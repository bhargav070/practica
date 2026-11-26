"""Ensure pipeline tables exist (dev) — also covered by Alembic 20260915_0007."""

from __future__ import annotations

from sqlalchemy import inspect, text
from sqlalchemy.engine import Engine

from app.core.database import Base
from app.content_pipeline import models as _models  # noqa: F401


def ensure_pipeline_schema(engine: Engine) -> None:
    Base.metadata.create_all(
        bind=engine,
        tables=[
            _models.ContentSyllabusVersion.__table__,
            _models.ContentNode.__table__,
            _models.ContentAtom.__table__,
            _models.ContentNodeNote.__table__,
            _models.ContentQuestionRecord.__table__,
            _models.ContentPipelineRun.__table__,
        ],
    )
    inspector = inspect(engine)
    if "content_question_records" in inspector.get_table_names():
        indexes = {idx.get("name") for idx in inspector.get_indexes("content_question_records")}
        if "ix_cqr_exam_fingerprint" not in indexes:
            with engine.begin() as conn:
                conn.execute(
                    text(
                        "CREATE INDEX IF NOT EXISTS ix_cqr_exam_fingerprint "
                        "ON content_question_records (exam_id, fingerprint)"
                    )
                )
