---
title: MLCC Design-Rule Checklist (selection and board integration)
type: concept
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-01-standards-and-measurement.md
  - resources/design-rules/dr-02-electrical-stress-design-rules.md
  - resources/design-rules/dr-03-life-and-humidity-reliability.md
  - resources/design-rules/dr-04-board-level-mechanical-reliability.md
tags: []
status: complete
importance: high
---

# MLCC Design-Rule Checklist

A one-page synthesis of the wiki's application rules: what to check, in order, when choosing an MLCC and putting it on a board. Each line points to the page with the numbers and sources. Rules marked (g) are general engineering practice, not a cited limit. Built from [[mlcc-standards-measurement-research-notes]], [[mlcc-electrical-stress-research-notes]], [[mlcc-life-humidity-reliability-research-notes]] and [[mlcc-board-level-reliability-research-notes]].

## 1. Capacitance you actually get

| Check | Rule | Page |
|---|---|---|
| Measurement basis | Datasheet C is at 1 kHz (≤ 10 µF) or 120 Hz (> 10 µF), 0.5-1.0 Vrms, no DC bias, referred to an ageing time. Compare vendors only at the same conditions | [[mlcc-measurement-conditions]] |
| DC bias | Class 2 loses C with field V/t. Same nominal 0805 X7R 10 µF 6.3 V: −35 to −65 % at 6.3 V, −12 to −32 % at 3.3 V across vendors. Use the vendor curve for the exact part | [[dc-bias-derating]] |
| Temperature | X7R ±15 %, X5R ±15 %, C0G ±30 ppm/K, over the class range; TCC and bias interact | [[temperature-coefficient-of-capacitance]], [[tcc-dc-bias-interaction]] |
| Ageing | Class 2 decays per decade of time after the last heat; reflow resets it | [[aging-class-2]], [[dc-bias-aging]] |
| AC level | Class 2 C rises with AC amplitude; small-signal use reads lower | [[ac-voltage-coefficient-mlcc]] |
| Tolerance | Add initial tolerance (±10 / ±20 %) on top | [[eia-rs-198-dielectric-classes]] |

(g) Effective C ≈ nominal × (1 − tolerance) × (1 − bias loss) × (1 − TCC) × (1 − ageing). If that misses the requirement, go up a case size or voltage rating before adding parts.

## 2. Voltage and electrical stress

| Check | Rule | Page |
|---|---|---|
| Applied voltage | DC + AC peak (or AC peak-to-peak) + worst transient ≤ U_R; includes surge and ESD | [[voltage-derating-mlcc]] |
| Life margin | Murata: ≤ 80 % U_R and ≤ T_max − 20 °C to extend life beyond 5 years. NASA 0.60 at ≤ 110 °C; ESA 60 % → 40 % at 85-110 °C. "50 %" is only a rule of thumb | [[voltage-derating-mlcc]] |
| Category voltage | High-CV Class 2 with U_R ≤ 16 V rated at 85 °C: only 0.63 × U_R allowed at 125 °C (IEC) | [[iec-60384]] |
| Low-voltage rails, high rel | NASA: < 10 V circuits use ≥ 100 V-rated parts (thickness rule) | [[voltage-derating-mlcc]] |
| Hot-plug inputs | Low-ESR input rings to ≈ 2 × V_in: U_R ≥ 2 × V_in,max or damp/clamp | [[surge-esd-robustness-mlcc]] |
| ESD at connectors | Small-C parts take most of the ESD gun voltage; use ≥ 1 nF / ≥ 50-100 V or ESD-rated parts behind a TVS (g) | [[surge-esd-robustness-mlcc]] |
| Ripple | ΔT_self < 20 °C at 25 °C ambient; surface temperature ≤ upper category temperature, so X7R ambient ≤ 105 °C at full 20 °C rise | [[ripple-current-self-heating]] |
| AC across the part | V_rms < U_R / (2√2); high frequency becomes heat-limited | [[ripple-current-self-heating]] |
| dV/dt, snubbers, pulse | C0G / U2J; check ΔT at the real edge rate | [[surge-esd-robustness-mlcc]] |
| High voltage (≥ 500 V) | Plan for surface arc-over: slot or mask removal under the chip, coating, or shielded / serial-electrode parts | [[high-voltage-and-safety-mlcc]] |
| Mains positions | Certified X/Y parts only (IEC 60384-14); +10 % mains margin | [[high-voltage-and-safety-mlcc]] |
| Acoustic noise | Class 2 parts sing under AC/pulse load; C0G, smaller case, or interposer/metal-frame parts | [[mlcc-acoustic-noise]] |

## 3. Life and environment

