from unittest.mock import AsyncMock, patch
from uuid import uuid4

from app.shared.models import User
from app.core.security import hash_password
from app.core.entitlements import grant_exam_id


def test_google_url_requires_allowlisted_redirect(client):
    bad = client.get("/api/v1/auth/google/url", params={"redirect_uri": "https://phish.example/cb"})
    assert bad.status_code == 400
    ok = client.get(
        "/api/v1/auth/google/url",
        params={"redirect_uri": "http://localhost:8080/login/google/callback"},
    )
    assert ok.status_code == 200
    assert "accounts.google.com" in ok.json()["url"]
    assert "test-google-client-id" in ok.json()["url"]


def test_google_exchange_invalid_code(client):
    with patch(
        "app.auth.router.google_exchange_and_profile",
        AsyncMock(side_effect=__import__("fastapi").HTTPException(status_code=401, detail="Google token exchange failed.")),
    ):
        r = client.post(
            "/api/v1/auth/google/exchange",
            json={"code": "invalid-code-value", "redirect_uri": "http://localhost:8080/login/google/callback"},
        )
    assert r.status_code == 401


def test_google_missing_email_and_sub(client):
    from app.auth.google_flow import authenticate_google_profile
    from fastapi import HTTPException
    import pytest
    from app.core.database import SessionLocal

    db = SessionLocal()
    try:
        with pytest.raises(HTTPException):
            authenticate_google_profile(db, {"sub": "x"})
        with pytest.raises(HTTPException):
            authenticate_google_profile(db, {"email": "a@b.co"})
    finally:
        db.close()


def test_new_google_user_has_null_password(client, db, catalogue):
    email = f"gnew-{uuid4().hex[:8]}@example.com"
    profile = {"sub": "google-sub-new", "email": email, "name": "G New"}
    with patch("app.auth.router.google_exchange_and_profile", AsyncMock(return_value=profile)):
        r = client.post(
            "/api/v1/auth/google/exchange",
            json={"code": "valid-looking-authorization-code", "redirect_uri": "http://localhost:8080/login/google/callback"},
        )
    assert r.status_code == 200
    user = db.query(User).filter(User.email == email).first()
    assert user is not None
    assert user.password_hash is None
    assert user.oauth_provider == "google"
    assert user.premium_all_exams is False


def test_existing_google_user_login(client, db, catalogue):
    email = f"gex-{uuid4().hex[:8]}@example.com"
    db.add(User(email=email, full_name="Old", password_hash=None, oauth_provider="google", oauth_subject="same-sub"))
    db.commit()
    profile = {"sub": "same-sub", "email": email, "name": "Old"}
    with patch("app.auth.router.google_exchange_and_profile", AsyncMock(return_value=profile)):
        r = client.post(
            "/api/v1/auth/google/exchange",
            json={"code": "valid-looking-authorization-code", "redirect_uri": "http://localhost:8080/login/google/callback"},
        )
    assert r.status_code == 200
    assert db.query(User).filter(User.email == email).count() == 1


def test_link_google_to_email_account_preserves_premium(client, db, catalogue):
    email = f"link-{uuid4().hex[:8]}@example.com"
    user = User(email=email, full_name="Paid", password_hash=hash_password("Testpass1!"), premium_all_exams=True)
    db.add(user)
    db.flush()
    grant_exam_id(db, user, catalogue["upsc"].id)
    db.commit()
    profile = {"sub": "link-sub", "email": email, "name": "Paid"}
    with patch("app.auth.router.google_exchange_and_profile", AsyncMock(return_value=profile)):
        r = client.post(
            "/api/v1/auth/google/exchange",
            json={"code": "valid-looking-authorization-code", "redirect_uri": "http://localhost:8080/login/google/callback"},
        )
    assert r.status_code == 200
    db.refresh(user)
    assert user.premium_all_exams is True
    assert user.oauth_subject == "link-sub"
    assert user.password_hash is not None


def test_google_exchange_rejects_bad_redirect(client):
    r = client.post(
        "/api/v1/auth/google/exchange",
        json={"code": "valid-looking-authorization-code", "redirect_uri": "https://evil.test/cb"},
    )
    assert r.status_code == 400
