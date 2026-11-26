"""SQLAlchemy models for the reusable exam content pipeline."""

from __future__ import annotations

import uuid
from datetime import UTC, datetime

from sqlalchemy import JSON, Boolean, DateTime, Float, ForeignKey, Integer, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class ContentSyllabusVersion(Base):
    __tablename__ = "content_syllabus_versions"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    exam_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("exams.id", ondelete="CASCADE"), index=True)
    version_label: Mapped[str] = mapped_column(String(64))
    content_version: Mapped[str] = mapped_column(String(64), default="0.1")
    source_name: Mapped[str] = mapped_column(String(255), default="")
    source_url: Mapped[str] = mapped_column(Text, default="")
    is_current: Mapped[bool] = mapped_column(Boolean, default=True, index=True)
    readiness: Mapped[str] = mapped_column(String(32), default="NOT_READY")
    readiness_payload: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )
    __table_args__ = (UniqueConstraint("exam_id", "version_label", name="uq_syllabus_version_label"),)


class ContentNode(Base):
    __tablename__ = "content_nodes"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    exam_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("exams.id", ondelete="CASCADE"), index=True)
    syllabus_version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("content_syllabus_versions.id", ondelete="CASCADE"), index=True
    )
    parent_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("content_nodes.id", ondelete="CASCADE"), nullable=True, index=True
    )
    level: Mapped[str] = mapped_column(String(32), index=True)
    name: Mapped[str] = mapped_column(String(240))
    slug: Mapped[str] = mapped_column(String(280))
    order: Mapped[int] = mapped_column(Integer, default=0)
    subject_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("subjects.id", ondelete="SET NULL"), nullable=True)
    topic_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("topics.id", ondelete="SET NULL"), nullable=True)
    status: Mapped[str] = mapped_column(String(40), default="NOT_STARTED", index=True)
    high_value: Mapped[bool] = mapped_column(Boolean, default=False)
    source_ref: Mapped[str] = mapped_column(String(255), default="")
    extra: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )
    __table_args__ = (
        UniqueConstraint("syllabus_version_id", "parent_id", "slug", name="uq_content_node_parent_slug"),
    )


class ContentAtom(Base):
    __tablename__ = "content_atoms"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    node_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("content_nodes.id", ondelete="CASCADE"), index=True)
    kind: Mapped[str] = mapped_column(String(32), default="fact", index=True)
    statement: Mapped[str] = mapped_column(Text)
    correct: Mapped[str] = mapped_column(Text, default="")
    wrongs: Mapped[list] = mapped_column(JSON, default=list)
    explanation: Mapped[str] = mapped_column(Text, default="")
    related: Mapped[list] = mapped_column(JSON, default=list)
    false_related: Mapped[list] = mapped_column(JSON, default=list)
    numeric_expr: Mapped[str] = mapped_column(String(255), default="")
    numeric_answer: Mapped[str] = mapped_column(String(64), default="")
    source_ref: Mapped[str] = mapped_column(String(255), default="")
    difficulty_hint: Mapped[str] = mapped_column(String(16), default="medium")
    fingerprint: Mapped[str] = mapped_column(String(64), index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    __table_args__ = (UniqueConstraint("node_id", "fingerprint", name="uq_atom_node_fingerprint"),)


class ContentNodeNote(Base):
    __tablename__ = "content_node_notes"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    node_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("content_nodes.id", ondelete="CASCADE"), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    summary: Mapped[str] = mapped_column(Text, default="")
    content_blocks: Mapped[list] = mapped_column(JSON, default=list)
    reading_time_min: Mapped[int] = mapped_column(Integer, default=8)
    status: Mapped[str] = mapped_column(String(40), default="NOTES_COMPLETE")
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )


class ContentQuestionRecord(Base):
    __tablename__ = "content_question_records"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    question_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("questions.id", ondelete="CASCADE"), unique=True, index=True)
    exam_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("exams.id", ondelete="CASCADE"), index=True)
    node_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("content_nodes.id", ondelete="SET NULL"), nullable=True, index=True)
    atom_id: Mapped[uuid.UUID | None] = mapped_column(ForeignKey("content_atoms.id", ondelete="SET NULL"), nullable=True, index=True)
    fingerprint: Mapped[str] = mapped_column(String(64), index=True)
    normalized_stem: Mapped[str] = mapped_column(Text, default="")
    question_type: Mapped[str] = mapped_column(String(40), default="direct_factual")
    cognitive_level: Mapped[str] = mapped_column(String(16), default="medium")
    quality_score: Mapped[float] = mapped_column(Float, default=0)
    review_status: Mapped[str] = mapped_column(String(24), default="draft", index=True)
    validation: Mapped[dict] = mapped_column(JSON, default=dict)
    provenance: Mapped[dict] = mapped_column(JSON, default=dict)
    duplicate_of_id: Mapped[uuid.UUID | None] = mapped_column(UUID(as_uuid=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )


class ContentPipelineRun(Base):
    __tablename__ = "content_pipeline_runs"
    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    exam_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("exams.id", ondelete="CASCADE"), index=True)
    syllabus_version_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("content_syllabus_versions.id", ondelete="SET NULL"), nullable=True
    )
    stage: Mapped[str] = mapped_column(String(40), default="IMPORT_SYLLABUS", index=True)
    status: Mapped[str] = mapped_column(String(24), default="running", index=True)
    cursor: Mapped[dict] = mapped_column(JSON, default=dict)
    items_processed: Mapped[int] = mapped_column(Integer, default=0)
    items_remaining: Mapped[int] = mapped_column(Integer, default=0)
    errors: Mapped[list] = mapped_column(JSON, default=list)
    started_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(UTC))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(UTC), onupdate=lambda: datetime.now(UTC)
    )
