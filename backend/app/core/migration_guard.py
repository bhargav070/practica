"""Skip objects the baseline create_all already built from current models."""

from alembic import op
import sqlalchemy as sa


def has_table(name: str) -> bool:
    return sa.inspect(op.get_bind()).has_table(name)


def has_column(table: str, column: str) -> bool:
    insp = sa.inspect(op.get_bind())
    if not insp.has_table(table):
        return False
    return any(col["name"] == column for col in insp.get_columns(table))


def has_index(table: str, name: str) -> bool:
    insp = sa.inspect(op.get_bind())
    if not insp.has_table(table):
        return False
    return any(ix.get("name") == name for ix in insp.get_indexes(table))
