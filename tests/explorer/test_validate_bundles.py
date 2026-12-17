"""The bundle validator accepts the tiny fixture and rejects wrong scores, outcomes and routes."""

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


def with_line(tmp_path: Path, code: str, change) -> Path:
    """The tiny bundle with ``change`` applied to its first ``code`` line."""
    bundle = json.loads((FIXTURES / "tiny" / "bundle.json").read_text())
    stack = [bundle["classification"]["svcv4.classification:TINY"]]
    while stack:
        line = stack.pop()
        if line.get("specifiedBy", {}).get("name") == code:
            change(line)
            break
        items = line.get("hasEvidenceLines", line.get("hasEvidenceItems", []))
        stack += [i for i in items if i.get("type") == "EvidenceLine"]
    else:
        raise KeyError(code)
    (tmp_path / "tiny").mkdir()
    (tmp_path / "tiny" / "bundle.json").write_text(json.dumps(bundle))
    return tmp_path


def test_scored_line_needs_its_name(tmp_path: Path) -> None:
    result = run(with_line(tmp_path, "NUL", lambda x: x.pop("name")))
    assert result.returncode == 1
    assert "(NUL): name None, expected 'NUL(6.0)'" in result.stdout


def test_scored_line_name_matches_score(tmp_path: Path) -> None:
    def rename(line: dict) -> None:
        line["name"] = "NUL(+1)"

    result = run(with_line(tmp_path, "NUL", rename))
    assert result.returncode == 1
    assert "(NUL): name 'NUL(+1)', expected 'NUL(6.0)'" in result.stdout


def test_scored_line_has_no_outcome(tmp_path: Path) -> None:
    def add_outcome(line: dict) -> None:
        line["evidenceOutcome"] = {"type": "MappableConcept", "name": "NUL(6.0)"}

    result = run(with_line(tmp_path, "NUL", add_outcome))
    assert result.returncode == 1
    assert "(NUL): a scored line carries an evidenceOutcome" in result.stdout


def test_select_one_needs_outcome(tmp_path: Path) -> None:
    result = run(with_line(tmp_path, "PFD", lambda x: x.pop("evidenceOutcome")))
    assert result.returncode == 1
    assert "(PFD): select_one line has no evidenceOutcome coded in SVCv4" in result.stdout


def test_select_one_outcome_names_a_child(tmp_path: Path) -> None:
    def rename(line: dict) -> None:
        line["evidenceOutcome"]["name"] = "SPL"
        line["evidenceOutcome"]["primaryCoding"]["code"] = "SPL"

    result = run(with_line(tmp_path, "PFD", rename))
    assert result.returncode == 1
    assert "(PFD): evidenceOutcome 'SPL' names 0 child lines, not one" in result.stdout


def test_select_one_score_is_the_selected_child(tmp_path: Path) -> None:
    def add_family(line: dict) -> None:
        spl = {
            "type": "EvidenceLine",
            "name": "SPL(-1.0)",
            "specifiedBy": {"type": "Method", "id": "svcv4:SPL:4.0", "name": "SPL"},
            "directionOfEvidenceProvided": "disputes",
            "scoreOfEvidenceProvided": -1.0,
        }
        line["hasEvidenceItems"].append(spl)
        line["evidenceOutcome"]["name"] = "SPL"
        line["evidenceOutcome"]["primaryCoding"]["code"] = "SPL"

    result = run(with_line(tmp_path, "PFD", add_family))
    assert result.returncode == 1
    assert "(PFD): score 6.0 is not the selected SPL score -1.0" in result.stdout


def test_contributing_extension_is_rejected(tmp_path: Path) -> None:
    def flag(line: dict) -> None:
        line["extensions"] = [{"name": "svcv4Contributing", "value": True}]

    result = run(with_line(tmp_path, "NUL", flag))
    assert result.returncode == 1
    assert "(NUL): carries a svcv4Contributing extension" in result.stdout


