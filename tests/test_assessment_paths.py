"""Registry data items carry a path into the bundle structure (spec §4.3, Q7)."""

from __future__ import annotations

import re

import pytest

from svcv4_model import ASSESSMENT_TYPES
from svcv4_model.assessment import DataItemSpec

PATH = re.compile(r"^(\w+\.\w+|proposition\.\w+|line:[A-Z_]+\.score|evidence:\w+\.\w+)$")

DATA_ITEMS = [
    (method_type, di)
    for method_type, pattern in ASSESSMENT_TYPES.items()
    for di in pattern.data_items
]


def test_registry_has_data_items():
    assert DATA_ITEMS


@pytest.mark.parametrize(
    ("method_type", "di"), DATA_ITEMS, ids=[f"{m}:{d.key}" for m, d in DATA_ITEMS]
)
def test_every_data_item_has_a_bundle_path(method_type: str, di: DataItemSpec):
    assert di.path, f"{method_type}: {di.key} has no path"
    assert PATH.match(di.path), f"{method_type}: {di.key} path {di.path!r} has no known form"


def test_path_defaults_to_none():
    assert DataItemSpec(key="x", role="input").path is None


def test_cln_aff_paths_follow_the_spec_example():
    paths = {
        di.key: di.path for di in ASSESSMENT_TYPES["affected-observation-assessment"].data_items
    }
    assert paths == {
        "pheno_specificity_for_mde": "affectedCaseObservation.phenotypeSpecificity",
        "moi": "proposition.modeOfInheritanceQualifier",
        "pop_frq_points": "line:POP_FRQ.score",
    }
