A `PFD` line is the second top line of the classification. It carries the predictive and functional evidence about the VBC's molecular effect, labeled Variant Impact in the Summary Table.

Beneath it sit six families; a bundle carries the family its variant type selects (both `MIS` and `SPL` for a missense VBC).

- `MIS`, a missense VBC (single amino-acid change);
- `NUL`, a null VBC (absent protein);
- `CDS`, a coding-sequence VBC (alteration, elongation or truncation);
- `SPL`, a splice VBC (altered splicing);
- `REG`, a regulatory VBC (a change in gene regulation, in a promoter or UTR);
- `NCG`, a VBC in a non-coding RNA gene.

The `PFD` line reads its own `variantConsequence` data item. Its `entryWorkflows` names the variant type, which selects the family or families, and its gate fields record the facts the variant type's workflow branches on. A missense VBC goes to `MIS`; canonical splice, intronic and synonymous variants go to `SPL`; an in-frame indel goes to `CDS`, and to `SPL` as well when a splice effect is predicted (`spliceImpactPredicted`). Nonsense, frameshift, start-lost, stop-lost, exon-deletion and exon-duplication variants go to `NUL` or `CDS`, by the branch their variant-type workflow takes, such as whether nonsense-mediated decay is predicted (`nmdPredicted`). For a missense VBC, the missense workflow also assesses the splice path: the higher of the two totals applies; a negative splice total or a tie keeps `MIS`. The same rule keeps `CDS` or `SPL` for an in-frame indel. A frameshift whose new stop lies past the native stop is assessed on two paths, the shortened protein (`CDS`) and non-stop decay (`NUL`) or the extension (`CDS`), and the higher applies; the two are never added. An exon duplication with a breakpoint outside the CDS (`bothBreakpointsInCds` false) has no table: the analyst may assign `NUL`, `CDS` or `SPL` codes.

`REG` and `NCG` are provisional. The route map has no regulatory or non-coding gene entry yet, and no practice variant reaches either family. A regulatory VBC that also reaches the coding sequence is to be scored on its coding path and on `REG`, with the higher result kept.

Only the selected family gives the `PFD` score. `PFD`'s `evidenceOutcome` names the family it selected, coded in `SVCv4` (for example `MIS`). A family line it did not select is still shown, with its own score, so the comparison stays visible. So read a `PFD` line by first finding the selected family, then following its prediction, functional and informative-variant lines beneath. The rule sets how each family's parts combine.
