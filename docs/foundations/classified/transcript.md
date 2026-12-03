# Transcript

**Proposition slot:** `transcriptQualifier` (proposed) · **In a bundle:**
`concepts`, a `MappableConcept` with `conceptType` `Transcript` ·
**Building block:** [`Transcript`](../../explore/blocks/concepts/Transcript.md)

## What it means

The transcript is the one the predictive and functional (`PFD`) evidence is
read against, usually the MANE Select transcript of the gene. Much of that
evidence depends on it: whether a variant is predicted to cause nonsense-mediated
decay, how much of the protein is lost, and which exon the variant falls in and
whether that exon is relevant to the disease. Read against a different
transcript, the same variant can have a different predicted effect.

## The slot is proposed

VA-Spec 1.1.0 has no transcript slot on `VariantPathogenicityProposition`.
`transcriptQualifier` is proposed for its next version. Until that version is
released:

- the bundles carry `transcriptQualifier` in the Proposition, and
- the bundle validator sets it aside before it checks the `Statement` against
  the VA-Spec 1.1.0 schema.

If the upstream name or shape changes, the bundle format changes with it, and
that change is versioned (see
[Records and the bundle](../evidence/records-and-bundle.md#the-bundle-format-version)).

## In the bundle

The transcript is an entry in the bundle's `concepts` section, coded with its
RefSeq accession (`NM_…`), version included. From the synthetic test bundle:

```json
"concepts": {
  "NM_000001.1": {
    "id": "NM_000001.1",
    "type": "MappableConcept",
    "conceptType": "Transcript",
    "primaryCoding": { "system": "NM_000001.1", "code": "NM_000001.1" }
  }
}
```

and in the Proposition:

```json
"transcriptQualifier": "#/concepts/NM_000001.1"
```

## Where the PFD evidence uses it

The `PFD` codes read transcript-dependent values from data items on their leaf
lines. For example:

- [`proteinConsequencePrediction`](../../explore/blocks/data-items/proteinConsequencePrediction.md),
  the predicted effect on the protein, read by codes such as
  [`NUL_PRD_INIT_PROT_IMP`](../../explore/codes/NUL_PRD_INIT_PROT_IMP.md);
- [`transcriptRelevance`](../../explore/blocks/data-items/transcriptRelevance.md),
  whether the affected exon is relevant to the disease, read by codes such as
  [`NUL_PRD_EXON_REL`](../../explore/codes/NUL_PRD_EXON_REL.md).

## See also

- [Gene](gene.md)
- [`Transcript` concept type](../../explore/blocks/concepts/Transcript.md)
