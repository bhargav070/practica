"""Simulated card + UPI validation for local/dev checkout only.

Accepted test credentials (documented in README):
  Card: 4111111111111111 · any future expiry · any 3-digit CVV
  UPI:  success@upi

Production must use Razorpay Checkout — never send raw card data to our API.
"""

from __future__ import annotations

import re
import uuid
from datetime import UTC, datetime

from fastapi import HTTPException, status


TEST_CARD = "4111111111111111"
TEST_UPI = "success@upi"


def _luhn_ok(number: str) -> bool:
    digits = [int(c) for c in number if c.isdigit()]
    if len(digits) < 13 or len(digits) > 19:
        return False
    checksum = 0
    parity = len(digits) % 2
    for i, d in enumerate(digits):
        if i % 2 == parity:
            d *= 2
            if d > 9:
                d -= 9
        checksum += d
    return checksum % 10 == 0


def validate_and_charge(
    *,
    method: str,
    amount_paise: int,
    card_number: str | None = None,
    card_expiry: str | None = None,
    card_cvv: str | None = None,
    card_name: str | None = None,
    upi_id: str | None = None,
) -> dict:
    """Validate payment details and return a provider payment receipt (mock only)."""
    if amount_paise <= 0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid amount.")

    method = (method or "").lower().strip()
    if method == "card":
        number = re.sub(r"\s+", "", card_number or "")
        if not _luhn_ok(number):
            raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="Invalid card number.")
        if number != TEST_CARD and not number.startswith("4"):
            raise HTTPException(
                status_code=status.HTTP_402_PAYMENT_REQUIRED,
                detail="Card declined. Use test card 4111 1111 1111 1111 for demo checkout.",
            )
        expiry = (card_expiry or "").strip()
        if not re.fullmatch(r"(0[1-9]|1[0-2])\/\d{2}", expiry):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Expiry must be MM/YY.")
        mm, yy = expiry.split("/")
        now = datetime.now(UTC)
        exp_year = 2000 + int(yy)
        exp_month = int(mm)
        if exp_year < now.year or (exp_year == now.year and exp_month < now.month):
            raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="Card expired.")
        if not re.fullmatch(r"\d{3,4}", (card_cvv or "").strip()):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid CVV.")
        if not (card_name or "").strip():
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cardholder name required.")
        provider = "mock_card"
        masked = f"****{number[-4:]}"
    elif method == "upi":
        upi = (upi_id or "").strip().lower()
        if not re.fullmatch(r"[a-z0-9.\-_]{2,256}@[a-z]{2,64}", upi):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid UPI ID format.")
        if upi.endswith("@fail"):
            raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail="UPI payment declined.")
        provider = "mock_upi"
        masked = upi
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="method must be card or upi.")

    return {
        "provider": provider,
        "provider_payment_id": f"pay_mock_{uuid.uuid4().hex[:16]}",
        "masked": masked,
        "amount_paise": amount_paise,
        "status": "captured",
    }


def mock_order_id() -> str:
    return f"order_mock_{uuid.uuid4().hex[:16]}"


def mock_payment_id() -> str:
    return f"pay_mock_{uuid.uuid4().hex[:16]}"


def mock_signature(order_id: str, payment_id: str) -> str:
    """Deterministic mock signature so verify can accept mock payments without Razorpay keys."""
    return hashlib_sha256(f"mock|{order_id}|{payment_id}")


def hashlib_sha256(value: str) -> str:
    import hashlib

    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def verify_mock_signature(*, order_id: str, payment_id: str, signature: str) -> bool:
    if not order_id.startswith("order_mock_") or not payment_id.startswith("pay_mock_"):
        return False
    return hmac_compare(mock_signature(order_id, payment_id), signature or "")


def hmac_compare(a: str, b: str) -> bool:
    import hmac

    return hmac.compare_digest(a, b)
