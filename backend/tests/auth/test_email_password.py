from uuid import uuid4

from jose import jwt

from app.core.config import settings
from app.core.security import create_access_token, hash_password
from app.shared.models import User


def test_signup_duplicate_email(client, catalogue):
    email = f"dup-{uuid4().hex[:8]}@example.com"
    body = {
        "email": email,
        "full_name": "One",
        "password": "Testpass1!",
    }
    assert client.post("/api/v1/auth/signup", json=body).status_code == 200
    assert client.post("/api/v1/auth/signup", json=body).status_code == 409


def test_invalid_email_rejected(client):
    r = client.post("/api/v1/auth/login", json={"email": "not-an-email", "password": "x"})
    assert r.status_code == 422


def test_signup_short_password(client):
    r = client.post(
        "/api/v1/auth/signup",
        json={
            "email": "a@b.co",
            "full_name": "Ab",
            "password": "short",
            "email_verification_token": "x" * 24,
        },
    )
    assert r.status_code == 422


def test_login_and_me(free_user, client):
    r = client.get("/api/v1/me", headers=free_user["headers"])
    assert r.status_code == 200
    body = r.json()
    assert body["tier"] == "free"
    assert "email" in body


def test_incorrect_password(client, free_user):
    me = client.get("/api/v1/me", headers=free_user["headers"]).json()
    r = client.post("/api/v1/auth/login", json={"email": me["email"], "password": "WrongPass1!"})
    assert r.status_code == 401


def test_inactive_account_cannot_login(client, db, catalogue):
    email = f"inact-{uuid4().hex[:8]}@example.com"
    user = User(
        email=email,
        full_name="Inactive",
        password_hash=hash_password("Testpass1!"),
        is_active=False,
    )
    db.add(user)
    db.commit()
    r = client.post("/api/v1/auth/login", json={"email": email, "password": "Testpass1!"})
    assert r.status_code == 401


def test_refresh_rotates_and_old_refresh_fails(client, free_user):
    old = free_user["tokens"]["refresh_token"]
    r = client.post("/api/v1/auth/refresh", json={"refresh_token": old})
    assert r.status_code == 200
    again = client.post("/api/v1/auth/refresh", json={"refresh_token": old})
    assert again.status_code == 401


def test_malformed_access_token(client):
    r = client.get("/api/v1/me", headers={"Authorization": "Bearer not-a-jwt"})
    assert r.status_code == 401


def test_refresh_token_cannot_be_used_as_access(client, free_user):
    r = client.get(
        "/api/v1/me",
        headers={"Authorization": f"Bearer {free_user['tokens']['refresh_token']}"},
    )
    assert r.status_code == 401


def test_expired_access_token(client, db, catalogue):
    user = User(email=f"exp-{uuid4().hex[:8]}@example.com", full_name="E", password_hash=hash_password("Testpass1!"))
    db.add(user)
    db.commit()
    from datetime import timedelta
    from app.core.security import _create_token

    token = _create_token(str(user.id), timedelta(seconds=-2), "access")
    r = client.get("/api/v1/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 401


def test_logout_revokes_refresh(client, free_user):
    refresh = free_user["tokens"]["refresh_token"]
    r = client.post("/api/v1/auth/logout", json={"refresh_token": refresh})
    assert r.status_code == 200
    again = client.post("/api/v1/auth/refresh", json={"refresh_token": refresh})
    assert again.status_code == 401


def test_google_only_user_password_login_fails(client, db, catalogue):
    email = f"go-{uuid4().hex[:8]}@example.com"
    db.add(
        User(
            email=email,
            full_name="Google Only",
            password_hash=None,
            oauth_provider="google",
            oauth_subject="sub-xyz",
        )
    )
    db.commit()
    r = client.post("/api/v1/auth/login", json={"email": email, "password": "Testpass1!"})
    assert r.status_code == 401
