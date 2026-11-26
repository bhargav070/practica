"""add subject/topic ordering and test topic_ids

Revision ID: 20260501_0001
Revises: 20260914_0000
Create Date: 2026-05-01
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from app.core.schema_inspect import has_column, has_index, has_table

revision = "20260501_0001"
down_revision = "20260914_0000"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    if not has_table(bind, "subjects"):
        return
    if not has_column(bind, "subjects", "order"):
        op.add_column("subjects", sa.Column("order", sa.Integer(), nullable=False, server_default="0"))
        op.alter_column("subjects", "order", server_default=None)
    if not has_column(bind, "topics", "order"):
        op.add_column("topics", sa.Column("order", sa.Integer(), nullable=False, server_default="0"))
        op.alter_column("topics", "order", server_default=None)
    if has_table(bind, "tests") and not has_column(bind, "tests", "topic_ids"):
        op.add_column("tests", sa.Column("topic_ids", sa.JSON(), nullable=False, server_default="[]"))
        op.alter_column("tests", "topic_ids", server_default=None)
        op.alter_column("tests", "topic_id", existing_type=postgresql.UUID(as_uuid=True), nullable=True)
    if not has_index(bind, "subjects", "ix_subjects_exam_order"):
        op.create_index("ix_subjects_exam_order", "subjects", ["exam_id", "order"], unique=False)
    if not has_index(bind, "topics", "ix_topics_subject_order"):
        op.create_index("ix_topics_subject_order", "topics", ["subject_id", "order"], unique=False)


def downgrade() -> None:
    bind = op.get_bind()
    if has_index(bind, "topics", "ix_topics_subject_order"):
        op.drop_index("ix_topics_subject_order", table_name="topics")
    if has_index(bind, "subjects", "ix_subjects_exam_order"):
        op.drop_index("ix_subjects_exam_order", table_name="subjects")
    if has_column(bind, "tests", "topic_ids"):
        op.alter_column("tests", "topic_id", existing_type=postgresql.UUID(as_uuid=True), nullable=False)
        op.drop_column("tests", "topic_ids")
    if has_column(bind, "topics", "order"):
        op.drop_column("topics", "order")
    if has_column(bind, "subjects", "order"):
        op.drop_column("subjects", "order")
