---
title: Overview
type: overview
created: 2026-05-19
updated: 2026-12-08
importance: high
status: complete
tags: []
---

# Overview

A synthesis of the MLCC knowledge base built around a single deliverable: a **design simulator** that predicts MLCC behavior from material, sheet thickness, layer count, overlap area, and chip size.

## Current state

The simulator specification lives at [`resources/design-rules/simulator-model.md`](../resources/design-rules/simulator-model.md) and is **v0 — sufficient to build a first-cut simulator**. It defines:

1. **Inputs**: dielectric class, εr₀, grain size r̄, layer thickness d, electrode thickness d_e, layer count N, case size, end/side margins, operating V_DC / V_AC / f / T / t_life.
2. **Capacitance**: `C₀ = εr · ε₀ · A · N / d` with effective area `A = (L − 2m_end)(W − 2m_side)` and an `N_max` budget from `H − 2 d_cover`.
3. **Stress factors**: multiplicative `f_VCC(E) · f_AC(V_AC) · f_T(T) · f_age(t,E,T)` corrections.
4. **Reliability**: Liu's structure × acceleration × Weibull, with two-mode BME acceleration (catastrophic power-law + slow exponential).
5. **Parasitics**: `Z(ω) = √(ESR² + (ωL − 1/ωC)²)` with case-size-keyed ESL.
6. **Voltage rating + arcing checks**.

A worked example (X7R BME 0805, 10 µF/6.3 V) reproduces published vendor envelopes. Open gaps are documented inline in the model file.

## Key themes that emerged

- **Field, not voltage**, is the right independent variable. `E = V/d` drives every Class-II non-ideality.
- **The N amplifier** ([[bme-reliability-model]]): tiny per-layer reliability defects multiply across hundreds of layers in modern BME parts, so dielectric quality at the grain scale is paramount.
- **Grain size is the new dimension**: state-of-the-art parts can no longer just thin the layer — they have to engineer [[core-shell-batio3]] microstructure with rare-earth doping ([[murata]] WO2024247128A1; [[samsung-electro-mechanics]] Tb-Dy patents). The patent activity here in 2024–2025 confirms this is the live competitive frontier.
- **BME vs PME** ([[bme-vs-pme]]) is largely settled (BME for cost / volumetric efficiency), but [[vishay]] still publishes the strongest case for PME on DC-bias-aging robustness.
- **Mechanical failure modes** ([[failure-modes-mlcc]]) — flex cracks, thermal shock, surface arcing — drive case-size and termination-style choices independently of the electrical model.
- **Application design rules are now a layer of their own** ([[mlcc-design-rule-checklist]]). Vendors publish limits, not derating factors: applied voltage including transients ≤ U_R ([[voltage-derating-mlcc]]), self-heating < 20 °C ([[ripple-current-self-heating]]), and no surge rating at all ([[surge-esd-robustness-mlcc]]). Datasheet capacitance is tied to specific measuring conditions and an ageing clock ([[mlcc-measurement-conditions]], [[iec-60384]]).
- **Most field failures are board-level, not dielectric wear-out.** Flex and soldering cracks ([[board-flex-cracking-mlcc]], [[soldering-thermal-shock-mlcc]]) open the path for humidity failures ([[humidity-reliability-mlcc]]); vendor FIT numbers cover neither. The core Class 2 tension is a larger case for DC-bias stability against a smaller case for flex and cycling robustness.
- **Life extrapolation is fragile** ([[accelerated-life-testing-mlcc]]): BME voltage exponents span 3–9 and activation energies 0.9–2.2 eV, both shifting with test conditions, and mixing the two BME failure modes over-predicts life ≈ 6.6×.

## What's intentionally absent

- TDK and Taiyo Yuden catalog data — the catalog PDFs were blocked by anti-bot during download. Their entity pages exist as drafts and pending catalogs should land in `resources/market/` next.
- Paywalled standard texts: AEC-Q200-005 (board flex), AEC-Q200-002 (ESD) and the 2024 IEC 60384-21/-22 numeric tables were not read; values come from vendor paraphrases, drafts and the 2011 JIS translations.
- Automotive OEM derating rules and per-case-size thermal resistance tables — none found publicly.
- Empirical (E₀, p) fits for the VCC sigmoid against published Murata/Samsung curves. Vendor PDFs publish graphs only; digitization is a v1 task.

## Open questions

- Quantitative `εr(grain size)` data points below ~150 nm. The collapse region is reported qualitatively but not curve-fitted in the open literature we've found.
- BME voltage exponent `n` ranges from about 2 to 9 across studies; Yousefian 2023 shows it falls with temperature within one population, which points to method/condition dependence rather than a material constant ([[accelerated-life-testing-mlcc]]).
- Commercial thin-layer BME rated field (V/µm) has no primary source; space parts work out to 3.5–6.6 V/µm ([[dielectric-breakdown]]).
- AEC-Q200 derating — the simulator currently approximates auto-grade as commercial × 0.8; a proper qualification-curve mapping is pending.
