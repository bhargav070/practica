"""Backup is proven by restoring onto another database, then dropping that copy."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("backup_database", ROOT / "scripts" / "backup_database.py")
backup_database = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(backup_database)


def test_verify_copy_matches_source_and_is_dropped():
    if not backup_database.find_tool("pg_dump") and not backup_database.shutil.which("docker"):
        pytest.skip("pg_dump is not installed and Docker is not available")
    url = backup_database.os.environ["DATABASE_URL"]
    result = backup_database.verify_copy(url, "practica_backup_check")
    assert result["matched"] is True
    assert result["tables"] > 0
    assert result["source"] != result["copy"]
    parts = backup_database.libpq_parts(url)
    admin = backup_database._admin_engine(parts)
    try:
        with admin.connect() as conn:
            still_there = conn.execute(
                backup_database.text("SELECT 1 FROM pg_database WHERE datname = 'practica_backup_check'")
            ).scalar()
    finally:
        admin.dispose()
    assert still_there is None
