# Statement

**In a bundle:** `classification`, one `Statement` per bundle ·
**Code:** [`SVCV4`](../../explore/codes/SVCV4.md), method id `svcv4:SVCV4:4.0`

## What it is

An SVCv4 classification is a VA-Spec `Statement`. It holds the question, the
[Proposition](../classified/proposition.md), and gives the answer:

| Field | Holds |
|---|---|
| `proposition` | the question: this variant, this disease, these qualifiers |
| `direction` | whether the evidence `supports` or `disputes` the Proposition, or is `neutral` |
| `score` | the total of the SVCv4 points |
| `classification` | the class, as a coded concept in the `SVCv4` coding system, for example `likely_pathogenic` |
| `specifiedBy` | the method that produced it: `svcv4:SVCV4:4.0` |
| `hasEvidenceLines` | the two top lines, `HOD` and `PFD` |

The score and the class are results of the SVCv4 methods. This site records
them; it does not restate how they are reached (see
[Classification vs Method model](../../start/classification-vs-method.md)).

## The root of the code tree

The SVCv4 codes form one tree, and the `Statement` is its root, the `SVCV4`
node. Its `specifiedBy.id` is `svcv4:SVCV4:4.0`. There is no separate `SVCV4`
evidence line: the two top-level lines sit directly in the `Statement`'s
`hasEvidenceLines`.

- `HOD`, human observational data: population, clinical and locus evidence.
- `PFD`, predictive and functional data: the variant-type families.

Every other line nests beneath one of these two (see
[Evidence lines](evidence-lines.md)). The [code map](../../explore/map.md)
shows the whole tree.

## An example

The `Statement` from the synthetic test bundle, with its two top lines cut
short. Values in angle brackets are placeholders.

```json
{
  "id": "svcv4.classification:TINY",
  "type": "Statement",
  "proposition": {
    "type": "VariantPathogenicityProposition",
    "subject": "#/variants/ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST",
    "predicate": "isCausalFor",
    "object": "#/concepts/MONDO:0000001",
    "geneContextQualifier": "#/concepts/HGNC:0001",
    "modeOfInheritanceQualifier": "#/concepts/HP:0000006",
    "transcriptQualifier": "#/concepts/NM_000001.1"
  },
  "direction": "supports",
  "score": "<number>",
  "classification": {
    "type": "MappableConcept",
    "name": "Likely Pathogenic",
    "primaryCoding": { "system": "SVCv4", "code": "likely_pathogenic" }
  },
  "specifiedBy": {
    "type": "Method",
    "id": "svcv4:SVCV4:4.0",
    "name": "SVCV4",
    "methodType": "<…>"
  },
  "hasEvidenceLines": [
    { "type": "EvidenceLine", "specifiedBy": { "id": "svcv4:HOD:4.0", "name": "HOD", "…": "…" }, "…": "…" },
    { "type": "EvidenceLine", "specifiedBy": { "id": "svcv4:PFD:4.0", "name": "PFD", "…": "…" }, "…": "…" }
  ]
}
```

## How much a Statement carries

A `Statement` can stop at the Proposition, score and class, or carry every line
down to the data items and the records they came from. Each layer adds to the
same `Statement` without changing what is above it. The levels are set out in
[The problem](../../start/the-problem.md#the-same-classification-at-increasing-depth).

The `Statement` is checked against the upstream VA-Spec 1.1.0 schema, with
`transcriptQualifier` set aside (see
[Transcript](../classified/transcript.md#the-slot-is-proposed)).

## See also

- [Evidence lines](evidence-lines.md): what sits in `hasEvidenceLines`.
- [`SVCV4` code page](../../explore/codes/SVCV4.md): the root code and every
  practice `Statement` that uses it.
- [Records and the bundle](records-and-bundle.md): where the `Statement` sits
  in a bundle.
