from pydantic import BaseModel, Field


class SubjectResponse(BaseModel):
    id: str
    name: str
    question_count: int = Field(ge=0, default=0)
    topic_count: int = Field(ge=0, default=0)
    attempted_count: int = Field(ge=0, default=0)
    progress_pct: float = Field(ge=0, default=0)
    avg_accuracy_pct: float | None = None
    is_locked: bool = False
    exam_code: str = ""
