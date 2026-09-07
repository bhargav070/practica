from pydantic import BaseModel, Field


class TopicResponse(BaseModel):
    id: str
    name: str
    question_count: int = Field(default=0)
    difficulty: str = Field(default="medium")
    attempted_count: int = Field(ge=0, default=0)
    progress_pct: float = Field(ge=0, default=0)
    avg_accuracy_pct: float | None = None
    is_locked: bool = False
