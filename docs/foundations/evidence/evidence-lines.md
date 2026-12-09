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

Some leaf codes have **cells** beneath them, one per case type, each
with its own method id, such as `svcv4:CLN_AFF_MONO_SPEC_THOR:4.0`. The leaf
line then holds cell lines, and the cell lines hold the data items. A code whose
children are all cells is shown as a leaf, and its cells appear as anchored rows
on the leaf's code page rather than as pages of their own, for example
[`CLN_AFF_MONO_SPEC_THOR`](../../explore/codes/CLN_AFF.md#CLN_AFF_MONO_SPEC_THOR).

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

## Results: scored, ND, NA, not contributing

| Status | What the line carries |
|---|---|
| **scored** | `directionOfEvidenceProvided` and `scoreOfEvidenceProvided`, and no `evidenceOutcome`. Its `name` is its code with its score, such as `CLN_AFF_MONO_CONS_THOR(0.5)`; it is a label, and the score and direction carry the result. |
| **ND** (no data) | no score; an `evidenceOutcome` coded `ND` in the `SVCv4` system: no evidence was found for the code. |
| **NA** (not applicable) | no score; an `evidenceOutcome` coded `NA` in the `SVCv4` system: the code does not apply to this variant. |
| **not contributing** | a score, plus the extension `svcv4Contributing` set to `false`: the line was assessed, but its parent does not count it. |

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

A line that is not counted carries this extension:

```json
"extensions": [ { "name": "svcv4Contributing", "value": false } ]
```

## Lines and code pages link both ways

On a practice variant's page, each line's code links to its code page. Each
code page's *In practice* section lists every practice line specified by that
code, with links back to the line.

## See also

[Statement](statement.md) · [Data items](data-items.md) ·
[Building blocks](../../explore/blocks/index.md)
