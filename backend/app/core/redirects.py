from urllib.parse import urlparse

from fastapi import HTTPException, status

from app.core.config import settings


def assert_frontend_redirect_allowed(redirect_uri: str) -> None:
    parsed = urlparse(redirect_uri)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid redirect_uri.")
    base = f"{parsed.scheme}://{parsed.netloc}".rstrip("/")
    target = redirect_uri.rstrip("/")
    for raw in settings.cors_origins:
        origin = str(raw).rstrip("/")
        if not origin:
            continue
        if target == origin or target.startswith(origin + "/"):
            return
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="redirect_uri is not allowlisted against CORS origins.",
    )
