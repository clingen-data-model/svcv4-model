A `PRD_EXON_REL` line is the second step of the missense prediction: the fraction of the initial points carried forward, by how many of the disease-relevant transcripts contain the exon that carries the VBC. Its output is a factor, not points. It scales the score on the `MIS_PRD_INIT` line, and the result is what `MIS_PRD` carries.

It reads:

- the score on the `MIS_PRD_INIT` line, the points being scaled;
- the `transcriptRelevance` data item: `exonRelevanceTier` (All, Most or Few relevant transcripts); the `maneStatus` of the assessed transcript, a gate (an exon in neither MANE Select nor MANE Plus Clinical takes Few); and two overrides, `exonKnownIrrelevant` (the factor is 0) and `establishedPathogenicInExon` (no reduction).

There is no mechanism part, since the missense predictors already capture mechanism; that is what sets it apart from `PRD_MECH_EXON_REL`. The rule sets the factor for each tier. Only positive initial points are scaled, so for a benign-leaning prediction this line is not applicable. In practice the tier is the value to check.
