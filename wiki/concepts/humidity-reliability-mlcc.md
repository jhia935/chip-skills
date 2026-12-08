---
title: Humidity Reliability of MLCCs (THB, HSSLV, migration, whiskers)
type: concept
created: 2026-12-08
updated: 2026-12-09
sources:
  - resources/design-rules/dr-03-life-and-humidity-reliability.md
  - resources/design-rules/dr-01-standards-and-measurement.md
  - resources/manufacturing/gap-04-termination-plating.md
tags: []
status: complete
importance: high
---

# Humidity Reliability of MLCCs

Moisture-driven failure in MLCCs: what the humidity tests are, why some use 1.3-1.5 V, what fails in PME vs BME parts, and the role of terminations and coating. Source: [[mlcc-life-humidity-reliability-research-notes]].

**Key point:** an intact MLCC body is essentially moisture-proof. Almost all humidity field failures go through a **crack** or along a **termination** path. Moisture and ions in the gap short electrodes directly or by electrochemical migration (ECM) and dendrites (Teverovsky, NASA).

## Test matrix

| Test | T / RH | Bias | Duration | Notes |
|---|---|---|---|---|
| AEC-Q200 #7 humidity bias | 85 °C / 85 % | U_R **and** 1.3-1.5 V via 100 kΩ | 1 000 h | 77/lot, 0 fail; low-V leg may be dropped if internal electrodes contain no Ag |
| IEC 60384 damp heat steady state | 40 °C / 93 % | none unless detail spec (Class 2: U_R on half if specified) | 4, 10, 21 or 56 days | IR ≥ 1 000 MΩ or 25 s after (Class 2) |
| IEC 60384 accelerated damp heat | 85 °C / 85 % | 50 V or U_R (lower) via 100 kΩ / 6.8 kΩ; 1.5 V check | 168, 500 or 1 000 h | MLCC-only; pass IR ≥ 0.1 × initial [dr-01] |
| IECQ damp heat (BS EN132100, Knowles) | 40 °C / 93 % | 0 V, 5 V, U_R legs (15 each) | 56 days | 45, 0 fail |
| Murata GCM/GRT (automotive) | 85 °C / 80-85 % | per spec | 1 000 h | |
| Murata GRM (general) | 40 °C / 90-95 % | U_R | 500 h | |
| MIL-PRF-123 HSSLV | 85 °C / 85 % | 1.3 ± 0.25 V via 100 kΩ | 240 h | 12/lot, 0 fail |
| JESD22-A110 HAST | 130 °C / 85 % or 110 °C / 85 % | biased | 96 h / 264 h | 96 h ≈ ≥ 1 000 h at 85/85 (snippet) |
| Murata PCBT (patent) | 125 °C / 95 % | 3.2 V | 72 h | fail = IR −1 decade |
| VW80000 K-15 dew | condensing | DC | 5 × 6.5 h | automotive condensation |

## Why a 1.3-1.5 V leg

Low-voltage failure (LVF): IR collapses to ≈ 0.1 kΩ-1 MΩ at bias far below the rating, activated by moisture. A common explanation (g) is that at high bias leakage heating dries or burns out a thin moisture path, while at ≈ 1.5 V it survives, so the low leg catches what high voltage misses. "Derating does not help", and no effective screen exists (NESC, 2011) [dr-03]. First documented 1978; behind the old NASA "≥ 100 V parts" rule.

HSSLV statistics are weak: 12 parts with 0 failures bound the lot defect rate only at ≈ 7.4 % (60 % CL) or 17.5 % (90 % CL) (derived). Today LVFs come more from soldering and handling cracks than from manufacturing defects.

## PME vs BME

| | PME (Ag/Pd electrodes) | BME (Ni electrodes) |
|---|---|---|
| Migrating species | Ag dendrites, even at 40 % RH and 0.4 V | Termination metals (Cu, Sn, Pb) migrate into the crack; Ni forms high-resistance deposits |
| Failed IR | 1-100 Ω (conductive Ag oxide) | ≈ 4 decades higher; > 30 MΩ when dry |
| Cracked parts failing HSSLV | all | 16 % of 93 |
| Voltage dependence | fails at 1.3 V | failures grow with voltage; "cracks can be revealed by THB at V ≫ 1.3 V" |
| Drying | does not restore IR | partial |

Construction matters: thicker cover plates fail less when cracks start at the surface ([[mlcc-margin-cover-design-rules]]). Hand soldering at 320 °C without preheat cracked half the BME samples ([[soldering-thermal-shock-mlcc]]).

> [!warning] Contradiction: is low-voltage humidity testing relevant to BME?
> AEC-Q200 lets parts with Ag-free internal electrodes skip the 1.3-1.5 V leg, and MIL/NASA BME qualification drops HSSLV. But 16 % of cracked BME parts still fail HSSLV, BME crack failures grow with voltage (so the 1.3 V leg misses them), and BME parts with **Ag-epoxy flex terminations** grow Ag dendrites at 1.5 V [dr-03]. "Ag-free electrodes" does not mean "Ag-free terminations".

## Terminations

