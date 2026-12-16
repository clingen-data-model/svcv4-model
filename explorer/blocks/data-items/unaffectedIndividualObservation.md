An `unaffectedIndividualObservation` records one person who carries the VBC
but does not have the MDE, for `CLN_UAF`: unrelated individuals, one per
family. A pathogenic variant for a highly
penetrant disease is not expected in people old enough to have shown it, so
such a person counts against pathogenicity. How much depends on penetrance at
the person's age and on how they carry the variant.

- `case` — a pointer to the individual's `CaseObservation` record.
- `ageMatchedPenetrance` — how penetrant the disease is by the person's age:
  whether they are old enough, for this condition's penetrance estimate, for
  being unaffected to mean something. The curator places it as near
  complete, high, or low or unknown.
- `phenotypeSpecificity` — how the person's findings, if any, relate to the
  MDE, which bears on whether they are truly unaffected.
- `zygosity` — how the person carries the VBC: heterozygous, homozygous or
  hemizygous.
- `secondAlleleFound` — for a recessive or X-linked MDE in a heterozygous
  person, whether a pathogenic or likely pathogenic variant was confirmed in
  trans with the VBC.
- `notCountedReason` — why a recorded observation does not count, kept
  rather than dropping the observation.
- `sourceRecords` — the case record, and the `epidemiologyRecord` that holds
  the penetrance estimate.

These judgments choose the case type, named by how the person carries the VBC
and by the penetrance band: `DOM` for a dominant MDE, `HOM` for a homozygous
or hemizygous carrier, and `TRANSP` or `TRANSLP` for a carrier with a
pathogenic or a likely pathogenic variant confirmed in trans, each at `NEAR`,
`HIGH` or `LOW` penetrance (for example `CLN_UAF_DOM_NEAR`).
`CLN_UAF_NON` holds a heterozygous carrier of a recessive or X-linked MDE with
no confirmed second variant. The number of observations on a case-type line
is its count of cases.

Cases come from published families and clinical laboratory data.
Unaffected relatives within a studied family are recorded in
`segregationObservation` instead. Fields the curator did not find or report
are left out.
