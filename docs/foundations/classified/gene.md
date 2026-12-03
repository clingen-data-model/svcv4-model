# Gene

**Proposition slot:** `geneContextQualifier` · **In a bundle:** `concepts`, a
`MappableConcept` with `conceptType` `Gene` ·
**Building block:** [`Gene`](../../explore/blocks/concepts/Gene.md)

## What it means

The gene gives the classification its gene context: the gene the variant sits
in and through which it is thought to act on the disease. VA-Spec describes the
`geneContextQualifier` as a gene affected by the variant that may contribute to
the association the Proposition describes.

Usually the variant's own gene *is* the gene associated with the MDE. The model
does not assume that, though. When a curator weighs an alternative cause of
disease, the other variant may sit in a different gene from the VBC (see
[`CLN_ALT`](../../explore/codes/CLN_ALT.md)). That second gene is named by the
evidence, not by the Proposition.

## In the bundle

The gene is an entry in the bundle's `concepts` section, keyed by its id and
coded with an HGNC identifier. From the synthetic test bundle:

```json
"concepts": {
  "HGNC:0001": {
    "id": "HGNC:0001",
    "type": "MappableConcept",
    "conceptType": "Gene",
    "name": "TESTG",
    "primaryCoding": { "system": "HGNC", "code": "HGNC:0001" }
  }
}
```

and in the Proposition:

```json
"geneContextQualifier": "#/concepts/HGNC:0001"
```

## Gene-level records

Some evidence belongs to the gene, or to the gene and disease pair, rather than
to one variant: for example the disease epidemiology behind the DAFT, the
gene's molecular mechanism, or which of its transcripts and exons are relevant.
These are collected records in the bundle's `evidence` section. Records name
the gene and other concepts by pointer, so one gene concept serves every record
that refers to it.

The concept-type page, [`Gene`](../../explore/blocks/concepts/Gene.md), shows
the shape the practice bundles use and what points to it.

## See also

- [Disease (MDE)](disease.md): why the gene alone does not fix the disease.
- [Transcript](transcript.md): the transcript of this gene that the predictive
  evidence is read against.
- [`Gene` concept type](../../explore/blocks/concepts/Gene.md)
