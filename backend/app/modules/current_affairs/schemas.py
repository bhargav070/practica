from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class CurrentAffairsItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    title: str
    summary: str = ""
    why_exam_relevant: str = ""
    url: str
    source_name: str = ""
    category: str = "national"
    region: str = "national"
    published_on: date | None = None
    is_featured: bool = False


class CurrentAffairsSourceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    name: str
    url: str
    blurb: str = ""
    category: str = "general"
    sort_order: int = 0


class CurrentAffairsFeedResponse(BaseModel):
    items: list[CurrentAffairsItemOut] = Field(default_factory=list)
    featured: list[CurrentAffairsItemOut] = Field(default_factory=list)
    sources: list[CurrentAffairsSourceOut] = Field(default_factory=list)
    categories: list[str] = Field(default_factory=list)
