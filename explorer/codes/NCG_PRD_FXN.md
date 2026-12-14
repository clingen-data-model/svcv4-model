An `NCG_PRD_FXN` line holds the combined value of the non-coding gene predictive evidence and the non-coding gene functional evidence, under a combination cap. As in the other families, the Standards give this held value no evidence code of its own; the registry gives it a code so that it has its own line.

It holds two child lines: `NCG_PRD` (the initial points, scaled by the mechanism and relevance matrix) and `NCG_FXN` (functional assays). The rule sets the cap.

Compare this line's score with the sum of its two children: when they differ, the cap has applied. When `NCG_FXN` is ND or NA, the combined value rests on the prediction alone. This line, not its children, is what `NCG` counts alongside `NCG_INF`. The code is provisional, and no practice variant reaches it.
