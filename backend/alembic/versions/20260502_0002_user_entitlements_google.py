"""null password for oauth, premium flags, exam entitlements

Revision ID: 20260502_0002
Revises: 20260501_0001
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from app.core.schema_inspect import has_column, has_index, has_table

revision = "20260502_0002"
down_revision = "20260501_0001"
branch_labels = None
depends_on = None


def upgrade() -> None:
    bind = op.get_bind()
    if not has_table(bind, "users"):
        return
    if not has_column(bind, "users", "oauth_provider"):
        op.add_column("users", sa.Column("oauth_provider", sa.String(length=32), nullable=True))
    if not has_column(bind, "users", "oauth_subject"):
        op.add_column("users", sa.Column("oauth_subject", sa.String(length=255), nullable=True))
    if not has_column(bind, "users", "premium_all_exams"):
        op.add_column(
            "users",
            sa.Column("premium_all_exams", sa.Boolean(), nullable=False, server_default="false"),
        )
        op.alter_column("users", "premium_all_exams", server_default=None)
    if not has_index(bind, "users", "ix_users_oauth_provider"):
        op.create_index(op.f("ix_users_oauth_provider"), "users", ["oauth_provider"], unique=False)
    if not has_index(bind, "users", "ix_users_oauth_subject"):
        op.create_index(op.f("ix_users_oauth_subject"), "users", ["oauth_subject"], unique=False)
    op.alter_column("users", "password_hash", existing_type=sa.String(length=255), nullable=True)

    if not has_table(bind, "user_exam_entitlements"):
        op.create_table(
            "user_exam_entitlements",
            sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
            sa.Column("user_id", postgresql.UUID(as_uuid=True), nullable=False),
            sa.Column("exam_id", postgresql.UUID(as_uuid=True), nullable=False),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
            sa.ForeignKeyConstraint(["exam_id"], ["exams.id"], ondelete="CASCADE"),
            sa.ForeignKeyConstraint(["user_id"], ["users.id"], ondelete="CASCADE"),
            sa.PrimaryKeyConstraint("id"),
            sa.UniqueConstraint("user_id", "exam_id", name="uq_user_exam_entitlement"),
        )
        op.create_index(op.f("ix_user_exam_entitlements_exam_id"), "user_exam_entitlements", ["exam_id"], unique=False)
        op.create_index(op.f("ix_user_exam_entitlements_user_id"), "user_exam_entitlements", ["user_id"], unique=False)


def downgrade() -> None:
    bind = op.get_bind()
    if has_table(bind, "user_exam_entitlements"):
        op.drop_index(op.f("ix_user_exam_entitlements_user_id"), table_name="user_exam_entitlements")
        op.drop_index(op.f("ix_user_exam_entitlements_exam_id"), table_name="user_exam_entitlements")
        op.drop_table("user_exam_entitlements")
    if has_column(bind, "users", "oauth_provider"):
        op.alter_column("users", "password_hash", existing_type=sa.String(length=255), nullable=False)
        op.drop_index(op.f("ix_users_oauth_subject"), table_name="users")
        op.drop_index(op.f("ix_users_oauth_provider"), table_name="users")
        op.drop_column("users", "premium_all_exams")
        op.drop_column("users", "oauth_subject")
        op.drop_column("users", "oauth_provider")
