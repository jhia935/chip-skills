---
title: "Research notes: board-level and mechanical reliability of mounted MLCCs"
type: source
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-04-board-level-mechanical-reliability.md
tags:
  - survey
status: complete
importance: high
---

# Research notes: board-level and mechanical reliability of mounted MLCCs

**Source:** `resources/design-rules/dr-04-board-level-mechanical-reliability.md` (collected 2026-12-08; 19 sources).

## What it is

What happens to an MLCC after it is soldered: board flex and depaneling cracks, solder-joint fatigue in temperature cycling, soldering and rework thermal shock, mechanical shock and vibration, pick-and-place damage, and coating/underfill stress. Sources: Murata automotive and commercial specifications and Capacitor Guide articles, Knowles bend-test notes, KEMET CARTS 2009 (Prymak), AVX FLEXITERM data and Maxwell's assembly-defect note, Vishay 2023 solder-crack white paper, KYOCERA handling guide, NASA NEPP (Teverovsky 2011, 2018), Exponent/IPC 2002, Sandia 2015. All TDK figures are search-summary only (HTTP 403) and kept in Gaps.

## Key claims

- **Flex capability, standard vs flexible termination:** KEMET 2225, 78 parts each: first crack at 2.25 mm (standard) vs 8.20 mm (flexible); extrapolated 1 ppm at 1.37 vs 5.57 mm. 1206 on 1.6 mm FR-4: 0.01 % at 1.84 mm → 10 % at 2.56 mm. Knowles sintered termination: X7R ≈ 4 mm, C0G ≈ 7 mm. The 2 mm AEC-Q200 minimum leaves little margin for X7R. See [[board-flex-cracking-mlcc]].
- **Capacitance is a weak crack detector:** separated electrodes touch again when the load is released; a 2 % ΔC threshold resolves crack initiation better than 10 %.
- **Process strain and keep-out:** Murata 500 µε (human-life products) / 1 000 µε (consumer); IPC/JEDEC-9704A (2012) removed its pass/fail limits. Keep-out from edges/screws 5 mm (Knowles), ≈ 5.1 mm (AVX), 10 mm (Murata). Slits or smaller pads each cut capacitor stress ≈ 50 %. Routers are low-stress; hand breaking is high-stress.
- **Orientation:** long axis parallel to the bend or break line (Murata position D, Knowles).
- **Solder-joint fatigue:** MLCC CTE 9.5-11.5 ppm/K vs FR-4 ≈ 17-18. AEC-Q200: −55/+125 °C, 1 000 cycles. Vishay SAC, 3 000 cycles: 1812 kept ≈ 23 % shear strength (metal termination) vs ≈ 50 % (polymer). AVX standard termination began failing after 1 000 cycles; FLEXITERM none at 3 000. See [[solder-joint-thermal-cycling-mlcc]].
- **Soldering thermal shock:** Murata ΔT ≤ 190 °C (0603-1206) / ≤ 130 °C (1210); iron ≤ 350 °C (≤ 1206) / ≤ 280 °C (1210); preheat ≥ 150 °C; IPC rework ≤ 2-4 °C/s. Hand soldering a 0603 onto cold FR-4 cracked ≈ 20-70 % of parts depending on tip size; none with 150 °C preheat. Cold shock is far worse than hot shock. See [[soldering-thermal-shock-mlcc]].
- **Coating and underfill (analogue FEA on leadless ceramic packages):** coat flowing under the part cut cycles to first crack 190 → 12; underfill raised cycles to open 1 020 → 4 000.

## Conflicts recorded in the note

- [[mlcc-pcb-layout-rules]] said "orient perpendicular" to the flex axis and "preheat within 80 °C of iron temperature"; sources say parallel to the bend line and give ΔT limits of 40-190 °C. Corrected there with callouts.
- Case-size sensitivity: NASA says larger cracks more easily; Knowles flat 0603-2220; AVX cycling worst at 0603; Vishay worst at 1812.
- Pb-free solder: less vs more flex cracking (two studies cited by NASA).
- Routing: old AVX note high-stress vs Murata low-stress.

## Gaps

AEC-Q200-005 text itself (2 mm / 3 mm, 60 s hold are vendor paraphrases), MIL-STD-202 Method 213 condition letters, Coffin-Manson constants for MLCC joints, metal-core board data, KEMET KPS / TDK MEGACAP / Murata KRM primary numbers.

## Pages created or updated from this source

[[board-flex-cracking-mlcc]], [[solder-joint-thermal-cycling-mlcc]], [[soldering-thermal-shock-mlcc]], [[mlcc-pcb-layout-rules]], [[mlcc-design-rule-checklist]].

## References

- [[failure-modes-mlcc]], [[soft-termination-mlcc]], [[us-8713770-kemet-flex-crack-voids]], [[nasa-cracking-low-voltage-mlcc]], [[x-ray-crack-detection-mlcc]], [[aec-q200-rev-e-2023]]
