"""Tests for the explorer code-tree extractor (scripts/export_explorer.py)."""

from __future__ import annotations

import pytest

import scripts.export_explorer as explorer
from svcv4_model import ASSESSMENT_TYPES, RULESETS, children, data_item_path, resolve


@pytest.fixture(scope="module")
def tree() -> dict:
    return explorer.build_tree()


def _nodes(tree: dict) -> list[dict]:
    return list(explorer.iter_nodes(tree["tree"]))


def test_root_is_svcv4(tree: dict) -> None:
    root = tree["tree"]
    assert root["code"] == "SVCV4"
    assert root["id"] == "svcv4:SVCV4:4.0"
    assert root["parent"] is None
    assert root["depth"] == 0
    assert tree["specification"] == "svcv4:4.0"


def test_hod_and_pfd_are_the_roots_children(tree: dict) -> None:
    assert [c["code"] for c in tree["tree"]["children"]] == ["HOD", "PFD"]


def test_parent_links_agree_with_children(tree: dict) -> None:
    for node in _nodes(tree):
        registry_kids = [c.code for c in children(node["id"])]
        assert [c["code"] for c in node["children"]] == registry_kids, node["code"]
        for child in node["children"]:
            assert child["parent"] == node["code"]
            assert child["depth"] == node["depth"] + 1
            assert resolve(child["id"]).parent == node["id"]


def test_ids_and_codes_are_unique(tree: dict) -> None:
    nodes = _nodes(tree)
    ids = [n["id"] for n in nodes]
    codes = [n["code"] for n in nodes]
    assert len(ids) == len(set(ids))
    assert len(codes) == len(set(codes))
    assert tree["nodeCount"] == len(nodes)


def test_tree_covers_every_master_ruleset(tree: dict) -> None:
    master = {rid for rid, r in RULESETS.items() if r.namespace == "svcv4" and r.version == "4.0"}
    assert {n["id"] for n in _nodes(tree)} == master


def test_node_fields_come_from_the_pattern(tree: dict) -> None:
    for node in _nodes(tree):
        pattern = ASSESSMENT_TYPES[node["methodType"]]
        assert node["group"] == pattern.group
        assert node["outputKind"] == pattern.output_kind
        rs = RULESETS[node["id"]]
        keys = [d.key for d in pattern.data_items] + [d.key for d in rs.data_items]
        assert [d["key"] for d in node["dataItems"]] == keys
        assert [d["path"] for d in node["dataItems"]] == [
            data_item_path(rs, d) for d in pattern.data_items
        ] + [d.path for d in rs.data_items]
        assert node["kind"] == ("combining" if node["children"] else "leaf")


def test_output_is_deterministic() -> None:
    first = explorer.render(explorer.build_tree())
    second = explorer.render(explorer.build_tree())
    assert first == second
    assert first.endswith("}\n")


def test_committed_tree_matches_generated() -> None:
    """Mirrors CI: regenerating must not change docs/_generated/explorer-tree.json."""
    assert explorer.TREE_PATH.read_text() == explorer.render(explorer.build_tree()), (
        "explorer-tree.json is stale; run `uv run python scripts/export_explorer.py`"
    )


def test_check_flag_passes_when_current_and_fails_when_stale(tmp_path, monkeypatch) -> None:
    stale = tmp_path / "explorer-tree.json"
    stale.write_text("{}\n")
    monkeypatch.setattr(explorer, "TREE_PATH", stale)
    monkeypatch.setattr(explorer, "REPO_ROOT", tmp_path)
    assert explorer.main(["--check"]) == 1
    assert explorer.main([]) == 0
    assert explorer.main(["--check"]) == 0
