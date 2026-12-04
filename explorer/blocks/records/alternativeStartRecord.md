The in-frame ATG codons near the start of a gene's coding sequence. When a VBC removes the normal start codon, whether translation from a downstream start could rescue the protein depends on where those codons lie, so a classification needs them written down.

The record is a plain VA-Spec `DataItem` with `name` `alternativeStartRecord`. It belongs to the gene and transcript, not to one variant. Its `value` holds:

- `gene` and `transcript` — the gene and the transcript read, pointers into the bundle's `concepts` section; `ensembl`, the matching Ensembl transcript;
- `proteinLength` — the length of the protein the transcript encodes;
- `firstCodingExon` — the first coding exon and the codons it holds;
- `inFrameAtg` — each in-frame ATG, with its codon, its position in the coding sequence and the share of the protein lost if translation began there.

**Where it comes from.** The transcript's coding sequence, read from Ensembl; `specifiedBy` names the method.

**What points to it.** The `proteinConsequencePrediction` data item on a `CDS_PRD_INIT` line lists this record in `sourceRecords`. The curator's reading of the candidate starts sits on the data item, under `alternativeStart`, and is read by the alternative-start codes (`CDS_PRD_INIT_ALT_START_IMP`, `CDS_PRD_INIT_ALT_START_FXN`). The `variantConsequence` data item on the `PFD` line cites it too, for `rescuePredicted`.
