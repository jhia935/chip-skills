---
title: X5R (Class II Lower-Temp Dielectric)
type: concept
created: 2026-05-20
updated: 2026-12-09
status: complete
importance: medium
sources:
  - rohm-ceramic-cap-app-note.md
  - epci-high-cv-mlcc-bias-aging.md
  - resources/literature/gap-05-dielectric-reliability.md
tags:
  - paper
---

# X5R (Class II Lower-Temp Dielectric)

The volume-dominant Class II dielectric for **consumer electronics** (smartphones, tablets, laptops). Operating range **−55 to +85 °C** with ΔC ≤ ±15 %. The "5" digit (T_max = +85 °C) is the **only** difference from [[x7r-dielectric|X7R]]; everything else — chemistry, εr range, voltage spec format — is essentially the same.

## Why X5R exists despite X7R being superior
- **Lower cost**: relaxed T_max → less stringent dopant engineering → ~ 10–20 % cheaper per µF than equivalent X7R.
- **Higher CV per case**: vendors can use slightly higher-εr (less heavily doped) BaTiO₃ because they don't have to maintain stability up to 125 °C → more cap in the same case size.
- **Consumer electronics rarely sees > 70 °C**: smartphone PCB ambient ~ 40–55 °C, server motherboards ~ 70 °C. The X7R extra 40 °C of stable range is unused.

## Spec envelope
- **EIA code**: X = T_low −55 °C, 5 = T_high **+85 °C**, R = ΔC ±15 %.
- **Aging rate**: typically ~ 5 %/decade-hour (higher than X7R because less doping → faster domain re-orientation).
- **DF max**: 2.5 % at 25 °C, 1 kHz, low V_AC.
- **εr range**: 1000–3000 typical for commercial X5R (vs 600–4000 for X7R).

## DC-bias derating
Generally **worse** than X7R for the same nominal cap and case size. [[epci-high-cv-mlcc-bias-aging|EPCI 2019]] data:
- 1 µF / 6.3 V / 0402 / X5R: drops ~ −70 % at 6.3 V_dc
- Same case / value as **X7R**: drops ~ −40 % at 6.3 V_dc

The mechanism: X5R formulations sit closer to the bulk BaTiO₃ Curie peak (no engineered shifting → higher peak εr at 25 °C → harder field-pinning behavior).

## When to use X5R
- **Smartphone / consumer**: low-cost, low-thermal-stress decoupling
- **High-cap bulk decoupling** (10 µF+) in 0805/1206 cases where X7R would be more expensive or unavailable
- **Battery-management** in handhelds (ambient < 60 °C)

## When NOT to use X5R
- Automotive (T_max routinely exceeds 85 °C)
- Industrial high-T (steel mill electronics, oil/gas)
- Anywhere ambient + [[ripple-current-self-heating|self-heating]] could push the part past 85 °C
- **High-reliability** apps: the looser aging spec compounds with DC-bias-aging

## Ho-doped X5R-type Ni-MLCC data (evidence checked 2026-12-09)
One academic X5R-type BME formulation with full dopant disclosure: 100BT + 0.5MgO + x·HoO₃/₂ + 0.1MnO + 1.5BaSiO₃ (x = 0–2.0 atom%), ~0.35 µm hydrothermal BT, 21 layers, fired 1280 °C reducing [chazono-2004].
- In this Mg-co-doped X5R-type Ni-MLCC, raising Ho from 0 to 0.5 atom% raises the low-temperature (shell) εr peak from about −40 °C to a 50–60 °C plateau, while the core peak stays at 125 °C for every Ho level ([chazono-2004]).
- In the same part, batch Ho sets HALT life (150 °C, 18 V/µm) in a threshold pattern: zero characterized life up to 0.1 atom%, improved at 0.5 atom% and longest above 0.8 atom%, with the gain above about 0.7 atom% tied to Ho at the grain boundary because shell Ho saturates below about 1 atom% ([chazono-2004]).
- Ho above 0.8 atom% lowers εr, ascribed to grain growth inhibited by Ho at the grain boundary ([chazono-2004]).
- The core peak at 125 °C contradicts the idea that X5R/X7R formulations shift T_C with Zr/Sr; see [[curie-temperature]] and [[gap-05-dielectric-reliability-research-notes]].

## ROHM size/V_r comparison (10 µF / B-char ≈ X7R; lessons apply to X5R too)
- Same V_r, smaller case → thinner d → larger E → worse DC-bias derating
- Same case, lower V_r → thicker d for the same nominal cap → better DC-bias derating
- See [[rohm-ceramic-cap-app-note|ROHM 62AN089E]] for the concrete charts (1608 vs 2012 vs 3216 at 10 µF / 10 V).

## Cross-references
- [[x7r-dielectric]]
- [[dielectric-class-comparison]]
- [[eia-rs-198-dielectric-classes]]
- [[dc-bias-derating]]
- [[aging-class-2]]
- [[core-shell-batio3]]

## References
- [[rohm-ceramic-cap-app-note]]
- [[epci-high-cv-mlcc-bias-aging]]
- [[psma-ceramic-capacitor-basics]]
- [[murata-grm-series-tcc-data]]
- [[gap-05-dielectric-reliability-research-notes]] — Chazono 2004 Ho X5R-type data (2026-12-09)
