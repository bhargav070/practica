"""Alembic-style note: bilingual question columns also added via schema_compat.

Revision ID: 20260806_0003
Revises: 20260502_0002
"""

from alembic import op
import sqlalchemy as sa

revision = "20260806_0003"
down_revision = "20260502_0002"
branch_labels = None
depends_on = None

_HI_COLS = (
    "question_text_hi",
    "option_a_hi",
    "option_b_hi",
    "option_c_hi",
    "option_d_hi",
    "explanation_hi",
)


def upgrade() -> None:
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    existing = {c["name"] for c in inspector.get_columns("questions")}
    for col in _HI_COLS:
        if col not in existing:
            op.add_column("questions", sa.Column(col, sa.Text(), server_default="", nullable=False))


def downgrade() -> None:
    for col in reversed(_HI_COLS):
        op.drop_column("questions", col)
