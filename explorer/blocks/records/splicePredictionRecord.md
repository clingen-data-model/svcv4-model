A splice predictor's output for a VBC, as reported: each predicted splicing event and the RNA and protein change that would follow. The splice family's predictive evidence starts from such scores, so a classification needs them and the tool they came from.

The record is a plain VA-Spec `DataItem` with `name` `splicePredictionRecord`. It belongs to one variant. Its `value` holds:

- `variant` and `transcript` — the variant, a pointer into the bundle's `variants` section, and the transcript the changes are given on;
- `events` — each predicted event, such as the loss or gain of an acceptor, with the site and the predictor's scores for the reference and the alternative allele;
- `predictedRna` and `predictedProtein` — the RNA change and protein change the events imply;
- `ptcExon` — the exon in which a premature stop codon would fall.

**Where it comes from.** A splice predictor, named in `specifiedBy`, or a source that reports its output.

**What points to it.** The `splicePrediction` data item on an `SPL_PRD_INIT` line lists this record in `sourceRecords`, and holds the scores the curator reads. The `proteinConsequencePrediction` data item on the same line cites it for the predicted consequence, and the `variantConsequence` data item on the `PFD` line for `spliceImpactPredicted`.
