# SVCv4 Classification Model

A **data model** for the **ACMG/AMP/CAP/ClinGen Sequence Variant Classification
v4 (SVCv4)** Standards, expressed as a **GA4GH GKS VA-Spec community profile**.
It is a standard model and a common baseline for implementers, producers and
consumers of SVCv4 classifications, from a summary-level classification down to
a fully evidence-based one. It models the evidence and the classification; it
does not define the methods or rules that produce the scores.

!!! warning "Draft profile"

    This is a draft. The SVCv4 Standards are not yet finalized and are still
    changing to varying degrees, and this model changes with them. The bundle
    JSON shape (`bundleFormat` 0.1.0) will change in small-to-medium ways as it
    is reviewed. Each change is versioned.

<div class="grid cards" markdown>

-   **Start here**

    ---

    What this is, who it's for, the problem it addresses, the SVCv4 Standards
    in brief, and the Classification Model vs the Method Model.

    [What this is](start/index.md)

-   **Foundations**

    ---

    What is being classified (the Proposition, variant, disease, gene, MOI)
    and how the evidence is structured (Statement, evidence lines, data
    items, records). Coming next.

    [About Foundations](start/reading-this-site.md#foundations)

-   **Explore**

    ---

    The SVCv4 code tree as an interactive map, a page for every code, and the
    building blocks a classification is made of.

    [Code map](explore/map.md) · [Code index](explore/codes/index.md) ·
    [Building blocks](explore/blocks/index.md)

</div>

The [Practice Variant Set](examples/practice-variant-set/index.md) has 32
worked examples. See the [project README][readme] for wider context and
licensing, and [Credits & acknowledgements](reference/credits.md) for the
people behind the Standards and this model.

[readme]: https://github.com/clingen-data-model/svcv4-model/blob/main/README.md
