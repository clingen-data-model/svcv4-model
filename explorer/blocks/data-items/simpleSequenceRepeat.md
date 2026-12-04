A `simpleSequenceRepeat` records an in-frame indel that adds or removes whole
units of a short tandem repeat in the coding sequence. Such a change is read
apart from other in-frame indels: what matters is whether the disease is known
to be tied to the length of the repeat, and whether lengths like the VBC's are
seen in people without it. It sits on the `CDS_PRD_INIT` line, where the
inputs for the coding-sequence family's initial prediction are recorded.

- `workflowPath` — the branch of the in-frame indel workflow taken, in words.
- `repeatUnit` — the repeated sequence.
- `referenceRepeatUnits`, `vbcRepeatUnits` — how many units the reference
  holds and how many the VBC's allele holds.
- `knownRepeatLengthAssociation` — whether the disease is known to be
  associated with the length of this repeat.
- `polymorphicInControls` — whether the repeat varies in length among people
  in population data.
- `sourceRecords` — the `repeatAlleleRecord` that lists the repeat lengths
  seen in a population database.

The record keeps the observed lengths; the data item holds the curator's
reading of them. Other lengths of the same repeat that have been classified
are recorded as `informativeVariant` data items under `CDS_INF`, which cite
the same record. Fields the curator did not establish are left out.
