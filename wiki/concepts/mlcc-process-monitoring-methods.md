---
title: MLCC Process Monitoring Methods (firing atmosphere, temperature, shrinkage, termination checks)
type: concept
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - process-metrology
status: draft
importance: medium
---

# MLCC Process Monitoring Methods

How the process parameters quoted on [[bme-sintering-atmosphere]], [[mlcc-manufacturing-process]] and [[termination-and-plating]] are measured, what each method can and cannot see, and where it sits in the flow. Electrical product measurement is on [[mlcc-measurement-conditions]] and [[production-test-and-screening-mlcc]]; structural analysis of fired chips is on [[mlcc-failure-analysis-techniques]]. Source: [[gap-06-measurement-methods-research-notes]].

## Firing atmosphere (PO₂, dew point)

- Kiln PO₂ is measured in-process with a Y₂O₃-stabilised zirconia oxygen cell (one Pt electrode in air, one in the furnace gas) using PO₂ = 0.2·exp(4FE/RT), where T is the gas/tube temperature, so the cell temperature must be known ([us4752858]).
- In the Matsushita lab tube-furnace example (Cu or Cu-5 wt % Ag inner electrodes), the N₂/H₂ ratio was adjusted to hold PO₂ at about 1×10⁻⁵ to 1×10⁻¹⁰ atm during firing at 840-1060 °C, with 400 °C/h heating and cooling and a 2 h hold ([us4752858]).
- Murata logs the zirconia-cell EMF against time through firing (1150-1300 °C, about 2 h) and cooling, and raises PO₂ during cooling to at least 1.0×10⁴ times the firing PO₂ by cutting the H₂/N₂ flow ratio "from 1/100 to 0.1/100" and adding steam; the text read gives no sensor construction or EMF values ([us8040658]).
- Converting the repo's reported sensor EMFs at 850 °C with the Nernst equation (0.209 atm air reference, RT/4F = 0.02419 V) gives PO₂ ≈ 1.3×10⁻¹³ atm at 680 mV (0.1 % H₂) and ≈ 4.7×10⁻¹⁵ atm at 760 mV (0.5 % H₂), so more H₂ gives a higher EMF and a lower PO₂ (arithmetic in the gap-06 note on EMF values from [us12374492]).
- Dew point in hot forming gas is not measured directly but calculated from the zirconia PO₂ plus an operator-entered H₂ % through the H₂O ⇌ H₂ + ½O₂ equilibrium, because "measuring water with standard instrumentation is impossible much above 60°C" ([csensotec-fga-wp] p. 7).
- The dew-point calculation is valid only above 500 °C, because below that hydrogen and oxygen do not re-associate on the sensor, and any error in the entered H₂ % propagates into the dew point ([csensotec-fga-wp] p. 11).
- In that analyser the zirconia sensor runs at 664 °C and a type-K thermocouple is used above 664 °C; a Langmuir Pt-surface steam-dissociation correction is applied ([csensotec-fga-wp] pp. 8, 11).
- A vendor gas analyser family (Rapidox 1100 with internal sensor, 2100 with remote sensor) is marketed for ceramic-capacitor kilns to "monitor sub-ppm oxygen levels in forming gas", but the page does not state the sensor type or whether sampling is in-situ or extractive ([csensotec-cc-web]).

## Kiln temperature

- In a research roller-hearth kiln, chamber temperature uniformity was measured with a fixed array of 21 thermocouples and found to be ±2.2 °C at 1300 °C; this is an equipment-qualification measurement on a research kiln, not a production profile ([lee-2013-rhk-kais]).

## Shrinkage and sintering curve

- Chip shrinkage in development is reported as (1 − L1/L0) × 100 on the body length, averaged over five samples, with no instrument named and only one axis measured ([us11264174]).
- In that Murata example (unfired length L0 = 1.16 mm), shrinkage was 12.9-19.5 % over firing at 1145-1195 °C; it never fell with firing temperature, samples 2 and 3 rose at every step, and sample 1 stayed at 12.9 % from 1145 to 1165 °C before rising ([us11264174]; corrected 2026-12-09: the note first said shrinkage rose with temperature for all three compositions).
- Sintering curves are measured off-line in development with a push-rod dilatometer (NETZSCH 402E, 2 % H₂/Ar, 15 °C/min up, 50 °C/min down) on green chips and with an optical dilatometer (TOM-AC, 0.4 µm resolution, one image per 60 s) on bulk electrode material and X5R dielectric ([yan-thesis-2013]).
- Finished-chip thickness is measured in-line by a light-section laser thickness meter on a glass-disk inspector, which measures the fired product, not shrinkage itself ([us9404732]).

## Termination and solderability checks

- Solderability by wetting balance (IEC 60068-2-69, bath or globule method) is a qualification / incoming test whose data are "not intended to be used as absolute quantitative data for pass–fail purposes" ([iec-60068-2-69-pv] clause 1).
- IEC 60068-2-69 makes Annex C normative for SMDs of size 0603M (0201) and smaller, and its globule masses are 200/100/25/5 mg for 4/3.2/2/1 mm pins ([iec-60068-2-69-pv]).
- IEC 60068-2-69 Table 1 lists steam preconditioning conditions A-D for non-tin finishes only, so for Sn-plated MLCC terminations only condition E (120 °C / 85 % RH pressurised vapour, 4 h) and F (155 °C dry bake, 4 h) apply ([iec-60068-2-69-pv]).

## Not found or unconfirmed

Production kiln sensor placement (per zone, exhaust, in-situ vs extractive); travelling-logger profiling of MLCC kilns; fired-chip camber measurement; paste metal content by TGA; optical print-thickness metrology; XRF plating-thickness conditions for MLCCs and their sampling rate; wetting-balance acceptance values for MLCCs. Snippet-level claims that strongly reducing gas or carbon fouling cause zirconia-cell errors are not confirmed. See [[gap-06-measurement-methods-research-notes]].

## Cross-references

- [[bme-sintering-atmosphere]] · [[mlcc-manufacturing-process]] · [[termination-and-plating]] · [[dielectric-shrinkage-in-mlcc-stack]]
- [[mlcc-failure-analysis-techniques]] — structure of the fired chip
- [[production-test-and-screening-mlcc]] — end-of-line test

## References

- [[gap-06-measurement-methods-research-notes]]
