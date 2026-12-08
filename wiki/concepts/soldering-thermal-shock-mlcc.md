---
title: Soldering and Rework Thermal Shock (MLCC)
type: concept
created: 2026-12-08
updated: 2026-12-09
sources:
  - resources/design-rules/dr-04-board-level-mechanical-reliability.md
  - resources/manufacturing/gap-04-termination-plating.md
tags: []
status: complete
importance: medium
---

# Soldering and Rework Thermal Shock (MLCC)

A fast temperature step across a ceramic chip sets up a gradient between surface and core; the part cracks where it is in tension. Hand soldering and rework are the main sources. Source: [[mlcc-board-level-reliability-research-notes]].

## Mechanism

- Heating: surface expands against a cooler core → surface in compression, bulk in tension. **Cold shock** (hot part into a cold liquid) is much worse than hot shock — e.g. washing a board that has not cooled after reflow [dr-04].
- Ice-water quench: most parts survive from 150 °C; mean critical ΔT 170-222 °C. Liquid N₂ from room temperature does less damage (vapour film).
- Normal 2220 lots survive a 350 °C terminal solder dip; one 1825 X7R lot fractured 55 %, another 0 %, unrelated to hardness or toughness — susceptibility is **lot-specific** [dr-04].
- Process severity: wave soldering > vapour phase > IR/convection reflow (normally no thermal-shock failures).
- Signature: thermal-shock cracks are at the top surface and usually single; placement damage is under the termination with multiple fractures; flex cracks angle in from the termination edge (AVX) [dr-04].

## Termination glass and thermal-shock cracking (verified 2026-12-09)

- In an air-fired Ag termination paste (peak 810 °C, frit 1–10 wt%), frit content above the optimum increases the frit–dielectric interface reaction and its stress, which can crack the termination–body interface, lower adhesion and admit plating solution (DuPont patent titled for thermal-shock crack resistance, [us5363271]).
- In the same patent, wave-soldered 1206 X7R parts (about 400 each) cracked at 0.00 % with CaO glasses, 0.24–0.64 % with ZnO glasses, 0.48–0.51 % with a Pb-borosilicate glass and 1.26 % with a ZnO-rich glass; these are glass-composition effects, not a clean softening-point trend ([us5363271] Table 1).
- Firing-profile ramp or cooling → chip thermal-stress cracking during termination firing: not found ([[cu-termination-paste-and-firing]]).
Source: [[gap-04-termination-plating-research-notes]].

## Preheat ΔT limits

| Source | Process | ΔT limit (solder − part) |
|---|---|---|
| Murata GCM | reflow, also solvent after mounting | ≤ 190 °C (0603-1206); ≤ 130 °C (1210) |
| Murata GCM | flow (0603-1206 only) | ≤ 150 °C |
| Panasonic | hand solder | 150 °C (≤ 1206); 130 °C (1210-1812) |
| Novocap | hand solder | 100 °C (≤ 1812); 50 °C (> 1812) |
| Johanson | hand solder | ≈ 100 °C |
| Some OEM rules | hand solder | as low as 40 °C |
| IPC-7711C/7721C, J-STD-001G | rework | heating rate < 2-4 °C/s; do not touch the part with the iron |

All via [dr-04] (Panasonic/Novocap/Johanson quoted by NASA). TDK values (≤ 150 °C for C3216 and smaller, ≤ 130 °C for C3225 and larger) are snippet-only.

> [!warning] Contradiction: "preheat to within 80 °C of the iron"
> [[mlcc-pcb-layout-rules]] said to pre-heat the assembly to within 80 °C of the soldering-iron temperature. No source found gives 80 °C; limits range 40-190 °C by vendor, process and case size, and most guidance says **preheat ≥ 150 °C** [dr-04]. Larger cases need a smaller ΔT.

## Hand soldering and rework

| Parameter | Value |
|---|---|
| Iron tip temperature | Murata ≤ 350 °C (≤ 1206), ≤ 280 °C (1210); ESA ≤ 340 °C; ATC ≤ 285 °C; Panasonic 270 °C (≤ 0805), < 250 °C (1206-1812) |
| Preheat | ≥ 150 °C (Murata, KYOCERA, most guidelines) |
| Tip / power / time | tip ≤ 3.0 mm, ≤ 30 W, ≤ 5 s |
| Hot-air | ≥ 5 mm away, 45°, outlet ≤ 400 °C, < 10 s (small) or < 30 s (≥ 1210) |
| Cooling | natural only — no forced or chilled air |
| Large cases | "never use soldering irons" above 1210 (Maxwell, AVX, quoted by NASA) |
| Neighbouring joints | keep below 125-135 °C during rework |

Experiment (NASA): 0603 BME 10 nF 25 V hand-soldered onto a 22 °C board cracked ≈ 20 % with a 0.03" tip and ≈ 70 % with a 0.08" tip; onto a board preheated to 150 °C, none [dr-04]. Hand soldering at 320 °C without preheat cracked half of a BME humidity sample ([[humidity-reliability-mlcc]]).

## Reflow / flow profile (Murata GCM)

Reflow peak 230-250 °C (Sn-Pb) or 240-260 °C (SAC). Flow: preheat 90-110 / 100-120 °C, solder 240-250 / 250-260 °C. Too cold a profile risks tombstoning and shift ([[mlcc-pcb-layout-rules]]).

## References

- [[mlcc-board-level-reliability-research-notes]] · [[nasa-cracking-low-voltage-mlcc]] · [[gap-04-termination-plating-research-notes]]
- [[board-flex-cracking-mlcc]] · [[solder-joint-thermal-cycling-mlcc]] · [[failure-modes-mlcc]] · [[mlcc-design-rule-checklist]]
