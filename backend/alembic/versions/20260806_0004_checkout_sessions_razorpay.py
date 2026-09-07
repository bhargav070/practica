"""Add checkout_sessions and extend payments for Razorpay.

Revision ID: 20260806_0004
Revises: 20260806_0003
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import UUID, JSON


revision = "20260806_0004"
down_revision = "20260806_0003"
branch_labels = None
depends_on = None


def upgrade() -> None:
    conn = op.get_bind()
    inspector = sa.inspect(conn)
    tables = set(inspector.get_table_names())

    if "checkout_sessions" not in tables:
        op.create_table(
            "checkout_sessions",
            sa.Column("id", UUID(as_uuid=True), primary_key=True, nullable=False),
            sa.Column("purpose", sa.String(32), nullable=False, server_default="signup"),
            sa.Column("status", sa.String(32), nullable=False, server_default="created"),
            sa.Column("email", sa.String(255), nullable=True),
            sa.Column("full_name", sa.String(255), nullable=True),
            sa.Column("password_hash", sa.String(255), nullable=True),
            sa.Column("user_id", UUID(as_uuid=True), sa.ForeignKey("users.id", ondelete="SET NULL"), nullable=True),
            sa.Column("sku", sa.String(32), nullable=False),
            sa.Column("exam_code", sa.String(64), nullable=True),
            sa.Column("amount_paise", sa.Integer(), nullable=False),
            sa.Column("currency", sa.String(8), nullable=False, server_default="INR"),
            sa.Column("provider", sa.String(32), nullable=False, server_default="razorpay"),
            sa.Column("provider_order_id", sa.String(128), nullable=False, server_default=""),
            sa.Column("provider_payment_id", sa.String(128), nullable=False, server_default=""),
            sa.Column("meta", JSON, nullable=False, server_default=sa.text("'{}'::json")),
            sa.Column("expires_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("fulfilled_at", sa.DateTime(timezone=True), nullable=True),
            sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        )
        op.create_index("ix_checkout_sessions_purpose", "checkout_sessions", ["purpose"])
        op.create_index("ix_checkout_sessions_status", "checkout_sessions", ["status"])
        op.create_index("ix_checkout_sessions_email", "checkout_sessions", ["email"])
        op.create_index("ix_checkout_sessions_user_id", "checkout_sessions", ["user_id"])
        op.create_index("ix_checkout_sessions_provider", "checkout_sessions", ["provider"])
        op.create_index("ix_checkout_sessions_provider_order_id", "checkout_sessions", ["provider_order_id"])
        op.create_index("ix_checkout_sessions_provider_payment_id", "checkout_sessions", ["provider_payment_id"])
        op.create_index("ix_checkout_sessions_created_at", "checkout_sessions", ["created_at"])

    if "payments" in tables:
        cols = {c["name"] for c in inspector.get_columns("payments")}
        if "checkout_session_id" not in cols:
            op.add_column(
                "payments",
                sa.Column(
                    "checkout_session_id",
                    UUID(as_uuid=True),
                    sa.ForeignKey("checkout_sessions.id", ondelete="SET NULL"),
                    nullable=True,
                ),
            )
            op.create_index("ix_payments_checkout_session_id", "payments", ["checkout_session_id"])
        if "currency" not in cols:
            op.add_column("payments", sa.Column("currency", sa.String(8), nullable=False, server_default="INR"))
        if "sku" not in cols:
            op.add_column("payments", sa.Column("sku", sa.String(32), nullable=False, server_default=""))
        if "exam_code" not in cols:
            op.add_column("payments", sa.Column("exam_code", sa.String(64), nullable=True))
        if "status" not in cols:
            op.add_column("payments", sa.Column("status", sa.String(32), nullable=False, server_default="captured"))
            op.create_index("ix_payments_status", "payments", ["status"])
        if "method" not in cols:
            op.add_column("payments", sa.Column("method", sa.String(32), nullable=False, server_default=""))
        if "provider_order_id" not in cols:
            op.add_column(
                "payments", sa.Column("provider_order_id", sa.String(128), nullable=False, server_default="")
            )
            op.create_index("ix_payments_provider_order_id", "payments", ["provider_order_id"])
        # ensure payment id index
        indexes = {idx["name"] for idx in inspector.get_indexes("payments")}
        if "ix_payments_provider_payment_id" not in indexes:
            op.create_index("ix_payments_provider_payment_id", "payments", ["provider_payment_id"])


def downgrade() -> None:
    # Non-destructive downgrade omitted intentionally for production safety.
    pass
