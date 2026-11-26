import hashlib
import hmac
import json
from uuid import uuid4


def _otp_token(client, email: str) -> str:
    send = client.post("/api/v1/auth/otp/send", json={"email": email, "purpose": "signup"})
    otp = send.json()["debug_otp"]
    return client.post(
        "/api/v1/auth/otp/verify",
        json={"email": email, "otp": otp, "purpose": "signup"},
    ).json()["email_verification_token"]


def test_plans_and_provider(client):
    plans = client.get("/api/v1/billing/plans")
    assert plans.status_code == 200
    skus = {p["sku"] for p in plans.json()}
    assert {"free", "exam_single", "exam_all"} <= skus
    provider = client.get("/api/v1/billing/provider")
    assert provider.status_code == 200
    assert provider.json()["provider"] == "mock"


def test_mock_purchase_exam_single(client, free_user, catalogue):
    r = client.post(
        "/api/v1/billing/purchase/mock",
        headers=free_user["headers"],
        json={"sku": "exam_single", "exam_code": "ssc_cgl"},
    )
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["tier"] in {"paid", "premium"}
    assert "ssc_cgl" in body["entitled_exam_codes"]
    subjects = client.get("/api/v1/subjects", params={"exam_code": "ssc_cgl"}, headers=free_user["headers"])
    assert subjects.status_code == 200


def test_mock_purchase_exam_all(client, free_user):
    r = client.post(
        "/api/v1/billing/purchase/mock",
        headers=free_user["headers"],
        json={"sku": "exam_all"},
    )
    assert r.status_code == 200
    assert r.json()["premium_all_exams"] is True


def test_checkout_purchase_happy_path(client, free_user, catalogue):
    created = client.post(
        "/api/v1/billing/checkout/create",
        headers=free_user["headers"],
        json={"purpose": "purchase", "sku": "exam_single", "exam_code": "ssc_cgl"},
    )
    assert created.status_code == 200, created.text
    checkout_id = created.json()["checkout_id"]
    confirm = client.post("/api/v1/billing/checkout/mock-confirm", json={"checkout_id": checkout_id})
    assert confirm.status_code == 200, confirm.text
    verify = client.post(
        "/api/v1/billing/checkout/verify",
        json={
            "checkout_id": checkout_id,
            "razorpay_order_id": confirm.json()["razorpay_order_id"],
            "razorpay_payment_id": confirm.json()["razorpay_payment_id"],
            "razorpay_signature": confirm.json()["razorpay_signature"],
        },
    )
    assert verify.status_code == 200, verify.text
    assert verify.json()["kind"] == "purchase"
    assert "ssc_cgl" in verify.json()["entitled_exam_codes"]


def test_invalid_payment_signature(client, free_user):
    created = client.post(
        "/api/v1/billing/checkout/create",
        headers=free_user["headers"],
        json={"purpose": "purchase", "sku": "exam_all"},
    )
    checkout_id = created.json()["checkout_id"]
    order_id = created.json()["order_id"]
    r = client.post(
        "/api/v1/billing/checkout/verify",
        json={
            "checkout_id": checkout_id,
            "razorpay_order_id": order_id,
            "razorpay_payment_id": "pay_mock_deadbeef",
            "razorpay_signature": "0" * 64,
        },
    )
    assert r.status_code == 402


def test_verify_is_idempotent(client, free_user):
    created = client.post(
        "/api/v1/billing/checkout/create",
        headers=free_user["headers"],
        json={"purpose": "purchase", "sku": "exam_all"},
    )
    checkout_id = created.json()["checkout_id"]
    confirm = client.post("/api/v1/billing/checkout/mock-confirm", json={"checkout_id": checkout_id}).json()
    payload = {
        "checkout_id": checkout_id,
        "razorpay_order_id": confirm["razorpay_order_id"],
        "razorpay_payment_id": confirm["razorpay_payment_id"],
        "razorpay_signature": confirm["razorpay_signature"],
    }
    first = client.post("/api/v1/billing/checkout/verify", json=payload)
    second = client.post("/api/v1/billing/checkout/verify", json=payload)
    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json()["premium_all_exams"] is True
    assert second.json()["premium_all_exams"] is True


