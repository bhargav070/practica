"""Signup email OTP + short-lived email verification tokens."""

from __future__ import annotations

import hashlib
import logging
import random
import smtplib
import time
from datetime import timedelta
from email.message import EmailMessage
from threading import Lock

import httpx
import redis
from jose import JWTError, jwt

from app.core.config import settings
from app.core.redis_client import redis_client
from app.core.security import _create_token

logger = logging.getLogger(__name__)

_memory_otps: dict[str, tuple[str, float]] = {}
_memory_lock = Lock()


def _redis() -> redis.Redis | None:
    return redis_client(ping=False)


def _otp_key(purpose: str, email: str) -> str:
    return f"otp:{purpose}:{email.lower().strip()}"


def _hash_otp(otp: str) -> str:
    return hashlib.sha256(f"{settings.jwt_secret_key}:{otp}".encode()).hexdigest()


def generate_otp() -> str:
    length = max(4, min(8, settings.otp_length))
    return "".join(str(random.randint(0, 9)) for _ in range(length))


def store_otp(*, email: str, purpose: str, otp: str) -> None:
    from fastapi import HTTPException, status

    key = _otp_key(purpose, email)
    digest = _hash_otp(otp)
    ttl = settings.otp_ttl_seconds
    client = _redis()
    if client is not None:
        client.setex(key, ttl, digest)
        return
    if settings.otp_require_redis:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Verification temporarily unavailable. Try again shortly.",
        )
    logger.warning("Redis unavailable for OTP storage — using in-memory fallback (single process only).")
    with _memory_lock:
        _memory_otps[key] = (digest, time.time() + ttl)


def verify_stored_otp(*, email: str, purpose: str, otp: str) -> bool:
    key = _otp_key(purpose, email)
    digest = _hash_otp(otp.strip())
    client = _redis()
    if client is not None:
        stored = client.get(key)
        if not stored or stored != digest:
            return False
        client.delete(key)
        return True
    if settings.otp_require_redis:
        return False
    with _memory_lock:
        row = _memory_otps.get(key)
        if not row:
            return False
        stored, expires = row
        if time.time() > expires or stored != digest:
            _memory_otps.pop(key, None)
            return False
        _memory_otps.pop(key, None)
        return True


def create_email_verification_token(email: str) -> str:
    return _create_token(
        email.lower().strip(),
        timedelta(minutes=settings.email_verification_token_minutes),
        "email_verify",
    )


def require_verified_email_token(token: str, expected_email: str) -> None:
    from fastapi import HTTPException, status

    try:
        payload = jwt.decode(token, settings.jwt_secret_key, algorithms=[settings.jwt_algorithm])
        if payload.get("type") != "email_verify":
            raise ValueError("wrong type")
        sub = (payload.get("sub") or "").lower().strip()
        if sub != expected_email.lower().strip():
            raise ValueError("email mismatch")
    except (JWTError, ValueError) as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email not verified or verification expired. Request a new OTP.",
        ) from exc


def send_otp_email(*, to_email: str, otp: str) -> None:
    subject = "Your Practica verification code"
    body = (
        f"Your Practica email verification code is: {otp}\n\n"
        f"It expires in {settings.otp_ttl_seconds // 60} minutes.\n"
        "If you did not request this, ignore this email."
    )
    provider = (settings.email_provider or "console").strip().lower()
    if provider == "resend" and settings.resend_api_key.strip():
        _send_resend(to_email, subject, body)
        return
    if provider == "smtp" and settings.smtp_host.strip():
        _send_smtp(to_email, subject, body)
        return
    # Dev / fallback — log OTP only outside production.
    if settings.environment != "production":
        logger.info("OTP for %s: %s (email_provider=%s)", to_email, otp, provider)
        print(f"[practica-otp] {to_email} => {otp}", flush=True)
    else:
        logger.info("OTP dispatched for %s (email_provider=%s)", to_email, provider)


def _send_smtp(to_email: str, subject: str, body: str) -> None:
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = settings.smtp_from
    msg["To"] = to_email
    msg.set_content(body)
    with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=20) as server:
        if settings.smtp_use_tls:
            server.starttls()
        if settings.smtp_username:
            server.login(settings.smtp_username, settings.smtp_password)
        server.send_message(msg)


def _send_resend(to_email: str, subject: str, body: str) -> None:
    resp = httpx.post(
        "https://api.resend.com/emails",
        headers={"Authorization": f"Bearer {settings.resend_api_key}"},
        json={"from": settings.resend_from, "to": [to_email], "subject": subject, "text": body},
        timeout=20.0,
    )
    if resp.status_code >= 400:
        logger.error("Resend failed: status=%s", resp.status_code)
        raise RuntimeError("Failed to send verification email")
