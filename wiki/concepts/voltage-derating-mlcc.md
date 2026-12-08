---
title: Voltage Derating (MLCC)
type: concept
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-02-electrical-stress-design-rules.md
  - resources/design-rules/dr-01-standards-and-measurement.md
  - resources/design-rules/dr-03-life-and-humidity-reliability.md
tags: []
status: complete
importance: high
---

# Voltage Derating (MLCC)

How far below the rated voltage U_R an MLCC should run. Two separate reasons to derate: **life** (degradation is field- and temperature-activated, see [[prokopowicz-vaskas-equation]]) and **capacitance** (Class 2 loses C under DC bias, see [[dc-bias-derating]]). This page covers the life/stress rules. Sources: [[mlcc-electrical-stress-research-notes]], [[mlcc-standards-measurement-research-notes]].

## What counts as "applied voltage"

- IEC 60384: DC + peak AC, or peak-to-peak AC, whichever is greater, must be ≤ U_R ([[iec-60384]]).
- Murata, KYOCERA: zero-to-peak (DC + AC peak) ≤ U_R; pure AC or pulse peak-to-peak ≤ U_R; surge, static and switching transients included [dr-02].
- KEMET: V_P + V_DC < U_R and V_P < U_R/2, i.e. V_rms < U_R/(2√2) for symmetric AC [dr-02].
- NASA and ESA apply their factor to DC + peak AC [dr-02].

## Rules by regime

| Regime | Rule | Source |
|---|---|---|
| Commercial / automotive vendors | no fixed factor; never exceed U_R including transients | Murata, KYOCERA, Vishay [dr-02] |
| Murata life guidance | estimated life > 5 years (1 % cumulative failure); extendable beyond 5 years at ≤ 80 % U_R and ≤ T_max − 20 °C | Murata caution page [dr-02] |
| IEC category voltage | high-CV Class 2 with U_R ≤ 16 V and T_R = 85 °C: U_C = 0.63 × U_R at 125 °C | IEC CDV 60384-22 [dr-01] |
| NASA GSFC EEE-INST-002 | factor 0.60, max ambient 110 °C; < 10 V circuits must use parts rated ≥ 100 V (Level 1) | Table 4, notes [dr-02] |
| ESA ECSS-Q-ST-30-11C Rev.2 | 60 % of U_R to 85 °C case, linear to 40 % at 110 °C; respect dV/dt rating | Table 6-1 [dr-02] |
| Generic rule of thumb | U_R ≥ 2 × applied (50 %) | Cadence blog only [dr-02] |

> [!warning] Contradiction: "50 % derating for ceramics"
> Widely quoted, but no vendor, AEC or NASA document found sets 50 % as a requirement. NASA uses 0.60, ESA 60 % → 40 %, vendors none [dr-02].

> [!warning] Contradiction: Murata life rule of thumb
> The wiki previously quoted Murata as "≥ 10 yr at 80 % V_rated / (T_max − 20 °C)". Murata's caution page says estimated life > 5 years, extendable beyond 5 years under those conditions, and calls it reference only [dr-02]. See [[aec-q200-rev-e-2023]].

## Why derating extends life

Murata's example model (n = 3, θ = 8 °C per doubling): 1 000 h at 85 °C / 20 V corresponds to ≈ 362 000 h (≈ 41 years) at 65 °C / 5 V, i.e. (20/5)³ × 2^(20/8) ≈ 362 [dr-02]. Voltage exponents for BME parts span 3-9 and activation energies 1.0-2.2 eV, so this acceleration factor can be off by orders of magnitude for a specific part — see [[accelerated-life-testing-mlcc]].

## Rated voltage is not a field

Degradation follows the field E = V/t, not V. Same-rated parts can differ ≈ 3× in dielectric thickness, so a ratio like V/U_R does not transfer between them (Teverovsky, via [dr-03]). Space-grade BME X7R works out to 3.5-6.6 V/µm at U_R (S-311-P-838 minimum thicknesses), ≈ 2.1-3.9 V/µm after the 0.60 factor; commercial high-CV parts run much higher fields (see [[dielectric-breakdown]], [[dielectric-layer-thickness-floor]]). NASA's "≥ 100 V parts for < 10 V circuits" rule is a thickness rule in disguise.

## Practical guidance (g)

1. Sum DC + peak ripple + worst-case transient (hot-plug ringing ≈ 2 × V_in, see [[surge-esd-robustness-mlcc]]) — that is the applied voltage.
2. Commercial: keep it ≤ U_R; aim ≤ 80 % U_R where life beyond 5 years matters.
3. Automotive: no public OEM rule found; ≤ 80 % U_R plus the T_max − 20 °C guidance is the defensible default.
4. Space/high-rel: NASA 0.60 / ESA curve, on top of construction rules in [[gsfc-mlcc-space-specs]].
5. Separately check effective C at the operating bias — a voltage choice that passes life derating can still lose 60-80 % of C ([[dc-bias-derating]]).

## References

- [[mlcc-electrical-stress-research-notes]] · [[mlcc-standards-measurement-research-notes]] · [[mlcc-life-humidity-reliability-research-notes]]
- [[ripple-current-self-heating]] · [[mlcc-design-rule-checklist]]
