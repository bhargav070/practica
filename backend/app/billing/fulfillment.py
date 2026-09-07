"""Idempotent entitlement grant after a captured payment."""

from __future__ import annotations

from datetime import UTC, datetime, timedelta

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.entitlements import grant_exam_by_code
from app.core.security import create_access_token, create_refresh_token
from app.shared.models import CheckoutSession, Payment, RefreshToken, Subscription, User


def _issue_tokens(db: Session, user: User) -> dict:
    access = create_access_token(str(user.id))
    refresh = create_refresh_token(str(user.id))
    db.add(
        RefreshToken(
            user_id=user.id,
            token=refresh,
            expires_at=datetime.now(UTC) + timedelta(days=settings.refresh_token_exp_days),
        )
    )
    return {"access_token": access, "refresh_token": refresh, "token_type": "bearer"}


def _already_fulfilled_payment(db: Session, provider_payment_id: str) -> Payment | None:
    if not provider_payment_id:
        return None
    return (
        db.query(Payment)
        .filter(Payment.provider_payment_id == provider_payment_id, Payment.status == "captured")
        .first()
    )


def fulfill_checkout_session(
    db: Session,
    session: CheckoutSession,
    *,
    provider_payment_id: str,
    method: str = "",
    issue_tokens: bool = False,
) -> dict:
    """
    Grant plan access for a paid checkout session.

    Safe to call multiple times for the same payment id / session.
    Returns either tokens (signup) or subscription summary fields.
    """
    if session.status == "fulfilled" and session.user_id:
        user = db.query(User).filter(User.id == session.user_id).first()
        if not user:
            raise HTTPException(status_code=500, detail="Fulfilled session missing user.")
        if issue_tokens or session.purpose == "signup":
            tokens = _issue_tokens(db, user)
            db.commit()
            return {"kind": "signup", "tokens": tokens, "user_id": str(user.id), "already_fulfilled": True}
        from app.billing.service import subscription_state

        return {"kind": "purchase", "subscription": subscription_state(db, user), "already_fulfilled": True}

    existing = _already_fulfilled_payment(db, provider_payment_id)
    if existing and existing.user_id:
        session.status = "fulfilled"
        session.provider_payment_id = provider_payment_id
        session.fulfilled_at = datetime.now(UTC)
        session.user_id = existing.user_id
        db.add(session)
        user = db.query(User).filter(User.id == existing.user_id).first()
        if issue_tokens or session.purpose == "signup":
            tokens = _issue_tokens(db, user)
            db.commit()
            return {"kind": "signup", "tokens": tokens, "user_id": str(user.id), "already_fulfilled": True}
        from app.billing.service import subscription_state

        db.commit()
        return {"kind": "purchase", "subscription": subscription_state(db, user), "already_fulfilled": True}

    if session.purpose == "signup":
        user = _fulfill_signup(db, session, provider_payment_id=provider_payment_id, method=method)
        tokens = _issue_tokens(db, user)
        db.commit()
        return {"kind": "signup", "tokens": tokens, "user_id": str(user.id), "already_fulfilled": False}

    if session.purpose == "purchase":
        if not session.user_id:
            raise HTTPException(status_code=400, detail="Checkout session has no user.")
        user = db.query(User).filter(User.id == session.user_id, User.is_active.is_(True)).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found for checkout.")
        _grant_plan(db, user, session.sku, session.exam_code)
        _record_payment(db, user, session, provider_payment_id=provider_payment_id, method=method)
        session.status = "fulfilled"
        session.provider_payment_id = provider_payment_id
        session.fulfilled_at = datetime.now(UTC)
        db.add(session)
        from app.billing.service import subscription_state

        db.commit()
        db.refresh(user)
        return {"kind": "purchase", "subscription": subscription_state(db, user), "already_fulfilled": False}

    raise HTTPException(status_code=400, detail=f"Unsupported checkout purpose: {session.purpose}")


def _fulfill_signup(
    db: Session,
    session: CheckoutSession,
    *,
    provider_payment_id: str,
    method: str,
) -> User:
    email = (session.email or "").lower().strip()
    if not email or not session.password_hash or not session.full_name:
        raise HTTPException(status_code=400, detail="Incomplete signup checkout session.")

    existing = db.query(User).filter(User.email == email).first()
    if existing:
        # Same email already registered — attach payment if this payment is new, but do not overwrite password.
        user = existing
    else:
        user = User(
            email=email,
            full_name=session.full_name,
            password_hash=session.password_hash,
            premium_all_exams=session.sku == "exam_all",
        )
        db.add(user)
        db.flush()

    _grant_plan(db, user, session.sku, session.exam_code)
    _record_payment(db, user, session, provider_payment_id=provider_payment_id, method=method)
    session.status = "fulfilled"
    session.user_id = user.id
    session.provider_payment_id = provider_payment_id
    session.fulfilled_at = datetime.now(UTC)
    db.add(session)
    db.flush()
    return user


def _grant_plan(db: Session, user: User, sku: str, exam_code: str | None) -> Subscription:
    if sku == "exam_single":
        if not exam_code:
            raise HTTPException(status_code=400, detail="exam_code required for exam_single SKU.")
        if not grant_exam_by_code(db, user, exam_code.lower()):
            raise HTTPException(status_code=404, detail="Unknown exam code.")
    elif sku == "exam_all":
        user.premium_all_exams = True
        db.add(user)
    else:
        raise HTTPException(status_code=400, detail="Unsupported SKU.")

    sub = Subscription(user_id=user.id, plan=sku, status="active")
    db.add(sub)
    db.flush()
    return sub


def _record_payment(
    db: Session,
    user: User,
    session: CheckoutSession,
    *,
    provider_payment_id: str,
    method: str,
) -> Payment:
    if provider_payment_id:
        dup = (
            db.query(Payment)
            .filter(Payment.provider_payment_id == provider_payment_id)
            .first()
        )
        if dup:
            return dup

    sub = (
        db.query(Subscription)
        .filter(Subscription.user_id == user.id, Subscription.plan == session.sku)
        .order_by(Subscription.created_at.desc())
        .first()
    )
    payment = Payment(
        user_id=user.id,
        subscription_id=sub.id if sub else None,
        checkout_session_id=session.id,
        amount_paise=session.amount_paise,
        currency=session.currency or "INR",
        sku=session.sku,
        exam_code=session.exam_code,
        status="captured",
        method=method or "",
        provider=session.provider,
        provider_order_id=session.provider_order_id or "",
        provider_payment_id=provider_payment_id or "",
    )
    db.add(payment)
    db.flush()
    return payment


def sku_amount_paise(sku: str) -> int:
    if sku == "exam_single":
        return settings.sku_exam_single_paise
    if sku == "exam_all":
        return settings.sku_exam_all_paise
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unsupported SKU.")
