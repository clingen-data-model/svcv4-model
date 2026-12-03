"""The bundle validator accepts the tiny fixture and rejects a wrong sum."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts" / "validate_bundles.py"
FIXTURES = ROOT / "tests" / "fixtures" / "explorer"


def run(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
        cwd=ROOT,
    )


def test_fixture_validates() -> None:
    result = run(FIXTURES)
    assert result.returncode == 0, result.stdout
    assert "tiny: ok" in result.stdout


def test_wrong_statement_score_fails(tmp_path: Path) -> None:
    bundle = json.loads((FIXTURES / "tiny" / "bundle.json").read_text())
    bundle["classification"]["svcv4.classification:TINY"]["score"] = 9.0
    (tmp_path / "tiny").mkdir()
    (tmp_path / "tiny" / "bundle.json").write_text(json.dumps(bundle))
    result = run(tmp_path)
    assert result.returncode == 1
    assert "!= sum" in result.stdout
