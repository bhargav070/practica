from app.core.production import assert_production_safe


def test_production_rejects_default_jwt(monkeypatch):
    from app.core import production as prod

    monkeypatch.setattr(prod.settings, "environment", "production")
    monkeypatch.setattr(prod.settings, "jwt_secret_key", "change_me_in_production")
    monkeypatch.setattr(prod.settings, "debug", False)
    monkeypatch.setattr(prod.settings, "dev_bypass_entitlements", False)
    monkeypatch.setattr(prod.settings, "auto_create_tables", False)
    monkeypatch.setattr(prod.settings, "email_provider", "smtp")
    monkeypatch.setattr(prod.settings, "payment_provider", "razorpay")
    monkeypatch.setattr(prod.settings, "razorpay_key_id", "rzp_live_x")
    monkeypatch.setattr(prod.settings, "razorpay_key_secret", "secret")
    monkeypatch.setattr(prod.settings, "cors_origins", ["https://practica.example"])
    try:
        assert_production_safe()
        ok = True
    except RuntimeError as exc:
        ok = False
        assert "JWT_SECRET_KEY" in str(exc)
    assert ok is False


def test_non_production_allows_dev_defaults():
    assert_production_safe()


def test_production_rejects_wildcard_cors(monkeypatch):
    from app.core import production as prod

    monkeypatch.setattr(prod.settings, "environment", "production")
    monkeypatch.setattr(prod.settings, "jwt_secret_key", "a" * 32)
    monkeypatch.setattr(prod.settings, "debug", False)
    monkeypatch.setattr(prod.settings, "dev_bypass_entitlements", False)
    monkeypatch.setattr(prod.settings, "auto_create_tables", False)
    monkeypatch.setattr(prod.settings, "email_provider", "smtp")
    monkeypatch.setattr(prod.settings, "payment_provider", "razorpay")
    monkeypatch.setattr(prod.settings, "razorpay_key_id", "rzp_live_x")
    monkeypatch.setattr(prod.settings, "razorpay_key_secret", "secret")
    monkeypatch.setattr(prod.settings, "cors_origins", ["*"])
    try:
        assert_production_safe()
        raised = False
    except RuntimeError as exc:
        raised = "wildcard" in str(exc).lower()
    assert raised
