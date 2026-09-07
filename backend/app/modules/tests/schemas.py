from pydantic import BaseModel, Field


class CreateTestRequest(BaseModel):
    subject_id: str
    topic_ids: list[str] = Field(default_factory=list)
    num_questions: int = Field(default=30, ge=1, le=100)


class CreateMockTestRequest(BaseModel):
    exam_code: str = "upsc"
    mock_id: str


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
    tags: list[str] = Field(default_factory=list)
    source_type: str = ""
    year: int | None = None
    is_pyq: bool = False
    appeared_in: str = ""


class CreateTestResponse(BaseModel):
    test_id: str
    time_limit_sec: int = 1200
    test_kind: str = "practice"
    questions: list[QuestionItem]


class MockTestItem(BaseModel):
    id: str
    name: str
    exam_code: str
    num_questions: int
    time_limit_sec: int
    description: str