def test_unscored_line_needs_coded_outcome(tmp_path: Path) -> None:
    def uncode(line: dict) -> None:
        line["evidenceOutcome"].pop("primaryCoding")

    result = run(with_line(tmp_path, "LOC_PHE", uncode))
    assert result.returncode == 1
    assert "(LOC_PHE): no score and no evidenceOutcome coded ND, NA or NE" in result.stdout


def test_unscored_line_may_be_not_evaluated(tmp_path: Path) -> None:
    def not_evaluated(line: dict) -> None:
        line["evidenceOutcome"]["primaryCoding"]["code"] = "NE"
        line["evidenceOutcome"]["name"] = "not evaluated"
        line["name"] = "LOC_PHE(NE)"

    result = run(with_line(tmp_path, "LOC_PHE", not_evaluated))
    assert result.returncode == 0, result.stdout


def test_unscored_line_rejects_other_codes(tmp_path: Path) -> None:
    def other(line: dict) -> None:
        line["evidenceOutcome"]["primaryCoding"]["code"] = "XX"

    result = run(with_line(tmp_path, "LOC_PHE", other))
    assert result.returncode == 1
    assert "(LOC_PHE): no score and no evidenceOutcome coded ND, NA or NE" in result.stdout


def test_unscored_line_needs_its_name(tmp_path: Path) -> None:
    result = run(with_line(tmp_path, "LOC_PHE", lambda x: x.pop("name")))
    assert result.returncode == 1
    assert "(LOC_PHE): name None, expected 'LOC_PHE(ND)'" in result.stdout


def test_unscored_line_name_matches_outcome(tmp_path: Path) -> None:
    def rename(line: dict) -> None:
        line["name"] = "LOC_PHE(NA)"

    result = run(with_line(tmp_path, "LOC_PHE", rename))
    assert result.returncode == 1
    assert "(LOC_PHE): name 'LOC_PHE(NA)', expected 'LOC_PHE(ND)'" in result.stdout


#: A nonsense variantConsequence with every core field; NMD predicted, so rescue is asked.
CONSEQUENCE = {
    "genesAffected": "one",
    "geneType": "protein-coding",
    "mitochondrial": False,
    "transcript": "#/concepts/NM_000001.1",
    "transcriptStatus": "MANE Select",
    "molecularConsequence": "SO:0001587",
    "changeType": "substitution",
    "location": "CDS",
    "nmdPredicted": True,
    "rescuePredicted": False,
    "entryWorkflows": ["nonsense"],
    "sourceRecords": [],
}


def with_consequence(tmp_path: Path, pending: dict | None = None, **changes) -> Path:
    """The tiny bundle with a variantConsequence on its PFD line (which holds NUL)."""
    bundle = json.loads((FIXTURES / "tiny" / "bundle.json").read_text())
    st = bundle["classification"]["svcv4.classification:TINY"]
    pfd = next(x for x in st["hasEvidenceLines"] if x["specifiedBy"]["name"] == "PFD")
    value = {k: v for k, v in {**CONSEQUENCE, **changes}.items() if v is not None}
    pfd["hasEvidenceItems"].insert(
        0, {"type": "DataItem", "name": "variantConsequence", "value": value}
    )
    (tmp_path / "tiny").mkdir()
    (tmp_path / "tiny" / "bundle.json").write_text(json.dumps(bundle))
    if pending is not None:
        (tmp_path / "pending-gates.json").write_text(json.dumps(pending))
    return tmp_path


def test_consequence_with_its_gates_passes(tmp_path: Path) -> None:
    result = run(with_consequence(tmp_path))
    assert result.returncode == 0, result.stdout


def test_conditional_gate_not_asked(tmp_path: Path) -> None:
    result = run(with_consequence(tmp_path, nmdPredicted=False, rescuePredicted=None))
    assert result.returncode == 0, result.stdout


def test_missing_gate_fails(tmp_path: Path) -> None:
    result = run(with_consequence(tmp_path, rescuePredicted=None))
    assert result.returncode == 1
    assert "nonsense variantConsequence lacks gate rescuePredicted" in result.stdout


