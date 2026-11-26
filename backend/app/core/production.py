"""Refuse unsafe production configuration at process start."""

from app.core.config import settings


_INSECURE_JWT = frozenset({"", "change_me_in_production", "secret", "changeme"})


def assert_production_safe() -> None:
    if not settings.is_production:
        return
    problems: list[str] = []
    if settings.jwt_secret_key.strip() in _INSECURE_JWT or len(settings.jwt_secret_key.strip()) < 32:
        problems.append("JWT_SECRET_KEY must be a unique secret of at least 32 characters")
    if settings.debug:
        problems.append("DEBUG must be false in production")
    if settings.dev_bypass_entitlements:
        problems.append("DEV_BYPASS_ENTITLEMENTS must be false in production")
    if settings.auto_create_tables:
        problems.append("AUTO_CREATE_TABLES must be false in production; use alembic upgrade head")
    if (settings.email_provider or "").strip().lower() == "console":
        problems.append("EMAIL_PROVIDER=console is not allowed in production")
    if settings.resolved_payment_provider() == "mock":
        problems.append("Mock payments are not allowed in production; configure Razorpay")
    if not settings.cors_origins:
        problems.append("CORS_ORIGINS must be an explicit https allowlist in production")
    if any(origin.strip() == "*" for origin in settings.cors_origins):
        problems.append("CORS_ORIGINS must not include a wildcard when credentials are enabled")
    if problems:
        raise RuntimeError("Unsafe production configuration: " + "; ".join(problems))
