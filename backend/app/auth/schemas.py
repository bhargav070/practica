from pydantic import BaseModel, EmailStr, Field





class SignupRequest(BaseModel):

    email: EmailStr

    full_name: str = Field(min_length=2, max_length=120)

    password: str = Field(min_length=8, max_length=128)

    # Optional: guest signup without OTP. Required for paid signup checkout (verify before pay).
    email_verification_token: str | None = Field(default=None, min_length=20, max_length=4096)





class PaidSignupRequest(BaseModel):

    email: EmailStr

    full_name: str = Field(min_length=2, max_length=120)

    password: str = Field(min_length=8, max_length=128)

    sku: str = Field(pattern="^(exam_single|exam_all)$")

    exam_code: str | None = Field(default=None, min_length=2, max_length=64)

    payment_method: str = Field(pattern="^(card|upi)$")

    card_number: str | None = None

    card_expiry: str | None = None

    card_cvv: str | None = None

    card_name: str | None = None

    upi_id: str | None = None





class LoginRequest(BaseModel):

    email: EmailStr

    password: str





class TokenPairResponse(BaseModel):

    access_token: str

    refresh_token: str

    token_type: str = "bearer"





class RefreshRequest(BaseModel):

    refresh_token: str





class LogoutRequest(BaseModel):

    refresh_token: str





class OAuthUrlResponse(BaseModel):

    url: str





class GoogleExchangeRequest(BaseModel):

    code: str = Field(min_length=10, max_length=4096)

    redirect_uri: str = Field(

        min_length=8,

        max_length=2048,

        description="Exact redirect_uri registered with Google OAuth client",

    )





class OtpSendRequest(BaseModel):

    email: EmailStr

    purpose: str = Field(default="signup", pattern="^(signup|checkout)$")





class OtpSendResponse(BaseModel):

    ok: bool = True

    message: str = "OTP sent"

    expires_in_seconds: int

    # Dev convenience — only populated when email_provider=console

    debug_otp: str | None = None





class OtpVerifyRequest(BaseModel):

    email: EmailStr

    otp: str = Field(min_length=4, max_length=8)

    purpose: str = Field(default="signup", pattern="^(signup|checkout)$")





class OtpVerifyResponse(BaseModel):

    email_verification_token: str

    email: EmailStr

