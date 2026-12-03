A `MIS` line is the missense family total under `PFD`: the evidence that a single amino-acid change in the VBC affects the protein. It brings together the predictive, functional and informative-variant evidence for that amino-acid change.

It holds two child lines:

- `MIS_PRD_FXN`: the predictive and functional evidence, combined under a combination cap;
- `MIS_INF`: other classified variants at the same codon as the VBC.

The rule adds the two and caps the family total; the rule sets the cap.

A missense VBC is also assessed for an effect on splicing, under `SPL`. Both assessments are kept, and the higher of the two totals is applied; when the splice total is negative, or the two are equal, the amino-acid path (`MIS`) applies. When reading a missense bundle, check which of `MIS` and `SPL` the `PFD` line counts. A line that was assessed but is not counted by its parent carries the `svcv4Contributing` extension set to `false`.
