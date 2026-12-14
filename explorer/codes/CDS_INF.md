A `CDS_INF` line stands for informative variants: variants other than the VBC, classified for the same MDE, that inform its classification. For `CDS` what counts as informative depends on how the VBC reached the family. The workflow pages give these eligibility rules:

- in-frame indels in a simple sequence repeat: a shorter repeat length for pathogenic informative variants, a longer one for benign;
- other in-frame indels, including small in-frame duplications: an effect the same as or less damaging than the VBC's for pathogenic, the same or more damaging for benign;
- exon deletions: a variant deleting a similarly altered or removed region;
- exon duplications: variants duplicating a similar region, with an effect no more damaging than the VBC's for pathogenic, no less damaging for benign;
- nonsense and frameshift: a P/LP premature stop between the VBC and the alternative start (rescue branch) or downstream of the VBC (no-NMD branch);
- extensions (frameshift or stop-lost): variants with an equivalent protein extension;
- start-lost: distinct variants within the start codon.

Each eligible variant is placed in one of three case types: `CDS_INF_PLP` (P and LP variants), `CDS_INF_VUS` (variants of uncertain significance, which earn nothing) and `CDS_INF_BLB` (B and LB variants). The case-type lines read the `informativeVariant` data item (`variant`, `classification` and `reviewStatus`, a gate). The branch decides which variants are eligible; the counting is the same on every branch. The rule sets the points and cap; see Rules as documented.

Only distinct variants count, each must have reached its classification through evidence other than the VBC's, and an external classification must pass the review-status gate and a circularity check. Informative-variant points are not scaled by exon relevance. Variants of uncertain significance do not move the score, and ND means no eligible informative variants were found. On the proven functional alternative-start and terminal-exon gain branches only benign informative variants count; a P/LP informative variant there is a reason to reconsider the path.