- **Ag-epoxy soft terminations:** Ag/Pd migration was the THB failure mechanism, with more permanent failures than standard terminations (Brock, UMD 2009); the resin layer may give moisture a path. SEMCO moved all new automotive Class 2 parts to **Cu-epoxy** soft termination from 2023 because Ag migrates fastest [dr-03]. See [[soft-termination-mlcc]].
- **Outer-electrode composition** (Murata PCBT patent): Cu-glass with ≤ 60 vol % Cu 0/17 failures vs 16/17 for the comparative example; mechanism (plating solution or H₂ ingress through gaps) is snippet-level.
- **Ni barrier** under Sn stops Ag leaching into solder ([[termination-and-plating]]).

### Termination process → moisture-load IR (verified 2026-12-09)

Patent embodiments and one journal study, checked on 2026-12-09 ([[gap-04-termination-plating-research-notes]]). Process detail on [[barrel-plating-mlcc]] and [[cu-termination-paste-and-firing]].
- Hydrogen generated during Ni/Sn plating is occluded in the external or internal electrodes and diffuses into the dielectric when temperature or voltage rises, and adding Sn or Bi to the Cu termination paste cut moisture-load IR failures to 0/20 against 6/20 with no additive, 3/20 with Ag and 14/20 with Pd (PCBT 125 °C/95 % RH, 3.2 V, 72 h, 1.0 × 0.5 × 0.5 mm 10 µF 6.3 V, ΔlogIR ≥ 0.5 = fail, Murata patent Table 1, [us9633793]).
- More Ni diffused from the inner electrodes into the Cu base layer gives plating hydrogen a path into the body and lowers moisture-load IR (125 °C/95 % RH, 3.2 V, Murata patent Table 1, [us10510496]).
- Adding water to the atmosphere late in the termination-firing peak hold lowers that Ni diffusion and improves moisture-load IR, from "poor" with no water to "excellent" with high water (Murata patent Table 1, [us10510496]).
- A locally thinner Cu base layer lets plating hydrogen reach the outermost ceramic layers more easily and lowers moisture-load IR (Murata patent description, [us10510496]).
- A first Ni film of at least 1.0 µm blocks hydrogen diffusion while a thicker film generates more hydrogen during plating, giving a stated window of 1.0–10.0 µm (Taiyo Yuden patent rationale, no data seen, [us12424387]).
- Glass area at the Cu termination mid-thickness below 35 % increases high-temperature IR (air-tightness) failures, 8/40 at 20 % against 0/40 at 35–80 % (SEMCO patent Table 3, [us8941971]).
- 85 °C/85 % RH exposure for 168 h followed by reflow (~245 °C peak) delaminated the Cu-epoxy/Cu interface in all 50 conditioned 0402 Cu-epoxy soft-termination MLCCs while reflow-only controls stayed intact (single study, structural evidence only, no electrical data reported, [mukhtar-jt-2026]).
- Where a conductive-resin layer is discontinuous over a large rounded corner, the corner may become a permeation path for humidity and plating liquid (Samsung patent, [us10529491]).

## Conformal coating

> [!warning] Contradiction (not like-for-like): coating benefit
> Acrylic coating did not change THB failure statistics (Brock 2009); silicone coating prevented Sn dendrite shorts in a salt-water drop test where an uncoated part shorted in 215 s at 1.5 V (Yoo 2024) [dr-03]. Coating helps against liquid electrolyte and contamination more than against bulk humidity.

## Tin whiskers

Matte Sn over a Ni barrier is the standard termination finish. Immunity claims rest on Sn grains > 5 µm, 5-10 µm Sn, Ni ≥ 2 µm and annealing. A counter-case: pure-Sn MLCCs in a hybrid grew ≈ 100 µm moss-like whiskers (up to 800/mm²) after 300+ cycles of −40/+90 °C, none after 90 °C storage (Brusse, NASA 2002). Tests: JESD201 / JESD22-A121; IEC 60068-2-82:2019 adds 85 °C / 85 % RH for 1 000 h [dr-03].

On Cu-alloy coupons (not MLCCs), a ~1.3 µm Ni underlayer did not prevent long whiskers: whiskers longer than 200 µm grew only on Ni-underlayer samples after −55/+85 °C cycling and 60 °C/85 % RH storage, but Ni was confounded with thinner Sn in that study [panashchenko-ectc-2009] (added 2026-12-09; see [[barrel-plating-mlcc]]). The "5-10 µm Sn" immunity claim conflicts with 2.5–3.5 µm Sn in patent examples and a 2.54 µm vendor minimum (contradiction box on [[termination-and-plating]]).

## Design rules (g)

1. Treat humidity robustness as a **crack and termination** problem: control flex and solder thermal shock ([[board-flex-cracking-mlcc]], [[soldering-thermal-shock-mlcc]]).
2. For automotive and outdoor products, ask whether a soft-termination part uses Ag- or Cu-epoxy.
3. Clean flux residues, especially water-soluble flux on high-voltage boards ([[high-voltage-and-safety-mlcc]]).
4. Coat where condensation or salt spray is expected; silicone performed better than acrylic in the data found.
5. Do not use vendor FIT numbers to argue humidity reliability ([[accelerated-life-testing-mlcc]]).

## References

- [[mlcc-life-humidity-reliability-research-notes]] · [[mlcc-standards-measurement-research-notes]]
- [[nasa-cracking-low-voltage-mlcc]] · [[aec-q200-rev-e-2023]] · [[mil-prf-123-spec]] · [[iec-60384]]
- [[insulation-resistance]] · [[failure-modes-mlcc]]
- [[gap-04-termination-plating-research-notes]] · [[barrel-plating-mlcc]] · [[cu-termination-paste-and-firing]]
