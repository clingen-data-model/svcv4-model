An `NCG_PRD_INIT` line holds the initial predictive points for a VBC in a non-coding RNA gene. There are two rows, and the first that applies sets the points: the VBC alters a critical motif, structure or region of the RNA that experiments implicate in the disease mechanism, such as the seed region of a microRNA or a stem-loop of a small nuclear RNA; or the region's role is unknown or uncertain, which gives no points. There is no predictor row. The rule sets the points.

The motif or structure, and the experiment that implicates it, are recorded in a `criticalRegion` data item, whose `kind` gives the row, as for the coding families; no practice bundle carries one for this code. Because the region already sets these points, a variant counted under `NCG_INF` only for sharing it would count the same fact twice.

These are initial points: `PRD_MECH_EXON_REL` scales them, and `NCG_PRD` carries the result. The code is provisional, and no practice variant reaches it.
