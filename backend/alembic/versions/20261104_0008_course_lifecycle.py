"""Course lifecycle columns and question versions.

Revision ID: 20261104_0008
Revises: 20260915_0007
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from app.core.migration_guard import has_column, has_index, has_table

revision = "20261104_0008"
down_revision = "20260915_0007"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if not has_column("exams", "lifecycle_state"):
        op.add_column(
            "exams",
            sa.Column("lifecycle_state", sa.String(length=32), nullable=False, server_default="published"),
        )
    if not has_column("exams", "content_version"):
        op.add_column("exams", sa.Column("content_version", sa.Integer(), nullable=False, server_default="1"))
    if not has_index("exams", "ix_exams_lifecycle_state"):
        op.create_index("ix_exams_lifecycle_state", "exams", ["lifecycle_state"])
    op.execute("UPDATE exams SET lifecycle_state = 'disabled' WHERE is_live = FALSE")
    op.execute("UPDATE exams SET lifecycle_state = 'published' WHERE is_live = TRUE")

    if not has_column("questions", "quality_state"):
        op.add_column(
            "questions",
            sa.Column("quality_state", sa.String(length=32), nullable=False, server_default="legacy_approved"),
        )
    if not has_column("questions", "withdrawn"):
        op.add_column("questions", sa.Column("withdrawn", sa.Boolean(), nullable=False, server_default=sa.false()))
    if not has_column("questions", "version_no"):
        op.add_column("questions", sa.Column("version_no", sa.Integer(), nullable=False, server_default="1"))
    if not has_index("questions", "ix_questions_quality_state"):
        op.create_index("ix_questions_quality_state", "questions", ["quality_state"])
    if not has_index("questions", "ix_questions_withdrawn"):
        op.create_index("ix_questions_withdrawn", "questions", ["withdrawn"])

    if not has_column("tests", "question_version_ids"):
        op.add_column(
            "tests",
            sa.Column("question_version_ids", sa.JSON(), nullable=False, server_default=sa.text("'[]'")),
        )

    if not has_table("question_versions"):
        op.create_table(
        "question_versions",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("question_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("version_no", sa.Integer(), nullable=False),
        sa.Column("snapshot", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["question_id"], ["questions.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("question_id", "version_no", name="uq_question_version_no"),
    )
    if not has_index("question_versions", "ix_question_versions_question_id"):
        op.create_index("ix_question_versions_question_id", "question_versions", ["question_id"])

    if not has_column("attempt_answers", "question_version_id"):
        op.add_column("attempt_answers", sa.Column("question_version_id", postgresql.UUID(as_uuid=True), nullable=True))
        op.create_foreign_key(
            "fk_attempt_answers_question_version",
            "attempt_answers",
            "question_versions",
            ["question_version_id"],
            ["id"],
            ondelete="SET NULL",
        )
    if not has_index("attempt_answers", "ix_attempt_answers_question_version_id"):
        op.create_index("ix_attempt_answers_question_version_id", "attempt_answers", ["question_version_id"])

    if not has_table("platform_controls"):
        op.create_table(
        "platform_controls",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("content_version", sa.Integer(), nullable=False, server_default="1"),
        sa.Column("kill_switch", sa.Boolean(), nullable=False, server_default=sa.false()),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    if not has_table("admin_audit_logs"):
        op.create_table(
        "admin_audit_logs",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("actor", sa.String(length=128), nullable=False),
        sa.Column("action", sa.String(length=64), nullable=False),
        sa.Column("entity_type", sa.String(length=64), nullable=False),
        sa.Column("entity_id", sa.String(length=64), nullable=False, server_default=""),
        sa.Column("from_state", sa.String(length=32), nullable=False, server_default=""),
        sa.Column("to_state", sa.String(length=32), nullable=False, server_default=""),
        sa.Column("detail", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    if not has_index("admin_audit_logs", "ix_admin_audit_logs_action"):
        op.create_index("ix_admin_audit_logs_action", "admin_audit_logs", ["action"])
    if not has_index("admin_audit_logs", "ix_admin_audit_logs_entity_type"):
        op.create_index("ix_admin_audit_logs_entity_type", "admin_audit_logs", ["entity_type"])
    if not has_index("admin_audit_logs", "ix_admin_audit_logs_entity_id"):
        op.create_index("ix_admin_audit_logs_entity_id", "admin_audit_logs", ["entity_id"])
    if not has_index("admin_audit_logs", "ix_admin_audit_logs_created_at"):
        op.create_index("ix_admin_audit_logs_created_at", "admin_audit_logs", ["created_at"])


def downgrade() -> None:
    op.drop_index("ix_admin_audit_logs_created_at", table_name="admin_audit_logs")
    op.drop_index("ix_admin_audit_logs_entity_id", table_name="admin_audit_logs")
    op.drop_index("ix_admin_audit_logs_entity_type", table_name="admin_audit_logs")
    op.drop_index("ix_admin_audit_logs_action", table_name="admin_audit_logs")
    op.drop_table("admin_audit_logs")
    op.drop_table("platform_controls")
    op.drop_index("ix_attempt_answers_question_version_id", table_name="attempt_answers")
    op.drop_constraint("fk_attempt_answers_question_version", "attempt_answers", type_="foreignkey")
    op.drop_column("attempt_answers", "question_version_id")
    op.drop_index("ix_question_versions_question_id", table_name="question_versions")
    op.drop_table("question_versions")
    op.drop_column("tests", "question_version_ids")
    op.drop_index("ix_questions_withdrawn", table_name="questions")
    op.drop_index("ix_questions_quality_state", table_name="questions")
    op.drop_column("questions", "version_no")
    op.drop_column("questions", "withdrawn")
    op.drop_column("questions", "quality_state")
    op.drop_index("ix_exams_lifecycle_state", table_name="exams")
    op.drop_column("exams", "content_version")
    op.drop_column("exams", "lifecycle_state")
