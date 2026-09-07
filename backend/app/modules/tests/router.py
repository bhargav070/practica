from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.core.exam_patterns import mock_catalogue
from app.modules.tests.schemas import (
    CreateMockTestRequest,
    CreateTestRequest,
    CreateTestResponse,
    MockTestItem,
    QuestionItem,
)
from app.modules.tests.service import generate_mock_test, generate_test
from app.shared.models import User
from app.shared.question_payload import question_public_dict

router = APIRouter(prefix="/tests", tags=["tests"])


def _test_response(test, questions) -> CreateTestResponse:
    return CreateTestResponse(
        test_id=str(test.id),
        time_limit_sec=test.time_limit_sec,
        test_kind=test.test_kind,
        questions=[QuestionItem(**question_public_dict(question)) for question in questions],
    )


@router.get("/mocks", response_model=list[MockTestItem])
def list_mocks(exam_code: str = Query(default="upsc")):
    return [
        MockTestItem(
            id=item.id,
            name=item.name,
            exam_code=item.exam_code,
            num_questions=item.num_questions,
            time_limit_sec=item.time_limit_sec,
            description=item.description,
        )
        for item in mock_catalogue(exam_code)
    ]


@router.post("/create", response_model=CreateTestResponse)
def create_test(payload: CreateTestRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    test, questions = generate_test(
        db=db,
        user=user,
        subject_id=payload.subject_id,
        topic_ids=payload.topic_ids,
        num_questions=payload.num_questions,
    )
    return _test_response(test, questions)


@router.post("/create-mock", response_model=CreateTestResponse)
def create_mock_test(
    payload: CreateMockTestRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    test, questions = generate_mock_test(
        db=db,
        user=user,
        exam_code=payload.exam_code,
        mock_id=payload.mock_id,
    )
    return _test_response(test, questions)
