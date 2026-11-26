"""Readiness and one-line request logs. No metrics vendor and no task queue."""

from __future__ import annotations

import json
import logging
import re
import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from app.core.config import settings
from app.core.database import engine
from app.core.redis_client import redis_client

logger = logging.getLogger("practica.access")
_REQUEST_ID = re.compile(r"^[A-Za-z0-9._-]{8,64}$")


def readiness() -> tuple[int, dict]:
    database = "reachable"
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except OperationalError:
        database = "unreachable"

    client = redis_client(ping=True)
    if client is not None:
        redis_state = "reachable"
    else:
        redis_state = "unreachable"

    redis_required = settings.otp_require_redis
    hard_failure = database != "reachable" or (redis_required and redis_state != "reachable")
    body = {
        "status": "ok" if database == "reachable" and redis_state == "reachable" else "degraded",
        "database": database,
        "redis": redis_state,
        "redis_required": redis_required,
        "queue": {
            "configured": False,
            "depth": None,
        },
    }
    return (503 if hard_failure else 200), body


class RequestLogMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        incoming = request.headers.get("x-request-id", "")
        request_id = incoming if _REQUEST_ID.match(incoming) else uuid.uuid4().hex
        request.state.request_id = request_id
        started = time.perf_counter()
        status_code = 500
        try:
            response = await call_next(request)
            status_code = response.status_code
            response.headers["X-Request-ID"] = request_id
            return response
        finally:
            duration_ms = round((time.perf_counter() - started) * 1000, 1)
            logger.info(
                json.dumps(
                    {
                        "event": "http",
                        "request_id": request_id,
                        "method": request.method,
                        "path": request.url.path,
                        "status": status_code,
                        "duration_ms": duration_ms,
                    },
                    separators=(",", ":"),
                )
            )
