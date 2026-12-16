# Evidence lines

**In a bundle:** nested in the `Statement`'s `hasEvidenceLines` ·
**Explore:** [code map](../../explore/map.md) ·
[code index](../../explore/codes/index.md)

## What a line is

Each assessment of an SVCv4 code is recorded as a VA-Spec `EvidenceLine`. A
line records which code it is for, the evidence it used, and its result: a
direction and a score, or a coded reason why it has no score. Lines nest,
following the code tree from `HOD` and `PFD` down to the leaf codes.

## Combining lines and leaf lines

| Kind | Its `hasEvidenceItems` holds | Examples |
|---|---|---|
| **combining** | child evidence lines, whose results it combines | `HOD`, `POP`, `CLN`, `NUL` |
| **leaf** | `DataItem`s: the curated values the code's rule reads (see [Data items](data-items.md)) | `POP_FRQ`, `CLN_UAF` |

Some leaf codes have **cells** beneath them, the case types of `CLN_AFF` for
example, each with its own method id, such as `svcv4:CLN_AFF_MONO_SPEC_EXCL:4.0`. The leaf
line then holds cell lines, and the cell lines hold the data items. A code whose
children are all cells is shown as a leaf, and its cells appear as anchored rows
on the leaf's code page rather than as pages of their own, for example
[`CLN_AFF_MONO_SPEC_EXCL`](../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_EXCL).

## `specifiedBy`: which code a line is for

Every line, and the `Statement` at the top, names its code in a `specifiedBy`
`Method`:

| Field | Holds | Example |
|---|---|---|
| `id` | the method id, `svcv4:<CODE>:4.0` | `svcv4:POP_FRQ:4.0` |
| `name` | the bare code | `POP_FRQ` |
| `description` | a readable name | Population frequency |
| `methodType` | the pattern the code's rule follows | `range_lookup` |

The method id is the key that joins a line to its code page:
`svcv4:POP_FRQ:4.0` is described on
[`explore/codes/POP_FRQ`](../../explore/codes/POP_FRQ.md). The `methodType`
names are not yet settled; each code page shows both the registry's pattern
name and the `methodType` the bundles use. The rule itself belongs to the
Method Model and is not restated here.

## Results: scored, ND, NA, NE, not selected

| Status | What the line carries |
|---|---|
| **scored** | `directionOfEvidenceProvided` and `scoreOfEvidenceProvided`, and no `evidenceOutcome` (except on `PFD`, below). Its `name` is its code with its score, such as `CLN_AFF_MONO_CONS_EXCL(0.5)`; it is a label, and the score and direction carry the result. |
| **ND** (no data) | no score; an `evidenceOutcome` coded `ND` in the `SVCv4` system: no evidence is available now, though some could arise. Its `name` is its code with the outcome code, such as `LOC_PHE(ND)`. |
| **NA** (not applicable) | no score; an `evidenceOutcome` coded `NA` in the `SVCv4` system: the code is not relevant to the variant and the MDE's mechanism. Named like ND, such as `LOC_SEG(NA)`. |
| **NE** (not evaluated) | no score; an `evidenceOutcome` coded `NE` in the `SVCv4` system: the curator did not search for evidence for the code. Named like ND, such as `CLN_DNV(NE)`. |
| **not selected** | a score, under a `PFD` line whose `evidenceOutcome` names a different family: the line was assessed, but `PFD` did not select it. |

The **direction** is `supports` (towards pathogenic), `disputes` (towards
benign) or `neutral`.

A scored leaf line, from the synthetic test bundle (placeholders in angle
brackets):

```json
{
  "type": "EvidenceLine",
  "name": "POP_FRQ(<number>)",
  "specifiedBy": {
    "type": "Method",
    "id": "svcv4:POP_FRQ:4.0",
    "name": "POP_FRQ",
    "description": "Population frequency",
    "methodType": "range_lookup"
  },
  "directionOfEvidenceProvided": "neutral",
  "scoreOfEvidenceProvided": "<number>",
  "hasEvidenceItems": [
    { "type": "DataItem", "name": "alleleFrequency", "value": { "…": "…" } },
    { "type": "DataItem", "name": "daft", "value": { "…": "…" } }
  ]
}
```

An ND line from the same bundle:

```json
{
  "type": "EvidenceLine",
  "name": "LOC_PHE(ND)",
  "specifiedBy": {
    "type": "Method",
    "id": "svcv4:LOC_PHE:4.0",
    "name": "LOC_PHE",
    "description": "Locus phenotype",
    "methodType": "band_selection"
  },
  "directionOfEvidenceProvided": "neutral",
  "evidenceOutcome": {
    "type": "MappableConcept",
    "name": "no data",
    "primaryCoding": { "system": "SVCv4", "code": "ND" }
  },
  "hasEvidenceItems": []
}
```

`PFD`'s `evidenceOutcome` names the family it selected, coded in `SVCv4`
(for example `MIS`). A family line it did not select is still shown, with its
own score, so the comparison stays visible. The `PFD` line of the FBN1
practice variant, which selects `MIS` (+2.0) over `SPL` (−1.0):

```json
{
  "type": "EvidenceLine",
  "name": "PFD(2.0)",
  "specifiedBy": {
    "type": "Method",
    "id": "svcv4:PFD:4.0",
    "name": "PFD",
    "description": "Predictive and functional data",
    "methodType": "select_one"
  },
  "evidenceOutcome": {
    "type": "MappableConcept",
    "name": "MIS",
    "primaryCoding": { "system": "SVCv4", "code": "MIS" }
  },
  "directionOfEvidenceProvided": "supports",
  "scoreOfEvidenceProvided": 2.0,
  "hasEvidenceItems": [
    { "type": "DataItem", "name": "variantConsequence", "value": { "…": "…" } },
    { "type": "EvidenceLine", "name": "MIS(2.0)", "…": "…" },
    { "type": "EvidenceLine", "name": "SPL(-1.0)", "…": "…" }
  ]
}
```

## Lines and code pages link both ways

On a practice variant's page, each line's code links to its code page. Each
code page's *In practice* section lists every practice line specified by that
code, with links back to the line.

## See also

[Statement](statement.md) · [Data items](data-items.md) ·
[Building blocks](../../explore/blocks/index.md)
