from data.exams.common.compose import compose_notes, compose_questions, run_catalogue
from data.exams.gate.content import GATE_SUBJECT_TOPICS, GATE_SUBJECTS, gate_cards, gate_notes

EXAM_CODE = "gate"
EXAM_NAME = "GATE CS"
EXAM_DESCRIPTION = "GATE Computer Science & IT — GA, Engineering Mathematics, and CS core (medium syllabus bank)."


def build_questions(*, quality_mode: bool = False) -> list[dict]:
    factories = {s: [gate_cards] for s in GATE_SUBJECTS}
    return compose_questions(GATE_SUBJECT_TOPICS, factories, target=40, quality_mode=quality_mode)


def build_notes() -> dict[tuple[str, str], dict]:
    return compose_notes(GATE_SUBJECT_TOPICS, EXAM_NAME, extra_by_topic=gate_notes())


def seed() -> None:
    run_catalogue(
        exam_code=EXAM_CODE,
        exam_name=EXAM_NAME,
        exam_description=EXAM_DESCRIPTION,
        subjects=GATE_SUBJECTS,
        subject_topics=GATE_SUBJECT_TOPICS,
    )
