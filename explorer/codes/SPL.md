An `SPL` line holds the splice family's assessment of the VBC: the evidence that the variant disrupts normal splicing of the transcript. A VBC reaches it as a canonical splice variant (the essential donor and acceptor dinucleotides), as an intronic or synonymous variant assessed for its splicing potential, or as a missense variant, whose splice effect is assessed alongside its amino-acid effect. Each follows one of five splice paths, chosen by the predicted splice consequence: predicted NMD, frameshift without NMD, no frameshift, uncertain, or unlikely.

The line combines two child lines:

- `SPL_PRD_SPA_FXN`: the splice prediction, splice assay and functional evidence, held under a combination cap;
- `SPL_INF`: informative variants, which sit beside that cap rather than under it.

The `SPL` score is the capped family total, and its range depends on the splice path; the rule sets the cap. A scored `SPL` line carries a direction and a score. For a VBC routed to another family, `SPL` does not apply. For a missense VBC, both the amino-acid (`MIS`) and splice totals are worked out: the higher of the two totals applies; a negative splice total or a tie keeps `MIS`. An `SPL` line there may be assessed but not selected: `PFD`'s `evidenceOutcome` names the family it selected, and the `SPL` line is still shown, with its own score. In practice, read the splice path first, then the two child lines.
