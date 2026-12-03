# SVCv4 Standards in brief

!!! note "About this page"

    A high-level primer on the **SVCv4 Standards**, provided to ground the
    modeling documentation. The SVCv4 Standards are authored by the
    **ACMG/AMP/CAP/ClinGen SVCv4 Working Group**; this page is a summary, not the
    Standard. The Standards are not yet finalized and are still changing to
    varying degrees. The Working Group's publication and specifications are the
    authoritative source. See [Credits](../reference/credits.md).

## What SVCv4 is

**Sequence Variant Classification v4 (SVCv4)** is the next iteration of the
ACMG/AMP variant-classification guidelines, succeeding the 2015 Richards et al.
guidelines (v3). It is being developed by the ACMG/AMP/CAP/ClinGen SVCv4 Working
Group, with publication targeted in *Genetics in Medicine*.

## What changed from v3 to v4

- **Points-based, not strength-categories.** v3 combined strength categories
  (Strong, Moderate, …) via combining rules that didn't cover every scenario.
  v4 assigns **points** to each line of evidence and sums them, which is more
  granular, improves calibration, and lets positive and negative evidence
  combine on one scale.
- **Codes carry type, not strength.** A v4 code names the *type* of evidence
  (e.g. `CLN_AFF` — Clinical observation of an Affected individual). The points
  a line carries are recorded separately as its score, so the same code can
  carry different scores across curations.
- **Decision-tree "curation SOP."** v4 evidence types are framed as detailed
  decision trees that mimic the steps a curator follows, rather than simple
  Met / Not-Met criteria.

## The Summary Table

Curators work with SVCv4 through a **Summary Table** that organizes the
evidence top-down: Evidence Category, then Evidence Concept, then Evidence
Code, each code being the starting point for a workflow that produces a score.
The scores roll up the table into the final classification.

The two top-level categories are **Human Observational Data** (`HOD`:
population, clinical and locus-specificity evidence) and **Predictive &
Functional Data** (`PFD`, also called Variant Impact). In this model each level
of the Summary Table is an evidence line, and each code has a method code of the
form `svcv4:<CODE>:4.0`. The [code map](../explore/map.md) shows the whole tree;
the [Workflows overview](../workflows/index.md) gives the full Summary Table
hierarchy.

![The SVCv4 Summary Table](../assets/images/summary-table.png){ loading=lazy }

## The classification bands

The total score places the variant in one of five classes (per the SVCv4
Working Group):

![SVCv4 points-based classification bands](../assets/images/points-bands.png){ loading=lazy }

*SVCv4 points-based classification bands: Benign (≤ −4), Likely Benign (−3 to
−1), Uncertain significance (0 to 5; "Low" 0–1, "Mid" 2–3, "High" 4–5), Likely
Pathogenic (6 to 9), Pathogenic (≥ 10). (Figure provided by the SVCv4 Standards
group.)*

## How the model relates

The Standards define *what* the evidence and codes are. This project's
Classification Model defines *how the data is structured*: the classification,
its lines of evidence and the curated data beneath them. The methods and rules
that turn captured evidence into scores belong to the Method Model, which is
not yet built. See [Classification vs Method model](classification-vs-method.md).
