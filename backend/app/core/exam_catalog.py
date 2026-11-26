"""Display metadata for exam catalogues (API + consistent ordering)."""

from __future__ import annotations

from typing import Any

# Codes hidden from the exam switcher (GK has its own hub).
HIDDEN_EXAM_CODES = frozenset({"upsc_cse_prelims", "gk", "cat", "bank_po"})

EXAM_META: dict[str, dict[str, Any]] = {
    "upsc": {"short_label": "UPSC", "category": "Civil Services", "order": 10},
    "ssc_cgl": {"short_label": "CGL", "category": "SSC", "order": 20},
    "ssc_chsl": {"short_label": "CHSL", "category": "SSC", "order": 21},
    "ssc_gd": {"short_label": "GD", "category": "SSC", "order": 22},
    "ibps_po": {"short_label": "PO", "category": "Banking", "order": 30},
    "ibps_clerk": {"short_label": "Clerk", "category": "Banking", "order": 31},
    "rrb_ntpc": {"short_label": "NTPC", "category": "Railways", "order": 40},
    "ctet": {"short_label": "CTET", "category": "Teaching", "order": 50},
    "reet": {"short_label": "REET", "category": "Teaching", "order": 51},
    "gate": {"short_label": "GATE", "category": "Engineering", "order": 60},
    "jee": {"short_label": "JEE", "category": "Engineering", "order": 61},
    "neet": {"short_label": "NEET", "category": "Medical", "order": 70},
    "upsc_cse_mains": {"short_label": "Mains", "category": "Civil Services", "order": 900},
}


def meta_for(code: str) -> dict[str, Any]:
    row = EXAM_META.get((code or "").lower())
    if row:
        return row
    return {
        "short_label": (code or "EXAM")[:4].upper(),
        "category": "Other",
        "order": 500,
    }


def sort_key(code: str) -> tuple[int, str]:
    m = meta_for(code)
    return (int(m["order"]), (code or "").lower())
