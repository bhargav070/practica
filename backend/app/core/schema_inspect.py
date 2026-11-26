from sqlalchemy import inspect


def has_table(bind, name: str) -> bool:
    return name in inspect(bind).get_table_names()


def has_column(bind, table: str, column: str) -> bool:
    insp = inspect(bind)
    if table not in insp.get_table_names():
        return False
    return column in {c["name"] for c in insp.get_columns(table)}


def has_index(bind, table: str, index_name: str) -> bool:
    insp = inspect(bind)
    if table not in insp.get_table_names():
        return False
    return any(idx.get("name") == index_name for idx in insp.get_indexes(table))
