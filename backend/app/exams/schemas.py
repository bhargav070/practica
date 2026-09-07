from pydantic import BaseModel


class ExamResponse(BaseModel):
    id: str
    code: str
    name: str
    description: str
    is_live: bool


class SubjectResponse(BaseModel):
    id: str
    exam_id: str
    name: str
    description: str


class TopicResponse(BaseModel):
    id: str
    subject_id: str
    name: str
