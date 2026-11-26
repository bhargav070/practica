"""Make users.password_hash nullable for Google-only accounts.

Revision ID: 20260913_0006
Revises: 20260807_0005

Google OAuth creates users with password_hash=NULL. The SQLAlchemy model already
allows this, but databases created via create_all / schema_compat (or before
20260502_0002 was applied) can still have users.password_hash NOT NULL.

This revision only drops that NOT NULL constraint. Existing hashes are not
modified.

Downgrade limitation: restoring NOT NULL will fail if any Google-only users
already have password_hash IS NULL. Downgrade does not delete or rewrite those
rows; resolve null hashes operationally before running downgrade.
"""

from alembic import op
import sqlalchemy as sa

revision = "20260913_0006"
down_revision = "20260807_0005"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.alter_column(
        "users",
        "password_hash",
        existing_type=sa.String(length=255),
        nullable=True,
    )


def downgrade() -> None:
    # Fails if any users.password_hash is NULL (typical for Google-only accounts).
    # Do not fill or delete those values here.
    op.alter_column(
        "users",
        "password_hash",
        existing_type=sa.String(length=255),
        nullable=False,
    )
