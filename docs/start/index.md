# What this is

This site documents the **SVCv4 Classification Model**: a data model for the
**ACMG/AMP/CAP/ClinGen Sequence Variant Classification v4 (SVCv4)** Standards,
expressed as a **GA4GH GKS VA-Spec community profile**. It gives implementers,
producers and consumers of SVCv4 classifications a standard model and a common
baseline for the structure and meaning of a classification, from a
summary-level classification down to a fully evidence-based one, so that
SVCv4 classifications can be produced, exchanged and read in one shape.

!!! warning "Draft profile"

    This is a draft. The SVCv4 Standards are not yet finalized and are still
    changing to varying degrees, and this model changes with them. The bundle
    JSON shape (`bundleFormat` 0.1.0) will change in small-to-medium ways as it
    is reviewed. Each change is versioned, so a bundle always says which shape
    it follows.

## What you can do here

- **Learn the shape of a classification.** The rest of Start here explains the
  problem the model addresses, the SVCv4 Standards in brief, and where the
  Classification Model ends and the Method Model begins.
  [Foundations](../foundations/index.md) covers each part of the structure in
  turn.
- **Walk the code tree.** The [code map](../explore/map.md) shows every SVCv4
  method code as one tree, from the classification down to the leaf codes.
  Every code has a page saying what its line means, what it holds and where it
  sits.
- **Look up a code.** Search for a code (`CLN_AFF`) or its method id
  (`svcv4:CLN_AFF:4.0`), or use the [code index](../explore/codes/index.md).
- **See the building blocks.** The [building blocks](../explore/blocks/index.md)
  are the data items, records and concepts a classification is built from,
  each explained once with a list of the codes that use it.
- **See it in practice.** The [Practice Variant Set](../examples/practice-variant-set/index.md)
  holds 32 worked examples.

## Who does what

The **SVCv4 Standards** (the Summary Table, evidence concepts and codes,
workflows and scoring) are defined by the **ACMG/AMP/CAP/ClinGen SVCv4 Working
Group**. The framework is theirs.

**This project** is a separate effort that works in coordination with them: the
**SVCv4 Standards data-modeling team**, a task-force offshoot of the ClinGen
Data Platform Working Group. It builds the **Classification Model**: the
structure, codes and uses of SVCv4 classification data. It does **not** author
the Standards, and it does not define the methods or rules that turn evidence
into scores. Those belong to the **Method Model**, which is not yet built;
ClinGen's Criteria Specification (CSpec) is one early implementer of the
methods. See [Classification vs Method model](classification-vs-method.md).

The output aligns with the **GA4GH GKS VA-Spec SVCv4 community profile**: an
SVCv4 classification is a VA-Spec `Statement` whose lines of evidence follow
the SVCv4 code tree.

## Project context

See the [project README][readme] for the FAIR posture, broader context and
licensing, and [Credits & acknowledgements](../reference/credits.md) for the
people behind the Standards and this model.

[readme]: https://github.com/clingen-data-model/svcv4-model/blob/main/README.md
