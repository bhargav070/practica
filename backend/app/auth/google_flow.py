from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.auth.service import _issue_tokens
from app.shared.models import User


def authenticate_google_profile(db: Session, profile: dict):
    """Google OAuth login/signup — new accounts land on free tier (no paid entitlements)."""
    oauth_sub = profile.get("sub")
    email = (profile.get("email") or "").strip().lower()
    name = profile.get("name") or profile.get("given_name") or "Student"
    if not oauth_sub:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Google profile missing subject.")
    if not email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Google profile missing email.")

    linked = db.query(User).filter(User.oauth_provider == "google", User.oauth_subject == oauth_sub).first()
    if linked:
        tokens = _issue_tokens(db, linked)
        db.commit()
        return tokens

    existing = db.query(User).filter(User.email == email).first()
    if existing:
        existing.oauth_provider = "google"
        existing.oauth_subject = oauth_sub
        if not existing.full_name and name:
            existing.full_name = name
        db.add(existing)
        tokens = _issue_tokens(db, existing)
        db.commit()
        return tokens

    user = User(
        email=email,
        full_name=name,
        password_hash=None,
        oauth_provider="google",
        oauth_subject=oauth_sub,
        is_active=True,
        premium_all_exams=False,
    )
    db.add(user)
    db.flush()
    tokens = _issue_tokens(db, user)
    db.commit()
    return tokens
