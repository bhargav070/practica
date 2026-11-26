from unittest.mock import patch

from fastapi import HTTPException
from sqlalchemy.exc import OperationalError


def test_google_unavailable(client):
    with patch(
        "app.auth.router.google_exchange_and_profile",
        side_effect=HTTPException(status_code=401, detail="Google token exchange failed."),
    ):
        r = client.post(
            "/api/v1/auth/google/exchange",
            json={"code": "valid-looking-authorization-code", "redirect_uri": "http://localhost:8080/login/google/callback"},
        )
    assert r.status_code == 401
    assert "traceback" not in r.text.lower()


def test_razorpay_order_failure_is_controlled(client, free_user, monkeypatch):
    from app.core.config import settings

    monkeypatch.setattr(settings, "payment_provider", "razorpay")
    monkeypatch.setattr(settings, "razorpay_key_id", "rzp_test_x")
    monkeypatch.setattr(settings, "razorpay_key_secret", "secret")
    with patch("app.billing.razorpay_client.create_order", side_effect=HTTPException(status_code=502, detail="Payment provider unavailable.")):
        r = client.post(
            "/api/v1/billing/checkout/create",
            headers=free_user["headers"],
            json={"purpose": "purchase", "sku": "exam_all"},
        )
    assert r.status_code == 502
    assert "secret" not in r.text.lower()


def test_database_error_handler_shape():
    from fastapi.testclient import TestClient
    from app.main import app, database_unavailable_handler
    from starlette.requests import Request

    # Handler is registered; invoke directly
    class Dummy:
        pass

    # Use the registered handler via a synthetic OperationalError
    import asyncio

    async def _run():
        req = Request({"type": "http", "method": "GET", "path": "/", "headers": [], "query_string": b""})
        resp = await database_unavailable_handler(req, OperationalError("select", {}, Exception("down")))
        assert resp.status_code == 503
        assert b"unavailable" in resp.body.lower()

    asyncio.run(_run())
