A `POP` line combines the population evidence about the VBC: what large population databases say about how common it is and whether it is seen in homozygous or hemizygous form.

It holds two child lines:

- `POP_FRQ`, the VBC's filtering allele frequency (FAF) compared with the MDE's disease allele frequency threshold (DAFT);
- `POP_HMZ`, homozygous or hemizygous occurrences of the VBC in a population database.

Both children are benignity-only: they can count against pathogenicity, never for it. A `POP` line is therefore either neutral or `disputes`. For a rare VBC, `POP_FRQ` falls in its band too low to count. The `POP_FRQ` result also matters beyond `POP`: it decides whether the affected-proband and de novo codes under `CLN` apply, so when `POP_FRQ` shows the VBC is too common, expect `CLN_AFF` and `CLN_DNV` to be NA.
