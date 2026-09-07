"""
Merge Hindi fields onto English question rows without mutating source modules.

Translations live in:
  data/exams/<exam>/questions/hi_bank.json

Each entry is keyed by SHA1 of question_text (UTF-8) and holds:
  question_text_hi, option_a_hi … option_d_hi, explanation_hi (optional)
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

_HI_FIELDS = (
    "question_text_hi",
    "option_a_hi",
    "option_b_hi",
    "option_c_hi",
    "option_d_hi",
    "explanation_hi",
)

# Light cleanup aligned with UPSC/SSC Hindi paper wording
_CLEANUPS: list[tuple[str, str]] = [
    (r"रेगुलेटिंग एक्ट", "विनियम अधिनियम"),
    (r"गवर्नर जनरल", "गवर्नर-जनरल"),
    (r"फंडामेंटल राइट्स", "मूल अधिकार"),
    (r"पार्लियामेंट", "संसद"),
    (r"सुप्रीम कोर्ट", "उच्चतम न्यायालय"),
    (r"हाई कोर्ट", "उच्च न्यायालय"),
    (r"कंजिट्यूएंट असेंबली", "संविधान सभा"),
    (r"ड्राफ्टिंग कमेटी", "मसौदा समिति"),
    (r"दावा\s*\([एA]\)", "अभिकथन (A)"),
    (r"कारण\s*\([आरR]\)", "कारण (R)"),
]


def text_key(question_text: str) -> str:
    return hashlib.sha1((question_text or "").encode("utf-8")).hexdigest()


def _clean_hi(text: str) -> str:
    out = text or ""
    for pattern, repl in _CLEANUPS:
        out = re.sub(pattern, repl, out)
    return out


def load_hi_bank(path: Path) -> dict[str, dict[str, str]]:
    if not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        return {}
    cleaned: dict[str, dict[str, str]] = {}
    for key, payload in data.items():
        if not isinstance(payload, dict):
            continue
        cleaned[key] = {field: _clean_hi(str(payload.get(field) or "")) for field in _HI_FIELDS}
    return cleaned


def enrich_rows(rows: list[dict[str, Any]], hi_bank: dict[str, dict[str, str]]) -> list[dict[str, Any]]:
    if not hi_bank:
        return rows
    out: list[dict[str, Any]] = []
    for row in rows:
        item = dict(row)
        hit = hi_bank.get(text_key(item.get("question_text", "")))
        if hit:
            for field in _HI_FIELDS:
                incoming = (hit.get(field) or "").strip()
                if not incoming:
                    continue
                if not (item.get(field) or "").strip():
                    item[field] = incoming
        for field in _HI_FIELDS:
            item.setdefault(field, "")
            if item.get(field):
                item[field] = _clean_hi(str(item[field]))
        out.append(item)
    return out


def enrich_from_path(rows: list[dict[str, Any]], bank_path: Path) -> list[dict[str, Any]]:
    return enrich_rows(rows, load_hi_bank(bank_path))
