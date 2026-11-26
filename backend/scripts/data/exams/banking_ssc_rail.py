"""
IBPS Clerk/PO, SSC CHSL, SSC GD, RRB NTPC — catalogues + banks.

Syllabus-aligned medium banks (~40 Q/topic) via shared aptitude cards + notes.
"""

from __future__ import annotations

from data.exams.common.aptitude import (
    BANKING_TOPICS,
    COMPUTER_TOPICS,
    ENGLISH_TOPICS,
    GA_TOPICS,
    QUANT_TOPICS,
    REASONING_TOPICS,
    banking_cards,
    computer_cards,
    english_cards,
    ga_static_cards,
    quant_cards,
    reasoning_cards,
)
from data.exams.common.compose import compose_notes, compose_questions, run_catalogue

# --- topic subsets by exam difficulty / official paper ---

_CHSL_REASONING = [t for t in REASONING_TOPICS if t not in {"Input-Output & Data Sufficiency"}]
_GD_REASONING = [
    "Analogies & Classification",
    "Coding-Decoding",
    "Series (Number & Alphabet)",
    "Blood Relations",
    "Direction Sense",
    "Syllogism & Venn Diagrams",
    "Non-Verbal Reasoning",
    "Ranking Ordering & Alphabet Test",
]
_GD_QUANT = [
    "Number System & Simplification",
    "Percentage Ratio Average",
    "Profit Loss & Discount",
    "SI CI & Partnership",
    "Time Work & Pipes",
    "Time Speed Distance",
    "Geometry & Mensuration",
]
_NTPC_QUANT = [t for t in QUANT_TOPICS if t != "Quadratic Equations"]
_CLERK_REASONING = list(REASONING_TOPICS)
_PO_REASONING = list(REASONING_TOPICS)
_CLERK_QUANT = list(QUANT_TOPICS)
_PO_QUANT = list(QUANT_TOPICS)

PACKS: dict[str, dict] = {
    "ssc_chsl": {
        "code": "ssc_chsl",
        "name": "SSC CHSL",
        "description": "SSC Combined Higher Secondary Level (10+2) — Tier-I style: Reasoning, GA, Quant, English.",
        "subjects": ["Reasoning", "General Awareness", "Quantitative Aptitude", "English"],
        "topics": {
            "Reasoning": _CHSL_REASONING,
            "General Awareness": GA_TOPICS,
            "Quantitative Aptitude": [t for t in QUANT_TOPICS if t != "Quadratic Equations"],
            "English": ENGLISH_TOPICS,
        },
        "factories": {
            "Reasoning": [reasoning_cards],
            "General Awareness": [ga_static_cards],
            "Quantitative Aptitude": [quant_cards],
            "English": [english_cards],
        },
        "target": 40,
    },
    "ssc_gd": {
        "code": "ssc_gd",
        "name": "SSC GD Constable",
        "description": "SSC GD Constable — Intelligence, GK, Elementary Maths, English (class 10 difficulty).",
        "subjects": ["General Intelligence", "General Knowledge", "Elementary Mathematics", "English"],
        "topics": {
            "General Intelligence": _GD_REASONING,
            "General Knowledge": GA_TOPICS,
            "Elementary Mathematics": _GD_QUANT,
            "English": ENGLISH_TOPICS[:5],
        },
        "factories": {
            "General Intelligence": [reasoning_cards],
            "General Knowledge": [ga_static_cards],
            "Elementary Mathematics": [quant_cards],
            "English": [english_cards],
        },
        "target": 36,
    },
    "rrb_ntpc": {
        "code": "rrb_ntpc",
        "name": "RRB NTPC",
        "description": "Railway Recruitment Board NTPC (CBT-1 style) — Maths, Reasoning, GA & General Science.",
        "subjects": ["Mathematics", "Reasoning", "General Awareness", "General Science"],
        "topics": {
            "Mathematics": _NTPC_QUANT,
            "Reasoning": _CHSL_REASONING,
            "General Awareness": [t for t in GA_TOPICS if t != "General Science"],
            "General Science": ["General Science"],
        },
        "factories": {
            "Mathematics": [quant_cards],
            "Reasoning": [reasoning_cards],
            "General Awareness": [ga_static_cards],
            "General Science": [ga_static_cards],
        },
        "target": 40,
    },
    "ibps_clerk": {
        "code": "ibps_clerk",
        "name": "IBPS Clerk",
        "description": "IBPS Clerk Prelims/Mains-style: Reasoning, Quant, English, Computer, Banking GA (medium).",
        "subjects": ["Reasoning", "Quantitative Aptitude", "English", "Computer Awareness", "Banking & GA"],
        "topics": {
            "Reasoning": _CLERK_REASONING,
            "Quantitative Aptitude": _CLERK_QUANT,
            "English": ENGLISH_TOPICS,
            "Computer Awareness": COMPUTER_TOPICS,
            "Banking & GA": BANKING_TOPICS + [t for t in GA_TOPICS if t in {"Indian Polity & Constitution", "Current Affairs & Schemes Awareness"}],
        },
        "factories": {
            "Reasoning": [reasoning_cards],
            "Quantitative Aptitude": [quant_cards],
            "English": [english_cards],
            "Computer Awareness": [computer_cards],
            "Banking & GA": [banking_cards, ga_static_cards],
        },
        "target": 40,
    },
    "ibps_po": {
        "code": "ibps_po",
        "name": "IBPS PO",
        "description": "IBPS PO Prelims/Mains-style: harder puzzles, DI, inequalities, banking & economy (medium–hard).",
        "subjects": ["Reasoning", "Quantitative Aptitude", "English", "Computer Awareness", "Banking Economy & GA"],
        "topics": {
            "Reasoning": _PO_REASONING,
            "Quantitative Aptitude": _PO_QUANT,
            "English": ENGLISH_TOPICS,
            "Computer Awareness": COMPUTER_TOPICS,
            "Banking Economy & GA": BANKING_TOPICS + ["Indian Polity & Constitution", "Economy & Static GK", "Current Affairs & Schemes Awareness"],
        },
        "factories": {
            "Reasoning": [reasoning_cards],
            "Quantitative Aptitude": [quant_cards],
            "English": [english_cards],
            "Computer Awareness": [computer_cards],
            "Banking Economy & GA": [banking_cards, ga_static_cards],
        },
        "target": 42,
    },
}


def _pack(code: str) -> dict:
    return PACKS[code]


def build_questions(code: str, *, quality_mode: bool = False) -> list[dict]:
    p = _pack(code)
    return compose_questions(
        p["topics"], p["factories"], target=int(p["target"]), quality_mode=quality_mode
    )


def build_notes(code: str) -> dict[tuple[str, str], dict]:
    p = _pack(code)
    return compose_notes(p["topics"], p["name"])


def seed(code: str) -> None:
    p = _pack(code)
    run_catalogue(
        exam_code=p["code"],
        exam_name=p["name"],
        exam_description=p["description"],
        subjects=p["subjects"],
        subject_topics=p["topics"],
    )


def all_codes() -> list[str]:
    return list(PACKS)
