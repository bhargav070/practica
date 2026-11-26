import urllib.parse

import httpx
from fastapi import HTTPException, status

from app.core.config import settings


def google_authorization_url(*, frontend_redirect_uri: str) -> str:
    if not settings.google_oauth_client_id:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google login is not configured (missing GOOGLE_OAUTH_CLIENT_ID).",
        )
    params = {
        "client_id": settings.google_oauth_client_id,
        "redirect_uri": frontend_redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "online",
        "include_granted_scopes": "true",
        "prompt": "select_account",
    }
    qs = urllib.parse.urlencode(params)
    return f"https://accounts.google.com/o/oauth2/v2/auth?{qs}"


async def google_exchange_and_profile(*, code: str, frontend_redirect_uri: str) -> dict:
    if not settings.google_oauth_client_id or not settings.google_oauth_client_secret:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google login is not configured on the server.",
        )
    payload = urllib.parse.urlencode(
        {
            "code": code,
            "client_id": settings.google_oauth_client_id,
            "client_secret": settings.google_oauth_client_secret,
            "redirect_uri": frontend_redirect_uri,
            "grant_type": "authorization_code",
        }
    ).encode()
    async with httpx.AsyncClient(timeout=20.0) as client:
        token_resp = await client.post(
            "https://oauth2.googleapis.com/token",
            content=payload,
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )
    if token_resp.status_code >= 400:
        try:
            err_body = token_resp.json()
            hint = err_body.get("error_description") or err_body.get("error") or "Google token exchange failed."
        except Exception:
            hint = "Google token exchange failed."
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"{hint} Ensure redirect URI in Google Cloud matches exactly: {frontend_redirect_uri}",
        )
    tokens = token_resp.json()
    access_token = tokens.get("access_token")
    if not access_token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Google token exchange missing access_token.")

    async with httpx.AsyncClient(timeout=20.0) as client:
        user_resp = await client.get(
            "https://openidconnect.googleapis.com/v1/userinfo",
            headers={"Authorization": f"Bearer {access_token}"},
        )
    if user_resp.status_code >= 400:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Google profile fetch failed.")
    return user_resp.json()
