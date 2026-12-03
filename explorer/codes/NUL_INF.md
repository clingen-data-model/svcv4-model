A `NUL_INF` line holds the informative-variant evidence for a null VBC: other classified variants that inform its classification. The pathway overview describes the characteristic informative variant as a distinct P/LP loss-of-function variant in the same exon, which must not rest on the same predictive-only evidence as the VBC. Which variants are eligible differs by the branch that led to `NUL`:

- nonsense and frameshift with NMD: a premature stop in the same exon with the same NMD prediction;
- non-stop decay (frameshift, stop-lost): a variant producing a termination codon downstream of the polyA site;
- start-lost: distinct variants at the nucleotides of the start codon;
- exon deletion: variants deleting a similar region (another whole-gene deletion for a whole-gene VBC), or a premature stop in the same exon on the NMD branches;
- exon duplication: variants duplicating a similar region.

It reads the `informativeVariant` data item: the `variant`, its `classification`, and its `reviewStatus`, a gate that admits only classifications with the review level the rule requires. The registry currently lists the same paths as `MIS_INF`, including the amino-acid and Grantham fields; for the null family its scoring groups are provisional placeholders, a clinically significant group and a not-significant group, that the null pathway's own groups are to replace.

Only distinct variants count: one variant seen many times counts once. An informative variant classified as uncertain adds nothing. The line is ND when no informative variants were found. These points are not scaled by exon relevance; the rule sets the points and the cap; see Rules as documented.
