"""Razorpay HTTP client + signature helpers.

Uses the official `razorpay` SDK when available; falls back to httpx + HMAC
so local installs without the package still verify mock signatures.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from typing import Any

import httpx
from fastapi import HTTPException, status

from app.core.config import settings


class RazorpayError(Exception):
    pass


def razorpay_configured() -> bool:
    return bool(settings.razorpay_key_id.strip() and settings.razorpay_key_secret.strip())


def _basic_auth() -> tuple[str, str]:
    return settings.razorpay_key_id, settings.razorpay_key_secret


def create_order(*, amount_paise: int, receipt: str, notes: dict[str, str] | None = None) -> dict[str, Any]:
    """Create a Razorpay Order. Amount must be integer paise."""
    if amount_paise <= 0:
        raise HTTPException(status_code=400, detail="Invalid amount.")
    if not razorpay_configured():
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Razorpay is not configured. Set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET.",
        )

    payload = {
        "amount": int(amount_paise),
        "currency": "INR",
        "receipt": receipt[:40],
        "notes": notes or {},
        "payment_capture": 1,
    }

    try:
        import razorpay  # type: ignore

        client = razorpay.Client(auth=_basic_auth())
        return client.order.create(data=payload)
    except ImportError:
        pass
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Payment provider unavailable.",
        ) from exc

    try:
        with httpx.Client(timeout=20.0) as client:
            resp = client.post(
                "https://api.razorpay.com/v1/orders",
                json=payload,
                auth=_basic_auth(),
            )
        if resp.status_code >= 400:
            raise RazorpayError(resp.text)
        return resp.json()
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Payment provider unavailable.",
        ) from exc


def verify_payment_signature(*, order_id: str, payment_id: str, signature: str) -> bool:
    """HMAC-SHA256(order_id|payment_id) with key secret."""
    if not razorpay_configured():
        return False
    body = f"{order_id}|{payment_id}"
    expected = hmac.new(
        settings.razorpay_key_secret.encode("utf-8"),
        body.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()
    return hmac.compare_digest(expected, signature or "")


def verify_webhook_signature(*, body: bytes, signature: str) -> bool:
    secret = (settings.razorpay_webhook_secret or "").strip()
    if not secret:
        return False
    expected = hmac.new(secret.encode("utf-8"), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature or "")


def fetch_payment(payment_id: str) -> dict[str, Any]:
    if not razorpay_configured():
        raise HTTPException(status_code=503, detail="Razorpay is not configured.")
    try:
        import razorpay  # type: ignore

        client = razorpay.Client(auth=_basic_auth())
        return client.payment.fetch(payment_id)
    except ImportError:
        pass
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=502, detail="Payment provider unavailable.") from exc

    with httpx.Client(timeout=20.0) as client:
        resp = client.get(f"https://api.razorpay.com/v1/payments/{payment_id}", auth=_basic_auth())
    if resp.status_code >= 400:
        raise HTTPException(status_code=502, detail="Payment provider unavailable.")
    return resp.json()


def parse_webhook_event(body: bytes) -> dict[str, Any]:
    return json.loads(body.decode("utf-8"))
