A `CDS_PRD_FXN` line stands for the predictive and functional evidence for a coding-sequence VBC taken together: the prediction in `CDS_PRD` plus the functional assays in `CDS_FXN`, held under a combination cap. The variant-type workflow pages call this the held PRD + FXN combined value; here it has a line of its own, so the capped value can be read directly.

It holds two child lines, `CDS_PRD` and `CDS_FXN`. The rule sets the cap, and the workflow pages show that the cap can differ between branches of the same variant type; see Rules as documented.

In practice, compare this line's score with the sum of its two children: when they differ, the cap has applied. Functional data are often absent, so `CDS_FXN` is frequently ND and this line then follows the prediction alone. On the gain-type exon-duplication branches functional data are not considered (`CDS_FXN` is NA). This line, not its children, is what `CDS` counts alongside `CDS_INF`.
