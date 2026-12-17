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
    assert "line-SVCV4.HOD.CLN.CLN_AFF.CLN_AFF_MONO_SPEC_EXCL" in anchors
    root = _find(lines, "SVCV4")
    assert root.parent_code is None and root.pointer.startswith("#/classification/")


def test_status_and_score():
    _, lines = _lines()
    loc = _find(lines, "LOC_PHE")
    assert loc.status == "ND" and loc.score is None
    nul = _find(lines, "NUL")
    assert nul.status == "scored"
    assert nul.line["name"] == "NUL(6.0)" and "evidenceOutcome" not in nul.line
    assert _find(lines, "CLN_AFF").parent_code == "CLN"


def test_not_evaluated_status():
    bundles = copy.deepcopy(load_bundles(ROOT))
    for slug, bundle in bundles.items():
        for x in index_lines({slug: bundle}):
            if x.code == "LOC_PHE":
                x.line["evidenceOutcome"]["primaryCoding"]["code"] = "NE"
    loc = _find(index_lines(bundles), "LOC_PHE")
    assert loc.status == "NE" and loc.score is None


def _resolve(bundle, pointer):
    node = bundle
    for part in pointer.removeprefix("#/").split("/"):
        part = part.replace("~1", "/").replace("~0", "~")
        node = node[int(part)] if isinstance(node, list) else node[part]
    return node


def _statement(bundle):
    return next(iter(bundle["classification"].values()))


def _line(root, code):
    stack = [root]
    while stack:
        n = stack.pop()
        if n.get("specifiedBy", {}).get("name") == code:
            return n
        stack += [
            i
            for i in n.get("hasEvidenceLines", n.get("hasEvidenceItems", []))
            if i.get("type") == "EvidenceLine"
        ]
    raise KeyError(code)


def _parent_items(root, code):
    stack = [root]
    while stack:
        n = stack.pop()
        items = n.get("hasEvidenceLines", n.get("hasEvidenceItems", []))
        if any(i.get("specifiedBy", {}).get("name") == code for i in items):
            return items
        stack += [i for i in items if i.get("type") == "EvidenceLine"]
    raise KeyError(code)


def test_repeat_anchor_gets_suffix():
    bundles = copy.deepcopy(load_bundles(ROOT))
    items = _parent_items(_statement(bundles["tiny"]), "CLN_AFF_MONO_SPEC_EXCL")
    items.append(copy.deepcopy(_line({"hasEvidenceItems": items}, "CLN_AFF_MONO_SPEC_EXCL")))
    anchors = [x.anchor for x in index_lines(bundles) if x.code == "CLN_AFF_MONO_SPEC_EXCL"]
    assert anchors[0].endswith("EXCL") and anchors[1].endswith("EXCL-2")


def test_not_selected_status():
    bundles = copy.deepcopy(load_bundles(ROOT))
    pfd = _line(_statement(bundles["tiny"]), "PFD")
    assert pfd["evidenceOutcome"]["primaryCoding"]["code"] == "NUL"
    assert _find(index_lines(bundles), "NUL").status == "scored"
    pfd["evidenceOutcome"]["primaryCoding"]["code"] = "SPL"
    lines = index_lines(bundles)
    assert _find(lines, "NUL").status == "not selected"
    assert _find(lines, "PFD").status == "scored"


def test_bad_outcome_and_extra_statement_raise():
    bundles = copy.deepcopy(load_bundles(ROOT))
    loc = _line(_statement(bundles["tiny"]), "LOC_PHE")
    loc["evidenceOutcome"]["primaryCoding"]["code"] = "XX"
    with pytest.raises(ValueError, match="tiny"):
        index_lines(bundles)
    bundles = copy.deepcopy(load_bundles(ROOT))
    bundles["tiny"]["classification"]["other"] = {}
    with pytest.raises(ValueError, match="tiny"):
        index_lines(bundles)


def test_root_score_and_pointers_resolve():
    bundles, lines = _lines()
    assert _find(lines, "SVCV4").score == 7.0
    for ref in lines:
        assert _resolve(bundles[ref.slug], ref.pointer) is ref.line
    idx = build_index(bundles, lines)
    for section in ("dataItems", "records", "concepts"):
        for entries in idx[section].values():
            for e in entries:
                node = _resolve(bundles[e["slug"]], e["pointer"])
                assert isinstance(node, dict)
    for e in idx["dataItems"]["affectedCaseObservation"]:
        assert _resolve(bundles[e["slug"]], e["pointer"])["name"] == "affectedCaseObservation"
        assert e["lineAnchor"] in {x.anchor for x in lines} and e["lineId"].startswith("svcv4:")
    assert build_index(bundles, lines) == idx
    assert json.dumps(build_index(bundles, lines)) == json.dumps(idx)


def test_key_escaping():
    bundles = copy.deepcopy(load_bundles(ROOT))
    ev = bundles["tiny"]["evidence"]
    ev["a/b~c"] = {"id": "a/b~c", "type": "CaseObservation"}
    idx = build_index(bundles, index_lines(bundles))
    ptr = next(e["pointer"] for e in idx["records"]["CaseObservation"] if e["key"] == "a/b~c")
    assert ptr == "#/evidence/a~1b~0c"
    assert _resolve(bundles["tiny"], ptr)["id"] == "a/b~c"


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
    assert [(s.id, s.level) for s in sections] == [(None, 1), ("l-HOD", 2), ("s-open-questions", 2)]
    assert sections[0].heading == "TINY TESTG c.1A>G"
    assert sections[0].body.startswith("A synthetic variant")
    assert sections[1].heading == "HOD: human observational data"


def test_practice_variants_status_follows_score():
    """In the practice bundles, a line is ND / NA exactly when it has no score."""
    pvs = Path(__file__).resolve().parents[2] / "examples" / "practice-variant-set"
    lines = [x for x in index_lines(load_bundles(pvs)) if x.parent_code]
    assert lines
    for x in lines:
        assert (x.status in ("ND", "NA")) == (x.score is None), (x.slug, x.anchor)
