ClinGen's dosage sensitivity curation of a gene: whether losing one copy of the gene is known to cause disease. Haploinsufficiency is gene-level evidence that loss of function causes disease, which the curator weighs when judging exon relevance and functional results.

The record is a plain VA-Spec `DataItem` with `name` `dosageSensitivityRecord`. It belongs to the gene, so one record serves every variant in it. Its `value` holds:

- `gene` — the gene curated;
- `condition` — the disease the curation names, when it names one; it need not be the MDE;
- `haploinsufficiency` — ClinGen's haploinsufficiency rating and its wording;
- `supportingPublications` — the publications ClinGen cites.

**Where it comes from.** ClinGen's Dosage Sensitivity curation list; `specifiedBy` names the curation, `contributions` records when it was evaluated, and `reportedIn` links the ClinGen page.

**What points to it.** The `transcriptRelevance` data item on the exon-relevance lines (`NUL_PRD_EXON_REL`, `CDS_PRD_EXON_REL`, `SPL_PRD_EXON_REL`) lists this record in `sourceRecords`, as does the `functionalAssayResult` data item on some `MIS_FXN` lines.
