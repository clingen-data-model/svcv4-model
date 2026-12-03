A `MIS_PRD_FXN` line holds the combined value of the missense predictive evidence and the missense functional evidence, under a combination cap. In the SVCv4 Standards this combination has no evidence code of its own: the combined value is held until the informative-variant step, and the separate values are recorded as well. The registry gives it a code so that the held value has its own line; the registry flags it as provisional.

It holds two child lines: `MIS_PRD` (the prediction, scaled by exon relevance) and `MIS_FXN` (functional assays). The rule sets the cap.

Read the combined score against the two child scores: when the cap applies, the combined value is less than their sum. When `MIS_FXN` is ND (no functional data found), the combined value rests on the prediction alone. The parent `MIS` then adds `MIS_INF` to this value.
