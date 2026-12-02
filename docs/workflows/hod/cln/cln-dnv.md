# De Novo (CLN_DNV)

**`CLN_DNV`** captures evidence from **affected individuals in whom the VBC
occurred de novo** (not inherited from either parent) — strong support under
autosomal-dominant / X-linked-male inheritance.

## What evidence to capture

Required for a De Novo case (see the full
[applicability table](../../case-model.md)):

- `moi` — mode of inheritance.
- `pop_frq_points` — the population-frequency contribution.
- **`pheno_specificity_for_mde`**, **`confirmed_parental_relationship`** (was
  the parentage confirmed?), and **`testing.covers_all_genes_relevant_to_mde`**.
- `vbc` — the variant being classified (`id`, case-level `zygosity`), and optionally
  `vbc.region` (`CODING` / `NON_CODING`).
- `mde.de_novo_rate_percent` (optional) — the MDE's overall de novo rate, used when parentage
  is not confirmed.

The compound-het and additional-variant fields are **not applicable** to
`CLN_DNV`.

## Scoring

Points for `CLN_DNV` come from its CSpec workflow. The reference scorer follows SM 4 Table 3:

- **Confirmed parentage:** SPECIFIC +7.0, CONSISTENT +4.0.
- **Unconfirmed parentage:** the points follow the MDE's overall de novo rate. SPECIFIC scores
  +6.0 at ≥ 50%, +4.0 at 10–49%, +3.0 at 5–9% and 0.0 below 5% or when the rate is unknown.
  CONSISTENT scores +3.0 at ≥ 50%, +2.0 at 10–49% and 0.0 at 9% or less or when unknown.
- **Recessive disorders:** an unconfirmed de novo scores 0.0; a confirmed one uses the
  CONSISTENT row only.
- **Non-coding VBC** (beyond −16 at the acceptor or +5 at the donor): confirmed at most +1.0,
  unconfirmed 0.0.
- **Mitochondrial MDEs:** de novo evidence does not apply.
- **Transcript gate:** as for `CLN_AFF`, the points are halved when the VBC's exon is in only
  most of the clinically relevant transcripts (`vbc.exon_in_relevant_transcripts = MOST`), and
  the row does not apply when it is in fewer.

The printed rate bands leave gaps (49–50%, 9–10%). The reference scorer treats each lower edge
as inclusive and each band as running up to the next edge; this is an open question (see the
[scoring map](../../../reference/scoring-map/clinical.md)). The rules themselves live in
ClinGen CSpec. This model captures the evidence;
see [Case model & applicability](../../case-model.md) for the exact `CLN_DNV` fields.
