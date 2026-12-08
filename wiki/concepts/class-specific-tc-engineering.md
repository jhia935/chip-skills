---
title: Class-Specific T_C Engineering — Why Each MLCC Dielectric Class Has Its Own Curie Temperature
type: concept
created: 2026-05-27
updated: 2026-12-09
sources:
  - resources/literature/gap-05-dielectric-reliability.md
  - deluca-2018-biybo3-batio3-doping.md
  - yabuta-2017-bi-mn-batio3-tetragonality.md
  - x9r-batio3-bimg-nanbo3-2022.md
  - cazro3-x8r-batio3-2015.md
  - liu-2019-sm-mn-codoped-batio3-permittivity.md
  - epsilon-r-from-dopant-composition.md
tags:
  - paper
status: complete
importance: high
---

# Class-Specific T_C Engineering

Why does **[[y5v-z5u-class-iii-dielectric|Y5V]]** have its [[curie-temperature|Curie peak]] near room temperature, **[[x7r-dielectric|X7R]]** at ~125 °C, **[[x8r-x8l-x9r-high-temperature-dielectrics|X8R]]** at ~150 °C, and **[[c0g-npo-dielectric|C0G]]** not in the operating range at all? Each class corresponds to a **deliberate compositional engineering** of the underlying [[batio3|BaTiO₃]] dielectric — with the engineering goal of placing T_C **exactly where the EIA TCC envelope requires it**.

This page synthesizes the academic literature on how dopant chemistry sets T_C across the major dielectric classes.

## Why T_C placement matters

The peak of `ε_r(T)` is at T_C. For useful high-CV operation, the **EIA-letter envelope** requires `ε_r` to stay within a tolerance band across the operating range. The two ways to satisfy this are:

1. **Put T_C OUTSIDE the operating range** and rely on the **shoulder** of the Curie peak:
   - C0G: paraelectric throughout — no T_C in range, intrinsically flat
   - X7R / X5R: T_C ~120-130 °C — operating range is on the **rising shoulder** below T_C
   - X8R: T_C at or above the X7R position plus strong broadening (one NaNbO₃–Gd₂O₃ core–shell X8R ceramic shows its high-temperature peak near 135 °C at 4–6 mol% NaNbO₃, with no undoped-BT baseline reported [zhao-2024-crystals])
   - X9R: not a shifted-up T_C. The published BT–BMT–NN X9R composition has Tm ≈ 0 °C and meets ±15 % from −70 to 220 °C through a broad relaxor-like peak [muhammad-2022] (corrected 2026-12-09: earlier revision said "X8R / X9R: T_C ~150-200 °C — same approach, just shifted up"; see [[gap-05-dielectric-reliability-research-notes]])

2. **Put T_C INSIDE the operating range** and rely on a **broadened peak**:
   - Y5V: T_C near room T (≈ 25 °C) to maximize zero-bias ε_r at use temperature; peak broadened to meet ±82/+22 % envelope
   - Compositionally graded MLCCs ([[song-2017-compositionally-graded-mlcc|Song 2017]]): stack of compositions with staggered T_C, intended to flatten the effective `ε_r(T)`. Song 2017 reports an internal bias field from the grading but no ε(T) or ΔC(T) data for the graded MLCC [song-2017] (corrected 2026-12-09: earlier wording implied the flattening was shown). A graded BST stack keeps 20–28 % tunability at 15 kV/cm over 30–100 °C versus 3–11 % for single x = 0.5 [jili-2024].

Each EIA class is **one of these two strategies** with a particular T_C placement.

## Two design knobs: peak-shifter + peak-broadener

Academic literature splits MLCC dopants into two functional categories:

| Knob | What it does | Common dopants |
|---|---|---|
| **Peak-shifter** | Moves T_C up or down without dramatically changing peak shape | Sr²⁺, Ca²⁺, Sn⁴⁺, Zr⁴⁺, Pb²⁺, Bi³⁺, La³⁺ |
| **Peak-broadener** | Flattens / smears the peak (`d²ε/dT²` smaller) | Core-shell architecture, RE (Y/Dy/Ho), PNR-inducer (NaNbO₃, KNN), Mg/Mn |

