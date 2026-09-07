from __future__ import annotations

import uuid
from datetime import UTC, datetime, timedelta

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.billing import razorpay_client
from app.billing.fulfillment import fulfill_checkout_session, sku_amount_paise
from app.billing.payment_gateway import mock_order_id, mock_payment_id, mock_signature, verify_mock_signature
from app.auth.email_otp import require_verified_email_token
from app.core.config import settings
from app.core.entitlements import grant_exam_by_code, user_entitled_exam_codes, user_tier
from app.core.security import hash_password
from app.shared.models import CheckoutSession, Payment, Subscription, User


def subscription_state(db: Session, user: User) -> dict:
    sub = db.query(Subscription).filter(Subscription.user_id == user.id).order_by(Subscription.created_at.desc()).first()
    return {
        "sku": sub.plan if sub else "free",
        "status": sub.status if sub else "inactive",
        "tier": user_tier(db, user),
        "premium_all_exams": bool(user.premium_all_exams),
        "entitled_exam_codes": user_entitled_exam_codes(db, user),
    }


def mock_purchase(db: Session, user: User, sku: str, exam_code: str | None) -> dict:
    if sku == "exam_single":
        if not exam_code:
            raise HTTPException(status_code=400, detail="exam_code required for exam_single SKU.")
        amount = settings.sku_exam_single_paise
        if not grant_exam_by_code(db, user, exam_code.lower()):
            raise HTTPException(status_code=404, detail="Unknown exam code.")
        payment = Payment(user_id=user.id, amount_paise=amount, provider="mock_checkout", sku=sku, exam_code=exam_code)
        sub = Subscription(user_id=user.id, plan="exam_single", status="active")
        db.add_all([payment, sub])
        db.flush()
        payment.subscription_id = sub.id
        db.add(payment)

    elif sku == "exam_all":
        amount = settings.sku_exam_all_paise
        user.premium_all_exams = True
        payment = Payment(user_id=user.id, amount_paise=amount, provider="mock_checkout", sku=sku)
        sub = Subscription(user_id=user.id, plan="exam_all", status="active")
        db.add_all([payment, sub, user])
        db.flush()
        payment.subscription_id = sub.id
        db.add(payment)

    else:
        raise HTTPException(status_code=400, detail="Unsupported SKU.")

    db.commit()
    db.refresh(user)
    return subscription_state(db, user)


def create_checkout(
    db: Session,
    *,
    purpose: str,
    sku: str,
    exam_code: str | None,
    email: str | None = None,
    full_name: str | None = None,
    password: str | None = None,
    email_verification_token: str | None = None,
    user: User | None = None,
) -> dict:
    purpose = (purpose or "").strip().lower()
    if purpose not in ("signup", "purchase"):
        raise HTTPException(status_code=400, detail="purpose must be signup or purchase.")

    if sku == "exam_single" and not exam_code:
        raise HTTPException(status_code=400, detail="exam_code required for exam_single SKU.")

    amount = sku_amount_paise(sku)
    provider = settings.resolved_payment_provider()

    if purpose == "signup":
        if not email or not full_name or not password:
            raise HTTPException(status_code=400, detail="email, full_name, and password required for signup checkout.")
        if not email_verification_token:
            raise HTTPException(status_code=400, detail="Verify your email with OTP before checkout.")
        email_norm = email.lower().strip()
        require_verified_email_token(email_verification_token, email_norm)
        existing = db.query(User).filter(User.email == email_norm).first()
        if existing:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")
        session = CheckoutSession(
            purpose="signup",
            status="created",
            email=email_norm,
            full_name=full_name.strip(),
            password_hash=hash_password(password),
            sku=sku,
            exam_code=exam_code.lower() if exam_code else None,
            amount_paise=amount,
            currency="INR",
            provider=provider,
            expires_at=datetime.now(UTC) + timedelta(minutes=settings.checkout_session_ttl_minutes),
        )
        prefill_name = full_name.strip()
        prefill_email = email_norm
    else:
        if not user:
            raise HTTPException(status_code=401, detail="Authentication required for purchase checkout.")
        session = CheckoutSession(
            purpose="purchase",
            status="created",
            user_id=user.id,
            email=user.email,
            full_name=user.full_name,
            sku=sku,
            exam_code=exam_code.lower() if exam_code else None,
            amount_paise=amount,
            currency="INR",
            provider=provider,
            expires_at=datetime.now(UTC) + timedelta(minutes=settings.checkout_session_ttl_minutes),
        )
        prefill_name = user.full_name
        prefill_email = user.email

    db.add(session)
    db.flush()

    receipt = f"prac_{session.id.hex[:20]}"
    notes = {
        "checkout_id": str(session.id),
        "sku": sku,
        "purpose": purpose,
        "exam_code": (exam_code or "")[:64],
    }

    if provider == "razorpay":
        if settings.environment == "production" and not razorpay_client.razorpay_configured():
            raise HTTPException(
                status_code=503,
                detail="Razorpay keys missing in production. Set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET.",
            )
        order = razorpay_client.create_order(amount_paise=amount, receipt=receipt, notes=notes)
        order_id = order["id"]
        key_id = settings.razorpay_key_id
    else:
        order_id = mock_order_id()
        key_id = "rzp_test_mock"

    session.provider_order_id = order_id
    session.status = "pending_payment"
    db.add(session)
    db.commit()
    db.refresh(session)

    return {
        "checkout_id": str(session.id),
        "provider": provider,
        "key_id": key_id,
        "order_id": order_id,
        "amount_paise": amount,
        "currency": "INR",
        "sku": sku,
        "exam_code": session.exam_code,
        "purpose": purpose,
        "prefill": {"name": prefill_name, "email": prefill_email},
        "mock_payment": (
            {
                "razorpay_order_id": order_id,
                "razorpay_payment_id": "",  # filled on mock confirm
                "hint": "Call POST /billing/checkout/mock-confirm then verify, or use mock-confirm which returns verify payload.",
            }
            if provider == "mock"
            else None
        ),
    }


