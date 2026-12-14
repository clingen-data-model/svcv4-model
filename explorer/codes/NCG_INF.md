An `NCG_INF` line holds the informative-variant evidence for a VBC in a non-coding RNA gene: other variants, classified P/LP or B/LB for the same MDE, shown to have the same effect. Because the motif or region already set the initial points, a variant counts only when it was shown independently to act the same way, not merely for lying in the same motif or region.

It holds `informativeVariant` data items, one per variant, with its `classification`. Only distinct variants count, each classification must be trustworthy and must not rest on the VBC, and a VUS adds nothing.

The line is ND when no informative variant was found. Its points are added after the matrix and are not scaled by it, and its cap is narrower than in the other families; the rule sets the points and the cap. The code is provisional, and no practice variant reaches it.
