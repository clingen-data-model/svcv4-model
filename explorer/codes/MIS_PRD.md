A `MIS_PRD` line is the predictive evidence for a missense VBC: the initial prediction from one in-silico predictor, scaled by exon relevance.

It holds two child lines:

- `MIS_PRD_INIT_INSILICO`: the initial points from the chosen predictor;
- `MIS_PRD_EXON_REL`: the exon-relevance factor that scales those points.

Unlike the other families, the missense prediction is not adjusted for molecular mechanism or gated on gene-disease validity: missense predictors already capture both loss- and gain-of-function effects, so only exon relevance applies. The rule caps the result.

Only positive (pathogenic-leaning) initial points are scaled; benign-leaning points pass through as they are. Compare the `MIS_PRD` score with the score on `MIS_PRD_INIT_INSILICO` to see what exon relevance changed. This line feeds `MIS_PRD_FXN`, where it is combined with the functional evidence.
