"""Content pipeline tables (syllabus nodes, atoms, validation records).

Revision ID: 20260915_0007
Revises: 20260913_0006
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from app.core.migration_guard import has_index, has_table

revision = "20260915_0007"
down_revision = "20260913_0006"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if not has_table("content_syllabus_versions"):
        op.create_table(
        "content_syllabus_versions",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("exam_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("version_label", sa.String(length=64), nullable=False),
        sa.Column("content_version", sa.String(length=64), nullable=False),
        sa.Column("source_name", sa.String(length=255), nullable=False),
        sa.Column("source_url", sa.Text(), nullable=False),
        sa.Column("is_current", sa.Boolean(), nullable=False),
        sa.Column("readiness", sa.String(length=32), nullable=False),
        sa.Column("readiness_payload", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["exam_id"], ["exams.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("exam_id", "version_label", name="uq_syllabus_version_label"),
    )
    if not has_index("content_syllabus_versions", "ix_content_syllabus_versions_exam_id"):
        op.create_index("ix_content_syllabus_versions_exam_id", "content_syllabus_versions", ["exam_id"])
    if not has_index("content_syllabus_versions", "ix_content_syllabus_versions_is_current"):
        op.create_index("ix_content_syllabus_versions_is_current", "content_syllabus_versions", ["is_current"])

    if not has_table("content_nodes"):
        op.create_table(
        "content_nodes",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("exam_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("syllabus_version_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("parent_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("level", sa.String(length=32), nullable=False),
        sa.Column("name", sa.String(length=240), nullable=False),
        sa.Column("slug", sa.String(length=280), nullable=False),
        sa.Column("order", sa.Integer(), nullable=False),
        sa.Column("subject_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("topic_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("status", sa.String(length=40), nullable=False),
        sa.Column("high_value", sa.Boolean(), nullable=False),
        sa.Column("source_ref", sa.String(length=255), nullable=False),
        sa.Column("extra", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["exam_id"], ["exams.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["parent_id"], ["content_nodes.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["subject_id"], ["subjects.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["syllabus_version_id"], ["content_syllabus_versions.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["topic_id"], ["topics.id"], ondelete="SET NULL"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("syllabus_version_id", "parent_id", "slug", name="uq_content_node_parent_slug"),
    )
    if not has_index("content_nodes", "ix_content_nodes_exam_id"):
        op.create_index("ix_content_nodes_exam_id", "content_nodes", ["exam_id"])
    if not has_index("content_nodes", "ix_content_nodes_syllabus_version_id"):
        op.create_index("ix_content_nodes_syllabus_version_id", "content_nodes", ["syllabus_version_id"])
    if not has_index("content_nodes", "ix_content_nodes_parent_id"):
        op.create_index("ix_content_nodes_parent_id", "content_nodes", ["parent_id"])
    if not has_index("content_nodes", "ix_content_nodes_level"):
        op.create_index("ix_content_nodes_level", "content_nodes", ["level"])
    if not has_index("content_nodes", "ix_content_nodes_status"):
        op.create_index("ix_content_nodes_status", "content_nodes", ["status"])

    if not has_table("content_atoms"):
        op.create_table(
        "content_atoms",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("node_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("kind", sa.String(length=32), nullable=False),
        sa.Column("statement", sa.Text(), nullable=False),
        sa.Column("correct", sa.Text(), nullable=False),
        sa.Column("wrongs", sa.JSON(), nullable=False),
        sa.Column("explanation", sa.Text(), nullable=False),
        sa.Column("related", sa.JSON(), nullable=False),
        sa.Column("false_related", sa.JSON(), nullable=False),
        sa.Column("numeric_expr", sa.String(length=255), nullable=False),
        sa.Column("numeric_answer", sa.String(length=64), nullable=False),
        sa.Column("source_ref", sa.String(length=255), nullable=False),
        sa.Column("difficulty_hint", sa.String(length=16), nullable=False),
        sa.Column("fingerprint", sa.String(length=64), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["node_id"], ["content_nodes.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("node_id", "fingerprint", name="uq_atom_node_fingerprint"),
    )
    if not has_index("content_atoms", "ix_content_atoms_node_id"):
        op.create_index("ix_content_atoms_node_id", "content_atoms", ["node_id"])
    if not has_index("content_atoms", "ix_content_atoms_kind"):
        op.create_index("ix_content_atoms_kind", "content_atoms", ["kind"])
    if not has_index("content_atoms", "ix_content_atoms_fingerprint"):
        op.create_index("ix_content_atoms_fingerprint", "content_atoms", ["fingerprint"])

    if not has_table("content_node_notes"):
        op.create_table(
        "content_node_notes",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("node_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("summary", sa.Text(), nullable=False),
        sa.Column("content_blocks", sa.JSON(), nullable=False),
        sa.Column("reading_time_min", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=40), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["node_id"], ["content_nodes.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("node_id"),
    )
    if not has_index("content_node_notes", "ix_content_node_notes_node_id"):
        op.create_index("ix_content_node_notes_node_id", "content_node_notes", ["node_id"], unique=True)

    if not has_table("content_question_records"):
        op.create_table(
        "content_question_records",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("question_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("exam_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("node_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("atom_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("fingerprint", sa.String(length=64), nullable=False),
        sa.Column("normalized_stem", sa.Text(), nullable=False),
        sa.Column("question_type", sa.String(length=40), nullable=False),
        sa.Column("cognitive_level", sa.String(length=16), nullable=False),
        sa.Column("quality_score", sa.Float(), nullable=False),
        sa.Column("review_status", sa.String(length=24), nullable=False),
        sa.Column("validation", sa.JSON(), nullable=False),
        sa.Column("provenance", sa.JSON(), nullable=False),
        sa.Column("duplicate_of_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["atom_id"], ["content_atoms.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["exam_id"], ["exams.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["node_id"], ["content_nodes.id"], ondelete="SET NULL"),
        sa.ForeignKeyConstraint(["question_id"], ["questions.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("question_id"),
    )
    if not has_index("content_question_records", "ix_content_question_records_question_id"):
        op.create_index("ix_content_question_records_question_id", "content_question_records", ["question_id"])
    if not has_index("content_question_records", "ix_content_question_records_exam_id"):
        op.create_index("ix_content_question_records_exam_id", "content_question_records", ["exam_id"])
    if not has_index("content_question_records", "ix_content_question_records_node_id"):
        op.create_index("ix_content_question_records_node_id", "content_question_records", ["node_id"])
    if not has_index("content_question_records", "ix_content_question_records_fingerprint"):
        op.create_index("ix_content_question_records_fingerprint", "content_question_records", ["fingerprint"])
    if not has_index("content_question_records", "ix_content_question_records_review_status"):
        op.create_index("ix_content_question_records_review_status", "content_question_records", ["review_status"])
    if not has_index("content_question_records", "ix_cqr_exam_fingerprint"):
        op.create_index("ix_cqr_exam_fingerprint", "content_question_records", ["exam_id", "fingerprint"])

    if not has_table("content_pipeline_runs"):
        op.create_table(
        "content_pipeline_runs",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("exam_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("syllabus_version_id", postgresql.UUID(as_uuid=True), nullable=True),
        sa.Column("stage", sa.String(length=40), nullable=False),
        sa.Column("status", sa.String(length=24), nullable=False),
        sa.Column("cursor", sa.JSON(), nullable=False),
        sa.Column("items_processed", sa.Integer(), nullable=False),
        sa.Column("items_remaining", sa.Integer(), nullable=False),
        sa.Column("errors", sa.JSON(), nullable=False),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["exam_id"], ["exams.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["syllabus_version_id"], ["content_syllabus_versions.id"], ondelete="SET NULL"),
        sa.PrimaryKeyConstraint("id"),
    )
    if not has_index("content_pipeline_runs", "ix_content_pipeline_runs_exam_id"):
        op.create_index("ix_content_pipeline_runs_exam_id", "content_pipeline_runs", ["exam_id"])
    if not has_index("content_pipeline_runs", "ix_content_pipeline_runs_stage"):
        op.create_index("ix_content_pipeline_runs_stage", "content_pipeline_runs", ["stage"])
    if not has_index("content_pipeline_runs", "ix_content_pipeline_runs_status"):
        op.create_index("ix_content_pipeline_runs_status", "content_pipeline_runs", ["status"])


def downgrade() -> None:
    op.drop_table("content_pipeline_runs")
    op.drop_table("content_question_records")
    op.drop_table("content_node_notes")
    op.drop_table("content_atoms")
    op.drop_table("content_nodes")
    op.drop_table("content_syllabus_versions")
