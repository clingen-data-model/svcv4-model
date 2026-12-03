# Image manifest

Graphics used by the docs site. To update a figure, replace the file in place
(keep the filename); pages reference these stable names.

| File | Depicts | Used on |
|------|---------|---------|
| `summary-table.png` | The full SVCv4 Summary Table (Evidence Category → Concept → Code → Workflow → Score) | `start/svcv4-in-brief.md` |
| `hod-workflows.png` | Human Observational Data section of the Summary Table, with its workflows (POP, CLN, LOC) | `reference/rules/index.md` |
| `variant-impact-workflows.png` | Variant Impact / Predictive & Functional Data section of the Summary Table, with its workflows (MIS, CDS, NUL, SPL) | `reference/rules/pfd.md` |
| `points-bands.png` | The SVCv4 points-based classification bands (B / LB / VUS Low-Mid-High / LP / P score ranges) | `start/svcv4-in-brief.md` |

Source graphics are authored by the SVCv4 Standards group and kept locally
(under the git-ignored `tmp/`); only the published copies above are committed.

Diagrams of the data model (for example the evidence-depth ladder on
`start/the-problem.md`) are authored **in-repo** as Mermaid or text, so they
stay editable and version-controlled.