NaNbO₃ is a broadener that **lowers** T_C, not an up-shifter (verified 2026-12-09, [[gap-05-dielectric-reliability-research-notes]]):
- NaNbO₃ in BaTiO₃ solid solution lowers T_C: 1 mol% NN–BT has its permittivity peak at about 100 °C versus 125 °C for undoped BT, and 2.5 mol% shows only a broad maximum near 60 °C (bulk ceramics, [dean-2016-jmca]).
- In an X8R core–shell BaTiO₃–NaNbO₃–Gd₂O₃ ceramic (X8R met at 5 mol% NN + 0.20 mol% Gd₂O₃), NaNbO₃ lowers the T_C of the shell phase ([zhao-2024-crystals]).
- An NN-rich relaxor filler (Tmax ≈ −135 °C) in a BCT matrix gives X8R through a broader peak, "as opposed to an increase in Tc" ([killeen-2026-apl]).
- Only one patent on unreacted two-phase BT + NaNbO₃ composites asserts a higher Curie peak, with no measured T_C ([us9023748]); treat as undetermined.

X-class engineering is **always a combination** of both:
- X7R = BaTiO₃ + light shifter to keep T_C ~125 °C + core-shell + RE + Mg + Mn for broadening
- Y5V = BaTiO₃ + heavy down-shifter (Zr, Sr) to put T_C ~25 °C + relaxor/PNR broadening
- X8R = BaTiO₃ + up-shifter (Bi-based or core-shell-stress) + RE + Mg + Mn, or a broadener route (NaNbO₃-doped shell or NN-rich relaxor filler) that does not raise T_C

## Quantitative dopant slopes (T_C shift)

Consolidated from the wiki's source corpus and the broader literature. Rows marked † were checked against primary sources on 2026-12-09 ([[gap-05-dielectric-reliability-research-notes]]); the relation sentences below each table carry the conditions.

> [!warning] Correction (2026-12-09)
> Earlier revisions of this page gave: Zr "−4.1 °C/mol% (canonical)", Sn "similar magnitude to Zr / ~ −4.0", A-site Ca "≈ neutral on T_C" and "~ −0.5 (small)", BiYbO₃ "+10 K at 0.005 mol%" and "+2000 (effective at 0.005 mol%)" with "~1000× higher slope", and X9R "T_C target ~180 °C". The checked values are Zr −8.5 to −9.2, Sn ≈ −6.8, A-site Ca +0.8 to +0.9 (to ≈ 8 mol%), B-site Ca ≈ −17, BiYbO₃ +10 K at **0.5 mol%** (≈ +20 K/mol%), and X9R Tm ≈ 0 °C (all °C or K per mol%). The Hf −3.5 value stands (the source gives −2 to −3 from the permittivity peak). Sources: [binhayeeniyi-2020], [zaitouni-2019-arxiv], [dawson-2014], [he-2026-microstructures], [park-1991], [deluca-2018], [muhammad-2022], [brault-2023]; see [[gap-05-dielectric-reliability-research-notes]].

### A-site substitution (replacing Ba²⁺)

| Dopant | Direction | Slope dT_C/dx | Mechanism | Reference |
|---|---|---|---|---|
| Sr²⁺ (r = 1.44 Å vs Ba 1.61 Å) | ↓ | ~ **−3 °C/mol%** (linear) † (verified in part) | Smaller ion → smaller unit cell → less tetragonal distortion | [jili-2024] (cited values), [dawson-2014] (direction) |
| Ca²⁺ on A site (r = 1.34 Å) | ↑ slight to ≈ 8 mol%, then ↓ | **+0.8 to +0.9 °C/mol%** (≤ 8 mol%) † | Off-centering, cell-volume effect | [dawson-2014], [he-2026-microstructures] |
| Pb²⁺ (r = 1.49 Å) | ↑↑ | ~ **+3-4 °C/mol%** (not verified; snippet only) | PbTiO₃ has T_C = 490 °C; lone-pair stabilizes tetragonal | Legacy PMN-PT / X7R-Pb |
| Bi³⁺ (with charge-balance dopant) | ↑ then slight ↓ | **+10 K at 0.5 mol% BiYbO₃** (≈ +20 K/mol%), then −2.0 K/mol% to 2 mol% † | 6s² lone-pair drives local strain | [[deluca-2018-biybo3-batio3-doping|Deluca 2018]] [deluca-2018] |
| La³⁺ (donor) | ↓ slight | Small, varies with compensation | A-site donor with B-site V_Ti | [[epsilon-r-from-dopant-composition]] |

