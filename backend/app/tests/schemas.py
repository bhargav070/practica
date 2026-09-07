from typing import Literal

from pydantic import BaseModel, Field


class TestCreateRequest(BaseModel):
    subject_id: str
    topic_id: str
    question_count: Literal[10, 30, 50] = 10


class QuestionItem(BaseModel):
    id: str
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    question_text_hi: str = ""
    option_a_hi: str = ""
    option_b_hi: str = ""
    option_c_hi: str = ""
    option_d_hi: str = ""
    tags: list[str] = []
    source_type: str = ""
    year: int | None = None
    is_pyq: bool = False
    appeared_in: str = ""


class TestCreateResponse(BaseModel):
    test_id: str
    time_limit_sec: int
    test_kind: str = "practice"
    questions: list[QuestionItem]


class SubmitAnswerItem(BaseModel):
    question_id: str
    selected_option: str | None = None
    time_spent_sec: int = 0


class SubmitRequest(BaseModel):
    answers: list[SubmitAnswerItem]


class DetailedResult(BaseModel):
    question_id: str
    question_text: str = ""
    option_a: str = ""
    option_b: str = ""
    option_c: str = ""
    option_d: str = ""
    question_text_hi: str = ""
    option_a_hi: str = ""
    option_b_hi: str = ""
    option_c_hi: str = ""
    option_d_hi: str = ""
    selected_option: str | None = None
    is_correct: bool
    correct_option: str
    explanation: str = ""
    explanation_hi: str = ""
    tags: list[str] = []
    source_type: str = ""
    year: int | None = None
    is_pyq: bool = False
    appeared_in: str = ""


class WeakTopicItem(BaseModel):
    topic_id: str
    topic_name: str | None = None
    subject_id: str | None = None
    subject_name: str | None = None
    accuracy_pct: float


class TargetNavContext(BaseModel):
    plan_id: str
    plan_name: str = "Mission Plan"
    set_index: int
    set_label: str = "Set"
    set_status: str | None = None
    unlocked_next: bool = False
    next_set_index: int | None = None
    unlock_threshold_pct: float = 90
    plan_status: str = "active"


class SubmitResponse(BaseModel):
    attempt_id: str
    test_id: str | None = None
    test_kind: str = "practice"
    subject_id: str | None = None
    subject_name: str | None = None
    score: int
    correct_count: int
    incorrect_count: int
    accuracy_pct: float
    weak_topics: list[WeakTopicItem]
    detailed: list[DetailedResult]
    target: TargetNavContext | None = None


class TestHistoryItem(BaseModel):
    attempt_id: str
    test_id: str
    score: int
    accuracy_pct: int
    submitted_at: str
