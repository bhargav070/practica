from app.auth.email_otp import store_otp, verify_stored_otp


def test_otp_memory_roundtrip(monkeypatch):
    import app.auth.email_otp as otp

    monkeypatch.setattr(otp, "_redis", lambda: None)
    otp._memory_otps.clear()
    store_otp(email="a@b.co", purpose="signup", otp="123456")
    assert verify_stored_otp(email="a@b.co", purpose="signup", otp="123456") is True
    assert verify_stored_otp(email="a@b.co", purpose="signup", otp="123456") is False


def test_redis_unavailable_degrades_to_memory(monkeypatch):
    import app.auth.email_otp as otp

    monkeypatch.setattr(otp, "_redis", lambda: None)
    otp._memory_otps.clear()
    store_otp(email="deg@b.co", purpose="signup", otp="654321")
    assert verify_stored_otp(email="deg@b.co", purpose="signup", otp="654321") is True


def test_production_otp_requires_redis(monkeypatch):
    import app.auth.email_otp as otp
    from fastapi import HTTPException

    monkeypatch.setattr(otp, "_redis", lambda: None)
    monkeypatch.setattr(otp.settings, "environment", "production")
    try:
        store_otp(email="prod@b.co", purpose="signup", otp="111111")
        raised = False
    except HTTPException as exc:
        raised = exc.status_code == 503
    assert raised


def test_redis_hit_miss_when_available():
    """If Redis is up, OTP should round-trip; if down, in-memory fallback still works."""
    store_otp(email="r@b.co", purpose="signup", otp="111222")
    assert verify_stored_otp(email="r@b.co", purpose="signup", otp="000000") is False
    assert verify_stored_otp(email="r@b.co", purpose="signup", otp="111222") is True
