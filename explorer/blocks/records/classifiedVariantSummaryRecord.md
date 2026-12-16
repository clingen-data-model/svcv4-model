A summary of the classified variants in part of a gene: how many there are, how they are classified and where they fall. Whether an exon matters for the disease can be judged in part from the classified variants in it, so a classification needs the summary and the query behind it.

The record is a plain VA-Spec `DataItem` with `name` `classifiedVariantSummaryRecord`. It describes a set of variants, not one. Its `value` holds:

- `gene` and `transcript` — the gene, and the transcript the positions are given on;
- `exon` — the exon summarised, when the summary is for one exon;
- `variantTypes` — the kinds of variant counted, such as nonsense and frameshift;
- `variantsByAggregate` and `byRegion` — counts of variants by aggregate classification, for the whole set or for each region of the transcript;
- lists of individual variants of interest, such as `inVbcExon` and `lofInVbcExon`, each with its ClinVar variation, name and aggregate classification, and for some its submissions and submitters;
- `highestReviewStatus` — the highest review status among the submissions counted.

Which lists a record carries depends on the question it answers.

**Where it comes from.** A query of ClinVar classifications in GKS form; `specifiedBy` names the query and `reportedIn` the ClinVar pages.

**What points to it.** The `transcriptRelevance` data item on the exon-relevance lines (`PRD_MECH_EXON_REL`, `PRD_MECH_EXON_REL`) lists this record in `sourceRecords`. A `Statement` record holds one classification of one variant; this record keeps a summary of many.
