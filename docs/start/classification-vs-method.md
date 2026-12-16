# Classification vs Method model

Three groups make SVCv4 work. Keeping their roles clear explains what this site
does and does not cover.

| Role | Who | What they own |
|---|---|---|
| **The Standards** | **ACMG/AMP/CAP/ClinGen SVCv4 Working Group** | The SVCv4 Summary Table, evidence concepts and codes, workflows and scoring approach. The framework itself: authoritative, though not yet finalized and still changing to varying degrees. |
| **The Classification Model** | **SVCv4 Standards data-modeling team** (this project; a ClinGen Data Platform WG offshoot) | A standard data model for SVCv4 classification data: its structure, codes and uses. **Not the author of the Standards.** |
| **The Method Model** | Not yet built | The methods and rules that evaluate captured evidence and produce scores. ClinGen's Criteria Specification (CSpec) is one early implementer of these methods. |

This project works **in coordination with** the SVCv4 Working Group. It does
not define the framework, and it does not define the scoring rules. See
[Credits](../reference/credits.md) for the people in each group.

## Two models

| Model | What it represents | Status |
|---|---|---|
| **Classification Model** | The shape of an SVCv4 classification: the `Statement`, its `Proposition`, the evidence lines and the data items and records beneath them. *What* a classification is and what it carries. | Published on this site, as a draft VA-Spec community profile. |
| **Method Model** | The methods and rules that **evaluate** the data items a classification carries and **produce the score** of each line: point tables, ranges, caps and the arithmetic that combines lines. *How* each score is reached. | Not yet built. CSpec is one early implementer. |

This site covers **only the Classification Model**. Its output aligns with the
**GA4GH GKS VA-Spec SVCv4 community profile** (see
[VA-Spec community profile](../reference/va-spec-profile.md)).

## Where the two meet: `specifiedBy`

Every evidence line, and the `Statement` at the top, carries a `specifiedBy`
`Method`. It names the method that produced the line's score:

| Field | Holds | Example |
|---|---|---|
| `id` | the method id, `svcv4:<CODE>:4.0` | `svcv4:CLN_AFF:4.0` |
| `name` | the code | `CLN_AFF` |
| `description` | a readable name | Affected, Unrelated Observations |
| `methodType` | the pattern the rule follows (the names are not yet settled) | shown on each code page |

The Classification Model **names** a method; the Method Model **defines** what
it does. Each code page on this site names the pattern and does not restate the
rule. Point tables, thresholds, ranges, multipliers and caps are not on the
code and building-block pages; they are collected under Reference › Rules as
documented.

A line that carries no score is coded instead: **ND** (no data), **NA** (not
applicable) or **NE** (not evaluated), as an `evidenceOutcome` in the `SVCv4`
coding system. A scored
line carries no `evidenceOutcome`. Its `name` is its code with its score, such
as `CLN_AFF_MONO_CONS_EXCL(0.5)`; it is a label, and the score and direction
carry the result.

## The data flow

```text
                                  Classification Model
                                  ┌─────────────────────────────┐
  curator captures ──evidence──▶  │  data items and records     │
  evidence                        │  (inputs to the methods)    │
                                  └────────────┬────────────────┘
                                               │  provided to
                                               ▼
                                     Method Model: methods and rules
                                               │
                                  ┌────────────▼────────────────┐
                                  │  Evidence line (result)     │
                                  │   - specifiedBy (method id) │
                                  │   - data items used         │
                                  │   - score, or ND / NA / NE  │
                                  └─────────────────────────────┘
                                  Classification Model
```

The Classification Model carries both the **inputs** (the data items on each
leaf line and the records they point to) and the **outputs** (evidence lines
that record the method, the evidence used and the score produced). The
methods sit in between.

## What this means for readers

- To learn what a classification contains, or to build a tool that produces or
  reads one, use this site.
- To learn how many points a piece of evidence is worth, use the SVCv4
  Standards and, once published, the Method Model. Pending that, the
  [Rules as documented](../reference/rules/index.md) pages give the rules as the
  SVCv4 drafts document them.
- Where this site and the Standards differ, the Standards are the
  authoritative source.

## See also

- [What this is](index.md)
- [The problem](the-problem.md): the levels of detail a classification can
  carry.
- [VA-Spec community profile](../reference/va-spec-profile.md): how VA-Spec
  and SVCv4 are layered.
