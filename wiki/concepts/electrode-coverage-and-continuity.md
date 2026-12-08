---
title: Ni Electrode Coverage and Continuity (Fired)
type: concept
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-01-printing-electrode-thickness.md
tags:
  - patent
  - paper
status: draft
importance: high
---

# Ni Electrode Coverage and Continuity

**Coverage** is the share of the printed electrode area that is still covered by connected Ni after co-firing. **Discontinuity** is its complement (holes, islands). Coverage is measured by peel-off plus image analysis [us6295196], as "line coverage" on cross-sections [yoon-2012], or computed in DEM models [yan-2013]. It matters because holes do not carry charge, so they cut the effective electrode area in [[mlcc-capacitance-equation]], and because thin, porous electrodes connect poorly to the termination.

The break-up mechanism (Rayleigh–Plateau instability via the interfacial liquid) is on [[ni-batio3-cosintering-interface]]. The shrinkage-mismatch side is on [[metal-electrode-shrinkage-effect]]. This page collects the measured **cause → coverage → capacitance** relations from the gap-01 notes ([[gap-01-printing-electrode-thickness-research-notes]], verified 2026-12-09).

## Electrode thickness → coverage

- Thinning fired Ni electrodes from 0.45 to 0.40 µm lowers coverage by 4–6 points at every heating rate tested (TDK patent example, Ni 0.1 µm with 10 wt % BT co-material, 0.5 µm dielectric, [us10559423] Tables 1–2).
- Fired Ni electrodes of 0.6, 0.8 and 1.0 µm all reach 95 % coverage at 100 °C/s, so coverage plateaus above ~0.6 µm in that system (TDK patent example, 0.5 µm dielectric, [us10559423]).
- Thinner electrodes give larger discontinuity in DEM: 24.3 / 8.0 / 4.6 / 2.3 % at 0.2 / 0.4 / 0.6 / 1.0 µm (pure Ni, BT layers 2.4 µm thick, 15 °C/min 700–1050 °C, DEM model, [yan-2013] §7.7).
- Less paste deposited per print lowers fired electrode coverage (stated in [yan-2013] §1.2, citing [sugimura-2009]).

| Heating rate (°C/s) | te 0.45 µm | te 0.40 µm | te 0.60 | te 0.80 | te 1.00 |
|---|---|---|---|---|---|
| 10 | 75 | 69 | — | — | 85 |
| 25 | 82 | 77 | — | — | — |
| 50 | 85 | 81 | — | — | — |
| 100 | 95 | 90 | 95 | 95 | 95 |

_Coverage %, [us10559423] Tables 1–2; Ni 0.1 µm, 10 wt % BT, td 0.5 µm. In the same tables, faster heating gives higher coverage at every thickness._

**Thickness windows (thresholds, not monotonic trends).**
- Ni electrodes thicker than ~0.7 µm on ceramic layers of ~3 µm or less delaminate, which the patent attributes to a difference in shrinkage factors (Murata patent example, Ni-only paste, [us6295196]).
- Ni electrodes thinner than ~0.2 µm react with the ceramic and oxidize, and 0.1 µm samples delaminated 80–100 % (Murata patent example, 3 µm layers, [us6295196]).
- Thicker fired electrodes lowered MTTF at 160 °C and 5 V/µm from 15 h (0.6 µm) to 9 h (0.8 µm) and 8 h (1.0 µm), and the patent states reliability improves at 0.6 µm or less, preferably 0.45 µm or less (TDK patent example, 0.5 µm dielectric, 100 °C/s, [us10559423]).

## Ni particle size → coverage (optimum)

- Ni particle size has a coverage optimum: below ~10 nm thin spots and pinholes lower coverage, and above ~200 nm planar paste films are hard to form; preferred ~10–200 nm (Murata patent, [us6295196]).
- In the same patent's examples, 0.2 µm electrodes on 3 µm layers gave 67 % coverage with 5 nm Ni, 95 % with 15 nm Ni and 73 % with 100 nm Ni from 200 nm raw powder (Murata patent example, [us6295196] Ex. 1; Table 4 confounds Ni size with raw-powder size and firing temperature).
- In the same patent's examples, 0.7 µm electrodes gave 75 % coverage with 250 nm Ni, 80 % with 180 nm Ni and 95 % with 50 nm Ni, fired at 1200 / 1170 / 1100 °C respectively, so firing temperature is confounded (Murata patent example, [us6295196] Ex. 1).

