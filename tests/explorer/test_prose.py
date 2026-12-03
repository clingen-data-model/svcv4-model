"""The sidecar checks: every page code and building block has hand-written prose (Tasks 16, 16b)."""

from pathlib import Path

from svcv4_model.explorer.site import missing_block_prose, missing_prose
from svcv4_model.explorer.tree import load_nodes


def test_missing_prose_lists_codes_without_a_sidecar(tmp_path: Path) -> None:
    (tmp_path / "explorer" / "codes").mkdir(parents=True)
    (tmp_path / "explorer" / "codes" / "CLN_AFF.md").write_text("A line.\n")
    missing = missing_prose(tmp_path)
    assert "CLN_AFF" not in missing
    assert len(missing) == len(load_nodes().page_codes()) - 1


def test_missing_block_prose_lists_blocks_without_a_sidecar(tmp_path: Path) -> None:
    (tmp_path / "explorer" / "blocks" / "concepts").mkdir(parents=True)
    (tmp_path / "explorer" / "blocks" / "concepts" / "Gene.md").write_text("A gene.\n")
    missing = missing_block_prose(tmp_path)
    assert "concepts/Gene" not in missing
    assert "concepts/MOI" in missing
    assert "records/CaseObservation" in missing
