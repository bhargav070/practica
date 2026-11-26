"""Multi-stage question validation. Fail-closed for student-facing publish."""

from __future__ import annotations

import ast
import operator
from typing import Any

from app.content_pipeline.editorial import editorial_errors
from app.content_pipeline.fingerprints import fingerprint, normalize_stem

_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
    ast.Mod: operator.mod,
    ast.FloorDiv: operator.floordiv,
}


def _eval_numeric(expr: str) -> float | None:
    raw = (expr or "").strip()
    if not raw:
        return None
    try:
        tree = ast.parse(raw, mode="eval")
    except SyntaxError:
        return None

    def _walk(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return _walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](_walk(node.operand))
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](_walk(node.left), _walk(node.right))
        raise ValueError("unsupported")

    try:
        return float(_walk(tree))
    except (ValueError, ZeroDivisionError, TypeError):
        return None


def structural(row: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = ("question_text", "option_a", "option_b", "option_c", "option_d", "correct_option", "explanation")
    for key in required:
        if not str(row.get(key) or "").strip():
            errors.append(f"missing:{key}")
    corr = str(row.get("correct_option") or "").upper()
    if corr not in {"A", "B", "C", "D"}:
        errors.append("invalid_correct_option")
    diff = str(row.get("difficulty") or row.get("cognitive_level") or "medium").lower()
    if diff not in {"easy", "medium", "hard", "very_hard"}:
        errors.append("invalid_difficulty")
    opts = [str(row.get(k) or "").strip() for k in ("option_a", "option_b", "option_c", "option_d")]
    if any(not o for o in opts):
        errors.append("empty_option")
    if len({o.lower() for o in opts}) < 4:
        errors.append("duplicate_options")
    return errors


def logical(row: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    stem = str(row.get("question_text") or "")
    if len(stem) < 12:
        errors.append("stem_too_short")
    if "?" not in stem and "identify" not in stem.lower() and "which" not in stem.lower() and "consider" not in stem.lower():
        # not fatal — many assertion-reason stems omit '?'
        pass
    expl = str(row.get("explanation") or "")
    if len(expl) < 12:
        errors.append("thin_explanation")
    return errors


def content(row: dict[str, Any], atom: dict[str, Any] | None) -> list[str]:
    errors: list[str] = []
    if not atom:
        return errors
    corr_letter = str(row.get("correct_option") or "").upper()
    opt_key = {"A": "option_a", "B": "option_b", "C": "option_c", "D": "option_d"}.get(corr_letter)
    chosen = str(row.get(opt_key) or "")
    expected = str(atom.get("correct") or "").strip()
    if expected and expected.lower() not in chosen.lower() and chosen.lower() not in expected.lower():
        # allow statement-style remixes that still encode the fact
        fact = str(atom.get("statement") or "")
        if fact and fact[:24].lower() not in (row.get("question_text") or "").lower() and expected.lower() not in (
            row.get("explanation") or ""
        ).lower():
            errors.append("answer_not_aligned_to_atom")
    return errors


def mathematical(row: dict[str, Any], atom: dict[str, Any] | None) -> list[str]:
    errors: list[str] = []
    if not atom:
        return errors
    expr = str(atom.get("numeric_expr") or "")
    expected_raw = str(atom.get("numeric_answer") or "")
    if not expr and not expected_raw:
        return errors
    computed = _eval_numeric(expr) if expr else None
    if expr and computed is None:
        errors.append("numeric_expr_unevaluable")
        return errors
    corr_letter = str(row.get("correct_option") or "").upper()
    opt_key = {"A": "option_a", "B": "option_b", "C": "option_c", "D": "option_d"}.get(corr_letter, "option_a")
    chosen = str(row.get(opt_key) or "")
    target = expected_raw or (str(int(computed)) if computed is not None and computed == int(computed) else str(computed))
    if target and target not in chosen and (computed is not None and f"{computed:.4g}" not in chosen.replace(",", "")):
        errors.append("numeric_mismatch")
    return errors


def adversarial(row: dict[str, Any]) -> list[str]:
    """Try to break the item. Warnings are non-fatal; listed errors are fatal."""
    errors: list[str] = []
    warnings: list[str] = []
    stem = str(row.get("question_text") or "").lower()
    expl = str(row.get("explanation") or "").lower()
    opts = [str(row.get(k) or "") for k in ("option_a", "option_b", "option_c", "option_d")]
    if "not enough information" in stem and "cannot be determined" not in " ".join(opts).lower():
        warnings.append("insufficient_info_without_cnd_option")
    if any(w in stem for w in ("always", "never", "only")) and "exception" not in expl:
        warnings.append("absolute_wording")
    letter = str(row.get("correct_option") or "").upper()
    chosen = opts[{"A": 0, "B": 1, "C": 2, "D": 3}.get(letter, 0)]
    if chosen.lower() not in expl and letter.lower() not in expl and len(chosen) > 8:
        warnings.append("explanation_omits_answer_text")
    row["_adv_warnings"] = warnings
    return errors


def validate_question(row: dict[str, Any], atom: dict[str, Any] | None = None) -> dict[str, Any]:
    stages = {
        "structural": structural(row),
        "logical": logical(row),
        "content": content(row, atom),
        "mathematical": mathematical(row, atom),
        "editorial": editorial_errors(row),
        "adversarial": adversarial(row),
    }
    fatal = [e for errs in stages.values() for e in errs]
    passed = not fatal
    quality = 1.0
    if fatal:
        quality = max(0.0, 0.4 - 0.05 * len(fatal))
    else:
        warnings = list(row.get("_adv_warnings") or [])
        quality = max(0.55, 0.95 - 0.08 * len(warnings))
        if len(str(row.get("explanation") or "")) > 80:
            quality = min(1.0, quality + 0.05)
    return {
        "passed": passed,
        "fatal": fatal,
        "stages": stages,
        "warnings": list(row.get("_adv_warnings") or []),
        "quality_score": round(quality, 3),
        "fingerprint": fingerprint(str(row.get("question_text") or "")),
        "normalized_stem": normalize_stem(str(row.get("question_text") or "")),
    }
