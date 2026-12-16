A `PRD_MECH_EXON_REL` line is the second step of a predictive line in the null, coding-sequence, splice, regulatory and non-coding RNA families: the fraction of the initial points carried forward. Its output is a factor, not points. It scales the score on the `_PRD_INIT` line beside it, and the result is what that family's `_PRD` line carries. The same code is used under `NUL_PRD`, `CDS_PRD`, `SPL_PRD`, `REG_PRD` and `NCG_PRD`.

It crosses two things:

- relevance: whether the VBC's exon is in all, most or few of the disease-relevant transcripts. For a regulatory VBC the exon is the promoter or UTR exon, and other start sites used in the relevant tissue count against it;
- mechanism: how well established it is that the disease mechanism is consistent with the predicted effect of the VBC (Established, Likely, Suspected, or Uncertain or not consistent). The rule has two mechanism types: loss of function, for the null, coding-sequence and splice families, and consistency with the predicted direction of effect, for the regulatory and non-coding RNA families. A VBC predicted to lower expression is weighed against loss of function.

It reads:

- the score on the `_PRD_INIT` line beside it (the points being scaled);
- the `transcriptRelevance` data item: `exonRelevanceTier` (All, Most or Few), `maneStatus` (a gate), `mechanismClass`, and two overrides, `exonKnownIrrelevant` (the relevance fraction is 0) and `establishedPathogenicInExon` (no relevance reduction);
- the `molecularMechanismRecord` evidence record, for its `mechanism` and the gene-disease validity: at Limited or below, the mechanism is treated as Uncertain.

The factor is the relevance fraction times the mechanism weight; the rule sets both. It applies to positive initial points only, so where the initial value is zero or negative this line does not change it. Paths with no second step, such as an in-frame indel in a simple sequence repeat or a proven functional alternative start, record this line as not applicable, with the reason. In practice, check which transcript was assessed (its MANE status), the tier and the mechanism, since a low tier or an uncertain mechanism can remove most or all of the initial points.
