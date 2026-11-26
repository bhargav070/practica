from uuid import uuid4

from app.core.entitlements import (
    exam_access_level,
    user_can_access_exam,
    user_has_full_exam_access,
    user_tier,
)
from app.shared.models import User


def test_free_user_upsc_peek_not_full(db, catalogue):
    user = User(email=f"e-{uuid4().hex[:8]}@example.com", full_name="F", password_hash="x", premium_all_exams=False)
    db.add(user)
    db.commit()
    assert user_can_access_exam(db, user, catalogue["upsc"].id) is True
    assert user_has_full_exam_access(db, user, catalogue["upsc"].id) is False
    assert exam_access_level(db, user, catalogue["upsc"]) == "free"
    assert exam_access_level(db, user, catalogue["ssc"]) == "locked"
    assert exam_access_level(db, user, catalogue["gk"]) == "full"
    assert user_tier(db, user) == "free"


def test_premium_user_full_everywhere(db, catalogue):
    user = User(email=f"e-{uuid4().hex[:8]}@example.com", full_name="P", password_hash="x", premium_all_exams=True)
    db.add(user)
    db.commit()
    assert user_has_full_exam_access(db, user, catalogue["ssc"].id) is True
    assert user_tier(db, user) == "premium"
    assert exam_access_level(db, None, catalogue["upsc"]) == "locked"
