"""Shared Redis client with reconnect (not a sticky process-wide failure)."""

from __future__ import annotations

import logging
import time

import redis

from app.core.config import settings

logger = logging.getLogger(__name__)

_client: redis.Redis | None = None
_failed_at: float = 0.0
_RETRY_SECONDS = 15.0


def redis_client(*, ping: bool = False) -> redis.Redis | None:
    global _client, _failed_at
    now = time.time()
    if _client is not None:
        if ping:
            try:
                _client.ping()
            except Exception:
                _client = None
                _failed_at = now
                return None
        return _client
    if _failed_at and (now - _failed_at) < _RETRY_SECONDS:
        return None
    try:
        client = redis.from_url(
            settings.redis_url,
            decode_responses=True,
            socket_connect_timeout=1.5,
            socket_timeout=2.0,
        )
        client.ping()
        _client = client
        _failed_at = 0.0
        return _client
    except Exception:
        _failed_at = now
        logger.warning("Redis unavailable at %s", settings.redis_url.split("@")[-1])
        return None


def reset_redis_client_for_tests() -> None:
    global _client, _failed_at
    _client = None
    _failed_at = 0.0
