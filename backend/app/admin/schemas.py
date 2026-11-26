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


class CourseCreate(BaseModel):
    code: str
    name: str
    description: str = ""


class KillSwitchUpdate(BaseModel):
    enabled: bool


class CanonicalTopicRef(BaseModel):
    topic_id: str


class CanonicalLinkRequest(BaseModel):
    subject_name: str
    topic_name: str
    subtopic_name: str = ""
    topic_ids: list[str]
    share_existing: bool = True


class EligibilityUpdate(BaseModel):
    exam_code: str
    status: str
    difficulty_band: str = ""
