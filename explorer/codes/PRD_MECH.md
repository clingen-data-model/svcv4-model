A `PRD_MECH` line is the second step of a predictive line when the VBC takes in the whole gene, so there is no exon to weigh: the fraction of the initial points carried forward, by mechanism alone. Its output is a factor, not points. It scales the score on the `NUL_PRD_INIT` line, and the result is what `NUL_PRD` carries.

It reads the score on the `NUL_PRD_INIT` line, the `mechanismClass` on `transcriptRelevance` (Established, Likely, Suspected, or Uncertain or not consistent), and the `molecularMechanismRecord` evidence record, for its `mechanism` and the gene-disease validity: at Limited or below, the mechanism is treated as Uncertain.

It is used for whole-gene deletions, including the deletion of a whole non-coding RNA gene, which is scored under `NUL`. The rule sets the weight for each mechanism level, and it applies to positive initial points only. The code is provisional, and no practice variant reaches it.
