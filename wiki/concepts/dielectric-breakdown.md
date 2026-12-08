---
title: Dielectric Breakdown
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: medium
sources:
  - escies-bme-mlcc-high-reliability.md
  - psma-ceramic-capacitor-basics.md
  - mlcc-electrical-stress-research-notes.md
  - mlcc-standards-measurement-research-notes.md
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - paper
---

# Dielectric Breakdown

The catastrophic loss of insulating capability of a dielectric when the electric field exceeds a material-specific threshold. For MLCCs, breakdown manifests as a low-resistance short across one dielectric layer (intrinsic) or as surface arcing between terminations (extrinsic). Sets the **upper hard limit on operating voltage**.

## Two regimes

### Intrinsic dielectric breakdown
Bulk-driven, set by the **dielectric strength** of the material in V/µm. Mechanisms:
- **Avalanche / impact ionization**: at very high fields (~ 10² V/µm) free carriers gain enough energy to ionize lattice atoms, creating more carriers in a runaway cascade.
- **Thermal runaway**: leakage current heats a local region, which raises its conductivity (negative dV/dT), which raises current further → local melt-through.
- **Defect-localized**: a pre-existing extrinsic defect (pore, second-phase inclusion, grain-boundary irregularity) concentrates the field locally → breakdown happens there well below the bulk intrinsic limit. This is the dominant mode in real MLCCs.

### Surface arcing (creepage)
Discharge **across the surface** between opposite-polarity terminations or between a termination and an internal-electrode edge. Drivers:
- Humidity (water film raises surface conductivity)
- Surface contamination (flux, dust)
- **Creepage distance** = chip length minus 2× end-margin
- Local field intensification at sharp terminations / electrode edges

Surface arcing happens at fields **much lower** than bulk intrinsic breakdown — typically 1–3 V/µm of surface gap vs 50–200 V/µm of bulk dielectric strength.

## Typical numbers (BaTiO₃-based BME X7R)
| Quantity | Value |
|---|---|
| Intrinsic bulk breakdown | 80–150 V/µm (laboratory) |
| Defect-localized breakdown | 25–50 V/µm (real parts) |
| **Rated field for commercial X7R BME** | ≈ 25 V/µm (typical; unsourced — see callout) |
| Withstanding voltage test (250 % rated V, 1–5 s) | implicit field 60+ V/µm |
| [[bme-c0g|BME C0G CaZrO₃]] breakdown at 150 °C | **> 200 V/µm** (much higher than BaTiO₃-based) |

The CaZrO₃ advantage at high T is one of the key reasons BME C0G works for energy-storage and pulse applications.

> [!warning] Unsourced value: rated field
> The ≈ 25 V/µm rated-field figure has no primary citation. Space-grade BME X7R (GSFC S-311-P-838 minimum fired thickness) works out to only 3.5–6.6 V/µm at rated voltage, ≈ 2.1–3.9 V/µm after NASA's 0.60 derating ([[mlcc-electrical-stress-research-notes]], [[voltage-derating-mlcc]]). Commercial high-CV parts run much higher fields than space parts, but a measured value still needs cross-section data.

## Withstanding voltage test (DWV)
A production screen and qualification test, not an application rating ([[surge-esd-robustness-mlcc]]):
- **AEC-Q200 Rev E Table 2:** 250 % of rated voltage. The Rev E text gives only the percentage.
- **[[iec-60384|IEC 60384-21]]/-22:** 1 min for qualification, 1 s lot-by-lot, charging current ≤ 50 mA ([[mlcc-measurement-conditions]]).
- **Vendors:** Samsung 250 % (Class 2) / 300 % (Class 1), 1–5 s, < 50 mA; Würth 5 s; KEMET 5 ± 1 s. High-voltage parts use 120–200 %.

> [!warning] Contradiction: DWV duration and current
> This page previously attributed "1–5 s, < 50 mA" to AEC-Q200 Table 2B. Those values come from Samsung's datasheet, not AEC-Q200; IEC uses 1 min / 1 s ([[mlcc-standards-measurement-research-notes]]).

## Breakdown-voltage (VBR) ramp test

- In Teverovsky's constant-voltage-ramp tests on one BME part type (0805 1 µF 10 V), ramp rates from 25 to 100 V/s gave no significant variation in VBR and current limits from 1 to 10 mA gave no substantial variation, and the failures were thermal breakdown ([teverovsky-carts-2014] slide 9).
- Testing in oil increases VBR by 10 % to 50 % compared with air, so VBR values measured in different media are not comparable ([teverovsky-carts-2014] slide 9).
- BME VBR distributions are "in most cases" bimodal, with a high-voltage intrinsic mode (standard deviation about 4 % of the mean) and a low-voltage subgroup that marks defects ([teverovsky-carts-2014] slide 10).
- For low-voltage BME parts VBR exceeds 15 × U_R, and for U_R = 50 V parts it is 17-45 × U_R ([teverovsky-carts-2014] slide 13).
- NASA's proposed lot-acceptance procedure (a proposal, not industry practice) ramps 50 samples in oil (and in air for one group) at 10 mA maximum, 25 V/s for C ≥ 1 µF and 100 V/s for C < 1 µF, rejects lots with VBRmin < 0.5 × VBR75 in oil, and limits a flash screen in air to 0.5 × VBR75 in air ([teverovsky-carts-2014] slide 19).
- Cracks lower VBR but leave it well above 2 × U_R, so a DWV at 2-2.5 × U_R passes most cracked parts ([teverovsky-imaps-2013] p. 5); see [[production-test-and-screening-mlcc]].

