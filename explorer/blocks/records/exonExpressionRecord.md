How much of a gene's expression, tissue by tissue, comes from transcripts that include the VBC's exon. An exon little used in the tissues the disease affects may not matter for it, so expression is one of the inputs to the judgment of exon relevance.

The record is a plain VA-Spec `DataItem` with `name` `exonExpressionRecord`. Its `value` holds:

- `gene` — the gene;
- `exon` — the exon: the transcript it is numbered on, its number and its genomic start and end;
- `pext` — the exon's pext score, the share of the gene's expression from transcripts that include it, as a mean and for each tissue reported;
- `maneExonsPext` and `neighbouringExons` — the same measure for the MANE Select coding exons or for nearby exons, for comparison;
- `transcriptExpression` — the expression of individual transcripts by tissue, and whether each contains the exon;
- `repeatOverlap` — a repeat element the exon overlaps, when it overlaps one.

**Where it comes from.** gnomAD's pext measure, read from the gnomAD browser; `specifiedBy` names pext and `reportedIn` the source.

**What points to it.** The `transcriptRelevance` data item on the exon-relevance lines (`MIS_PRD_EXON_REL`, `NUL_PRD_EXON_REL`, `SPL_PRD_EXON_REL`) lists this record in `sourceRecords`. The record keeps the measurements; the relevance tier the curator reads from them sits on the data item.
