"""Harness for the ClinVar-GKM query tests.

Each test opens a fresh in-memory DuckDB, sets the query's parameters as session variables,
runs ``setup.sql`` and then the query file, and reads the rows of the file's last statement.
"""

import json
import os
from pathlib import Path

import duckdb
import pytest

REPO = Path(__file__).resolve().parents[2]
QUERIES_DIR = REPO / "queries" / "clinvar-gkm"
FIXTURE_DIR = REPO / "tests" / "fixtures" / "clinvar_gkm"


def _connect(params: dict, release_dir: Path) -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    for name, value in {"release_dir": str(release_dir), **params}.items():
        if isinstance(value, list) and all(isinstance(v, str) for v in value):
            con.execute(f"SET VARIABLE {name} = ?::VARCHAR[]", [value])
        else:
            con.execute(f"SET VARIABLE {name} = ?", [value])
    return con


def _rows(result: duckdb.DuckDBPyConnection) -> list[dict]:
    columns = [d[0] for d in result.description]
    return [dict(zip(columns, row, strict=True)) for row in result.fetchall()]


def run_sql(sql: str, params: dict, release_dir: Path) -> list[dict]:
    """Run ``setup.sql`` then ``sql``; return the last statement's rows as dicts."""
    con = _connect(params, release_dir)
    con.execute((QUERIES_DIR / "setup.sql").read_text())
    return _rows(con.execute(sql))


def query_columns(name: str, params: dict, release_dir: Path) -> list[str]:
    """The column names of ``<name>.sql``'s result, even when it returns no rows."""
    con = _connect(params, release_dir)
    con.execute((QUERIES_DIR / "setup.sql").read_text())
    return [d[0] for d in con.execute((QUERIES_DIR / f"{name}.sql").read_text()).description]


def run_query(name: str, params: dict, release_dir: Path) -> list[dict]:
    """Run ``setup.sql`` then ``<name>.sql``; return the last statement's rows as dicts."""
    return run_sql((QUERIES_DIR / f"{name}.sql").read_text(), params, release_dir)


def run_example(slug: str, query: str, release_dir: Path, **overrides) -> list[dict]:
    """Run ``<query>.sql`` with the parameters in ``examples/<slug>.sql``, then any overrides."""
    con = _connect({}, release_dir)
    con.execute((QUERIES_DIR / "examples" / f"{slug}.sql").read_text())
    for name, value in overrides.items():
        con.execute(f"SET VARIABLE {name} = ?", [value])
    con.execute((QUERIES_DIR / "setup.sql").read_text())
    return _rows(con.execute((QUERIES_DIR / f"{query}.sql").read_text()))


@pytest.fixture
def fixture_release() -> Path:
    return FIXTURE_DIR


@pytest.fixture
def full_release() -> Path:
    path = os.environ.get("CLINVAR_GKM_RELEASE")
    if not path or not Path(path).expanduser().is_dir():
        pytest.skip("CLINVAR_GKM_RELEASE is not set to a ClinVar-GKM release directory")
    return Path(path).expanduser()


def manifest(release_dir: Path) -> dict:
    return json.loads((release_dir / "manifest.json").read_text())
