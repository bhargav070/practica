from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class NoteBlock(BaseModel):
    """Flexible note content block. Known types:
    heading | paragraph | story | list | steps | timeline | trick | table |
    callout | chart | learn_more | diagram
    """

    model_config = ConfigDict(extra="allow")

    type: str = Field(
        description=(
            "heading | paragraph | story | list | steps | timeline | trick | "
            "table | callout | chart | learn_more | diagram"
        )
    )
    text: str | None = None
    title: str | None = None
    summary: str | None = None
    style: str | None = None
    items: list[Any] | None = None
    headers: list[str] | None = None
    rows: list[list[str]] | None = None
    chart_type: str | None = None
    data: list[dict] | None = None
    tone: str | None = None
    blocks: list[dict[str, Any]] | None = None
    nodes: list[dict[str, Any]] | None = None
    edges: list[dict[str, Any]] | None = None


class TopicNoteResponse(BaseModel):
    topic_id: str
    topic_name: str
    subject_id: str
    subject_name: str
    title: str
    summary: str
    reading_time_min: int
    content_blocks: list[NoteBlock]


class TopicNoteSummary(BaseModel):
    topic_id: str
    topic_name: str
    title: str
    summary: str
    reading_time_min: int
    is_locked: bool = False
    subject_id: str | None = None
    subject_name: str | None = None


class SubjectNotesGroup(BaseModel):
    subject_id: str
    subject_name: str
    is_locked: bool = False
    topics: list[TopicNoteSummary]
