A `NUL_PRD_INIT_ALT_START_FXN` line stands for functional data showing that protein made from a downstream in-frame alternative start codon still works. It is one part of the initial prediction for `NUL_PRD`. The start-lost and exon-deletion workflow pages treat a VBC upstream of a start whose protein is shown to be functional in an in-vitro assay as likely benign.

It holds the `proteinConsequencePrediction` data item, at `alternativeStart`: `functional` (whether the protein from the alternative start retains function compared with the full-length protein) and `candidateBlockingVariants` (P/LP variants that introduce a premature stop between the normal start and the alternative start, which are evidence that rescue is unlikely).

In the practice bundles this evidence appears on one NUL_PRD_INIT line. The workflow pages place a proven functional alternative start on a `CDS` branch, not a null one. The rule sets the points; see Rules as documented.
