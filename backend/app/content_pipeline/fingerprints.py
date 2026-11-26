"""Stem normalization, fingerprints, and near-duplicate detection."""

from __future__ import annotations

import hashlib
import re
from difflib import SequenceMatcher

_PUNCT = re.compile(r"[^\w\s]+", re.UNICODE)
_SPACE = re.compile(r"\s+")
_FILLER = re.compile(
    r"\b(the|a|an|of|in|on|to|for|and|or|which|what|who|whom|whose|among|following|"
    r"identify|choose|select|correct|option|statement|regarding|with|reference)\b",
    re.I,
)


def normalize_stem(text: str) -> str:
    t = (text or "").lower().replace("’", "'")
    t = _PUNCT.sub(" ", t)
    t = _FILLER.sub(" ", t)
    t = _SPACE.sub(" ", t).strip()
    return t


def fingerprint(text: str) -> str:
    return hashlib.sha1(normalize_stem(text).encode("utf-8")).hexdigest()


def token_set(text: str) -> set[str]:
    return {tok for tok in normalize_stem(text).split() if len(tok) > 1}


def jaccard(a: str, b: str) -> float:
    sa, sb = token_set(a), token_set(b)
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def sequence_ratio(a: str, b: str) -> float:
    return SequenceMatcher(None, normalize_stem(a), normalize_stem(b)).ratio()


def duplicate_kind(existing_stem: str, new_stem: str) -> str | None:
    """Return exact | normalized | semantic | None."""
    if existing_stem.strip() == new_stem.strip():
        return "exact"
    if normalize_stem(existing_stem) == normalize_stem(new_stem):
        return "normalized"
    jac = jaccard(existing_stem, new_stem)
    seq = sequence_ratio(existing_stem, new_stem)
    if jac >= 0.88 or seq >= 0.92:
        return "semantic"
    if jac >= 0.75 and seq >= 0.8:
        return "near_concept"
    return None
