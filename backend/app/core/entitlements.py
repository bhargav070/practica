import uuid

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.shared.models import Exam, Subscription, Test, User, UserExamEntitlement

# Free-tier practice limits (paid/premium get unlimited within entitled catalogues).
FREE_SUBJECT_COUNT = 2
FREE_CHAPTER_COUNT = 3
FREE_MOCK_LIMIT = 1

# Cross-exam shared catalogues: every logged-in user gets full practice/notes access.
SHARED_FREE_FULL_ACCESS_CODES = frozenset({"gk"})


def _free_tier_exam_codes() -> list[str]:
    raw = (settings.free_tier_exam_codes or settings.signup_grant_exam_codes or "").strip()
    if not raw:
        return ["upsc", "gk"]
    codes = [c.strip().lower() for c in raw.split(",") if c.strip()]
    # Always expose shared GK hub in free-tier catalogue list.
    if "gk" not in codes:
        codes.append("gk")
    return codes


def _is_shared_full_access(exam_code: str | None) -> bool:
    return bool(exam_code) and exam_code.lower() in SHARED_FREE_FULL_ACCESS_CODES


def grant_exam_by_code(db: Session, user: User, exam_code: str) -> bool:
    exam = db.query(Exam).filter(Exam.code == exam_code.lower()).first()
    if not exam:
        return False
    grant_exam_id(db, user, exam.id)
    return True


def grant_exam_id(db: Session, user: User, exam_id: uuid.UUID) -> None:
    exists = (
        db.query(UserExamEntitlement)
        .filter(UserExamEntitlement.user_id == user.id, UserExamEntitlement.exam_id == exam_id)
        .first()
    )
    if exists:
        return
    db.add(UserExamEntitlement(user_id=user.id, exam_id=exam_id))
    db.flush()


def user_tier(db: Session, user: User) -> str:
    """Return free | paid | premium for UI / analytics."""
    if settings.dev_bypass_entitlements or user.premium_all_exams:
        return "premium"
    entitled = (
        db.query(UserExamEntitlement.id).filter(UserExamEntitlement.user_id == user.id).first()
    )
    if entitled:
        return "paid"
    sub = (
        db.query(Subscription.id)
        .filter(Subscription.user_id == user.id, Subscription.status == "active")
        .first()
    )
    if sub:
        return "paid"
    return "free"


def user_has_full_exam_access(db: Session, user: User, exam_id: uuid.UUID) -> bool:
    """Paid for this catalogue, premium_all_exams, or shared free-full catalogues (e.g. gk)."""
    if settings.dev_bypass_entitlements:
        return True
    if user.premium_all_exams:
        return True
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if exam and _is_shared_full_access(exam.code):
        return True
    row = (
        db.query(UserExamEntitlement)
        .filter(UserExamEntitlement.user_id == user.id, UserExamEntitlement.exam_id == exam_id)
        .first()
    )
    return row is not None


def user_can_access_exam(db: Session, user: User, exam_id: uuid.UUID) -> bool:
    """
    True if the user may enter the catalogue at all (full or free-limited).
    Locked catalogues (not free-tier and not purchased) return False.
    """
    if user_has_full_exam_access(db, user, exam_id):
        return True
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        return False
    return exam.code.lower() in _free_tier_exam_codes()


def exam_access_level(db: Session, user: User | None, exam: Exam) -> str:
    """full | free | locked — used by exams listing for locked cards."""
    return access_levels(db, user, [exam]).get(exam.code, "locked")


def access_levels(db: Session, user: User | None, exams: list[Exam]) -> dict[str, str]:
    """One entitlement lookup for a whole catalogue, instead of a query per course."""
    if user is None:
        return {exam.code: "locked" for exam in exams}
    free = set(_free_tier_exam_codes())
    if settings.dev_bypass_entitlements or user.premium_all_exams:
        owned: set[uuid.UUID] | None = None
    else:
        owned = {
            row[0]
            for row in db.query(UserExamEntitlement.exam_id).filter(UserExamEntitlement.user_id == user.id).all()
        }
    levels: dict[str, str] = {}
    for exam in exams:
        code = (exam.code or "").lower()
        if owned is None or exam.id in owned or _is_shared_full_access(code):
            levels[exam.code] = "full"
        elif code in free:
            levels[exam.code] = "free"
        else:
            levels[exam.code] = "locked"
    return levels


def require_exam_uuid_for_code(db: Session, exam_code: str) -> uuid.UUID:
    exam = db.query(Exam).filter(Exam.code == exam_code.lower()).first()
    if not exam:
        raise ValueError("unknown_exam_code")
    return exam.id


