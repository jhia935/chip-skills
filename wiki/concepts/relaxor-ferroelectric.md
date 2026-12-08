---
title: Relaxor Ferroelectric
type: concept
created: 2026-05-27
updated: 2026-12-09
sources:
  - resources/literature/gap-05-dielectric-reliability.md
  - he-2025-bsite-ca-batio3-pnr.md
tags:
  - paper
status: draft
importance: medium
---

# Relaxor Ferroelectric

A class of ferroelectric materials characterized by:
- **A broadened, frequency-dependent dielectric peak** (T_m rather than a sharp Curie temperature)
- **No long-range ferroelectric order** at zero field — only short-range polar correlations ([[polar-nanoregions-pnr|PNRs]])
- **Field-induced ferroelectric behavior**: applying a strong DC bias can convert the relaxor into a long-range ferroelectric, then it reverts on field removal

Originally observed in lead-based compositions (PMN, PMN-PT), the field has shifted aggressively toward **lead-free relaxors** including Ba(Ti,Zr)O₃, (Ba,Ca)(Ti,Zr)O₃ ("BCTZ"), and the **B-site-Ca-doped BaTiO₃** that [[he-2025-bsite-ca-batio3-pnr|He et al. 2025]] characterize.

## Why relaxors are interesting for MLCCs

- **High ε_r over a broader temperature range** — flattened peak helps meet wide [[temperature-coefficient-of-capacitance|TCC envelopes]] like X8R / X8L / X9R.
- **Better DC-bias stability** — no large domains to align means [[dc-bias-derating|`f_V` is shallower]].
- **Reduced [[aging-class-2|aging]]** — no long-range order to age.

The trade-off is typically lower ε_r at the dielectric maximum compared to a sharp ferroelectric peak. Modern formulations bridge the gap.

Examples checked 2026-12-09 ([[gap-05-dielectric-reliability-research-notes]]):
- The X9R composition 0.5BT–0.25BMT–0.25NN has Tm ≈ 0 °C and holds εr ≈ 630 within ±15 % from −70 to 220 °C through a broad relaxor-like peak (diffuseness γ 1.32–1.54), not through a high T_C (bulk ceramics, [muhammad-2022]).
- An NN-rich relaxor filler (Tmax ≈ −135 °C) in a BCT matrix gives X8R through a broader peak, "as opposed to an increase in Tc" ([killeen-2026-apl]).
- B-site Ca up to 4 mol% cuts the DC-bias permittivity loss at 30 kV/cm from 60 % (BaTiO₃) to 15 % (BaTi₀.₉₆Ca₀.₀₄O₃) while lowering T_C from 129 to 60 °C (bulk ceramics, [he-2026-microstructures]).

## Cross-references

- [[polar-nanoregions-pnr]] — the defining microstructure
- [[batio3]] — host material in lead-free relaxors
- [[curie-temperature]] — replaced by T_m in relaxor systems
- [[dc-bias-derating]] — characteristically shallow in relaxors
- [[temperature-coefficient-of-capacitance]] — broader peak helps wide envelopes

## References

- [[he-2025-bsite-ca-batio3-pnr]]
- [[gap-05-dielectric-reliability-research-notes]]
