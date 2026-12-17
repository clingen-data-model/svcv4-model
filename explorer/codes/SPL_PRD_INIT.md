An `SPL_PRD_INIT` line holds the initial predictive points for a splice VBC: the starting value before exon relevance is applied. A calibrated splice predictor, such as SpliceAI or Pangolin, sorts the VBC as likely, uncertain or unlikely to affect splicing, and for a likely effect the predicted product (a frameshift with NMD, a frameshift without NMD, or no frameshift) selects the splice path. The predictor is chosen in advance and used consistently; a second tool may be recorded but does not set the path.

The path sets the points. On the NMD, uncertain and unlikely paths they are a fixed value. On the frameshift-without-NMD and no-frameshift paths they come from a table read top to bottom, and the first row that applies sets them: how much of the protein the altered transcript removes or changes, or how much of a critical region it alters, with the region's link to the disease mechanism. On the no-frameshift path, small in-frame changes are decided by an in-frame predictor. The rule sets the points for each path and row.

It holds these data items:

- `splicePrediction`, one per tool: the `predictor`, its `version`, its `scores`, whose keys differ by predictor, and the `predictedOutcome` (likely, indeterminate or unlikely, or for a likely effect the predicted product), which picks the path;
- `proteinConsequencePrediction`: `workflowPath` (the splice path), the `predictedSpliceProduct`, `nmdPredicted` and the stop's distance to the last exon-exon junction (`ptcDistanceToLastJunction`), the fraction of protein altered, and how the change meets a critical domain or a region with some evidence in the disease (`criticalDomainImpact`: entire, portion, some evidence or unknown);
- `inSilicoPrediction`, on the in-frame rows: the in-frame indel `predictor`, its `score`, its `band` (damaging, indeterminate or benign) and, for a calibrated tool, its `calibration`;
- `criticalRegion`, when a critical region is used: the region and the evidence tying it to the mechanism (`mechanismEvidence`).

A high score with an unclear consequence, such as near-equal loss and gain predictions, is treated as uncertain. Positive points from this line are then scaled by `PRD_MECH_EXON_REL`; on the uncertain and unlikely paths the scaling is not used. The registry marks this code as provisional.
