The transcript the predictive and functional (`PFD`) evidence is read against, usually the gene's MANE Select transcript. It fills the Proposition's `transcriptQualifier` slot.

Much of the predictive evidence depends on it: whether a variant is predicted to cause nonsense-mediated decay, how much of the protein is lost, and which exon the variant falls in and whether that exon is relevant to the disease. Read against a different transcript, the same variant can have a different predicted effect.

`transcriptQualifier` is not part of VA-Spec 1.1.0. It is proposed for the next version of `VariantPathogenicityProposition`. Until then the bundles carry it in the Proposition and the bundle validator sets it aside before checking the `Statement` against the VA-Spec schema. If the upstream name or shape changes, the bundle format changes with it.

The concept is a GKS `MappableConcept` in the bundle's `concepts` section, keyed by its id:

- `conceptType` — `Transcript`;
- `primaryCoding` — the RefSeq accession (`NM_…`), version included, as both `system` and `code`;
- `name` — when the bundle gives one.

**What refers to it.** The Proposition's `transcriptQualifier` points to it. The `PFD` codes read transcript-dependent values from data items on their own lines, such as `proteinConsequencePrediction` and `transcriptRelevance`, whose `maneStatus` records whether the transcript assessed is MANE Select. A predictor result records the transcript it was made against in its own `transcriptVariationContext`.
