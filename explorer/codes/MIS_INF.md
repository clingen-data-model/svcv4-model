A `MIS_INF` line holds the informative-variant evidence for a missense VBC: other classified variants at the same codon as the VBC, each with a different nucleotide change. (The same nucleotide change as the VBC is case evidence under `CLN_AFF`, not an informative variant.) Each informative variant is placed in one of six case types:

- `MIS_INF_PLP_SAME_AA`: a P/LP variant that predicts the same amino-acid change as the VBC;
- `MIS_INF_PLP_DISTINCT_AA_GRANTHAM_LE`: a P/LP variant that predicts a different amino acid, with a Grantham distance from the wild-type residue no greater than the VBC's;
- `MIS_INF_BLB_DISTINCT_AA_GRANTHAM_GE`: a B/LB variant that predicts a different amino acid, with a Grantham distance no less than the VBC's;
- `MIS_INF_BLB_SAME_AA`: a B/LB variant with the same amino-acid change;
- `MIS_INF_OTHER`: a classified variant that fits none of these, which earns nothing;
- `MIS_INF_MOTIF`: the VBC lies at a residue robustly shown to be critical, such as the glycine of a collagen Gly-X-Y repeat. It counts once, and only when there are no P/LP and no B/LB informative variants.

The case-type lines read the `informativeVariant` DataItem: the `variant`, its `classification`, its `aminoAcid` change (same or different from the VBC), its `granthamDistance` and the VBC's own (`vbcGranthamDistance`), and its `reviewStatus`, a gate that admits only classifications with the review level the rule requires. The motif row reads `criticalRegion.kind`.

Only distinct variants count: one variant seen many times counts once. A classification that rests on the VBC, or an LP reached on predictive evidence alone, does not count, and a variant classified as uncertain earns nothing. Only variants that act through the amino-acid change count here; one that acts through splicing counts under `SPL_INF`. With no qualifying variants and no motif, the line is ND. These points are not scaled by exon relevance; the rule sets the points for each case type and the cap.
