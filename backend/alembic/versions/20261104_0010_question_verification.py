"""Question verification records. Independent solving is not implied.

Revision ID: 20261104_0010
Revises: 20261104_0009
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from app.core.migration_guard import has_index, has_table

revision = "20261104_0010"
down_revision = "20261104_0009"
branch_labels = None
depends_on = None


def upgrade() -> None:
    if has_table("question_verifications"):
        if not has_index("question_verifications", "ix_question_verifications_question_id"):
            op.create_index("ix_question_verifications_question_id", "question_verifications", ["question_id"])
        if not has_index("question_verifications", "ix_question_verifications_created_at"):
            op.create_index("ix_question_verifications_created_at", "question_verifications", ["created_at"])
        return
    op.create_table(
        "question_verifications",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("question_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("structural_status", sa.String(length=24), nullable=False),
        sa.Column("deterministic_status", sa.String(length=24), nullable=False),
        sa.Column("independent_status", sa.String(length=24), nullable=False),
        sa.Column("independent_detail", sa.Text(), nullable=False, server_default=""),
        sa.Column("source_status", sa.String(length=24), nullable=False),
        sa.Column("source_detail", sa.Text(), nullable=False, server_default=""),
        sa.Column("code_execution_status", sa.String(length=24), nullable=False),
        sa.Column("code_detail", sa.Text(), nullable=False, server_default=""),
        sa.Column("fatal", sa.JSON(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["question_id"], ["questions.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_question_verifications_question_id", "question_verifications", ["question_id"])
    op.create_index("ix_question_verifications_created_at", "question_verifications", ["created_at"])


def downgrade() -> None:
    op.drop_index("ix_question_verifications_created_at", table_name="question_verifications")
    op.drop_index("ix_question_verifications_question_id", table_name="question_verifications")
    op.drop_table("question_verifications")