def mock_confirm_payment(db: Session, checkout_id: uuid.UUID) -> dict:
    """Dev-only: mark a mock order as paid and return signature payload for /verify."""
    if settings.resolved_payment_provider() != "mock" and settings.environment == "production":
        raise HTTPException(status_code=403, detail="Mock confirm disabled.")

    session = db.query(CheckoutSession).filter(CheckoutSession.id == checkout_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Checkout session not found.")
    if session.provider != "mock":
        raise HTTPException(status_code=400, detail="Checkout is not a mock session.")
    if session.status == "fulfilled":
        raise HTTPException(status_code=400, detail="Checkout already fulfilled.")
    if session.expires_at and session.expires_at < datetime.now(UTC):
        session.status = "expired"
        db.add(session)
        db.commit()
        raise HTTPException(status_code=410, detail="Checkout session expired.")

    payment_id = mock_payment_id()
    signature = mock_signature(session.provider_order_id, payment_id)
    session.status = "paid"
    session.provider_payment_id = payment_id
    db.add(session)
    db.commit()

    return {
        "checkout_id": str(session.id),
        "razorpay_order_id": session.provider_order_id,
        "razorpay_payment_id": payment_id,
        "razorpay_signature": signature,
    }


def verify_checkout(
    db: Session,
    *,
    checkout_id: uuid.UUID,
    razorpay_order_id: str,
    razorpay_payment_id: str,
    razorpay_signature: str,
) -> dict:
    session = db.query(CheckoutSession).filter(CheckoutSession.id == checkout_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Checkout session not found.")
    if session.expires_at and session.expires_at < datetime.now(UTC) and session.status not in ("fulfilled", "paid"):
        session.status = "expired"
        db.add(session)
        db.commit()
        raise HTTPException(status_code=410, detail="Checkout session expired.")

    if session.provider_order_id and session.provider_order_id != razorpay_order_id:
        raise HTTPException(status_code=400, detail="Order id mismatch.")

    if session.provider == "razorpay":
        ok = razorpay_client.verify_payment_signature(
            order_id=razorpay_order_id,
            payment_id=razorpay_payment_id,
            signature=razorpay_signature,
        )
        if not ok:
            raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="Invalid payment signature.")
    else:
        ok = verify_mock_signature(
            order_id=razorpay_order_id,
            payment_id=razorpay_payment_id,
            signature=razorpay_signature,
        )
        if not ok:
            raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="Invalid mock payment signature.")

    session.status = "paid"
    session.provider_payment_id = razorpay_payment_id
    db.add(session)
    db.flush()

    result = fulfill_checkout_session(
        db,
        session,
        provider_payment_id=razorpay_payment_id,
        method="",
        issue_tokens=session.purpose == "signup",
    )
    if result["kind"] == "signup":
        return {"kind": "signup", **result["tokens"]}
    return {"kind": "purchase", **result["subscription"]}


def handle_razorpay_webhook(db: Session, *, body: bytes, signature: str) -> dict:
    if not razorpay_client.verify_webhook_signature(body=body, signature=signature):
        raise HTTPException(status_code=400, detail="Invalid webhook signature.")

    event = razorpay_client.parse_webhook_event(body)
    event_name = event.get("event") or ""
    payload = event.get("payload") or {}

    if event_name not in ("payment.captured", "order.paid"):
        return {"ok": True, "ignored": event_name}

    payment_entity = ((payload.get("payment") or {}).get("entity")) or {}
    order_entity = ((payload.get("order") or {}).get("entity")) or {}

    payment_id = payment_entity.get("id") or ""
    order_id = payment_entity.get("order_id") or order_entity.get("id") or ""
    method = payment_entity.get("method") or ""
    notes = payment_entity.get("notes") or order_entity.get("notes") or {}
    checkout_id_raw = notes.get("checkout_id") if isinstance(notes, dict) else None

    session: CheckoutSession | None = None
    if checkout_id_raw:
        try:
            session = db.query(CheckoutSession).filter(CheckoutSession.id == uuid.UUID(str(checkout_id_raw))).first()
        except ValueError:
            session = None
    if session is None and order_id:
        session = db.query(CheckoutSession).filter(CheckoutSession.provider_order_id == order_id).first()

    if not session:
        return {"ok": True, "ignored": "unknown_checkout", "order_id": order_id}

    if session.status == "fulfilled":
        return {"ok": True, "already_fulfilled": True, "checkout_id": str(session.id)}

    if not payment_id:
        # order.paid without nested payment — leave for payment.captured
        if event_name == "order.paid":
            session.status = "paid"
            db.add(session)
            db.commit()
            return {"ok": True, "marked_paid": True}
        raise HTTPException(status_code=400, detail="Webhook missing payment id.")

    session.status = "paid"
    session.provider_payment_id = payment_id
    db.add(session)
    db.flush()
    fulfill_checkout_session(db, session, provider_payment_id=payment_id, method=method)
    return {"ok": True, "fulfilled": True, "checkout_id": str(session.id)}
