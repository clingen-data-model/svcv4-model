A `deNovoCaseObservation` records one affected individual in whom the VBC
arose de novo: it is present in the proband and absent from both biological
parents. For a dominant or X-linked MDE this is strong support for
pathogenicity, because a new variant appearing in a person with the matching
disease is unlikely to be a coincidence. How strong depends on whether the
parentage was confirmed and how well the phenotype fits.

- `case` — a pointer to the proband's `CaseObservation` record in the
  bundle's `evidence` section.
- `parentageConfirmed` — whether the biological relationship to both parents
  was confirmed, for example by testing, rather than assumed. It separates a
  confirmed de novo observation from an assumed one.
- `phenotypeSpecificity` — how closely the proband's phenotype matches what is
  expected for the MDE: `SPECIFIC`, `CONSISTENT` or `INCONSISTENT`.
- `deNovoRateBand` — the band for how often de novo variants arise in this
  gene or disease, which bears on how surprising one is.
- `vbcRegion` — whether the VBC is in the coding sequence or adjacent intronic
  positions, or outside them. Outside, de novo events are more common and the
  `NONCOD` case types apply.
- `sourceRecords` — the case record the values were taken from.

The judgments of phenotype and parentage choose the case type:
`CLN_DNV_SPEC_CONF` or `CLN_DNV_CONS_CONF` when parentage is confirmed, and
when it is not, one of `CLN_DNV_SPEC_UNCONF_*` or `CLN_DNV_CONS_UNCONF_*`, by
the de novo rate band. A VBC outside the coding sequence and the adjacent
intronic positions goes to `CLN_DNV_NONCOD_CONF` or `CLN_DNV_NONCOD_UNCONF`.
A proband whose phenotype is not consistent with the MDE has no case type
here; it is recorded under `CLN_UAF`. The number of observations on a
case-type line is its count of cases.

Like `CLN_AFF`, `CLN_DNV` reads the `POP_FRQ` result: a variant that is too
common in the population does not gain support from de novo observations. It
also reads the `transcriptRelevance` tier: full points when the VBC's exon is
in all clinically relevant transcripts, half for most, none otherwise. The mode
of inheritance limits the case types: a mitochondrial MDE has none, and an
unconfirmed de novo counts only for a dominant, semidominant or X-linked
dominant MDE, or an X-linked recessive one in a male. The proband's sex is read
from the `CaseObservation` record.

Cases are curated from published reports and clinical laboratory data, often
from trio sequencing. Fields the curator did not find or report are left
out; an unreported parentage check is omitted, not recorded as unconfirmed.
