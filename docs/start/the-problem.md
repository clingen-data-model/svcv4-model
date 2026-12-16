# The problem

SVCv4 is points-based: each line of evidence carries a code and a score, and
the scores combine into a final classification. A classification can be shared
at very different levels of detail. At one end is the conclusion alone: this
variant, this condition, this class, this score. At the other is every line of
evidence, every curated value and the record each value came from.

Producers share at different depths today, in different shapes. A consumer then
cannot tell what was looked at, compare two classifications line by line, or
check how a score was reached. This model gives one shape that holds every
depth, so a summary-level classification and a fully evidence-based one are
the same structure with more or fewer layers filled in.

## Why structure the evidence

The cornerstone of SVCv4, and of this model, is **showing your work with
structured evidence**. A classification is a conclusion *plus* the evidence and
reasoning behind it, captured so that people and software can see, check and
reuse it.

- **Reproducible.** When the evidence behind a score is captured explicitly,
  another curator or system can follow how the classification was reached.
- **Computable.** The points come from evidence evaluated by workflows.
  Capturing that evidence in a common structure lets the scoring be applied
  consistently.
- **Shareable.** Structured evidence moves between tools and organizations
  without losing meaning.

## The same classification at increasing depth

Each rung adds a layer to the same `Statement`. Nothing on a lower rung changes
when a higher one is added.

| Rung | Adds | A reader can answer |
|---|---|---|
| 0 | `Statement`: proposition, classification, score, `specifiedBy` `svcv4:SVCV4:4.0` | What was concluded, about which variant and condition, by which specification? |
| 1 | `HOD` and `PFD` lines | How much came from human observations vs predictive and functional data? |
| 2 | family and code lines down to the leaf lines | Which codes contributed, and which were ND / NA / NE? |
| 3 | `DataItem`s on the leaf lines | What curated values was each leaf judged on? |
| 4 | collected records in `evidence`, reached by `sourceRecords` | Where did each value come from? |

A sketch of one classification with every rung filled in (values in angle
brackets are placeholders):

```text
Statement  specifiedBy svcv4:SVCV4:4.0           rung 0
│  proposition: <variant> · isCausalFor · <condition> · <MOI>
│  classification: <class>   score: <points>
├─ HOD                                           rung 1
│  ├─ POP                                        rung 2
│  │  └─ POP_FRQ  (leaf)
│  │     ├─ DataItem alleleFrequency             rung 3
│  │     │    sourceRecords → #/evidence/<gnomAD record>   rung 4
│  │     └─ DataItem daft
│  │          sourceRecords → #/evidence/<epidemiology record>
│  └─ CLN
│     └─ CLN_AFF  (leaf) …
└─ PFD
   └─ NUL …
```

- **Rung 0** is a summary-level classification: the `Statement` with its
  proposition (the variant, the condition and qualifiers such as mode of
  inheritance), the class, the total score and the specification it was made
  under.
- **Rung 1** splits the total between the two top-level categories of the
  Summary Table.
- **Rung 2** fills in the code tree: each family (`POP`, `CLN`, `LOC`, `NUL`,
  `MIS`, …) and each code down to the leaf codes, with a score or an ND / NA / NE
  outcome on each line.
- **Rung 3** adds the curated values each leaf line was judged on, as
  `DataItem`s: an allele frequency, a phenotype match, a functional assay
  result.
- **Rung 4** adds the collected records those values came from (a population
  database result, a case observation, a functional study), held once in the
  bundle's `evidence` section and pointed to from the data items.

This page describes the rungs. It does not say which of them make a valid
SVCv4 classification under the profile; that is an open question.

## Why the full tree matters

Codes in SVCv4 depend on one another. Mode of inheritance selects which table a
clinical-observation code is read against. The result of the population
frequency code can gate other codes. Where related evidence could be counted
twice, a parent line may cap what its children contribute.

With only the summary, none of this is visible. With the full tree, a reader
or a tool can:

- trace each dependency between codes, line by line;
- re-check each score against the lines and data items beneath it;
- tell a code that was looked at and found to have no data (ND) or not to
  apply (NA) from one that was never considered;
- follow each value back to the record it came from.

This model records **what rolled up into what** and the data underneath. It
does not implement the roll-up arithmetic or the caps; those are the methods
and rules (see [Classification vs Method model](classification-vs-method.md)).

## Next

- [SVCv4 Standards in brief](svcv4-in-brief.md) for the points, codes and the
  Summary Table.
- The [code map](../explore/map.md) to see the full tree.
