---
title: "Research notes: MLCC application design rules for electrical stress"
type: source
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-02-electrical-stress-design-rules.md
tags:
  - survey
status: complete
importance: high
---

# Research notes: MLCC application design rules for electrical stress

**Source:** `resources/design-rules/dr-02-electrical-stress-design-rules.md` (collected 2026-12-08; 35 sources).

## What it is

Application-side rules that keep an MLCC inside its electrical stress envelope: ripple current and self-heating, AC voltage limits, voltage derating (vendor, automotive, NASA, ESA), surge / pulse / dV/dt / hot-plug, ESD, and high-voltage arc-over and safety parts. Primary inputs are vendor FAQs and caution pages (Murata, KYOCERA), KEMET/Knowles/Vishay application notes, NASA EEE-INST-002 and ESA ECSS-Q-ST-30-11C Rev.2. TDK pages and the AEC-Q200-002 PDF could not be fetched; those values are snippet-level.

## Key claims

- **Ripple current is a self-heating limit, not a current rating.** Murata, TDK and KYOCERA use ΔT < 20 °C measured at 25 °C ambient; the surface temperature including the rise must stay ≤ the upper category temperature. KEMET zones: ≤ 25 °C low risk, 25-50 °C medium, > 50 °C thermal-runaway risk. ΔT = I²·ESR·R_th; worked example 5 A_rms, 40 mΩ, 32 °C/W → ≈ 32 °C. See [[ripple-current-self-heating]].
- **AC voltage:** DC + AC peak ≤ U_R; pure AC peak-to-peak ≤ U_R, i.e. V_rms < U_R/(2√2). Example: 500 V C0G 1210 → 176 V_rms. Low frequency is voltage-limited, high frequency heat-limited.
- **Derating:** vendors require applied voltage including surge and ESD ≤ U_R and publish no general derating factor. Murata: estimated life > 5 years, extendable at ≤ 80 % U_R and ≤ T_max − 20 °C; its example model uses n = 3 and θ = 8 °C. NASA EEE-INST-002: factor 0.60 at ≤ 110 °C ambient on DC + peak AC, and ≥ 100 V rated parts for < 10 V circuits. ESA: 60 % to 85 °C case, linear to 40 % at 110 °C. The "50 %" figure is only a rule of thumb. See [[voltage-derating-mlcc]].
- **Surge:** no vendor MLCC surge rating (1.2-1.5 × U_R) was found; AEC-Q200 has no surge test for ceramics; DWV (250 % U_R ≤ 250 V parts; 120-200 % for 500-1 000 V parts) is a screen, not an application rating. Hot-plugged low-ESR inputs ring to nearly 2 × V_in (TI: > 100 V on a 54 V input). See [[surge-esd-robustness-mlcc]].
- **ESD:** AEC-Q200-002 uses 150 pF / 2 kΩ with classes 1A (< 500 V) to 6 (≥ 25 kV air); IEC 61000-4-2 uses 150 pF / 330 Ω. Small-C, small-size parts are most exposed because they take most of the gun voltage.
- **High voltage:** arc-over risk stated at > 1 000 V (Vishay) yet a 500 V 1812 failure is shown; KYOCERA AVX advises coating from 600 V. Board slots, coating, or internal serial / shield electrodes are the fixes. [[iec-60384|IEC 60384-14]] impulse: X1 4 kV, X2 2.5 kV, Y1 8 kV, Y2 5 kV. See [[high-voltage-and-safety-mlcc]].

## Conflicts recorded in the note

- Self-heating limit 20 °C (Murata/TDK/KYOCERA) vs 25 °C "low risk" (KEMET TechTopic).
- Space derating 0.60 (NASA, ESA) vs generic 50 %.
- Arc-over onset > 1 000 V vs a documented 500 V failure and coating advice from 600 V.
- Murata/KYOCERA "static must not exceed U_R" vs Vishay selling 100-200 V MLCCs as ESD absorbers (AEC-Q200-002 class 6).

## Gaps

No generic MLCC surge rating, no automotive OEM derating rule, no per-case R_th table, no MIL-STD-975/1547 factors. The wiki's "≈ 25 V/µm rated field" in [[dielectric-breakdown]] has no primary source; space BME parts work out to 3.5-6.6 V/µm at rated voltage.

## Pages created or updated from this source

[[ripple-current-self-heating]], [[voltage-derating-mlcc]], [[surge-esd-robustness-mlcc]], [[high-voltage-and-safety-mlcc]], [[mlcc-design-rule-checklist]], [[dielectric-breakdown]].

## References

- [[esr-esl-srf]], [[decoupling-design-rules]], [[ac-voltage-coefficient-mlcc]], [[kemet-arcshield]], [[gsfc-mlcc-space-specs]], [[aec-q200-rev-e-2023]], [[kemet-k-sim-tool]]
