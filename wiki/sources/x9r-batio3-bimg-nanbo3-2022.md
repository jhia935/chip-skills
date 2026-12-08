---
title: "BT-BMT-NN X9R MLCC Composition (2022)"
type: source
created: 2026-05-27
updated: 2026-12-09
sources:
  - x9r-batio3-bimg-nanbo3-2022.md
  - resources/literature/gap-05-dielectric-reliability.md
tags:
  - paper
status: complete
importance: high
---

# 2022 — Enhanced Thermal Stability in BaTiO₃–BiMg₁/₂Ti₁/₂O₃–NaNbO₃ Ceramics for X9R-MLCC Applications

**Source**: (2022). **Enhanced Thermal Stability in Dielectric Properties of NaNbO₃-Modified BaTiO₃-BiMg₁/₂Ti₁/₂O₃ Ceramics for X9R-MLCC Applications**. *Crystals*, **12** (2), 141.
DOI: [10.3390/cryst12020141](https://doi.org/10.3390/cryst12020141)

> [!note] Paywalled / open-access mixed
> Crystals is open access; ResearchGate repost is also available. Extraction from search snippets and abstract — confirm citation on a second pass. (2026-12-09: the full text was read for [[gap-05-dielectric-reliability-research-notes]] as [muhammad-2022], Muhammad et al., *Crystals* 12:141; the Tm data below come from that check.)

## Summary

A demonstration of how **multi-end-member ternary perovskite formulations** are used to hit the **[[x8r-x8l-x9r-high-temperature-dielectrics|X9R envelope]]** (±15 % over −55…+200 °C). The composition `0.5BaTiO₃ – (0.5 − x)BiMg₁/₂Ti₁/₂O₃ – xNaNbO₃` (abbreviated **BT-BMT-NN**) achieves X9R compliance at x = 0.25, with:

- **ε_r ≈ 630 ± 15 %** across −70 to +220 °C (slightly exceeds the −55 to +200 °C X9R requirement)
- **tan δ < 0.025** across −57 to +350 °C
- **Recoverable energy density ~ 0.55 J/cm³**

This composition is representative of the modern Bi-based X8R/X9R lineup — three end-members combining as **peak-shifters and broadeners**.

## Role of each end-member

| End-member | Role | Mechanism |
|---|---|---|
| **BaTiO₃** (50 %) | Provides bulk ferroelectric ε_r; standard Class II base | Tetragonal ferroelectric T_C ~125 °C |
| **BiMg₁/₂Ti₁/₂O₃** (BMT) | Assumed peak-shifter (the paper does not quantify BMT's effect on T_C; its Introduction only remarks on Bi-based perovskites "broadening of Tc") | Bi³⁺ lone-pair drives local strain ([[bi-lone-pair-doping]]); Mg½Ti½ replaces Ti to balance charge |
| **NaNbO₃** (NN) | Peak-broadener and relaxor inducer; **lowers Tm** | Random Na/Nb cation disorder → [[polar-nanoregions-pnr|PNR microstructure]]; broadens dielectric peak |

As NaNbO₃ content `x` increases:
- ε_r at room temperature **drops** from 850 → 565 (corrected 2026-12-09, earlier revision said 564; more disorder → less single-domain alignment).
- Temperature stability **improves** dramatically (broader peak; diffuseness γ 1.32–1.54, "relaxor-like").
- The X9R sweet spot is at x = 0.25 where the trade-off between ε_r magnitude and thermal stability is optimized.
- In the 0.5BT–(0.5−x)BMT–xNN ternary, raising NaNbO₃ from x = 0.10 to 0.30 (replacing BMT at fixed 0.5 BT) lowers Tm from 91 °C to −40 °C, about −6.6 °C per mol% NN (bulk ceramics, [muhammad-2022]).
- The X9R composition 0.5BT–0.25BMT–0.25NN has Tm ≈ 0 °C and holds εr ≈ 630 within ±15 % from −70 to 220 °C through a broad relaxor-like peak, not through a high T_C (bulk ceramics, [muhammad-2022]).
- No composition in the series has a Curie temperature above 100 °C ([muhammad-2022]).

Tm by composition (Table 2): ≈ 91 °C (x = 0.10), < 66 °C (0.15), < 28 °C (0.20), 0 °C (0.25), −40 °C (0.30).

## Implications for class-specific T_C engineering

This paper is a representative example of **the general X9R / X8R approach**: rather than relying on a single peak-shifter, use **two or three** simultaneously:

1. **Peak-shifter** — push T_C upward (here assumed for BiMg₁/₂Ti₁/₂O₃; not quantified in the paper)
2. **Peak-broadener** — spread the dielectric peak (here: NaNbO₃, which also lowers Tm)

In this paper the X9R envelope is met with the dielectric maximum near 0 °C, so the "shift T_C up" knob is not what carries the high-temperature end; the broad relaxor plateau does.
3. **Bulk dielectric provider** — BaTiO₃ provides the ε_r magnitude

Similar ternary systems used in published X8R / X9R formulations:
- `BT–BiScO₃–KNbO₃` (BiScO₃ shifts T_C; KNbO₃ adds disorder)
- `BT–BMT–CaZrO₃` (CaZrO₃ provides internal-stress shifter)
- `Bi₀.₅Na₀.₅TiO₃–NaNbO₃–CaZrO₃` (lead-free NBT-based)
- `(K₀.₈Na₀.₂)NbO₃–BT` (Lead-free KNN-BT)

All share the principle: **at least two end-members beyond BaTiO₃**, balancing shift and broadening.

## Entities Mentioned

- [[batio3]] — host

## Concepts Discussed

- [[class-specific-tc-engineering]] — central topic
- [[x8r-x8l-x9r-high-temperature-dielectrics]] — application
- [[bi-lone-pair-doping]] — BMT mechanism
- [[polar-nanoregions-pnr]] — NaNbO₃-induced relaxor microstructure
- [[curie-temperature]] — Tm moved **down** to ≈ 0 °C at the X9R composition (corrected 2026-12-09: earlier revision said "engineered up to ~ 200 °C"; the paper reports no T_C, only Tm, and none above 100 °C; see [[gap-05-dielectric-reliability-research-notes]])
- [[relaxor-ferroelectric]] — NN inducer
- [[gap-05-dielectric-reliability-research-notes]] — Tm data and NaNbO₃ direction check (2026-12-09)

## References

_Crystals (MDPI), open access. Confirm DOI on second pass._