- Sr substitution on the A site lowers T_C of BaTiO₃ by about 3.0 °C per mol% (Ba₀.₈Sr₀.₂TiO₃ ≈ 70 °C → Ba₀.₇Sr₀.₃TiO₃ ≈ 40 °C, values cited by [jili-2024] from its ref. 24; direction also stated by [dawson-2014]).
- Ca on the A (Ba) site raises T_C of BaTiO₃ slightly, by about +0.8 to +0.9 °C per mol% up to about 8 mol% (403 → 410 K at 8 mol% per [dawson-2014]; 129 → 134 °C over x ≤ 6 % in [he-2026-microstructures]; bulk ceramics), and T_C falls again above about 8 mol% ([dawson-2014]).
- BiYbO₃ addition (Ba₁₋ₓBiₓTi₁₋ₓYbₓO₃) raises T_C of BaTiO₃ by about 10 K at x = 0.005 (0.5 mol%), about +20 K per mol% on the first step (124 → 134 °C at 10 kHz, bulk ceramics, [deluca-2018]).
- Further BiYbO₃ from 0.5 to 2 mol% lowers T_C of BaTiO₃ slightly, by about 2.0 K per mol% (134 → 131 °C, bulk ceramics, [deluca-2018]); a La–Yb control at 1 mol% lowers T_C by about 18 K (≈ 106 °C).

### B-site substitution (replacing Ti⁴⁺)

| Dopant | Direction | Slope dT_C/dx | Mechanism | Reference |
|---|---|---|---|---|
| Zr⁴⁺ (r = 0.72 Å vs Ti 0.605 Å) | ↓ | **−8.5 to −9.2 °C/mol%** (x ≤ 0.08) † | Larger ion suppresses Ti off-centering | [binhayeeniyi-2020] (one series) |
| Sn⁴⁺ (r = 0.69 Å) | ↓ | **≈ −6.8 °C/mol%** (x ≤ 0.10) † | Same mechanism as Zr | [zaitouni-2019-arxiv]; direction [song-2017] |
| Hf⁴⁺ (r = 0.71 Å) | ↓ | ≈ −2 to −3 °C/mol% (one composition) † | Same | [brault-2023], [peng-2026] |
| Ca²⁺ on B site | ↓↓ steep | **≈ −17 °C/mol%** (≤ 4 mol%, solubility limit) † | Acceptor on Ti site | [he-2026-microstructures], [park-1991] |
| Ce⁴⁺ (r = 0.87 Å) | ↓↓ strong | Stronger than Zr | Larger ionic radius | — |
| Nb⁵⁺ (donor) | ↓ small | Charge-compensation drives V_Ba | [[epsilon-r-from-dopant-composition]] |

- Zr substitution on the B site lowers T_C (Tm at 1 kHz) of BaTiO₃ by about 8.5 °C per mol% over x = 0–0.08 and 9.2 °C per mol% over x = 0–0.05 (399 → 331 K; sol-gel bulk ceramics fired at 1300 °C, grains 10–30 µm, one series, [binhayeeniyi-2020]).
- Sn substitution on the B site lowers T_C (Tm) by about 6.8 K per mol% in Ba₀.₉Sr₀.₁Ti₁₋ₓSnₓO₃ ceramics (362 → 294 K for x = 0 → 0.10, [zaitouni-2019-arxiv]); the direction is also stated for BTS–BCN with Sn 0.01–0.08 ([song-2017]).
- Hf substitution on the B site lowers T_C by about 2–3 °C per mol% judged from the 110 °C permittivity peak of BaHf₀.₀₅Ti₀.₉₅O₃ (bulk pellet, 1500 °C) against an external BT T_C of 120–125 °C, or 4–5 °C per mol% if the 101 °C Curie–Weiss-extrapolated value is used ([brault-2023], derived cross-source, one composition).
- Ca on the B (Ti) site lowers T_C of BaTiO₃ by about 17 °C per mol% (129 → 60 °C at 4 mol%, the B-site solubility limit; bulk ceramics, [he-2026-microstructures]), consistent with about 16–20 °C per mol% within 2 mol% Ca ([park-1991], abstract).

