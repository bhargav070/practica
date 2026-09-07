"""Shared bilingual question serialization for API responses."""

from __future__ import annotations

import re
from typing import Any

_HI_CLEANUPS: list[tuple[str, str]] = [
    (r"दावा\s*\([एA]\)", "अभिकथन (A)"),
    (r"कारण\s*\([आरR]\)", "कारण (R)"),
    (r"रेगुलेटिंग एक्ट", "विनियम अधिनियम"),
    (r"सुप्रीम कोर्ट", "उच्चतम न्यायालय"),
    (r"हाई कोर्ट", "उच्च न्यायालय"),
]


def _clean_hi(text: str) -> str:
    out = text or ""
    for pattern, repl in _HI_CLEANUPS:
        out = re.sub(pattern, repl, out)
    return out


def question_public_dict(q: Any) -> dict[str, Any]:
    """EN + HI fields exposed to practice/mock/target clients."""
    tags = list(getattr(q, "tags", None) or [])
    year = 0
    for tag in tags:
        if isinstance(tag, str) and tag.startswith("year-"):
            try:
                year = int(tag.split("-", 1)[1])
            except ValueError:
                continue
            break
    source_type = getattr(q, "source_type", None) or ""
    is_pyq = source_type == "pyq" or "pyq" in tags or year > 0
    appeared_in = ""
    for tag in tags:
        if isinstance(tag, str) and tag.startswith("appeared-"):
            # appeared-upsc-cse-prelims-2019 → "UPSC CSE Prelims 2019"
            parts = tag.replace("appeared-", "").rsplit("-", 1)
            if len(parts) == 2 and parts[1].isdigit():
                label = parts[0].replace("-", " ").upper()
                # nicer casing for known exams
                nice = {
                    "UPSC CSE PRELIMS": "UPSC CSE Prelims",
                    "SSC CGL": "SSC CGL",
                }.get(label, label.title())
                appeared_in = f"{nice} {parts[1]}"
            break
    if not appeared_in and year:
        appeared_in = f"Previous year {year}"

    return {
        "id": str(q.id),
        "question_text": q.question_text or "",
        "option_a": q.option_a or "",
        "option_b": q.option_b or "",
        "option_c": q.option_c or "",
        "option_d": q.option_d or "",
        "question_text_hi": _clean_hi(getattr(q, "question_text_hi", None) or ""),
        "option_a_hi": _clean_hi(getattr(q, "option_a_hi", None) or ""),
        "option_b_hi": _clean_hi(getattr(q, "option_b_hi", None) or ""),
        "option_c_hi": _clean_hi(getattr(q, "option_c_hi", None) or ""),
        "option_d_hi": _clean_hi(getattr(q, "option_d_hi", None) or ""),
        "tags": tags,
        "source_type": source_type,
        "year": year or None,
        "is_pyq": is_pyq,
        "appeared_in": appeared_in,
    }


def question_review_dict(q: Any) -> dict[str, Any]:
    """Full review payload including explanations."""
    base = question_public_dict(q)
    base["explanation"] = q.explanation or ""
    base["explanation_hi"] = _clean_hi(getattr(q, "explanation_hi", None) or "")
    return base
