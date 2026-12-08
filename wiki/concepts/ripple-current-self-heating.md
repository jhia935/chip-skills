---
title: Ripple Current and Self-Heating (MLCC)
type: concept
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-02-electrical-stress-design-rules.md
tags: []
status: complete
importance: high
---

# Ripple Current and Self-Heating (MLCC)

MLCCs have no industry-standard "allowable ripple current" rating. What vendors actually limit is the **temperature rise** that ripple current causes through ESR. Source: [[mlcc-electrical-stress-research-notes]].

## The rule

| Vendor | Criterion |
|---|---|
| Murata (< 100 V, and X7R/X7T > 200 V) | ΔT < 20 °C, measured at 25 °C ambient; surface temperature in the real circuit ≤ max operating temperature |
| Murata (C0G / U2J > 200 V) | low loss; a load giving 20 °C at rated voltage "may be exceeded" |
| TDK (snippet) | ΔT ≤ 20 °C above ambient, all MLCCs |
| KYOCERA | Class 2 ΔT ≤ 20 °C at 25 °C room; Class 1 dielectric-dependent |
| KEMET TechTopic | ≤ 25 °C low risk, 25-50 °C medium, > 50 °C thermal-runaway risk |

> [!warning] Contradiction: self-heating limit
> Murata, TDK and KYOCERA use 20 °C. KEMET's TechTopic calls up to 25 °C "low risk", while a KEMET training slide uses < 20 °C as "safe for all applications" [dr-02]. Use 20 °C as the design limit unless the vendor's part-specific tool says otherwise.

Murata states there is **no** allowable ripple-current specification and that the load must be confirmed in the circuit; TDK, by contrast, lists allowable ripple per part number in its SEAT tool [dr-02].

## Physics

ΔT = I_rms² · ESR(f) · R_th

- ESR must be taken **at the ripple frequency** (see [[esr-esl-srf]]); for Class 2 it also changes with temperature and DC bias.
- R_th (°C/W) depends on the part design and, heavily, on the board: pads, copper, trace width, neighbours, airflow.
- Worked example (KEMET): 5 A_rms, 40 mΩ, 32 °C/W → P ≈ 1.0 W → ΔT ≈ 32 °C (medium risk) [dr-02].
- Measured, 1812 parts: X7R reaches ≈ 40 °C rise near 5 A_rms; C0G and U2J stay ≈ 13 °C at 10 A_rms [dr-02]. Class 1 dielectrics handle far more AC current because their ESR is lower across frequency ([[c0g-npo-dielectric]]).
- Larger cases radiate more and run cooler at the same power, but reaching the same C in a bigger case can raise ESR, so check per part [dr-02].

## Combining with the temperature rating

The surface temperature including self-heating must stay at or below the upper category temperature:

T_amb,max = T_upper − ΔT_self

With ΔT_self = 20 °C: X7R (125 °C) → ambient ≤ 105 °C; X5R (85 °C) → ambient ≤ 65 °C (derived) [dr-02]. ESA additionally treats ESR heating as an ageing accelerant to be covered by temperature margin. Running above the upper temperature lowers capacitance, speeds life degradation ([[prokopowicz-vaskas-equation]]) and can end in a short.

## AC voltage limit at low frequency

At low frequency the limit is voltage, not heat (see [[voltage-derating-mlcc]]): DC + AC peak ≤ U_R, and pure AC peak-to-peak ≤ U_R (V_rms < U_R/(2√2)). KEMET example: KC-LINK 100 nF 650 V is voltage-limited (≈ 230 V_rms) below ≈ 65 kHz and heat-limited above it [dr-02].

## Measuring it

Murata's method for HV X7R parts: K-type thermocouple of ø0.1 mm on the chip, no radiant heat from neighbours, no airflow or fan [dr-02]. A thermal camera with emissivity correction is the usual alternative (g).

## Tools

Murata SimSurfing (self-heating reference curves), TDK SEAT (allowable ripple by part), KEMET K-SIM (R_th, AC current vs frequency, temperature rise) — see [[kemet-k-sim-tool]], [[murata-spice-library-and-curves]], [[vendor-spice-models]].

## Gaps

No vendor table of R_th per case size on a standard board was found; only the K-SIM 32 °C/W example and a 3640 stack figure (≈ 28 °C/W).

## References

- [[mlcc-electrical-stress-research-notes]]
- [[esr-esl-srf]] · [[decoupling-design-rules]] · [[mlcc-design-rule-checklist]]