def test_signup_checkout(client, catalogue):
    email = f"pay-{uuid4().hex[:8]}@example.com"
    token = _otp_token(client, email)
    created = client.post(
        "/api/v1/billing/checkout/create",
        json={
            "purpose": "signup",
            "sku": "exam_all",
            "email": email,
            "full_name": "Paid Signup",
            "password": "Testpass1!",
            "email_verification_token": token,
        },
    )
    assert created.status_code == 200, created.text
    confirm = client.post("/api/v1/billing/checkout/mock-confirm", json={"checkout_id": created.json()["checkout_id"]}).json()
    verify = client.post(
        "/api/v1/billing/checkout/verify",
        json={
            "checkout_id": created.json()["checkout_id"],
            "razorpay_order_id": confirm["razorpay_order_id"],
            "razorpay_payment_id": confirm["razorpay_payment_id"],
            "razorpay_signature": confirm["razorpay_signature"],
        },
    )
    assert verify.status_code == 200
    assert verify.json()["kind"] == "signup"
    assert verify.json()["access_token"]


def test_webhook_rejects_bad_signature(client):
    r = client.post(
        "/api/v1/billing/webhooks/razorpay",
        content=b'{"event":"payment.captured"}',
        headers={"X-Razorpay-Signature": "nope", "Content-Type": "application/json"},
    )
    assert r.status_code == 400


def test_webhook_unknown_checkout_ok(client):
    body = json.dumps(
        {
            "event": "payment.captured",
            "payload": {"payment": {"entity": {"id": "pay_x", "order_id": "order_unknown", "notes": {}}}},
        }
    ).encode()
    sig = hmac.new(b"whsec_test_practica", body, hashlib.sha256).hexdigest()
    r = client.post(
        "/api/v1/billing/webhooks/razorpay",
        content=body,
        headers={"X-Razorpay-Signature": sig, "Content-Type": "application/json"},
    )
    assert r.status_code == 200
    assert r.json().get("ignored") == "unknown_checkout"


def test_webhook_idempotent_fulfillment(client, free_user):
    created = client.post(
        "/api/v1/billing/checkout/create",
        headers=free_user["headers"],
        json={"purpose": "purchase", "sku": "exam_all"},
    ).json()
    checkout_id = created["checkout_id"]
    order_id = created["order_id"]
    payload = {
        "event": "payment.captured",
        "payload": {
            "payment": {
                "entity": {
                    "id": "pay_wh_1",
                    "order_id": order_id,
                    "method": "upi",
                    "notes": {"checkout_id": checkout_id},
                }
            }
        },
    }
    body = json.dumps(payload).encode()
    sig = hmac.new(b"whsec_test_practica", body, hashlib.sha256).hexdigest()
    headers = {"X-Razorpay-Signature": sig, "Content-Type": "application/json"}
    first = client.post("/api/v1/billing/webhooks/razorpay", content=body, headers=headers)
    second = client.post("/api/v1/billing/webhooks/razorpay", content=body, headers=headers)
    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json().get("fulfilled") or first.json().get("already_fulfilled")
    assert second.json().get("already_fulfilled") or second.json().get("fulfilled")


def test_purchase_requires_auth(client):
    r = client.post("/api/v1/billing/checkout/create", json={"purpose": "purchase", "sku": "exam_all"})
    assert r.status_code == 401


def test_mismatched_order_id(client, free_user):
    created = client.post(
        "/api/v1/billing/checkout/create",
        headers=free_user["headers"],
        json={"purpose": "purchase", "sku": "exam_all"},
    ).json()
    confirm = client.post("/api/v1/billing/checkout/mock-confirm", json={"checkout_id": created["checkout_id"]}).json()
    r = client.post(
        "/api/v1/billing/checkout/verify",
        json={
            "checkout_id": created["checkout_id"],
            "razorpay_order_id": "order_mock_other",
            "razorpay_payment_id": confirm["razorpay_payment_id"],
            "razorpay_signature": confirm["razorpay_signature"],
        },
    )
    assert r.status_code == 400
