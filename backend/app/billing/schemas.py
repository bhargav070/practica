from pydantic import BaseModel, EmailStr, Field


class PlanItem(BaseModel):
    sku: str
    title: str
    amount_inr: float
    amount_paise: int
    description: str


class SubscriptionStateResponse(BaseModel):
    sku: str = "free"
    status: str = "inactive"
    tier: str = "free"
    premium_all_exams: bool = False
    entitled_exam_codes: list[str] = Field(default_factory=list)


class MockPurchaseRequest(BaseModel):
    sku: str = Field(pattern="^(exam_single|exam_all)$")
    exam_code: str | None = Field(
        default=None,
        description="Required when sku=exam_single. Grants access to exactly one exam catalogue.",
        min_length=2,
        max_length=64,
    )


class CheckoutCreateRequest(BaseModel):
    purpose: str = Field(pattern="^(signup|purchase)$")
    sku: str = Field(pattern="^(exam_single|exam_all)$")
    exam_code: str | None = Field(default=None, min_length=2, max_length=64)
    # Required for purpose=signup
    email: EmailStr | None = None
    full_name: str | None = Field(default=None, min_length=2, max_length=120)
    password: str | None = Field(default=None, min_length=8, max_length=128)
    email_verification_token: str | None = Field(default=None, min_length=20, max_length=4096)


class CheckoutCreateResponse(BaseModel):
    checkout_id: str
    provider: str
    key_id: str
    order_id: str
    amount_paise: int
    currency: str = "INR"
    sku: str
    exam_code: str | None = None
    purpose: str
    prefill: dict
    mock_payment: dict | None = None


class CheckoutVerifyRequest(BaseModel):
    checkout_id: str
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str


class CheckoutVerifyResponse(BaseModel):
    kind: str
    # signup
    access_token: str | None = None
    refresh_token: str | None = None
    token_type: str | None = "bearer"
    # purchase
    sku: str | None = None
    status: str | None = None
    tier: str | None = None
    premium_all_exams: bool | None = None
    entitled_exam_codes: list[str] | None = None


class MockConfirmRequest(BaseModel):
    checkout_id: str


class MockConfirmResponse(BaseModel):
    checkout_id: str
    razorpay_order_id: str
    razorpay_payment_id: str
    razorpay_signature: str
