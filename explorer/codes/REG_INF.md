A `REG_INF` line holds the informative-variant evidence for a regulatory VBC: other variants, classified P/LP or B/LB for the same MDE, that act through the same mechanism. Being in the same element is not enough. A P/LP variant counts when it affects the same binding site or motif with the same or a smaller effect, and a B/LB variant when its effect is the same or larger. For a new upstream start codon, the informative variant must create the same kind of reading frame.

It holds `informativeVariant` data items, one per variant, with its `classification`. Only distinct variants count, each classification must be trustworthy and must not rest on the VBC, and a VUS adds nothing.

The line is ND when no informative variant was found. Its points are added after the matrix and are not scaled by it; the rule sets the points and the cap. The code is provisional, and no practice variant reaches it.
