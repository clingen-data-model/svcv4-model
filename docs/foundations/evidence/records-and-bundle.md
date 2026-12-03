# Records and the bundle

**Explore:** [record types](../../explore/blocks/index.md#record-types) ·
[concept types](../../explore/blocks/index.md#concept-types)

## The bundle

A **bundle** is one JSON file that holds a classification and everything it
refers to. Each practice variant is one bundle. It has a format version and four
sections:

| Section | Holds | Typical entries |
|---|---|---|
| `variants` | GA4GH VRS `Allele`s | the VBC; other variants the evidence names |
| `concepts` | `MappableConcept`s | gene, disease (MDE), mode of inheritance, transcript |
| `evidence` | collected records | a `CaseObservation`; a gnomAD frequency result; an epidemiology or locus phenotype record; a VCEP's summarized ClinVar classification (a `Statement`); predictor results |
| `classification` | the SVCv4 `Statement` | one per bundle |

The skeleton of the synthetic test bundle, with entries cut short:

```json
{
  "bundleFormat": "0.1.0",
  "variants": {
    "ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST": { "type": "Allele", "…": "…" }
  },
  "concepts": {
    "HGNC:0001": { "type": "MappableConcept", "conceptType": "Gene", "…": "…" },
    "MONDO:0000001": { "type": "MappableConcept", "conceptType": "Disease", "…": "…" },
    "HP:0000006": { "type": "MappableConcept", "conceptType": "MOI", "…": "…" },
    "NM_000001.1": { "type": "MappableConcept", "conceptType": "Transcript", "…": "…" }
  },
  "evidence": {
    "svcv4.record:TINY.proband-1": { "type": "CaseObservation", "…": "…" },
    "svcv4.record:TINY.gnomad": { "type": "CohortAlleleFrequencyStudyResult", "…": "…" },
    "svcv4.record:TESTG-test.epidemiology": { "type": "DataItem", "name": "epidemiologyRecord", "…": "…" }
  },
  "classification": {
    "svcv4.classification:TINY": { "type": "Statement", "…": "…" }
  }
}
```

## Keyed by id

Each section is an object, not a list. Each entry's key is the entry's own `id`,
so an entry is kept once and found by its id. Keys never contain `/` or `~`;
ids use `.` as a separator instead (`svcv4.record:TINY.gnomad`). That keeps
pointers free of escape sequences.

## JSON Pointers

Every reuse is a JSON Pointer from the bundle root, written as a fragment:
`#/` followed by the section and the key.

```text
#/variants/ga4gh:VA.TESTTESTTESTTESTTESTTESTTESTTEST
#/concepts/MONDO:0000001
#/evidence/svcv4.record:TINY.gnomad
```

VA-Spec fields that take an `iriReference` accept a fragment, so a pointer can
stand where VA-Spec expects either an object or a reference. Every pointer in a
bundle must resolve; the bundle validator checks this.

## What may point to what

```text
classification ─ proposition ──────────────▶ variants, concepts
classification ─ leaf line ─ data item ────▶ evidence  (sourceRecords, case, …)
evidence ─ record ─────────────────────────▶ variants, concepts
```

- The Proposition points to the variant and the concepts.
- Data items point to records, through `sourceRecords` and fields such as
  `case`.
- Records name variants and concepts by pointer: a case record's `subject`, a
  frequency result's `focus`.
- Records never point into `classification`. The evidence does not depend on
  the conclusion drawn from it.

## Record types

A record's type is its `type`, such as `CaseObservation` or
`CohortAlleleFrequencyStudyResult`. A record that is a plain `DataItem` is
typed by its `name` instead, such as `epidemiologyRecord`. Each record type has
a building-block page listing the data-item types whose `sourceRecords` reach
it: see [record types](../../explore/blocks/index.md#record-types). Some record
types, such as `CaseObservation`, are proposed for VA-Spec and have no upstream
schema yet.

## The bundle format version

The bundle's shape is a draft. `bundleFormat` gives the version of the shape a
bundle follows; the current version is `0.1.0`. The format will change in small
to medium ways as it is reviewed. Each change is versioned, so a bundle always
says which shape it follows.

## See also

- [Data items](data-items.md): what points into `evidence`.
- [Variant (VBC)](../classified/variant.md) and the other
  [What is being classified](../index.md#what-is-being-classified) pages: the
  entries in `variants` and `concepts`.
- [Building blocks](../../explore/blocks/index.md) ·
  [Code map](../../explore/map.md) · [Code index](../../explore/codes/index.md)
