A `CLN` line combines the clinical observations: evidence from individuals who carry the VBC, whether they are affected by the MDE or not, and from studies that compare cases with controls.

It holds five child lines:

- `CLN_AFF`, affected probands carrying the VBC;
- `CLN_UAF`, unrelated unaffected carriers (one per family) within the age range of the penetrance estimate;
- `CLN_ALT`, probands whose disease is explained by another P/LP variant;
- `CLN_DNV`, affected individuals in whom the VBC occurred de novo;
- `CLN_CCS`, case-control studies.

`CLN` can count either way: `CLN_AFF` and `CLN_DNV` usually support pathogenicity, while `CLN_UAF` and `CLN_ALT` count against it. Several children can be NA by design. `CLN_AFF` and `CLN_DNV` are NA when `POP_FRQ` shows the VBC is too common, and when `CLN_CCS` scores positive points, the other `CLN` codes except `CLN_DNV` are NA. `CLN` is the sum of its children, with no cap. A child is ND when no observations of that kind were found, which is common for a variant seen in few patients.
