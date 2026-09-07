from pydantic import BaseModel


class ExamResponse(BaseModel):
    id: str
    code: str
    name: str
    description: str = ""
    is_live: bool = False
    # full | free | locked — relative to the current user (locked when anonymous)
    access_level: str = "locked"
    is_locked: bool = True