## BT co-material in the paste → coverage

- Raising BT co-material from 10 to 25 wt % of Ni lowers coverage from 95 to 69 %, raises dielectric-layer thickness scatter (σ 73 → 146 nm) and lowers MTTF from 8 to 2 h (TDK patent, 1.0 µm electrodes, 0.5 µm dielectric, 100 °C/s, [us10559423] Table 4; the 25 wt % row is a comparative example).
- In volume terms, 10 / 15 / 20 / 25 wt % of Ni is 12.9 / 18.2 / 22.8 / 27.0 vol % of solids (derived in the gap-01 notes from Ni 8.908 and BT 6.020 g/cm³).
- Smaller BT additive particles need less additive for the same Ni film coverage, and 30 nm BT gave coverage above 75 % (thin-film Ni electrodes in MLCC, [sugimura-2009] abstract).

> [!note] Too little and too much BT
> Pure Ni electrodes break up (see [[ni-electrode-paste-formulation]]), and [us10559423] shows coverage falling again above ~15–20 wt %. So BT co-material has a window, not a monotonic benefit. The data above cover the high side only.

## Coverage → capacitance

- Higher line coverage raises capacitance, but less than proportionally: coverage 78.3 → 93.0 % (×1.19) raised C from 0.93 to 1.04 µF (×1.12), and 88.1 → 93.0 % gave no further C gain (1.6 × 0.8 mm, i.e. EIA 0603; the paper calls it the "0402 series" in metric code; 200 layers, 1.8 µm green sheets, heating rate 120–3600 °C/h, [yoon-2012] Table 1; grain size also changed with heating rate).
- [yan-2013] states without data that an average discontinuity of 15 % causes about 20 % capacitance loss, i.e. a more-than-proportional loss (thesis §1.1, p. 11).
- Thinner Ni application (0.65 vs 0.85 µm) gave more parts at ≤ 90 % of nominal capacitance in two of six multi-terminal designs, 3.1–3.5 % vs 0.5–0.6 % (derived from Murata patent [us7319582] Table 2; the other designs were 0 % at both thicknesses).

| Heating rate (°C/h) | Line coverage (%) | C (µF) | DF (%) |
|---|---|---|---|
| 120 | 78.3 | 0.93 ± 0.02 | 6.82 |
| 900 | 81.7 | 1.00 ± 0.02 | 6.69 |
| 1800 | 88.1 | 1.04 ± 0.03 | 6.49 |
| 3600 | 93.0 | 1.04 ± 0.04 | 6.33 |

_[yoon-2012] Table 1: 0402, 200 layers, 0.2 µm BT, 1250 °C, 1 kHz._

> [!warning] Contradiction
> Coverage → capacitance scaling differs between sources. [yoon-2012] measured a sub-proportional gain with a plateau. [yan-2013] states a more-than-proportional loss (15 % → ~20 %) without data. The wiki simulator form `A_eff ∝ (1 − disc)` on [[electrode-overlap-and-registration]] assumes exact proportionality, which neither source supports. The [yoon-2012] link is confounded by grain size.

## Coverage → termination contact and ESR

- Pores in thin electrodes at the electrode–termination junction reduce contact, and the patent says poor connectivity may raise ESR; it targets a connection ratio of ≥ ~90 % (Murata patent, [us11735368], no ESR numbers).
- ESR vs electrode thickness data are on [[layer-thickness-and-metal-ceramic-ratio]].

## Open questions
- Paste Ni loading (wt %) → coverage, with numbers: not found.
- How much of the [yoon-2012] capacitance change comes from grain size rather than coverage.
- Whether the [us10559423] 95 % plateau above 0.6 µm holds at the 10 °C/s heating rate (only 0.45, 0.40 and 1.0 µm were run there).

## Cross-references
- [[ni-batio3-cosintering-interface]] — break-up mechanism
- [[metal-electrode-shrinkage-effect]] · [[ni-electrode-paste-formulation]] · [[layer-thickness-and-metal-ceramic-ratio]]
- [[electrode-overlap-and-registration]] · [[mlcc-capacitance-equation]]
- [[internal-electrode-printing]] — print thickness that sets the fired thickness

## References
- [[gap-01-printing-electrode-thickness-research-notes]]
- [[yan-thesis-2013-mlcc-sintering-nanotomography]]
- [[sugimura-hirao-2009-batio3-additive-ni-electrode]]
