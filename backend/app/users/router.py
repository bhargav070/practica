from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.entitlements import user_entitled_exam_codes, user_tier
from app.shared.models import User
from app.users.schemas import MeResponse, UpdateMeRequest
from app.users.xp import compute_xp_stats, default_avatar_data_url

router = APIRouter(tags=["users"])


def _me_payload(db: Session, user: User) -> MeResponse:
    xp = compute_xp_stats(db, user)
    avatar = user.avatar_url or default_avatar_data_url(user.full_name or user.email)
    return MeResponse(
        id=str(user.id),
        email=user.email,
        full_name=user.full_name,
        streak_count=user.streak_count,
        tier=user_tier(db, user),
        premium_all_exams=bool(user.premium_all_exams),
        entitled_exam_codes=user_entitled_exam_codes(db, user),
        avatar_url=avatar,
        bio=user.bio or "",
        headline=user.headline or "",
        education=user.education or [],
        experience=user.experience or [],
        xp=xp["xp"],
        stars=xp["stars"],
        star_title=xp["star_title"],
        next_star_xp=xp["next_star_xp"],
        questions_answered=xp["questions_answered"],
        correct_answers=xp["correct_answers"],
        tests_completed=xp["tests_completed"],
        avg_accuracy_pct=xp["avg_accuracy_pct"],
    )


@router.get("/me", response_model=MeResponse)
def me(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return _me_payload(db, user)


@router.patch("/me", response_model=MeResponse)
def update_me(payload: UpdateMeRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    if payload.full_name is not None:
        user.full_name = payload.full_name
    if payload.headline is not None:
        user.headline = payload.headline
    if payload.bio is not None:
        user.bio = payload.bio
    if payload.avatar_url is not None:
        if payload.avatar_url and not (
            payload.avatar_url.startswith("data:image/") or payload.avatar_url.startswith("https://") or payload.avatar_url.startswith("http://")
        ):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="avatar_url must be an image data URL or http(s) URL")
        if payload.avatar_url and len(payload.avatar_url) > 350_000:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Avatar too large — use a smaller image.")
        user.avatar_url = payload.avatar_url or None
    if payload.education is not None:
        user.education = [item.model_dump() for item in payload.education]
    if payload.experience is not None:
        user.experience = [item.model_dump() for item in payload.experience]

    db.add(user)
    db.commit()
    db.refresh(user)
    return _me_payload(db, user)
