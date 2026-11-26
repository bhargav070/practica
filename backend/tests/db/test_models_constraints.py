import pytest
from sqlalchemy.exc import IntegrityError

from app.core.security import hash_password
from app.shared.models import User, UserExamEntitlement


def test_email_unique(db):
    db.add(User(email="dup@example.com", full_name="A", password_hash=hash_password("x" * 8)))
    db.commit()
    db.add(User(email="dup@example.com", full_name="B", password_hash=hash_password("y" * 8)))
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_password_hash_nullable_google_user(db):
    user = User(
        email="google-only@example.com",
        full_name="G",
        password_hash=None,
        oauth_provider="google",
        oauth_subject="sub-1",
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    assert user.password_hash is None


def test_entitlement_unique(db, catalogue):
    user = User(email="u@example.com", full_name="U", password_hash="h")
    db.add(user)
    db.commit()
    db.add(UserExamEntitlement(user_id=user.id, exam_id=catalogue["upsc"].id))
    db.commit()
    db.add(UserExamEntitlement(user_id=user.id, exam_id=catalogue["upsc"].id))
    with pytest.raises(IntegrityError):
        db.commit()
    db.rollback()


def test_rollback_discards_uncommitted_user(db):
    db.add(User(email="roll@example.com", full_name="R", password_hash="h"))
    db.flush()
    db.rollback()
    assert db.query(User).filter(User.email == "roll@example.com").first() is None
