"""Create the current application schema on an empty database.

Revision ID: 20260914_0000
Revises: None

This is the missing baseline. Later revisions (20260501_0001 …) are written as
idempotent ALTERs so:

- empty DB: this revision create_all, then later upgrades no-op
- existing DB already at 0001+: this revision is an ancestor and is not re-run
"""

from alembic import op

revision = "20260914_0000"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    from app.core.database import Base
    import app.shared.models  # noqa: F401

    bind = op.get_bind()
    Base.metadata.create_all(bind=bind)


def downgrade() -> None:
    # Never drop the full schema from Alembic.
    pass
