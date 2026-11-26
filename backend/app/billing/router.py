import uuid

from fastapi import APIRouter, Depends, Header, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.billing.schemas import (
    CheckoutCreateRequest,
    CheckoutCreateResponse,
    CheckoutVerifyRequest,
    CheckoutVerifyResponse,
    MockConfirmRequest,
    MockConfirmResponse,
    MockPurchaseRequest,
    PlanItem,
    SubscriptionStateResponse,
)
from app.billing.service import (
    create_checkout,
    handle_razorpay_webhook,
    mock_confirm_payment,
    mock_purchase,
    subscription_state,
    verify_checkout,
)
from app.core.config import settings
from app.core.database import get_db
from app.core.deps import get_current_user, get_current_user_optional
from app.core.rate_limit import rate_limit
from app.shared.models import User

router = APIRouter(prefix="/billing", tags=["billing"])


@router.get("/plans", response_model=list[PlanItem])
def list_plans():
    return [
        PlanItem(
            sku="free",
            title="Free",
            amount_inr=0,
            amount_paise=0,
            description="2 subjects, top 3 chapters each, 1 mock test. Notes open to all. Missions: create plan only.",
        ),
        PlanItem(
            sku="exam_single",
            title="Paid — one course",
            amount_inr=settings.sku_exam_single_paise / 100,
            amount_paise=settings.sku_exam_single_paise,
            description="Unlock one exam catalogue fully (practice, mocks, missions). Buy more courses anytime at ₹500 each.",
        ),
        PlanItem(
            sku="exam_all",
            title="Premium — all courses",
            amount_inr=settings.sku_exam_all_paise / 100,
            amount_paise=settings.sku_exam_all_paise,
            description="Unlimited access to every exam catalogue on Practica.",
        ),
    ]


@router.get("/provider")
def payment_provider_info():
    provider = settings.resolved_payment_provider()
    return {
        "provider": provider,
        "key_id": settings.razorpay_key_id if provider == "razorpay" else "rzp_test_mock",
        "currency": "INR",
        "methods": ["upi", "card", "netbanking", "wallet"] if provider == "razorpay" else ["mock"],
    }


@router.get("/subscription", response_model=SubscriptionStateResponse)
def get_subscription_summary(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return subscription_state(db, user)


@router.post("/checkout/create", response_model=CheckoutCreateResponse)
def checkout_create(
    payload: CheckoutCreateRequest,
    db: Session = Depends(get_db),
    user: User | None = Depends(get_current_user_optional),
    _: None = Depends(rate_limit("checkout_create", 10, 60)),
):
    if payload.purpose == "purchase":
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Login required to purchase.")
        return create_checkout(
            db,
            purpose="purchase",
            sku=payload.sku,
            exam_code=payload.exam_code,
            user=user,
        )
    return create_checkout(
        db,
        purpose="signup",
        sku=payload.sku,
        exam_code=payload.exam_code,
        email=str(payload.email) if payload.email else None,
        full_name=payload.full_name,
        password=payload.password,
        email_verification_token=payload.email_verification_token,
    )


@router.post("/checkout/mock-confirm", response_model=MockConfirmResponse)
def checkout_mock_confirm(payload: MockConfirmRequest, db: Session = Depends(get_db)):
    if settings.is_production:
        raise HTTPException(status_code=403, detail="Mock confirm disabled in production.")
    try:
        checkout_id = uuid.UUID(payload.checkout_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Invalid checkout_id.") from exc
    return mock_confirm_payment(db, checkout_id)


@router.post("/checkout/verify", response_model=CheckoutVerifyResponse)
def checkout_verify(payload: CheckoutVerifyRequest, db: Session = Depends(get_db)):
    try:
        checkout_id = uuid.UUID(payload.checkout_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail="Invalid checkout_id.") from exc
    result = verify_checkout(
        db,
        checkout_id=checkout_id,
        razorpay_order_id=payload.razorpay_order_id,
        razorpay_payment_id=payload.razorpay_payment_id,
        razorpay_signature=payload.razorpay_signature,
    )
    return CheckoutVerifyResponse(**result)


@router.post("/webhooks/razorpay")
async def razorpay_webhook(
    request: Request,
    db: Session = Depends(get_db),
    x_razorpay_signature: str | None = Header(default=None, alias="X-Razorpay-Signature"),
):
    body = await request.body()
    if not x_razorpay_signature:
        raise HTTPException(status_code=400, detail="Missing X-Razorpay-Signature.")
    return handle_razorpay_webhook(db, body=body, signature=x_razorpay_signature)


@router.post("/purchase/mock", response_model=SubscriptionStateResponse)
def purchase_mock(payload: MockPurchaseRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if settings.is_production:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Mock checkout is disabled in production.")
    return mock_purchase(db, user, payload.sku, payload.exam_code)
