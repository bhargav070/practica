from datetime import datetime, timedelta
from types import SimpleNamespace

from app.services.streak import update_user_streak, IST


class _FakeDB:
    def add(self, obj):
        self.obj = obj


def test_streak_starts_at_one():
    user = SimpleNamespace(streak_count=0, streak_last_date=None)
    db = _FakeDB()
    now = datetime(2026, 9, 13, 10, 0, tzinfo=IST)
    assert update_user_streak(db, user, activity_at=now) == 1
    assert user.streak_last_date.isoformat() == "2026-09-13"


def test_streak_same_day_does_not_increment():
    user = SimpleNamespace(streak_count=4, streak_last_date=datetime(2026, 9, 13, tzinfo=IST).date())
    db = _FakeDB()
    now = datetime(2026, 9, 13, 22, 0, tzinfo=IST)
    assert update_user_streak(db, user, activity_at=now) == 4


def test_streak_consecutive_day_increments():
    user = SimpleNamespace(streak_count=4, streak_last_date=datetime(2026, 9, 12, tzinfo=IST).date())
    db = _FakeDB()
    now = datetime(2026, 9, 13, 8, 0, tzinfo=IST)
    assert update_user_streak(db, user, activity_at=now) == 5


def test_streak_gap_resets():
    user = SimpleNamespace(streak_count=9, streak_last_date=datetime(2026, 9, 1, tzinfo=IST).date())
    db = _FakeDB()
    now = datetime(2026, 9, 13, 8, 0, tzinfo=IST)
    assert update_user_streak(db, user, activity_at=now) == 1
