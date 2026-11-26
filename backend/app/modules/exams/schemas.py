from pydantic import BaseModel


class ExamResponse(BaseModel):
    id: str
    code: str
    name: str
    description: str = ""
    is_live: bool = False
    lifecycle_state: str = "published"
    sessions_open: bool = True
    content_version: int = 1
    # full | free | locked — relative to the current user (locked when anonymous)
    access_level: str = "locked"
    is_locked: bool = True
    short_label: str = ""
    category: str = ""
    question_count: int = 0
    topic_count: int = 0
