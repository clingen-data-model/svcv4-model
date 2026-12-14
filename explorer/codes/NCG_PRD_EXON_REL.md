An `NCG_PRD_EXON_REL` line holds the mechanism and relevance matrix for a VBC in a non-coding RNA gene: the fraction of the initial points carried forward. Its output is a factor, not points: it scales the score on the `NCG_PRD_INIT` line, and the result is what `NCG_PRD` carries.

It crosses two things: whether the altered exon is in all, most or few of the gene's disease-relevant transcripts, and how well established loss of the RNA's function is as the disease mechanism. It reads the score on the `NCG_PRD_INIT` line, and the relevance tier and mechanism level on `transcriptRelevance`.

The rule sets the factor for each cell. It applies to positive initial points only. A whole-gene deletion of an RNA gene is not scored here; it goes to `NUL`, where only the mechanism part applies. The code is provisional, and no practice variant reaches it.