> [!warning] Contradiction
> Zr slope: [binhayeeniyi-2020] gives −8.5 to −9.2 K/mol% (sol-gel, Tm at 1 kHz, 10–30 µm grains). An MLCC-oriented paper seen only as a snippet gives 4.1 °C/mol% (y ≤ 0.10), and a BT–CaTiO₃ composite snippet gives ≈ 10 °C/mol%. Neither snippet could be verified; processing route, T_C definition and grain size differ. A second primary source is still needed.

### Multi-cation peak-shifters

| Component | Role | Reference |
|---|---|---|
| BiYbO₃ | A-site Bi³⁺ + B-site Yb³⁺ at 0.5–2 mol% (x = 0.005–0.02) | [[deluca-2018-biybo3-batio3-doping|Deluca 2018]]: +10 K at 0.5 mol% (corrected 2026-12-09: earlier revision said "0.005-0.02 mol%" and "+10 K at 0.005 mol%") |
| BiMg₁/₂Ti₁/₂O₃ (BMT) | A-site Bi³⁺ + B-site Mg½Ti½ | [[x9r-batio3-bimg-nanbo3-2022|BT-BMT-NN]] X9R; the BMT effect on T_C is not quantified there [muhammad-2022] |
| BiScO₃ | A-site Bi³⁺ + B-site Sc³⁺ | BiScO₃-BT-KNbO₃ X8R |
| NaNbO₃ (NN) | A-site Na⁺ + B-site Nb⁵⁺; PNR inducer; **lowers** T_C | [[x9r-batio3-bimg-nanbo3-2022]], [dean-2016-jmca], [zhao-2024-crystals] |

- In the 0.5BT–(0.5−x)BMT–xNN ternary, raising NaNbO₃ from x = 0.10 to 0.30 (replacing BMT at fixed 0.5 BT) lowers Tm from 91 °C to −40 °C, about −6.6 °C per mol% NN (bulk ceramics, [muhammad-2022]).
| KNbO₃ | A-site K⁺ + B-site Nb⁵⁺; peak-broadener | KNN-BT lead-free |
| CaZrO₃ | A-site Ca + B-site Zr in core-shell stress mode | [[cazro3-x8r-batio3-2015]] |
| Bi₀.₅Na₀.₅TiO₃ (NBT) | Bi+Na at A-site; relaxor base | NBT-based lead-free X8R/X9R |

## Three orthogonal mechanisms for T_C up-shift

For X8R/X9R targeting T_C > 125 °C without using Pb:

