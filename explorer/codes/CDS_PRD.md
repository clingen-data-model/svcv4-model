A `CDS_PRD` line stands for the predictive evidence about a coding-sequence VBC: initial points from the table that fits how the VBC reached `CDS`, scaled by the molecular mechanism and the relevance of the VBC's exon.

It holds two child lines:

- `CDS_PRD_INIT`: the initial points, from the first row of the branch's table that applies: the fraction of protein lost or altered, a critical domain lost, a protein extension, a downstream alternative start codon, a simple sequence repeat, or an in-frame indel predictor;
- `PRD_MECH_EXON_REL`: the adjuster that scales the initial points.

The table used differs by variant type and branch.

Read the score as the value after scaling. The adjustment applies to positive initial points only, so a negative initial value passes through unchanged. The workflow pages note branches where the mechanism and exon adjustment is not applied: in-frame indels in a simple sequence repeat, a proven functional alternative start, and a whole-gene duplication. A duplication with a breakpoint outside the CDS has no table: the analyst assigns its codes and points. ND means no predictive data were found; the whole-gene duplication branch codes `CDS_PRD` NA.
