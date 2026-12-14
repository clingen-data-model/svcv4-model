An `inSilicoPrediction` records the score an in-silico predictor gives the
VBC: a tool that estimates from sequence conservation, protein structure and
other features how likely an amino-acid change is to be damaging. For a
missense or other coding change without functional data, the prediction is
the first step of the predictive evidence, and the Standards give it more
weight than earlier versions did.

- `predictor` — the tool used. The code does not name a tool; the predictor is
  chosen from those the Standards accept, and each has its own calibrated
  bands.
- `score` — the tool's raw score for the VBC, as the tool reports it.
- `sourceRecords` — the predictor result the score was read from, a
  `ComputationalVariantFunctionalImpactAnalysisResult` record in the bundle's
  `evidence` section.

The curator records the score; the rule reads it against the chosen tool's
bands to give the initial predictive result. It is read by
`MIS_PRD_INIT_INSILICO`, and by `CDS_PRD_INIT` on the in-frame indel path,
which uses an in-frame indel predictor. The initial result is
then adjusted by the exon-relevance code of the family (`MIS_PRD_EXON_REL`,
`CDS_PRD_EXON_REL`), which reads `transcriptRelevance`, so a strong prediction
in an exon that is not relevant to the disease counts for less.

Scores are read from the predictor's published scores or by running the tool,
against the transcript in the Proposition's `transcriptQualifier`. A score is
taken from one predictor; scores from several tools are not added together.
When no score is available, the field is left out.
