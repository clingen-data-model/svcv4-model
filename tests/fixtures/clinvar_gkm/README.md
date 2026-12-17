# ClinVar-GKM test fixture

A small cut of the ClinVar-GKM 1.3 parquet release of 2026-12-15: the rows reachable from the PAH,
HNF4A and RS1 genes, made with `queries/clinvar-gkm/tools/make_fixture.sql`. `manifest.json` is the
release's own manifest. The tests in `tests/clinvar_gkm/` run against it.

The data are derived from NCBI's ClinVar. Cite ClinVar: Landrum MJ, et al. ClinVar: updates to
support classifications of both germline and somatic variants. *Nucleic Acids Res.*
2025;53(D1):D1313–D1321. doi:10.1093/nar/gkae1090. Cite ClinVar-GKM: doi:10.5281/zenodo.18343663.
ClinVar's disclaimer applies: not for direct diagnostic use or medical decision-making without
review by a genetics professional.