Vendor patent ramp and trip values (e.g. 50-200 V/s, 1-83 mA) were seen only in search snippets and are not confirmed.

## Mitigation
- **Increase dielectric thickness `d`** — directly raises voltage capability proportionally. Trade-off: fewer layers → lower capacitance.
- **Improve defect control** — narrower powder distribution, better tape casting, no agglomerates. Pushes the defect-localized breakdown closer to intrinsic.
- **Serial / cascade electrode designs** — split chip into N series sub-caps so each sees V/N (KEMET historical HV approach, before [[kemet-arcshield|ArcShield]]).
- **Shield electrodes** — [[kemet-arcshield]] redistributes the surface field to lengthen the effective creepage path.
- **Conformal coating** — low-K coating over the chip lengthens creepage path and suppresses surface ionization. Drawbacks: damage / voids defeat protection.

## Design field (V/µm) is a technology-node parameter, not a fixed constant

A subtle but important point for any design tool (see [[dielectric-layer-thickness-floor]] and the [[capacitance-simulation-from-recipe-and-geometry|chip-sim]] `mlcc-design` skill): the **per-µm field used to *size* the dielectric** (`E_design`, the code's `eField`) is **not the intrinsic dielectric strength**. It is a **derated working field set by the lifetime-reliability target**, and it therefore **drifts upward with every technology generation**.

- **Two different fields, don't conflate them:**
  - *Intrinsic / breakdown field* (BDV): 80–150 V/µm bulk, 25–50 V/µm defect-limited — the short-term "it shorts here" limit. A near-material property.
  - *Design (rated) working field*: ≈ 25 V/µm for commercial X7R BME — chosen **well below** breakdown so the part survives its rated life. Set by **[[insulation-resistance|IR]]-degradation reliability** ([[oxygen-vacancy-migration]] field acceleration, the [[prokopowicz-vaskas-equation]], [[weibull-distribution]] TTF, and the [[bme-reliability-model|grains-per-layer gate]]), **not** by the breakdown limit.
- **Why it moves:** material improvement (core-shell RE-doped [[core-shell-batio3|BaTiO₃]], tighter defect control), process improvement (better tape casting, sintering uniformity, thickness control), and design changes (floating-electrode, series) all let the **same rated voltage run at a thinner `d`** → the usable design field **rises**. The intrinsic↔rated gap is the reliability/defect margin, and it **narrows as the technology matures**.
- **Consequence — a hard-coded `V/µm` per grade encodes a snapshot.** A frozen `eField` will over-thicken next-gen materials (under-predicting achievable CV) and over-thin weaker ones. The criterion itself is still needed (you must cap the field to size `d`), but it should be a **measured / calibrated, node-dependent parameter** — the same *measure-then-calibrate* stance the sim already uses for effective ε_r — or **derived from the reliability model** so material/process gains flow through automatically.
- **How real data exposes this:** datasheets publish **rated V and thickness `d`, never V/µm**. Plotting measured `V/d` across a real lineup shows the node dependence directly — the fixed grade values (`commercial 30`, `automotive 22`) are revealed as single points on a moving distribution.

> [!note] Simulator status
> `simulator/tier1.js` currently hard-codes the design field in **two** places — `GRADES[*].eField` (grade-aware path) and the voltage-banded `eDesign()` (legacy `solveRecipe`). Both are flagged in-code as node-dependent assumptions to be replaced by a calibrated/reliability-derived field. This is a known limitation, surfaced to skill users in the CLI output and `SKILL.md`.

## Implications for the simulator
- Rated voltage `V_r = E_rated · d`. For X7R BME, `E_rated ≈ 25 V/µm`. For BME C0G, can go higher.
- Surface arcing check: `V_r / (chip_length − 2·m_end) < E_creepage_limit` (≈ 1–3 V/µm depending on coating).
- High-V parts (≥ 100 V) need explicit serial or shield designs — surface limit, not bulk limit, becomes the constraint.

## Cross-references
- [[failure-modes-mlcc]]
- [[case-size-geometry]]
- [[kemet-arcshield]]
- [[cazro3]]
- [[batio3]]
- [[insulation-resistance]]

## References
- [[escies-bme-mlcc-high-reliability]] — quantitative BDV(T) for BME C0G
- [[psma-ceramic-capacitor-basics]] — surface arcing physics
- [[aec-q200-rev-e-2023]] — withstanding voltage test conditions
- [[gap-06-measurement-methods-research-notes]] — VBR ramp test and distributions