def user_entitled_exam_codes(db: Session, user: User) -> list[str]:
    """Purchased / premium catalogues only (not free-tier peek access)."""
    if settings.dev_bypass_entitlements or user.premium_all_exams:
        return [str(r.code) for r in db.query(Exam).order_by(Exam.created_at.asc()).all()]
    codes = (
        db.query(Exam.code)
        .join(UserExamEntitlement, UserExamEntitlement.exam_id == Exam.id)
        .filter(UserExamEntitlement.user_id == user.id)
        .order_by(Exam.code.asc())
        .all()
    )
    return [c[0] for c in codes]


def user_on_shared_guest_pool(db: Session, user: User, exam_id: uuid.UUID | None = None) -> bool:
    """
    Free guests share the same subject/chapter gates and deterministic question draws.
    Paid, premium, and per-exam purchasers get personalised pools.
    """
    if settings.dev_bypass_entitlements or user.premium_all_exams:
        return False
    if user_has_paid_plan(db, user):
        return False
    if exam_id is not None and user_has_full_exam_access(db, user, exam_id):
        return False
    return True


def user_has_paid_plan(db: Session, user: User) -> bool:
    """True if user has any paid/premium entitlement (missions exercise, etc.)."""
    if settings.dev_bypass_entitlements:
        return True
    if user.premium_all_exams:
        return True
    entitled = (
        db.query(UserExamEntitlement.id).filter(UserExamEntitlement.user_id == user.id).first()
    )
    if entitled:
        return True
    sub = (
        db.query(Subscription)
        .filter(Subscription.user_id == user.id, Subscription.status == "active")
        .first()
    )
    return sub is not None


def subject_unlocked_for_index(db: Session, user: User, exam_id: uuid.UUID, index: int) -> bool:
    if user_has_full_exam_access(db, user, exam_id):
        return True
    if not user_can_access_exam(db, user, exam_id):
        return False
    return index < FREE_SUBJECT_COUNT


def chapter_unlocked_for_index(db: Session, user: User, exam_id: uuid.UUID, index: int) -> bool:
    if user_has_full_exam_access(db, user, exam_id):
        return True
    if not user_can_access_exam(db, user, exam_id):
        return False
    return index < FREE_CHAPTER_COUNT


def content_unlocked_for_index(db: Session, user: User, index: int, *, kind: str = "chapter", exam_id: uuid.UUID | None = None) -> bool:
    """
    Back-compat helper. Prefer subject_unlocked_for_index / chapter_unlocked_for_index.
    Without exam_id, treats paid plan as full unlock and free as index-gated.
    """
    if exam_id is not None:
        if kind == "subject":
            return subject_unlocked_for_index(db, user, exam_id, index)
        return chapter_unlocked_for_index(db, user, exam_id, index)
    if user_has_paid_plan(db, user):
        return True
    limit = FREE_SUBJECT_COUNT if kind == "subject" else FREE_CHAPTER_COUNT
    return index < limit


def count_mock_tests_for_exam(db: Session, user: User, exam_id: uuid.UUID) -> int:
    from app.shared.models import Subject

    subject_ids = [row.id for row in db.query(Subject.id).filter(Subject.exam_id == exam_id).all()]
    if not subject_ids:
        return 0
    return (
        db.query(Test)
        .filter(Test.user_id == user.id, Test.test_kind == "mock", Test.subject_id.in_(subject_ids))
        .count()
    )


def assert_mock_allowed(db: Session, user: User, exam_id: uuid.UUID) -> None:
    if user_has_full_exam_access(db, user, exam_id):
        return
    if not user_can_access_exam(db, user, exam_id):
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Purchase this catalogue to attempt mock tests.",
        )
    used = count_mock_tests_for_exam(db, user, exam_id)
    if used >= FREE_MOCK_LIMIT:
        raise HTTPException(
            status_code=status.HTTP_402_PAYMENT_REQUIRED,
            detail="Free plan allows 1 mock test. Buy a plan for unlimited mocks on this course.",
        )


def assert_mission_exercise_allowed(db: Session, user: User, exam_id: uuid.UUID) -> None:
    if user_has_full_exam_access(db, user, exam_id):
        return
    raise HTTPException(
        status_code=status.HTTP_402_PAYMENT_REQUIRED,
        detail="Buy a plan to exercise mission sets. Free users can create a plan but not start sets.",
    )
