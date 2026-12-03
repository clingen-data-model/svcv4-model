A `splicePrediction` records what an in-silico splice predictor says about the
VBC: whether it is likely to disrupt a splice site or create a new one. Many
variants act through splicing rather than through the amino acid they change,
including intronic and synonymous variants and some missense variants. The
prediction is the first step of the splice family's predictive evidence and
is read by `SPL_PRD_INIT_SPLICE`.

- `predictor` — the tool used, such as SpliceAI or Pangolin.
- `scores` — the tool's scores for the VBC. Their keys differ by predictor:
  SpliceAI, for example, gives separate scores for gain and loss of an
  acceptor site and of a donor site, with the position of each. The rule
  reads them against the predictor's calibrated bands.
- `sourceRecords` — the predictor result the scores were read from, a
  `ComputationalVariantFunctionalImpactAnalysisResult` record.

The curator records the scores and, where a splice effect is predicted,
judges what the altered transcript would do: skip an exon, keep part of an
intron, shift the reading frame. That consequence is recorded in
`proteinConsequencePrediction`, and the splice family's exon-relevance code
(`SPL_PRD_EXON_REL`) adjusts the result by `transcriptRelevance`. When an RNA
assay is available, its result is recorded in `spliceAssayResult` and read
by `SPL_SPA`.

Scores are read from the predictor's published scores or by running the tool,
against the transcript in the Proposition's `transcriptQualifier`. When no
score is available, the field is left out.
