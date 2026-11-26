"""CTET and REET (Grade 1 & 2) catalogues."""

from __future__ import annotations

from data.exams.common.aptitude import (
    ENGLISH_TOPICS,
    GA_TOPICS,
    QUANT_TOPICS,
    english_cards,
    ga_static_cards,
    quant_cards,
)
from data.exams.common.compose import compose_notes, compose_questions, run_catalogue
from data.exams.teaching.pedagogy import pedagogy_cards, pedagogy_notes

_CDP = [
    "Growth Development & Principles",
    "Piaget Vygotsky Kohlberg & Theories",
    "Inclusive Education & Assessment",
    "Learning Motivation & Classroom Processes",
]
_LANG_PED = ["Language Pedagogy"]
_P1_MATH = ["Mathematics Pedagogy & Content"] + [
    t for t in QUANT_TOPICS if t in {
        "Number System & Simplification",
        "Percentage Ratio Average",
        "Geometry & Mensuration",
        "Data Interpretation",
    }
]
_EVS = ["EVS Pedagogy & Themes"] + [
    t for t in GA_TOPICS if t in {"Geography", "General Science", "Indian Polity & Constitution"}
]
_P2_SCI = ["Science Pedagogy (Upper Primary)", "General Science"]
_P2_SST = ["Social Studies Pedagogy", "Indian History", "Geography", "Indian Polity & Constitution"]
_P2_MATH = ["Mathematics Pedagogy & Content"] + [
    t for t in QUANT_TOPICS if t in {
        "Number System & Simplification",
        "Algebra",
        "Geometry & Mensuration",
        "Percentage Ratio Average",
    }
]

CTET = {
    "code": "ctet",
    "name": "CTET",
    "description": "Central Teacher Eligibility Test — Paper I (I–V) and Paper II (VI–VIII) pedagogy + content.",
    "subjects": [
        "Paper 1 - CDP",
        "Paper 1 - Language Pedagogy",
        "Paper 1 - Mathematics",
        "Paper 1 - EVS",
        "Paper 2 - CDP",
        "Paper 2 - Mathematics",
        "Paper 2 - Science",
        "Paper 2 - Social Studies",
        "Language Skills",
    ],
    "topics": {
        "Paper 1 - CDP": _CDP,
        "Paper 1 - Language Pedagogy": _LANG_PED,
        "Paper 1 - Mathematics": _P1_MATH,
        "Paper 1 - EVS": _EVS,
        "Paper 2 - CDP": _CDP,
        "Paper 2 - Mathematics": _P2_MATH,
        "Paper 2 - Science": _P2_SCI,
        "Paper 2 - Social Studies": _P2_SST,
        "Language Skills": ENGLISH_TOPICS[:4],
    },
    "factories": {
        "Paper 1 - CDP": [pedagogy_cards],
        "Paper 1 - Language Pedagogy": [pedagogy_cards],
        "Paper 1 - Mathematics": [pedagogy_cards, quant_cards],
        "Paper 1 - EVS": [pedagogy_cards, ga_static_cards],
        "Paper 2 - CDP": [pedagogy_cards],
        "Paper 2 - Mathematics": [pedagogy_cards, quant_cards],
        "Paper 2 - Science": [pedagogy_cards, ga_static_cards],
        "Paper 2 - Social Studies": [pedagogy_cards, ga_static_cards],
        "Language Skills": [english_cards],
    },
    "target": 40,
}

_G1 = [
    "Paper 1 - CDP",
    "Paper 1 - Language Pedagogy",
    "Paper 1 - Mathematics",
    "Paper 1 - EVS",
]
# REET uses Grade labels
REET = {
    "code": "reet",
    "name": "REET",
    "description": "Rajasthan Eligibility Examination for Teachers — Grade 1 (I–V) and Grade 2 (VI–VIII).",
    "subjects": [
        "Grade 1 - CDP",
        "Grade 1 - Language Pedagogy",
        "Grade 1 - Mathematics",
        "Grade 1 - EVS",
        "Grade 2 - CDP",
        "Grade 2 - Mathematics",
        "Grade 2 - Science",
        "Grade 2 - Social Studies",
        "Rajasthan & Language",
    ],
    "topics": {
        "Grade 1 - CDP": _CDP,
        "Grade 1 - Language Pedagogy": _LANG_PED,
        "Grade 1 - Mathematics": _P1_MATH,
        "Grade 1 - EVS": _EVS,
        "Grade 2 - CDP": _CDP,
        "Grade 2 - Mathematics": _P2_MATH,
        "Grade 2 - Science": _P2_SCI,
        "Grade 2 - Social Studies": _P2_SST,
        "Rajasthan & Language": ["Rajasthan Context for Teachers"] + ENGLISH_TOPICS[:3],
    },
    "factories": {
        "Grade 1 - CDP": [pedagogy_cards],
        "Grade 1 - Language Pedagogy": [pedagogy_cards],
        "Grade 1 - Mathematics": [pedagogy_cards, quant_cards],
        "Grade 1 - EVS": [pedagogy_cards, ga_static_cards],
        "Grade 2 - CDP": [pedagogy_cards],
        "Grade 2 - Mathematics": [pedagogy_cards, quant_cards],
        "Grade 2 - Science": [pedagogy_cards, ga_static_cards],
        "Grade 2 - Social Studies": [pedagogy_cards, ga_static_cards],
        "Rajasthan & Language": [pedagogy_cards, english_cards],
    },
    "target": 40,
}


def _notes(p: dict) -> dict[tuple[str, str], dict]:
    return compose_notes(p["topics"], p["name"], extra_by_topic=pedagogy_notes())


def build_ctet_questions(*, quality_mode: bool = False) -> list[dict]:
    return compose_questions(
        CTET["topics"], CTET["factories"], target=CTET["target"], quality_mode=quality_mode
    )


def build_ctet_notes() -> dict[tuple[str, str], dict]:
    return _notes(CTET)


def build_reet_questions(*, quality_mode: bool = False) -> list[dict]:
    return compose_questions(
        REET["topics"], REET["factories"], target=REET["target"], quality_mode=quality_mode
    )


def build_reet_notes() -> dict[tuple[str, str], dict]:
    return _notes(REET)


def seed_ctet() -> None:
    run_catalogue(
        exam_code=CTET["code"], exam_name=CTET["name"], exam_description=CTET["description"],
        subjects=CTET["subjects"], subject_topics=CTET["topics"],
    )


def seed_reet() -> None:
    run_catalogue(
        exam_code=REET["code"], exam_name=REET["name"], exam_description=REET["description"],
        subjects=REET["subjects"], subject_topics=REET["topics"],
    )
