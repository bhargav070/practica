from uuid import uuid4


def test_otp_wrong_code(client, catalogue):
    email = f"otp-{uuid4().hex[:8]}@example.com"
    send = client.post("/api/v1/auth/otp/send", json={"email": email, "purpose": "signup"})
    assert send.status_code == 200
    bad = client.post(
        "/api/v1/auth/otp/verify",
        json={"email": email, "otp": "000000", "purpose": "signup"},
    )
    assert bad.status_code == 400


def test_otp_consumed_once(client, catalogue):
    email = f"otp2-{uuid4().hex[:8]}@example.com"
    send = client.post("/api/v1/auth/otp/send", json={"email": email, "purpose": "signup"})
    otp = send.json()["debug_otp"]
    ok = client.post("/api/v1/auth/otp/verify", json={"email": email, "otp": otp, "purpose": "signup"})
    assert ok.status_code == 200
    again = client.post("/api/v1/auth/otp/verify", json={"email": email, "otp": otp, "purpose": "signup"})
    assert again.status_code == 400


def test_guest_signup_without_otp(client):
    from uuid import uuid4

    email = f"guest-{uuid4().hex[:8]}@example.com"
    r = client.post(
        "/api/v1/auth/signup",
        json={"email": email, "full_name": "Guest User", "password": "Testpass1!"},
    )
    assert r.status_code == 200
    assert "access_token" in r.json()


def test_signup_rejects_invalid_verification_token(client):
    from uuid import uuid4

    email = f"badtok-{uuid4().hex[:8]}@example.com"
    r = client.post(
        "/api/v1/auth/signup",
        json={
            "email": email,
            "full_name": "Hello",
            "password": "Testpass1!",
            "email_verification_token": "totally-invalid-token-value-here",
        },
    )
    assert r.status_code == 400
