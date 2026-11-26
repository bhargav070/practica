"""In-process + Redis rate limiting for public endpoints."""

from __future__ import annotations

import time
from threading import Lock

from fastapi import HTTPException, Request, status

from app.core.config import settings

_memory: dict[str, list[float]] = {}
_lock = Lock()


def _client_ip(request: Request) -> str:
    forwarded = (request.headers.get("x-forwarded-for") or "").split(",")[0].strip()
    if forwarded:
        return forwarded[:64]
    if request.client:
        return request.client.host
    return "unknown"


def _allow_memory(key: str, max_requests: int, window_seconds: int) -> bool:
    now = time.time()
    with _lock:
        stamps = [t for t in _memory.get(key, []) if now - t < window_seconds]
        if len(stamps) >= max_requests:
            _memory[key] = stamps
            return False
        stamps.append(now)
        _memory[key] = stamps
        return True


def _allow_redis(key: str, max_requests: int, window_seconds: int) -> bool | None:
    try:
        from app.core.redis_client import redis_client

        client = redis_client(ping=True)
        if client is None:
            return None
        n = client.incr(key)
        if n == 1:
            client.expire(key, window_seconds)
        return int(n) <= max_requests
    except Exception:
        return None


def check_rate_limit(request: Request, scope: str, max_requests: int, window_seconds: int, *, extra: str = "") -> None:
    if not settings.rate_limit_enabled:
        return
    ip = _client_ip(request)
    ident = f"{ip}:{extra}" if extra else ip
    key = f"rl:{scope}:{ident}"
    allowed = _allow_redis(key, max_requests, window_seconds)
    if allowed is None:
        allowed = _allow_memory(key, max_requests, window_seconds)
    if not allowed:
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Too many requests. Please wait and try again.",
        )


def rate_limit(scope: str, max_requests: int, window_seconds: int):
    def _dep(request: Request) -> None:
        check_rate_limit(request, scope, max_requests, window_seconds)

    return _dep
