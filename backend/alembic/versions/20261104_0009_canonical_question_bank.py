"""Canonical subject maps and question reuse. Does not copy question rows.

Revision ID: 20261104_0009
Revises: 20261104_0008
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from app.core.migration_guard import has_index, has_table

revision = "20261104_0009"
down_revision = "20261104_0008"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if not has_table("canonical_subjects"):
        op.create_table(
        "canonical_subjects",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("slug", sa.String(length=80), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug"),
    )
    if not has_table("canonical_topics"):
        op.create_table(
        "canonical_topics",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("subject_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("slug", sa.String(length=80), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["subject_id"], ["canonical_subjects.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("subject_id", "slug", name="uq_canonical_topic_slug"),
    )
    if not has_table("canonical_subtopics"):
        op.create_table(
        "canonical_subtopics",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("topic_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("slug", sa.String(length=80), nullable=False),
        sa.Column("name", sa.String(length=160), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["topic_id"], ["canonical_topics.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("topic_id", "slug", name="uq_canonical_subtopic_slug"),
    )
    if not has_table("canonical_aliases"):
        op.create_table(
        "canonical_aliases",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("alias", sa.String(length=160), nullable=False),
        sa.Column("subject_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("topic_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.ForeignKeyConstraint(["subject_id"], ["canonical_subjects.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["topic_id"], ["canonical_topics.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("alias"),
    )
    if not has_table("exam_topic_maps"):
        op.create_table(
        "exam_topic_maps",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("exam_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("topic_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("canonical_topic_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["canonical_topic_id"], ["canonical_topics.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["exam_id"], ["exams.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["topic_id"], ["topics.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("topic_id"),
    )
    if not has_index("exam_topic_maps", "ix_exam_topic_maps_exam_id"):
        op.create_index("ix_exam_topic_maps_exam_id", "exam_topic_maps", ["exam_id"])
    if not has_index("exam_topic_maps", "ix_exam_topic_maps_canonical_topic_id"):
        op.create_index("ix_exam_topic_maps_canonical_topic_id", "exam_topic_maps", ["canonical_topic_id"])
    if not has_table("question_subtopics"):
        op.create_table(
        "question_subtopics",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("question_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("subtopic_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.ForeignKeyConstraint(["question_id"], ["questions.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["subtopic_id"], ["canonical_subtopics.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("question_id", "subtopic_id", name="uq_question_subtopic"),
    )
    if not has_table("question_exam_eligibility"):
        op.create_table(
        "question_exam_eligibility",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("question_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("exam_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("difficulty_band", sa.String(length=16), nullable=False, server_default=""),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["exam_id"], ["exams.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["question_id"], ["questions.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("question_id", "exam_id", name="uq_question_exam_eligibility"),
    )


def downgrade() -> None:
    op.drop_table("question_exam_eligibility")
    op.drop_table("question_subtopics")
    op.drop_index("ix_exam_topic_maps_canonical_topic_id", table_name="exam_topic_maps")
    op.drop_index("ix_exam_topic_maps_exam_id", table_name="exam_topic_maps")
    op.drop_table("exam_topic_maps")
    op.drop_table("canonical_aliases")
    op.drop_table("canonical_subtopics")
    op.drop_table("canonical_topics")
    op.drop_table("canonical_subjects")
