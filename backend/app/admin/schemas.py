from pydantic import BaseModel, Field


class AdminQuestionCreate(BaseModel):
    subject_id: str
    topic_id: str
    difficulty: str = Field(default="medium")
    question_text: str
    option_a: str
    option_b: str
    option_c: str
    option_d: str
    correct_option: str
    explanation: str
    tags: list[str] = []
    source_type: str = "admin"


class AdminQuestionImport(BaseModel):
    items: list[AdminQuestionCreate]
