from pydantic import BaseModel, EmailStr, Field


class EducationItem(BaseModel):
    school: str = Field(default="", max_length=200)
    degree: str = Field(default="", max_length=200)
    field: str = Field(default="", max_length=200)
    start_year: str = Field(default="", max_length=16)
    end_year: str = Field(default="", max_length=16)
    description: str = Field(default="", max_length=500)


class ExperienceItem(BaseModel):
    title: str = Field(default="", max_length=200)
    organization: str = Field(default="", max_length=200)
    start_year: str = Field(default="", max_length=16)
    end_year: str = Field(default="", max_length=16)
    description: str = Field(default="", max_length=500)


class MeResponse(BaseModel):
    id: str
    email: EmailStr
    full_name: str
    streak_count: int
    tier: str = "free"
    premium_all_exams: bool = False
    entitled_exam_codes: list[str] = Field(default_factory=list)
    avatar_url: str | None = None
    bio: str = ""
    headline: str = ""
    education: list[EducationItem] = Field(default_factory=list)
    experience: list[ExperienceItem] = Field(default_factory=list)
    xp: int = 0
    stars: int = 0
    star_title: str = "Newcomer"
    next_star_xp: int | None = None
    questions_answered: int = 0
    correct_answers: int = 0
    tests_completed: int = 0
    avg_accuracy_pct: float = 0


class UpdateMeRequest(BaseModel):
    full_name: str | None = Field(default=None, min_length=2, max_length=120)
    headline: str | None = Field(default=None, max_length=255)
    bio: str | None = Field(default=None, max_length=2000)
    avatar_url: str | None = Field(default=None, max_length=400_000)
    education: list[EducationItem] | None = None
    experience: list[ExperienceItem] | None = None
