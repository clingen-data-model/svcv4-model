A `criticalRegion` records the curator's determination that the VBC lies in a
critical part of the protein: a residue, motif or domain whose disruption is
known to cause disease. Examples are the glycine of a Gly-X-Y repeat in a
triple-helical collagen, or a cysteine that forms a disulfide bridge. A
variant in such a region is more likely to be damaging, and other variants in
the same region become more informative about it.

It is a judgment about the VBC's position, not about another variant, so it
is recorded once for the VBC and read by more than one code:

- `name` — the residue, motif or domain, as it is known.
- `kind` — what sort of critical region the VBC lies in, such as a single
  residue, a motif or a domain. The informative-variant codes (`MIS_INF`,
  `NUL_INF`, `CDS_INF`, `SPL_INF`) read it to decide whether variants in the
  same region qualify.
- `functionalRoleEstablished` — whether the region's role in the protein's
  function is well established, not only inferred from conservation.
- `mechanismEvidence` — the evidence that altering this region fits the
  disease's molecular mechanism, read by the molecular mechanism codes
  (`NUL_PRD_INIT_MECH_IMP`, `CDS_PRD_INIT_MECH_IMP`,
  `SPL_PRD_INIT_MECH_IMP`).
- `sourceRecords` — the `Statement` records of pathogenic variants in the
  region that support the determination.

Not every conserved domain is critical. A domain that tolerates disruption,
or one present in more than one copy, may not qualify, and the curator weighs
that. Because the in-silico predictors already capture much of the signal of
a critical domain, the curator also guards against counting the same signal
twice.

The determination is curated from the literature on the protein's structure
and function and from the gene's known pathogenic variants. Fields the curator
did not establish are left out.
