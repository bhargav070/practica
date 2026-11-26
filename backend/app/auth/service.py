from datetime import UTC, datetime, timedelta

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.auth.email_otp import require_verified_email_token
from app.auth.schemas import LoginRequest, PaidSignupRequest, SignupRequest
from app.billing.payment_gateway import validate_and_charge
from app.core.config import settings
from app.core.security import create_access_token, create_refresh_token, hash_password, verify_password
from app.core.entitlements import grant_exam_by_code
from app.shared.models import Payment, RefreshToken, Subscription, User


def signup(db: Session, payload: SignupRequest):
    """Guest signup (email + password). OTP is only required for paid checkout, not free tier."""
    email = payload.email.lower().strip()
    token = (payload.email_verification_token or "").strip()
    if token:
        require_verified_email_token(token, email)

    existing = db.query(User).filter(User.email == email).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    user = User(
        email=email,
        full_name=payload.full_name.strip(),
        password_hash=hash_password(payload.password),
        premium_all_exams=False,
        is_active=True,
    )
    db.add(user)
    db.flush()
    tokens = _issue_tokens(db, user)
    db.commit()
    return tokens


def signup_with_payment(db: Session, payload: PaidSignupRequest):
    """Legacy mock card/UPI signup. Prefer POST /billing/checkout/* with Razorpay in production."""
    if settings.environment == "production" or settings.resolved_payment_provider() == "razorpay":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Use /billing/checkout/create and Razorpay Checkout. Direct card/UPI posting is disabled.",
        )

    existing = db.query(User).filter(User.email == payload.email.lower()).first()
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")

    if payload.sku == "exam_single":
        if not payload.exam_code:
            raise HTTPException(status_code=400, detail="exam_code required for exam_single SKU.")
        amount = settings.sku_exam_single_paise
    elif payload.sku == "exam_all":
        amount = settings.sku_exam_all_paise
    else:
        raise HTTPException(status_code=400, detail="Unsupported SKU.")

    receipt = validate_and_charge(
        method=payload.payment_method,
        amount_paise=amount,
        card_number=payload.card_number,
        card_expiry=payload.card_expiry,
        card_cvv=payload.card_cvv,
        card_name=payload.card_name,
        upi_id=payload.upi_id,
    )

    user = User(
        email=payload.email.lower(),
        full_name=payload.full_name,
        password_hash=hash_password(payload.password),
        premium_all_exams=payload.sku == "exam_all",
    )
    db.add(user)
    db.flush()

    if payload.sku == "exam_single":
        if not grant_exam_by_code(db, user, payload.exam_code.lower()):
            raise HTTPException(status_code=404, detail="Unknown exam code.")
    else:
        user.premium_all_exams = True

    sub = Subscription(user_id=user.id, plan=payload.sku, status="active")
    db.add(sub)
    db.flush()
    payment = Payment(
        user_id=user.id,
        subscription_id=sub.id,
        amount_paise=amount,
        sku=payload.sku,
        exam_code=payload.exam_code.lower() if payload.exam_code else None,
        status="captured",
        method=payload.payment_method,
        provider=receipt["provider"],
        provider_payment_id=receipt["provider_payment_id"],
    )
    db.add(payment)

    tokens = _issue_tokens(db, user)
    db.commit()
    return tokens


def login(db: Session, payload: LoginRequest):
    user = db.query(User).filter(User.email == payload.email.lower(), User.is_active.is_(True)).first()
    if not user or not user.password_hash or not verify_password(payload.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    tokens = _issue_tokens(db, user)
    db.commit()
    return tokens


def refresh(db: Session, refresh_token: str):
    token_row = (
        db.query(RefreshToken)
        .filter(RefreshToken.token == refresh_token, RefreshToken.is_revoked.is_(False), RefreshToken.expires_at > datetime.now(UTC))
        .first()
    )
    if not token_row:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

    user = db.query(User).filter(User.id == token_row.user_id, User.is_active.is_(True)).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token")

    token_row.is_revoked = True
    tokens = _issue_tokens(db, user)
    db.commit()
    return tokens


def logout(db: Session, refresh_token: str):
    token_row = db.query(RefreshToken).filter(RefreshToken.token == refresh_token, RefreshToken.is_revoked.is_(False)).first()
    if token_row:
        token_row.is_revoked = True
        db.commit()
    return {"success": True}


def ensure_demo_account(db: Session) -> None:
    """Idempotent demo account for testing without payment."""
    email = settings.demo_account_email.lower()
    user = db.query(User).filter(User.email == email).first()
    if not user:
        user = User(
            email=email,
            full_name="Demo Aspirant",
            password_hash=hash_password(settings.demo_account_password),
            premium_all_exams=True,
        )
        db.add(user)
        db.flush()
    else:
        user.premium_all_exams = True
        if not user.password_hash:
            user.password_hash = hash_password(settings.demo_account_password)
        db.add(user)
    db.commit()


def ensure_test_full_access_account(db: Session) -> None:
    """Local QA account (non-production only)."""
    if settings.is_production:
        return
    email = (settings.test_full_access_email or "t@gmail.com").lower().strip()
    password = settings.test_full_access_password or "123456789"
    user = db.query(User).filter(User.email == email).first()
    if not user:
        user = User(
            email=email,
            full_name="Test Full Access",
            password_hash=hash_password(password),
            premium_all_exams=True,
            is_active=True,
        )
        db.add(user)
    else:
        user.premium_all_exams = True
        user.password_hash = hash_password(password)
        user.is_active = True
        db.add(user)
    db.commit()


def _issue_tokens(db: Session, user: User):
    access = create_access_token(str(user.id))
    refresh = create_refresh_token(str(user.id))
    db.add(
        RefreshToken(
            user_id=user.id,
            token=refresh,
            expires_at=datetime.now(UTC) + timedelta(days=settings.refresh_token_exp_days),
        )
    )
    return {"access_token": access, "refresh_token": refresh}
