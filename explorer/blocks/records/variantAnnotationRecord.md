An Ensembl VEP annotation of a VBC: its variant class and its consequence on each transcript annotated. Every other step of the predictive evidence starts from what the variant does to the transcript, so a classification needs the annotation it was read from.

The record is a plain VA-Spec `DataItem` with `name` `variantAnnotationRecord`. It belongs to one variant. Its `value` holds:

- `variant` — a pointer to the VBC in the bundle's `variants` section; `assembly` and `hgvsg`, the reference assembly and genomic HGVS expression; and `input`, the span annotated, when the VBC is annotated as a structural variant;
- `variantClass` — the variant class, as a Sequence Ontology term;
- `transcriptConsequences` — for each transcript annotated: the transcript and its RefSeq match, its MANE status, the gene and biotype; the consequence terms and VEP's impact; the HGVS names, the exon or intron and the positions in the coding sequence and protein; the codons and amino acids; and, where they apply, `predictedProtein`, `splicing`, `nmd` (whether nonsense-mediated decay is predicted, with the premature stop codon and its exon) and `nonStopDecay` (for a lost stop codon, the new stop and the extension beyond the native one).

Fields VEP does not give for a variant are left out.

**Where it comes from.** Ensembl VEP; `specifiedBy` names the method.

**What points to it.** Every bundle's `variantConsequence` data item, on the `PFD` line, lists this record in `sourceRecords`. The `proteinConsequencePrediction` data item on the initial-prediction lines (`CDS_PRD_INIT`, `NUL_PRD_INIT`, `SPL_PRD_INIT`) cites it too.
