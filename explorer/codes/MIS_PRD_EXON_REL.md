A `MIS_PRD_EXON_REL` line is the exon-relevance adjuster for the missense prediction. It scales the initial predictive points by how many of the clinically relevant transcripts contain the exon that carries the VBC. Its output is a multiplier, not points.

It reads:

- the score on the `MIS_PRD_INIT_INSILICO` line, the points being scaled;
- the `transcriptRelevance` DataItem: `exonRelevanceTier` (All, Most or Few relevant transcripts) and the `maneStatus` of the assessed transcript, which acts as a gate.

The registry also lists the mechanism inputs shared by every exon-relevance code (`transcriptRelevance.mechanismClass` and the `molecularMechanismRecord` record). Missense uses no mechanism type, since the predictors already capture mechanism, so those inputs do not apply here.

The rule sets the factor for each tier. Only positive initial points are scaled, so for a benign-leaning prediction this line does not change the result. In practice the tier is the value to check.
