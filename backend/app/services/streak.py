"""Update daily practice streak when a user completes a test."""

from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy.orm import Session

from app.shared.models import User

IST = ZoneInfo("Asia/Kolkata")


def _activity_date(now: datetime | None = None) -> date:
    return (now or datetime.now(IST)).astimezone(IST).date()


def update_user_streak(db: Session, user: User, *, activity_at: datetime | None = None) -> int:
    """
    Increment streak once per calendar day (IST) when the user completes a test.
    Same-day attempts do not increase the count again.
    """
    today = _activity_date(activity_at)
    last_date = user.streak_last_date

    if last_date is None:
        user.streak_count = 1
    elif last_date == today:
        pass
    elif last_date == today - timedelta(days=1):
        user.streak_count += 1
    else:
        user.streak_count = 1

    user.streak_last_date = today
    db.add(user)
    return user.streak_count
