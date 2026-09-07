from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.shared.models import Question, Test, TestAttempt, User
from app.shared.question_payload import question_public_dict
from app.tests.schemas import (
    QuestionItem,
    SubmitRequest,
    SubmitResponse,
    TestCreateRequest,
    TestCreateResponse,
    TestHistoryItem,
)
from app.tests.service import build_attempt_response, create_test, submit_test

router = APIRouter(prefix="/tests", tags=["tests"])


@router.post("/create-topic", response_model=TestCreateResponse)
def create_test_route(payload: TestCreateRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return create_test(db, str(user.id), payload.subject_id, payload.topic_id, payload.question_count)


@router.get("/id/{test_id}", response_model=TestCreateResponse)
def get_test_route(test_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)) -> TestCreateResponse:
    test_uuid = UUID(test_id)
    row = db.query(Test).filter(Test.id == test_uuid, Test.user_id == user.id).first()
    if not row:
        raise HTTPException(status_code=404, detail="Test not found")
    question_uuids = [UUID(qid) for qid in row.question_ids]
    questions = db.query(Question).filter(Question.id.in_(question_uuids)).all()
    question_map = {str(q.id): q for q in questions}
    ordered_questions = [question_map.get(str(qid)) for qid in row.question_ids]
    ordered_questions = [q for q in ordered_questions if q is not None]
    return TestCreateResponse(
        test_id=str(row.id),
        time_limit_sec=row.time_limit_sec,
        test_kind=getattr(row, "test_kind", "practice") or "practice",
        questions=[QuestionItem(**question_public_dict(q)) for q in ordered_questions],
    )


@router.post("/{test_id}/submit", response_model=SubmitResponse)
def submit_test_route(
    test_id: str, payload: SubmitRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)
):
    return submit_test(db, str(user.id), test_id, [item.model_dump() for item in payload.answers])


@router.get("/history", response_model=list[TestHistoryItem])
def history_route(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = (
        db.query(TestAttempt)
        .join(Test, TestAttempt.test_id == Test.id)
        .filter(TestAttempt.user_id == user.id, Test.test_kind != "target_set")
        .order_by(TestAttempt.submitted_at.desc())
        .limit(50)
        .all()
    )
    return [
        TestHistoryItem(
            attempt_id=str(row.id),
            test_id=str(row.test_id),
            score=row.score,
            accuracy_pct=row.accuracy_pct,
            submitted_at=row.submitted_at.isoformat(),
        )
        for row in rows
    ]


@router.get("/attempts/{attempt_id}", response_model=SubmitResponse)
def attempt_result_route(attempt_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    attempt_uuid = UUID(attempt_id)
    attempt = db.query(TestAttempt).filter(TestAttempt.id == attempt_uuid, TestAttempt.user_id == user.id).first()
    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found")
    return build_attempt_response(db, user, attempt)