| Check | Rule | Page |
|---|---|---|
| Life model | P-V acceleration with part-specific n (3-9) and Ea (0.9-2.2 eV); BME has two failure modes — do not extrapolate a single line | [[accelerated-life-testing-mlcc]], [[prokopowicz-vaskas-equation]], [[bme-reliability-model]] |
| Vendor FIT | Valid for random failures at 25 °C / 50 % U_R only; says nothing about cracks or humidity | [[accelerated-life-testing-mlcc]] |
| Grade | Automotive: AEC-Q200 (life at **1 ×** U_R, max T, 1 000 h; 85/85 with 1.3-1.5 V leg; 1 000 temperature cycles). Space: MIL-PRF-123/-32535, GSFC BME rules | [[aec-q200-rev-e-2023]], [[gsfc-mlcc-space-specs]] |
| Humidity | Failures go through cracks or terminations. Ag-epoxy soft terminations can grow Ag dendrites; ask whether a soft-term part is Ag- or Cu-epoxy | [[humidity-reliability-mlcc]], [[soft-termination-mlcc]] |
| Coating | Silicone helped against liquid/salt; acrylic did not change bulk THB. Keep coating out of the stand-off gap | [[humidity-reliability-mlcc]], [[board-flex-cracking-mlcc]] |
| IR | Spec form is min(MΩ, R·C s); large-C parts are limited by the R·C product | [[insulation-resistance]] |

## 4. Board integration

| Check | Rule | Page |
|---|---|---|
| Placement near flex | Keep 5-10 mm from board edges, break lines, screws, connectors | [[board-flex-cracking-mlcc]] |
| Orientation | Long axis **parallel** to the bend or break line | [[board-flex-cracking-mlcc]] |
| Depaneling | Router > disc/jig > hand; slots along the break line (−50 % stress) | [[board-flex-cracking-mlcc]] |
| Process strain | 500 µε (life-critical) / 1 000 µε (consumer), Murata; gauge empty sites with a rosette | [[board-flex-cracking-mlcc]] |
| Large cases in flex zones | Soft termination (crack at ≈ 5-8 mm vs ≈ 2 mm), or split into smaller parts (g) | [[soft-termination-mlcc]] |
| Pads and solder | Moderate fillet; reflow ≥ 0.2 mm up the end; avoid oversize paste; symmetric pads against tombstoning | [[mlcc-pcb-layout-rules]], [[solder-joint-thermal-cycling-mlcc]] |
| Temperature cycling | Pb-free fillets crack by 3 000 cycles on large bodies; prefer smaller cases or polymer termination for wide ΔT | [[solder-joint-thermal-cycling-mlcc]] |
| Hand soldering / rework | Preheat ≥ 150 °C; ΔT within vendor limit (≤ 130 °C for 1210+); iron ≤ 280-350 °C, ≤ 5 s; no forced cooling; no iron above 1210 | [[soldering-thermal-shock-mlcc]] |
| Shock / vibration | Avoid resonant antinodes for large MLCCs; no ultrasonic cleaning of populated boards (g/Murata) | [[board-flex-cracking-mlcc]] |
| PDN placement | Minimize loop inductance; vias at pads; same-value parallel parts | [[decoupling-design-rules]], [[esr-esl-srf]] |

## Worked example: 10 µF X7R 6.3 V on a 3.3 V rail (g)

1. **Bias:** an 0805 part loses 12-32 % at 3.3 V depending on vendor; a 1210 X7R 10 µF 6.3 V loses ≈ 10 % even at 6.3 V ([[dc-bias-derating]]). If the circuit needs ≥ 7 µF effective at 85 °C after tolerance and ageing, the worst-case 0805 (10 × 0.9 × 0.68 × 0.85 ≈ 5.2 µF before ageing) fails, while the 1210 (≈ 6.9 µF on the same arithmetic) is marginal — so check the specific vendor curve, or move to a higher voltage rating (thicker layers) and recheck.
2. **Voltage:** 3.3 V is 52 % of 6.3 V — inside Murata's 80 % guidance; above NASA's 0.60 only if transients push it past 3.8 V. Check for hot-plug or load-step overshoot.
3. **Ripple:** if it is a buck output cap, compute I_rms²·ESR·R_th and keep < 20 °C.
4. **Board:** an 1210 near a connector or break line is the case most exposed to flex cracking — keep it ≥ 5-10 mm away, align it parallel to the edge, or choose soft termination for automotive.
5. **Assembly:** no hand soldering of 1210 without ≥ 150 °C preheat.

The trade-off — larger case for bias stability vs smaller case for flex and cycling robustness — is the core tension in Class 2 selection.

## Open items

- AEC-Q200-005 board-flex text, IEC 60384-22 Ed. 4 numeric tables, and any automotive OEM derating rule were not read; see the source pages' Gaps.
- Commercial thin-layer BME rated field (V/µm) has no primary source in the wiki ([[dielectric-breakdown]]).

## References

- [[mlcc-standards-measurement-research-notes]] · [[mlcc-electrical-stress-research-notes]] · [[mlcc-life-humidity-reliability-research-notes]] · [[mlcc-board-level-reliability-research-notes]]
- [[failure-modes-mlcc]] · [[mlcc-pcb-layout-rules]] · [[decoupling-design-rules]]