def test_missing_core_field_fails(tmp_path: Path) -> None:
    result = run(with_consequence(tmp_path, location=None))
    assert result.returncode == 1
    assert "lacks core field(s) ['location']" in result.stdout


def test_unknown_entry_type_fails(tmp_path: Path) -> None:
    result = run(with_consequence(tmp_path, entryWorkflows=["single- or multi-exon deletion"]))
    assert result.returncode == 1
    assert "is not in PFD's route map" in result.stdout


def test_family_outside_the_route_fails(tmp_path: Path) -> None:
    result = run(
        with_consequence(
            tmp_path,
            entryWorkflows=["missense"],
            spliceImpactPredicted="unlikely",
            met1Affected=False,
        )
    )
    assert result.returncode == 1
    assert "family line NUL is not routed by ['missense']" in result.stdout


def test_gate_value_outside_its_set_fails(tmp_path: Path) -> None:
    result = run(with_consequence(tmp_path, spliceImpactPredicted=False))
    assert result.returncode == 1
    assert "spliceImpactPredicted is False; expected one of" in result.stdout


def test_mitochondrial_vbc_is_not_asked_nmd(tmp_path: Path) -> None:
    result = run(
        with_consequence(tmp_path, mitochondrial=True, nmdPredicted=None, rescuePredicted=None)
    )
    assert result.returncode == 0, result.stdout


def test_whole_noncoding_gene_deletion_routes_to_nul(tmp_path: Path) -> None:
    gates = {"nmdPredicted": None, "rescuePredicted": None, "singleGeneOnly": True}
    whole = with_consequence(
        tmp_path, entryWorkflows=["non-coding gene"], geneType="ncRNA", wholeGene=True, **gates
    )
    assert run(whole).returncode == 0, run(whole).stdout


def test_listed_gate_is_pending(tmp_path: Path) -> None:
    pending = {"tiny": {"nonsense": {"rescuePredicted": "no alternative-start data"}}}
    result = run(with_consequence(tmp_path, pending, rescuePredicted=None))
    assert result.returncode == 0, result.stdout
    assert "PENDING" in result.stdout and "gate rescuePredicted (nonsense) pending" in result.stdout


def test_stale_pending_entry_fails(tmp_path: Path) -> None:
    pending = {"tiny": {"nonsense": {"rescuePredicted": "no alternative-start data"}}}
    result = run(with_consequence(tmp_path, pending))
    assert result.returncode == 1
    assert "lists nonsense gate rescuePredicted, which the item carries" in result.stdout


def with_item(tmp_path: Path, value: dict) -> Path:
    """The tiny bundle with a proteinConsequencePrediction item on its NUL line."""
    item = {"type": "DataItem", "name": "proteinConsequencePrediction", "value": value}
    return with_line(tmp_path, "NUL", lambda x: x.setdefault("hasEvidenceItems", []).append(item))


def test_critical_domain_impact_passes(tmp_path: Path) -> None:
    result = run(with_item(tmp_path, {"criticalDomainImpact": "portion"}))
    assert result.returncode == 0, result.stdout


def test_critical_domain_impact_outside_its_set_fails(tmp_path: Path) -> None:
    result = run(with_item(tmp_path, {"criticalDomainImpact": "part"}))
    assert result.returncode == 1
    assert "criticalDomainImpact 'part' not in" in result.stdout


def test_retired_critical_domain_field_fails(tmp_path: Path) -> None:
    result = run(with_item(tmp_path, {"criticalDomainAffected": True}))
    assert result.returncode == 1
    assert "criticalDomainAffected is retired; use criticalDomainImpact" in result.stdout


def test_rule_rows_on_a_line_item_fail(tmp_path: Path) -> None:
    rows = [{"initialPoints": 6.0, "selected": True}]
    result = run(with_item(tmp_path, {"candidateRows": rows}))
    assert result.returncode == 1
    for field in ("candidateRows", "initialPoints", "selected"):
        assert f"proteinConsequencePrediction.{field} restates the rule" in result.stdout
