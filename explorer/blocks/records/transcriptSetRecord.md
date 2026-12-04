A gene's protein-coding transcripts and how each relates to the VBC. A gene can have several transcripts, and an effect on one may not reach the others, so a classification needs the list the curator worked from.

The record is a plain VA-Spec `DataItem` with `name` `transcriptSetRecord`. It belongs to one variant in one gene. Its `value` holds:

- `gene` and `variant` — pointers to the gene, in the bundle's `concepts` section, and to the VBC, in its `variants` section;
- `transcripts` — each protein-coding transcript, with its Ensembl and RefSeq identifiers, its MANE status (`maneSelect`, `manePlusClinical`), its genomic start and end, its exon count and protein length, and how it relates to the VBC: `containsVbc`, the exon or exons the VBC falls in (`vbcExon`, `vbcExons`), `containsPtcExon`, and `translationStartsAtVbcCodon`.

Fields that do not apply to a VBC are left out.

**Where it comes from.** An Ensembl lookup of the gene's transcripts; `specifiedBy` names the method.

**What points to it.** It is cited widely. The `variantConsequence` data item on the `PFD` line, the `transcriptRelevance` data item on the exon-relevance lines (`MIS_PRD_EXON_REL`, `NUL_PRD_EXON_REL`, `CDS_PRD_EXON_REL`, `SPL_PRD_EXON_REL`), and the `proteinConsequencePrediction` data item on the initial-prediction lines (`CDS_PRD_INIT`, `NUL_PRD_INIT`, `SPL_PRD_INIT`) list it in `sourceRecords`. Which transcripts matter for the disease is judged on `transcriptRelevance`, not here.
