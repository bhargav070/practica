"""Shared editorial rules for stems, options, and explanations.

These checks are deterministic. A failure here is fatal: wording quality
must not offset a wrong, leaked, or placeholder item.
"""

from __future__ import annotations

import hashlib
import re

# Placeholder language introduced by older remix / padding generators.
_PLACEHOLDER = re.compile(
    r"distractor variant|not applicable for|not a standard syllabus|"
    r"unrelated distractor|skip this chapter|standard syllabus point|"
    r"standard exam syllabus|syllabus drill|practice set \d+|"
    r"identify the correct completion|best corresponds to which option|"
    r"is examined in objective papers|never asked in any|"
    r"not the approved fact|cannot be determined from the given rule|"
    r"none of these apply|practise concept clarity|core concepts of|"
    r"remix-syllabus-drill|drill \d+ —|\(drill \d|"
    r"high-yield prelims angle|core factual recall linked|"
    r"irrelevant to all|memorising memes|study method best suits|"
    r"no connection to maps|prelims-oriented:|"
    r"official-pattern syllabus|can be skipped with no exam risk|"
    r"parent subject coverage substitutes|only trivia outside the chapter",
    re.I,
)

_GIVEAWAY = re.compile(
    r"\s*\((?:that'?s|this is)[^)]*\)|\s+wait that'?s\b.*$|\s+that'?s\b.*$",
    re.I,
)


def repair_seed_row(row: dict) -> dict:
    """Repair wording defects that do not change the underlying fact.

    Strips distractors that announce why they are wrong, and expands stems or
    explanations that are too short to stand alone. The correct option is not changed.
    """
    fixed = dict(row)
    for key in ("option_a", "option_b", "option_c", "option_d"):
        fixed[key] = _GIVEAWAY.sub("", str(fixed.get(key) or "")).strip()
    stem = str(fixed.get("question_text") or "").strip()
    if len(stem) < 18 and not re.match(
        r"^(which|what|if|find|how|who|when|where|select|choose|consider)\b",
        stem,
        re.I,
    ):
        topic = str(fixed.get("topic") or "this topic").strip() or "this topic"
        fixed["question_text"] = f"Which option is correct for {topic}? {stem}"
    expl = str(fixed.get("explanation") or "").strip()
    letter = str(fixed.get("correct_option") or "").upper()
    answer = str(
        fixed.get({"A": "option_a", "B": "option_b", "C": "option_c", "D": "option_d"}.get(letter, "")) or ""
    ).strip()
    if len(expl) < 12 and answer:
        base = expl.rstrip(".")
        if base:
            fixed["explanation"] = (
                f"{base}. The relation in the stem selects {answer}; the other options are the usual confusions."
            )
        else:
            fixed["explanation"] = (
                f"The relation in the stem selects {answer}; the other options do not satisfy it."
            )
    return fixed


_ARITH = re.compile(
    r"([0-9]+(?:\.[0-9]+)?(?:\s*[\+\-\*/×÷]\s*[0-9]+(?:\.[0-9]+)?)+)\s*(?:=|is)\s*\?",
    re.I,
)


def is_placeholder_text(text: str) -> bool:
    return bool(_PLACEHOLDER.search(text or ""))


def stable_rotation(salt: str, n: int = 4) -> int:
    """Process-stable option rotation. builtin hash() is salted per process."""
    if n <= 1:
        return 0
    digest = hashlib.sha1(salt.encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % n


def _norm_opt(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip().lower())


def editorial_errors(row: dict) -> list[str]:
    errors: list[str] = []
    stem = str(row.get("question_text") or "")
    expl = str(row.get("explanation") or "")
    opts = [str(row.get(k) or "") for k in ("option_a", "option_b", "option_c", "option_d")]
    if is_placeholder_text(stem) or is_placeholder_text(expl) or any(is_placeholder_text(o) for o in opts):
        errors.append("placeholder_language")
    norms = [_norm_opt(o) for o in opts if o.strip()]
    if len(norms) == 4 and len(set(norms)) < 4:
        errors.append("duplicate_options")
    letter = str(row.get("correct_option") or "").upper()
    idx = {"A": 0, "B": 1, "C": 2, "D": 3}.get(letter)
    if idx is not None and 0 <= idx < len(opts):
        answer = opts[idx].strip()
        if answer and answer.lower() in stem.lower() and len(answer) > 2:
            # Short tokens (2, 10, 11) often appear inside the working; only flag
            # when the full option is copied into the stem.
            if re.search(re.escape(answer), stem, re.I) and len(answer) >= 8:
                errors.append("answer_leaked_in_stem")
        if expl.strip() and expl.strip().lower() == answer.lower():
            errors.append("explanation_repeats_option_only")
    arith = inline_arithmetic_error(stem, opts, letter)
    if arith:
        errors.append(arith)
    return errors


def _eval_arith(expr: str) -> float | None:
    cleaned = (
        expr.replace("×", "*")
        .replace("÷", "/")
        .replace("−", "-")
        .replace(" ", "")
    )
    if not re.fullmatch(r"[0-9+\-*/().]+", cleaned):
        return None
    try:
        import ast
        import operator

        ops = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos,
        }

        def walk(node: ast.AST) -> float:
            if isinstance(node, ast.Expression):
                return walk(node.body)
            if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
                return float(node.value)
            if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
                return ops[type(node.op)](walk(node.operand))
            if isinstance(node, ast.BinOp) and type(node.op) in ops:
                return ops[type(node.op)](walk(node.left), walk(node.right))
            raise ValueError("unsupported")

        return float(walk(ast.parse(cleaned, mode="eval")))
    except (SyntaxError, ValueError, ZeroDivisionError, TypeError):
        return None


def inline_arithmetic_error(stem: str, opts: list[str], letter: str) -> str | None:
    """If the stem is a pure arithmetic expression, the keyed option must match."""
    match = _ARITH.search(stem or "")
    if not match:
        return None
    # Word problems often contain a product ("3×4") without asking for that product.
    residue = _ARITH.sub(" ", stem or "")
    if len(re.sub(r"[^A-Za-z]", "", residue)) > 12:
        return None
    value = _eval_arith(match.group(1))
    if value is None:
        return None
    idx = {"A": 0, "B": 1, "C": 2, "D": 3}.get(letter or "")
    if idx is None or idx >= len(opts):
        return "arithmetic_answer_unreadable"
    raw = opts[idx].strip().replace(",", "")
    num = re.match(r"^-?\d+(?:\.\d+)?", raw)
    if not num:
        return "arithmetic_answer_unreadable"
    got = float(num.group(0))
    if abs(got - value) > 1e-6:
        return "arithmetic_mismatch"
    return None
