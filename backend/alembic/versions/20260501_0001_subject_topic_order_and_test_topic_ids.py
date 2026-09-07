"""add subject/topic ordering and test topic_ids

Revision ID: 20260501_0001
Revises:
Create Date: 2026-05-01
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = "20260501_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("subjects", sa.Column("order", sa.Integer(), nullable=False, server_default="0"))
    op.add_column("topics", sa.Column("order", sa.Integer(), nullable=False, server_default="0"))
    op.add_column("tests", sa.Column("topic_ids", sa.JSON(), nullable=False, server_default="[]"))
    op.alter_column("tests", "topic_id", existing_type=postgresql.UUID(as_uuid=True), nullable=True)

    op.create_index("ix_subjects_exam_order", "subjects", ["exam_id", "order"], unique=False)
    op.create_index("ix_topics_subject_order", "topics", ["subject_id", "order"], unique=False)

    op.alter_column("subjects", "order", server_default=None)
    op.alter_column("topics", "order", server_default=None)
    op.alter_column("tests", "topic_ids", server_default=None)


def downgrade() -> None:
    op.drop_index("ix_topics_subject_order", table_name="topics")
    op.drop_index("ix_subjects_exam_order", table_name="subjects")
    op.alter_column("tests", "topic_id", existing_type=postgresql.UUID(as_uuid=True), nullable=False)
    op.drop_column("tests", "topic_ids")
    op.drop_column("topics", "order")
    op.drop_column("subjects", "order")