1. **Lone-pair-driven local strain**: low-level (≈ 0.5 mol%) Bi³⁺ ([[deluca-2018-biybo3-batio3-doping|Deluca 2018]]'s BiYbO₃; BMT, BiScO₃). High leverage — 10 K at 0.5 mol% BiYbO₃ (corrected 2026-12-09: earlier revision said 0.005 mol%). Sintering challenge: Bi volatility.
2. **Internal-stress core-shell**: CaZrO₃ diffusion creating tensile-strained core ([[cazro3-x8r-batio3-2015|Y2-O3 / CaZrO₃ X8R]]). Chemical analog of the electric-field [[field-induced-curie-shift|Curie shift]] (Dul'kin & Roth's pressure-field equivalence: 23.8 bar·cm/kV).
3. **Acceptor/donor compensation**: Bi + Mn co-doping ([[yabuta-2017-bi-mn-batio3-tetragonality|Yabuta 2017]]). Modest T_C shift; primarily increases c/a and slows aging.

Modern post-2010 X8R formulations **combine at least two** of these.

## Class-by-class compositional summary

| Class | T_C target | Peak shifter | Broadener | Example composition |
|---|---|---|---|---|
| [[c0g-npo-dielectric\|C0G / NP0]] | Outside operating range (paraelectric) | N/A | N/A | CaZrO₃, Ba(Nd,Ti)O₃, [[us-7172985-kemet-non-reducible-dielectric\|Ca-Sr-Zr titanate]] |
| [[x5r-dielectric\|X5R]] | ~ 120 °C | Light Sr or none | Standard core-shell + RE + Mg + Mn | BT + Dy + Ho + Mg + Mn ([[wang-2023-x5r-ni-mlcc-combined-out-field\|Wang 2023]]) |
| [[x7r-dielectric\|X7R]] | ~ 125 °C | Low-level Bi-based or none | Core-shell + RE + Mg + Mn | BT + Y/Dy/Ho + Mg + Mn ([[he-2022-dy-ho-batio3-dc-bias\|He 2022]]) |
| X7S (broader envelope) | ~ 125 °C | None | More aggressive core-shell | [[hwang-2024-coreshell-electrode-dc-bias\|Hwang 2024]] |
| [[x8r-x8l-x9r-high-temperature-dielectrics\|X8R]] (150 °C) | ~ 140 °C | Bi³⁺ lone-pair OR CaZrO₃ stress | Core-shell + RE | BT + BMT (BMT-NN), BT + CaZrO₃ + Y₂O₃ |
| X8L (150 °C asymm) | ~ 140 °C | Same as X8R | PNR inducer (NaNbO₃, KNbO₃; lowers T_C) | BT + BMT + NN |
| **X9R (200 °C)** | No high T_C: Tm ≈ 0 °C at x = 0.25 [muhammad-2022] (corrected 2026-12-09: earlier revision said "~ 180 °C") | BMT (effect on T_C not quantified) | NaNbO₃ + relaxor (broad peak, γ 1.32–1.54) | `0.5BT-0.25BMT-0.25NN` ([[x9r-batio3-bimg-nanbo3-2022\|BT-BMT-NN]]) |

- The X9R composition 0.5BT–0.25BMT–0.25NN has Tm ≈ 0 °C and holds εr ≈ 630 within ±15 % from −70 to 220 °C through a broad relaxor-like peak, not through a high T_C (bulk ceramics, [muhammad-2022]).
| [[y5v-z5u-class-iii-dielectric\|Y5V]] | ~ 25 °C (in operating range) | Heavy Zr⁴⁺ or Sr²⁺ | Relaxor/PNR via random doping | Ba(Ti,Zr)O₃, Ba₀.₉Sr₀.₁(Ti,Zr)O₃ |

## What chip-sim's recipe-to-T_C map should look like

The simulator's recipe input includes dopant identities and mol%. The T_C output should be:

$$
T_C = T_{C,0} + \sum_i \left(\frac{dT_C}{dx_i}\right) \cdot x_i + \text{(nonlinear cross-terms)}
$$

For first-order Tier 2 accuracy, the linear-sum form using the slope table above is sufficient. Specific calibration values:

| Dopant | dT_C/dx (°C / mol%) |
|---|---|
| Sr²⁺ → Ba | −3.0 |
| Zr⁴⁺ → Ti | **−8.5 to −9.2** (one sol-gel series; corrected 2026-12-09, was −4.1 "canonical") |
| Sn⁴⁺ → Ti | ≈ −6.8 (corrected 2026-12-09, was ~ −4.0) |
| Hf⁴⁺ → Ti | ~ −3.5 (consistent with −2 to −3 from one composition) |
| Ca²⁺ → Ba (≤ 8 mol%) | +0.8 to +0.9 (corrected 2026-12-09, was ~ −0.5) |
| Ca²⁺ → Ti (≤ 4 mol%) | ≈ −17 (new 2026-12-09) |
| Pb²⁺ → Ba | +3 to +4 (not verified) |
| BiYbO₃ (0 → 0.5 mol%) | ≈ +20 (corrected 2026-12-09, was "+2000 effective at 0.005 mol%") |
| BiYbO₃ (0.5 → 2 mol%) | −2.0 |
| NaNbO₃ (in BT–BMT–NN, Tm) | −6.6 |
| Bi/Mn co-doped | +1 (modest) |
| RE (Y, Dy, Ho, Mg/Mn) at typical 0.5-2 mol% | < |±2| K total |
| CaZrO₃ via core-shell stress | +3 to +6 K (process-dependent) |

BiYbO₃ is non-linear: a rise of about 10 K by 0.5 mol% and a slight fall after, so it still needs a separate non-linear model. Its first-step slope (≈ +20 K/mol%) is about 2–3× the magnitude of the Zr or Sn slopes, not ~1000× (corrected 2026-12-09: earlier revision said "~ 1000× higher slope than the others" and "saturate above ~0.01 mol%", based on reading x = 0.005 as 0.005 mol%; [deluca-2018] labels x = 0.01 as "1 mol% doped BiYbO3").

## Open gaps for the chip-sim simulator

1. **No machine-readable dopant-to-T_C database** exists publicly. Each entry above came from a different paper with non-uniform measurement protocols. A simulator should treat the dopant slopes as **uncertain to ~30 %** unless calibrated against a vendor part with known recipe.
2. **Cross-terms** (e.g., simultaneous Zr + Sr substitution) are NOT necessarily additive — the BCZT (`Ba₁₋ₓCaₓTi₁₋ᵧZrᵧO₃`) literature shows the joint effect deviates from the linear sum near the morphotropic phase boundary.
3. **Sintering profile dependence**: the same nominal composition with different sintering atmosphere/temperature can show different T_C because dopant site-occupancy (A vs B) shifts (see [[dopant-site-occupancy-batio3]]). The simulator should treat T_C as `f(composition, sintering)`, not `f(composition)` alone.

## Cross-references

- [[curie-temperature]] — what's being engineered
- [[temperature-coefficient-of-capacitance]] — the engineered observable (TCC envelope)
- [[eia-rs-198-dielectric-classes]] — letter-code definitions of the envelopes
- [[c0g-npo-dielectric]], [[x5r-dielectric]], [[x7r-dielectric]], [[x8r-x8l-x9r-high-temperature-dielectrics]], [[y5v-z5u-class-iii-dielectric]] — class pages
- [[batio3]] — host
- [[epsilon-r-from-dopant-composition]] — sibling synthesis on ε_r at peak
- [[dopant-site-occupancy-batio3]] — A vs B site partitioning
- [[core-shell-batio3]] — broadening mechanism
- [[polar-nanoregions-pnr]] — alternative broadening
- [[relaxor-ferroelectric]] — Y5V, X9R route
- [[field-induced-curie-shift]] — pressure-field-equivalent mechanism
- [[tetragonality-c-a-ratio]] — structural parameter that scales with T_C distance
- [[bi-lone-pair-doping]] — central mechanism for Bi-shifters

## References

- [[deluca-2018-biybo3-batio3-doping]] — low-level (0.5–2 mol%) Bi-based T_C up-shift
- [[yabuta-2017-bi-mn-batio3-tetragonality]] — Bi/Mn co-doping
- [[x9r-batio3-bimg-nanbo3-2022]] — BT-BMT-NN X9R formulation
- [[cazro3-x8r-batio3-2015]] — internal-stress X8R mechanism
- [[liu-2019-sm-mn-codoped-batio3-permittivity]] — Sm slope for X8R candidate
- [[epsilon-r-from-dopant-composition]] — sibling ε_r-engineering synthesis
- [[us-4115493-murata-sakabe-1978-bme-foundational]] — Ca-doped BT foundation
- [[song-2017-compositionally-graded-mlcc]] — graded-composition design (no ε(T) data reported)
- [[gap-05-dielectric-reliability-research-notes]] — verified dopant T_C slopes (Zr, Sn, Hf, Sr, A/B-site Ca, BiYbO₃, NaNbO₃), 2026-12-09
