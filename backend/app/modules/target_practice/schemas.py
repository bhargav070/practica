from pydantic import BaseModel, Field


class CreateTargetPlanRequest(BaseModel):
    exam_code: str = Field(min_length=2, max_length=64)
    days_left: int = Field(ge=1, le=365)
    pace: str = Field(pattern="^(slow|moderate|fast)$")


class TargetSetSummary(BaseModel):
    set_index: int
    label: str
    num_questions: int
    difficulty_mix: dict[str, int]
    status: str  # pending | ready | in_progress | attempted | completed
    test_id: str | None = None
    accuracy_pct: float | None = None
    attempts: int = 0


class TargetPlanResponse(BaseModel):
    plan_id: str
    exam_code: str
    plan_name: str = "Mission Plan"
    days_left: int
    pace: str
    total_sets: int
    current_set_index: int
    sets: list[TargetSetSummary]
    progress_pct: float = 0
    sets_completed: int = 0
    sets_attempted: int = 0
    avg_accuracy_pct: float | None = None
    unlock_threshold_pct: float = 90
    status: str = "active"


class WeakTopicItem(BaseModel):
    topic_id: str
    topic_name: str
    subject_id: str | None = None
    subject_name: str | None = None
    accuracy_pct: float
    attempts: int
    wrong_count: int = 0


class TargetPlanAnalyticsResponse(BaseModel):
    plan_id: str
    plan_name: str
    progress_pct: float
    sets_completed: int
    sets_attempted: int
    total_sets: int
    avg_accuracy_pct: float | None = None
    clear_streak: int = 0
    unlock_threshold_pct: float = 90
    weak_topics: list[WeakTopicItem] = []
    next_set_index: int | None = None


class StartSetResponse(BaseModel):
    plan_id: str
    set_index: int
    test_id: str
    time_limit_sec: int
    test_kind: str
    questions: list[dict]
