import pytest
from fastapi import HTTPException

from app.core.redirects import assert_frontend_redirect_allowed


def test_allowlisted_localhost_callback():
    assert_frontend_redirect_allowed("http://localhost:8080/login/google/callback")


def test_reject_open_redirect():
    with pytest.raises(HTTPException) as exc:
        assert_frontend_redirect_allowed("https://evil.example/steal")
    assert exc.value.status_code == 400


def test_reject_missing_scheme():
    with pytest.raises(HTTPException):
        assert_frontend_redirect_allowed("javascript:alert(1)")
