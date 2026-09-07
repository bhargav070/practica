import json

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "UPSC Practice AI API"
    environment: str = "dev"
    api_v1_prefix: str = "/api/v1"
    debug: bool = True
    auto_create_tables: bool = False

    database_url: str = "postgresql+psycopg2://postgres:postgres@localhost:5432/upsc_practice_ai"
    redis_url: str = "redis://localhost:6379/0"

    jwt_secret_key: str = "change_me_in_production"
    jwt_algorithm: str = "HS256"
    access_token_exp_minutes: int = 1440  # 24h — session stays active until logout or refresh expiry
    refresh_token_exp_days: int = 30

    # Comma-separated in .env (CORS_ORIGINS) or JSON list; localhost vs 127.0.0.1 are different Origins.
    cors_origins: list[str] = [
        "http://localhost:3000",
        "http://localhost:8080",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:8080",
    ]
    # Dev-friendly fallback: allow localhost/127.0.0.1 on any port for browser apps.
    cors_allow_origin_regex: str = r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$"

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        if v is None:
            return v
        if isinstance(v, str):
            raw = v.strip()
            if raw.startswith("["):
                return json.loads(raw)
            return [part.strip() for part in raw.split(",") if part.strip()]
        return v

    # Legacy alias — free-tier peek catalogues (limited subjects/chapters/mocks).
    signup_grant_exam_codes: str = "upsc,gk"
    # Comma-separated exam codes free users may browse with free-tier limits (e.g. "upsc,gk").
    # Note: `gk` is also fully unlocked via SHARED_FREE_FULL_ACCESS in entitlements.
    free_tier_exam_codes: str = "upsc,gk"
    # Emergency local switch: skip exam entitlement checks on content routes.
    dev_bypass_entitlements: bool = False

    google_oauth_client_id: str = ""
    google_oauth_client_secret: str = ""

    # SKU prices (₹500 single exam, ₹1500 all exams / premium) in paise.
    sku_exam_single_paise: int = 50_000
    sku_exam_all_paise: int = 150_000

    # Email OTP (signup verification)
    otp_ttl_seconds: int = 600
    otp_length: int = 6
    email_verification_token_minutes: int = 30
    # console | smtp | resend
    email_provider: str = "console"
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_username: str = ""
    smtp_password: str = ""
    smtp_from: str = "Practica <noreply@practica.app>"
    smtp_use_tls: bool = True
    resend_api_key: str = ""
    resend_from: str = "Practica <noreply@practica.app>"

    # Payment gateway: mock | razorpay | auto (razorpay when keys present, else mock).
    payment_provider: str = "auto"
    razorpay_key_id: str = ""
    razorpay_key_secret: str = ""
    razorpay_webhook_secret: str = ""
    # Checkout sessions expire if unpaid (minutes).
    checkout_session_ttl_minutes: int = 45

    # Dummy account that skips payment (for local testing).
    demo_account_email: str = "demo@practica.app"
    demo_account_password: str = "Demo@12345"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    def resolved_payment_provider(self) -> str:
        mode = (self.payment_provider or "auto").strip().lower()
        if mode == "mock":
            return "mock"
        if mode == "razorpay":
            return "razorpay"
        # auto
        if self.razorpay_key_id.strip() and self.razorpay_key_secret.strip():
            return "razorpay"
        return "mock"

settings = Settings()
