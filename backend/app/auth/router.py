from fastapi import APIRouter, Depends, HTTPException, Query, Request, status
from sqlalchemy.orm import Session

from app.auth.email_otp import (
    create_email_verification_token,
    generate_otp,
    send_otp_email,
    store_otp,
    verify_stored_otp,
)
from app.auth.google_flow import authenticate_google_profile
from app.auth.oauth_google import google_authorization_url, google_exchange_and_profile
from app.auth.schemas import (
    GoogleExchangeRequest,
    LoginRequest,
    LogoutRequest,
    OAuthUrlResponse,
    OtpSendRequest,
    OtpSendResponse,
    OtpVerifyRequest,
    OtpVerifyResponse,
    PaidSignupRequest,
    RefreshRequest,
    SignupRequest,
    TokenPairResponse,
)
from app.auth.service import login, logout, refresh, signup, signup_with_payment
from app.core.config import settings
from app.core.database import get_db
from app.core.rate_limit import check_rate_limit, rate_limit
from app.core.redirects import assert_frontend_redirect_allowed
from app.shared.models import User

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/otp/send", response_model=OtpSendResponse)
def otp_send(payload: OtpSendRequest, request: Request, db: Session = Depends(get_db)):
    check_rate_limit(request, "otp_send", 5, 600)
    check_rate_limit(request, "otp_send_email", 5, 600, extra=str(payload.email).lower())
    email = str(payload.email).lower().strip()
    existing = db.query(User).filter(User.email == email).first()
    if payload.purpose == "signup" and existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered. Please log in.")

    otp = generate_otp()
    store_otp(email=email, purpose=payload.purpose, otp=otp)
    try:
        send_otp_email(to_email=email, otp=otp)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Could not send verification email. Try again shortly.",
        ) from exc

    debug = (
        otp
        if (not settings.is_production and (settings.email_provider or "console").strip().lower() == "console")
        else None
    )
    return OtpSendResponse(
        ok=True,
        message="OTP sent to your email",
        expires_in_seconds=settings.otp_ttl_seconds,
        debug_otp=debug,
    )


@router.post("/otp/verify", response_model=OtpVerifyResponse)
def otp_verify(payload: OtpVerifyRequest, request: Request):
    check_rate_limit(request, "otp_verify", 20, 600)
    email = str(payload.email).lower().strip()
    if not verify_stored_otp(email=email, purpose=payload.purpose, otp=payload.otp):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid or expired OTP")
    token = create_email_verification_token(email)
    return OtpVerifyResponse(email_verification_token=token, email=email)


@router.post("/signup", response_model=TokenPairResponse)
def signup_route(
    payload: SignupRequest,
    db: Session = Depends(get_db),
    _: None = Depends(rate_limit("signup", 8, 60)),
):
    return signup(db, payload)


@router.post("/signup-paid", response_model=TokenPairResponse)
def signup_paid_route(payload: PaidSignupRequest, db: Session = Depends(get_db)):
    return signup_with_payment(db, payload)


@router.post("/login", response_model=TokenPairResponse)
def login_route(
    payload: LoginRequest,
    db: Session = Depends(get_db),
    _: None = Depends(rate_limit("login", 10, 60)),
):
    return login(db, payload)


@router.post("/refresh", response_model=TokenPairResponse)
def refresh_route(
    payload: RefreshRequest,
    db: Session = Depends(get_db),
    _: None = Depends(rate_limit("refresh", 30, 60)),
):
    return refresh(db, payload.refresh_token)


@router.post("/logout")
def logout_route(payload: LogoutRequest, db: Session = Depends(get_db)):
    return logout(db, payload.refresh_token)


@router.get("/google/url", response_model=OAuthUrlResponse)
def google_oauth_url(
    redirect_uri: str = Query(..., description="SPA callback URL matching Google OAuth client."),
    _: None = Depends(rate_limit("google_url", 30, 60)),
):
    assert_frontend_redirect_allowed(redirect_uri)
    return {"url": google_authorization_url(frontend_redirect_uri=redirect_uri)}


@router.post("/google/exchange", response_model=TokenPairResponse)
async def google_exchange(
    payload: GoogleExchangeRequest,
    db: Session = Depends(get_db),
    _: None = Depends(rate_limit("google_exchange", 20, 60)),
):
    assert_frontend_redirect_allowed(payload.redirect_uri)
    profile = await google_exchange_and_profile(code=payload.code, frontend_redirect_uri=payload.redirect_uri)
    return authenticate_google_profile(db, profile)
