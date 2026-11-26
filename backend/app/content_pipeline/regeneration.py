"""Safe full regeneration for in-scope exams (excludes UPSC + SSC CGL)."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Any, Callable

from sqlalchemy.orm import Session

from app.content_pipeline.exclusions import REGENERATION_EXCLUDED_EXAM_CODES, assert_regeneration_allowed
from app.content_pipeline.ingest import hydrate_atoms_from_cards, import_from_catalogue, upsert_notes_for_leaves
from app.content_pipeline.inventory import build_inventory, export_inventory_csv, export_inventory_json
from app.content_pipeline.llm import check_llm_availability
from app.content_pipeline.publish import (
    approve_validated,
    attach_existing_bank,
    generate_for_gaps,
    revalidate_exam,
)
from app.content_pipeline.quality_gate import filter_seed_rows
from app.content_pipeline.runner import audit_hierarchy, sync_readiness_version
from app.content_pipeline.schema import ensure_pipeline_schema
from app.core.database import engine
from app.shared.models import Exam, Question, Subject, Topic
from data.exams import EXAM_QUESTION_LOADERS
from data.exams.banking_ssc_rail import PACKS as BANKING_PACKS
from data.exams.banking_ssc_rail import build_notes as banking_notes
from data.exams.banking_ssc_rail import build_questions as banking_questions
from data.exams.banking_ssc_rail import seed as seed_banking
from data.exams.gate import build_notes as gate_notes
from data.exams.gate import build_questions as gate_questions
from data.exams.gate import seed as seed_gate
from data.exams.stem import build_jee_notes, build_jee_questions, build_neet_notes, build_neet_questions, seed_jee, seed_neet
from data.exams.teaching import (
    build_ctet_notes,
    build_ctet_questions,
    build_reet_notes,
    build_reet_questions,
    seed_ctet,
    seed_reet,
)
from data.exams.common.compose import compose_cards
from data.exams.gk.content import build_all_notes, build_all_questions
from seed_exam_pack import seed_notes
from seed_gk_data import run as seed_gk_catalogue
from seed_questions import seed_question_bank, wipe_pipeline_artifacts, wipe_question_bank

IN_SCOPE_EXAM_CODES: tuple[str, ...] = (
    *tuple(BANKING_PACKS.keys()),
    "ctet",
    "reet",
    "gate",
    "jee",
    "neet",
    "gk",
)

_SEEDERS: dict[str, Callable[[], None]] = {
    **{c: (lambda c=c: seed_banking(c)) for c in BANKING_PACKS},
    "ctet": seed_ctet,
    "reet": seed_reet,
    "gate": seed_gate,
    "jee": seed_jee,
    "neet": seed_neet,
    "gk": seed_gk_catalogue,
}


def _compose_cards_for_exam(exam_code: str) -> list[dict]:
    if exam_code in BANKING_PACKS:
        p = BANKING_PACKS[exam_code]
        return compose_cards(p["topics"], p["factories"])
    if exam_code == "ctet":
        from data.exams.teaching.exams import CTET

        return compose_cards(CTET["topics"], CTET["factories"])
    if exam_code == "reet":
        from data.exams.teaching.exams import REET

        return compose_cards(REET["topics"], REET["factories"])
    if exam_code == "gate":
        from data.exams.gate.content import GATE_SUBJECT_TOPICS, GATE_SUBJECTS, gate_cards

        return compose_cards(GATE_SUBJECT_TOPICS, {s: [gate_cards] for s in GATE_SUBJECTS})
    if exam_code == "jee":
        from data.exams.stem.content import JEE_TOPICS, math_cards, physics_cards, chemistry_cards

        return compose_cards(
            JEE_TOPICS,
            {"Physics": [physics_cards], "Chemistry": [chemistry_cards], "Mathematics": [math_cards]},
        )
    if exam_code == "neet":
        from data.exams.stem.content import NEET_TOPICS, biology_cards, chemistry_cards, physics_cards

        return compose_cards(
            NEET_TOPICS,
            {"Physics": [physics_cards], "Chemistry": [chemistry_cards], "Biology": [biology_cards]},
        )
    return []


def load_question_rows(exam_code: str, *, quality_mode: bool = True) -> list[dict]:
    if exam_code in BANKING_PACKS:
        return banking_questions(exam_code, quality_mode=quality_mode)
    if exam_code == "gk":
        return build_all_questions(quality_mode=quality_mode)
    loader = EXAM_QUESTION_LOADERS.get(exam_code)
    if not loader:
        raise KeyError(exam_code)
    if exam_code in {"ctet", "reet", "gate", "jee", "neet"} and quality_mode:
        builders = {
            "ctet": lambda: build_ctet_questions(quality_mode=True),
            "reet": lambda: build_reet_questions(quality_mode=True),
            "gate": lambda: gate_questions(quality_mode=True),
            "jee": lambda: build_jee_questions(quality_mode=True),
            "neet": lambda: build_neet_questions(quality_mode=True),
        }
        return builders[exam_code]()
    return loader()


def _notes_loader(exam_code: str):
    if exam_code in BANKING_PACKS:
        return banking_notes(exam_code)
    if exam_code == "ctet":
        return build_ctet_notes()
    if exam_code == "reet":
        return build_reet_notes()
    if exam_code == "gate":
        return gate_notes()
    if exam_code == "jee":
        return build_jee_notes()
    if exam_code == "neet":
        return build_neet_notes()
    if exam_code == "gk":
        return build_all_notes()
    return {}


@dataclass
class RegenerationResult:
    exam_code: str
    source_rows: int = 0
    accepted_rows: int = 0
    rejected_rows: int = 0
    rejection_reasons: dict[str, int] = field(default_factory=dict)
    inserted: int = 0
    pipeline: dict[str, Any] = field(default_factory=dict)
    readiness: dict[str, Any] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)


def regenerate_exam(
    db: Session | None,
    exam_code: str,
    *,
    per_leaf: int = 3,
    max_pipeline_new: int = 400,
    dry_run: bool = False,
) -> RegenerationResult:
    assert_regeneration_allowed(exam_code)
    code = exam_code.strip().lower()
    result = RegenerationResult(exam_code=code)
    if code not in IN_SCOPE_EXAM_CODES:
        result.errors.append(f"{code} not in IN_SCOPE_EXAM_CODES")
        return result

    seeder = _SEEDERS.get(code)
    if not seeder:
        result.errors.append("no seeder")
        return result

    rows = load_question_rows(code, quality_mode=True)
    result.source_rows = len(rows)
    accepted, rejected = filter_seed_rows(rows)
    result.accepted_rows = len(accepted)
    result.rejected_rows = len(rejected)
    reasons: Counter[str] = Counter()
    for row in rejected:
        for reason in (row.get("_rejection") or {}).get("fatal") or ["unspecified"]:
            reasons[str(reason)] += 1
    result.rejection_reasons = dict(reasons)

    if dry_run:
        return result

    ensure_pipeline_schema(engine)
    wipe_question_bank(db, exam_code=code)
    wipe_pipeline_artifacts(db, code)
    seeder()

    result.inserted = seed_question_bank(db, rows=accepted, exam_code=code)
    notes = _notes_loader(code)
    if notes:
        seed_notes(db, code, notes)

    import_from_catalogue(db, code)
    cards = _compose_cards_for_exam(code)
    if cards:
        hydrate_atoms_from_cards(db, code, cards)
    upsert_notes_for_leaves(db, code)
    audit_hierarchy(db, code)

    attach_existing_bank(db, code)
    gen = generate_for_gaps(
        db, code, max_new=max_pipeline_new, per_leaf=per_leaf, publish=False, allow_very_hard=True
    )
    revalidate_exam(db, code)
    approve_validated(db, code)
    gen2 = generate_for_gaps(
        db, code, max_new=max_pipeline_new, per_leaf=per_leaf, publish=True, allow_very_hard=True
    )
    result.pipeline = {"first_pass": gen, "publish_pass": gen2}
    result.readiness = sync_readiness_version(db, code)
    return result


def topic_counts(db: Session, exam_code: str) -> dict[str, int]:
    exam = db.query(Exam).filter(Exam.code == exam_code).first()
    if not exam:
        return {}
    topics = 0
    questions = 0
    for subj in db.query(Subject).filter(Subject.exam_id == exam.id):
        topics += db.query(Topic).filter(Topic.subject_id == subj.id).count()
        questions += db.query(Question).filter(Question.subject_id == subj.id, Question.is_active.is_(True)).count()
    return {"topics": topics, "active_questions": questions}
