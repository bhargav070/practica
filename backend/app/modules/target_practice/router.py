from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.deps import get_current_user
from app.modules.target_practice.schemas import (
    CreateTargetPlanRequest,
    StartSetResponse,
    TargetPlanAnalyticsResponse,
    TargetPlanResponse,
)
from app.modules.target_practice.service import (
    create_plan,
    end_plan,
    get_active_plan,
    plan_analytics,
    plan_to_response,
    start_set,
)
from app.shared.models import User
from app.shared.question_payload import question_public_dict

router = APIRouter(prefix="/target-practice", tags=["target-practice"])


@router.post("/plans", response_model=TargetPlanResponse)
def create_target_plan(payload: CreateTargetPlanRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    plan = create_plan(db, user, payload.exam_code, payload.days_left, payload.pace)
    return plan_to_response(db, plan)


@router.get("/plans/active")
def active_plan(
    exam_code: str | None = Query(default=None),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    plan = get_active_plan(db, user, exam_code)
    if not plan:
        return None
    return plan_to_response(db, plan)


@router.get("/plans/{plan_id}/analytics", response_model=TargetPlanAnalyticsResponse)
def get_plan_analytics(plan_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return plan_analytics(db, user, plan_id)


@router.post("/plans/{plan_id}/end", response_model=TargetPlanResponse)
def end_target_plan(plan_id: str, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    plan = end_plan(db, user, plan_id)
    return plan_to_response(db, plan)


@router.post("/plans/{plan_id}/sets/{set_index}/start", response_model=StartSetResponse)
def start_target_set(plan_id: str, set_index: int, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    test, questions, plan = start_set(db, user, plan_id, set_index)
    return StartSetResponse(
        plan_id=str(plan.id),
        set_index=set_index,
        test_id=str(test.id),
        time_limit_sec=test.time_limit_sec,
        test_kind=test.test_kind,
        questions=[question_public_dict(q) for q in questions],
    )
