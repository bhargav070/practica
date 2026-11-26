from app.core.schema_inspect import has_column, has_index, has_table
from app.core.database import engine


def test_schema_inspect_users_table():
    bind = engine
    assert has_table(bind, "users") is True
    assert has_table(bind, "definitely_missing_practica_table") is False
    assert has_column(bind, "users", "email") is True
    assert has_column(bind, "users", "not_a_column") is False
    assert has_column(bind, "missing_table", "id") is False
    assert has_index(bind, "missing_table", "ix_x") is False
    assert isinstance(has_index(bind, "users", "ix_users_email"), bool)
