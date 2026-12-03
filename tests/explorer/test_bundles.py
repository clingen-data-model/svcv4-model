import copy
import json
from pathlib import Path

import pytest

from svcv4_model.explorer.bundles import (
    build_index,
    index_lines,
    load_bundles,
    notes_sections,
    title_of,
)

ROOT = Path(__file__).resolve().parents[1] / "fixtures" / "explorer"


def _lines():
    bundles = load_bundles(ROOT)
    return bundles, index_lines(bundles)


def _find(items, code):
    return next(x for x in items if x.code == code)


def test_anchors():
    _, lines = _lines()
    anchors = {x.anchor for x in lines}
    assert "line-SVCV4" in anchors
    assert "line-SVCV4.HOD.CLN.CLN_AFF" in anchors
    assert "line-SVCV4.HOD.CLN.CLN_AFF.CLN_AFF_MONO_SPEC_THOR" in anchors
    root = _find(lines, "SVCV4")
    assert root.parent_code is None and root.pointer.startswith("#/classification/")


def test_status_and_score():
    _, lines = _lines()
    loc = _find(lines, "LOC_PHE")
    assert loc.status == "ND" and loc.score is None
    assert _find(lines, "NUL").status == "scored"
    assert _find(lines, "CLN_AFF").parent_code == "CLN"


def test_repeat_anchor_gets_suffix():
    bundles = copy.deepcopy(load_bundles(ROOT))
    st = next(iter(bundles["tiny"]["classification"].values()))

    def dup(line):
        items = line.get("hasEvidenceItems", [])
        for i, it in enumerate(items):
            if it.get("type") == "EvidenceLine":
                if it["specifiedBy"]["name"] == "CLN_AFF_MONO_SPEC_THOR":
                    items.insert(i, copy.deepcopy(it))
                    return True
                if dup(it):
                    return True
        return False

    assert dup(st["hasEvidenceLines"][0])
    anchors = [x.anchor for x in index_lines(bundles) if x.code == "CLN_AFF_MONO_SPEC_THOR"]
    assert anchors[0].endswith("THOR") and anchors[1].endswith("THOR-2")


def test_build_index():
    bundles, lines = _lines()
    idx = build_index(bundles, lines)
    assert idx["bundleFormat"] == "0.1.0"
    assert "phenotypeSpecificity" in idx["dataItems"]["affectedCaseObservation"][0]["fields"]
    assert "epidemiologyRecord" in idx["records"]
    assert "Gene" in idx["concepts"]
    entry = idx["lines"]["CLN_AFF"][0]
    assert {
        "slug",
        "anchor",
        "pointer",
        "id",
        "status",
        "score",
        "parentCode",
        "nChildLines",
    } <= set(entry)
    json.dumps(idx)


def test_load_bundles_empty_and_bad_format(tmp_path):
    assert load_bundles(tmp_path) == {}
    bad = tmp_path / "x"
    bad.mkdir()
    (bad / "bundle.json").write_text(json.dumps({"bundleFormat": "9.9.9"}))
    with pytest.raises(ValueError, match="bundle.json"):
        load_bundles(tmp_path)


def test_notes():
    notes = ROOT / "tiny" / "notes.md"
    assert title_of(notes) == "TINY TESTG c.1A>G"
    sections = notes_sections(notes)
    assert "l-HOD" in sections and "_intro" in sections
