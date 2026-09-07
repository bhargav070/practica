"""Add current_affairs_items and current_affairs_sources tables.

Revision ID: 20260807_0005
Revises: 20260806_0004
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID


revision = "20260807_0005"
down_revision = "20260806_0004"
branch_labels = None
depends_on = None


def upgrade() -> None:
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = set(inspector.get_table_names())

    if "current_affairs_items" not in tables:
        op.create_table(
            "current_affairs_items",
            sa.Column("id", UUID(as_uuid=True), primary_key=True, nullable=False),
            sa.Column("title", sa.String(400), nullable=False),
            sa.Column("summary", sa.Text(), nullable=False, server_default=""),
            sa.Column("why_exam_relevant", sa.Text(), nullable=False, server_default=""),
            sa.Column("url", sa.Text(), nullable=False),
            sa.Column("source_name", sa.String(160), nullable=False, server_default=""),
            sa.Column("category", sa.String(64), nullable=False, server_default="national"),
            sa.Column("region", sa.String(32), nullable=False, server_default="national"),
            sa.Column("published_on", sa.Date(), nullable=True),
            sa.Column("is_featured", sa.Boolean(), nullable=False, server_default=sa.text("false")),
            sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.UniqueConstraint("url", name="uq_current_affairs_items_url"),
        )
        op.create_index("ix_current_affairs_items_category", "current_affairs_items", ["category"])
        op.create_index("ix_current_affairs_items_region", "current_affairs_items", ["region"])
        op.create_index("ix_current_affairs_items_published_on", "current_affairs_items", ["published_on"])
        op.create_index("ix_current_affairs_items_is_featured", "current_affairs_items", ["is_featured"])
        op.create_index("ix_current_affairs_items_is_active", "current_affairs_items", ["is_active"])

    if "current_affairs_sources" not in tables:
        op.create_table(
            "current_affairs_sources",
            sa.Column("id", UUID(as_uuid=True), primary_key=True, nullable=False),
            sa.Column("name", sa.String(160), nullable=False),
            sa.Column("url", sa.Text(), nullable=False),
            sa.Column("blurb", sa.Text(), nullable=False, server_default=""),
            sa.Column("category", sa.String(64), nullable=False, server_default="general"),
            sa.Column("sort_order", sa.Integer(), nullable=False, server_default="0"),
            sa.Column("is_active", sa.Boolean(), nullable=False, server_default=sa.text("true")),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.UniqueConstraint("url", name="uq_current_affairs_sources_url"),
        )
        op.create_index("ix_current_affairs_sources_category", "current_affairs_sources", ["category"])
        op.create_index("ix_current_affairs_sources_is_active", "current_affairs_sources", ["is_active"])


def downgrade() -> None:
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = set(inspector.get_table_names())
    if "current_affairs_items" in tables:
        op.drop_table("current_affairs_items")
    if "current_affairs_sources" in tables:
        op.drop_table("current_affairs_sources")
