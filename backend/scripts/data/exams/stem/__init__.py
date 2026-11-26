from data.exams.common.compose import compose_notes, compose_questions, run_catalogue
from data.exams.stem.content import (
    JEE_TOPICS,
    NEET_TOPICS,
    biology_cards,
    chemistry_cards,
    math_cards,
    physics_cards,
    stem_notes,
)

JEE_CODE = "jee"
NEET_CODE = "neet"


def build_jee_questions(*, quality_mode: bool = False) -> list[dict]:
    factories = {
        "Physics": [physics_cards],
        "Chemistry": [chemistry_cards],
        "Mathematics": [math_cards],
    }
    return compose_questions(JEE_TOPICS, factories, target=40, quality_mode=quality_mode)


def build_neet_questions(*, quality_mode: bool = False) -> list[dict]:
    factories = {
        "Physics": [physics_cards],
        "Chemistry": [chemistry_cards],
        "Biology": [biology_cards],
    }
    return compose_questions(NEET_TOPICS, factories, target=40, quality_mode=quality_mode)


def build_jee_notes() -> dict[tuple[str, str], dict]:
    return compose_notes(JEE_TOPICS, "JEE Main", extra_by_topic=stem_notes())


def build_neet_notes() -> dict[tuple[str, str], dict]:
    return compose_notes(NEET_TOPICS, "NEET", extra_by_topic=stem_notes())


def seed_jee() -> None:
    run_catalogue(
        exam_code=JEE_CODE,
        exam_name="JEE Main",
        exam_description="JEE Main — Physics, Chemistry, Mathematics (NCERT + typical Main difficulty, medium bank).",
        subjects=list(JEE_TOPICS),
        subject_topics=JEE_TOPICS,
    )


def seed_neet() -> None:
    run_catalogue(
        exam_code=NEET_CODE,
        exam_name="NEET UG",
        exam_description="NEET UG — Physics, Chemistry, Biology (NCERT-aligned, medium bank).",
        subjects=list(NEET_TOPICS),
        subject_topics=NEET_TOPICS,
    )
