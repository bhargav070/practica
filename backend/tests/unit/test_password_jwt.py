from datetime import datetime, timedelta, UTC

from jose import JWTError, jwt

from app.core.config import settings
from app.core.security import (
    _create_token,
    create_access_token,
    create_refresh_token,
    hash_password,
    verify_password,
)


def test_password_hash_roundtrip():
    hashed = hash_password("Testpass1!")
    assert hashed != "Testpass1!"
    assert verify_password("Testpass1!", hashed)
    assert not verify_password("wrong", hashed)


def test_verify_password_none_hash():
    assert verify_password("anything", None) is False


def test_access_token_type_and_sub():
    token = create_access_token("user-1")
    payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
    assert payload["type"] == "access"
    assert payload["sub"] == "user-1"
    assert "jti" in payload


def test_refresh_token_type():
    token = create_refresh_token("user-1")
    payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
    assert payload["type"] == "refresh"


def test_expired_token_rejected():
    token = _create_token("user-1", timedelta(seconds=-5), "access")
    try:
        jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
        expired = False
    except JWTError:
        expired = True
    assert expired
    assert datetime.now(UTC)
