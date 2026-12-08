---
title: Board Flex Cracking and Mechanical Stress on Mounted MLCCs
type: concept
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-04-board-level-mechanical-reliability.md
  - resources/design-rules/dr-01-standards-and-measurement.md
tags: []
status: complete
importance: high
---

# Board Flex Cracking and Mechanical Stress on Mounted MLCCs

The most common field failure of MLCCs is a crack caused **after** soldering, when the board bends. The ceramic is strong in compression and weak in tension; the solder joint and termination transmit board strain straight into the chip. This page collects test methods, measured capability, layout and process rules, and related mechanical stresses (shock, vibration, placement, coatings). Source: [[mlcc-board-level-reliability-research-notes]]. Failure taxonomy in [[failure-modes-mlcc]]; layout basics in [[mlcc-pcb-layout-rules]].

## Crack signature

- Starts at the ceramic/termination interface, usually at the **bottom edge of the termination**, and runs at ≈ 45° into the body toward the chip end (AVX, Knowles, NASA) [dr-04].
- Excess solder can give K-shaped cracks from the top; large bulbous fillets pass more stress into the chip. Solder mask between the pads acts as a fulcrum.
- Strength: tensile ≈ 69 MPa, compressive ≈ 103 MPa; fracture toughness X7R 0.9-1.55 vs C0G ≈ 2.8 MPa·m^½ [dr-04].
- Cracks often pass a capacitance check: electrodes touch again when the load is removed. They show up later as low IR or shorts in humidity ([[humidity-reliability-mlcc]]). Detection: [[mlcc-failure-analysis-techniques]], [[x-ray-crack-detection-mlcc]].

## Test methods

| Spec | Board / fixture | Deflection | Pass |
|---|---|---|---|
| [[iec-60384\|IEC 60384-21]]/-22 substrate bending | jig radius 5 mm (230 mm allowed ≤ 2 mm), 5 s hold | 1, 2 or 3 mm; Ed. 4 adds "very robust" | ΔC ≤ 5 % (Class 1), ≤ 10 % (Class 2) under bend [dr-01] |
| AEC-Q200 test 21 → AEC-Q200-005 | FR-4, 90 mm span | supplier states "≥ x mm"; vendors quote 2 mm min (3 mm Class 1) | initial limits; 30/10/4 parts by family size |
| Murata GCM (automotive 1210) | 1.6 mm board, 45 + 45 mm supports, R4 jig | 2 mm, 60 s, 1 mm/s | ΔC ±10 % |
| Murata GRM (commercial 1210) | 1.6 mm board, R5 jig | 1 mm, 5 s | ΔC ±10 % |
| IECQ QC 32100 | — | 3 mm Class 1, 2 mm Class 2, 1 mm X7R without soft termination | — |
| MIL-PRF-32535 | FR-4 | ≥ 2 mm | ΔC > 10 % = fail |

A 2 % ΔC threshold resolves crack initiation better than 10 % (KEMET, via NASA) [dr-04]. The AEC-Q200-005 text itself was not read; the 2 mm figure is a vendor paraphrase.

## Measured capability

| Part | Result |
|---|---|
| 1206, 1.6 mm FR-4, 90 mm span | 0.01 % fail at 1.84 mm, 1 % at 2.25 mm, 10 % at 2.56 mm — failure probability rises almost exponentially |
| 2225 2.2 µF, standard vs soft termination | first crack 2.25 vs 8.20 mm; 1 ppm at 1.37 vs 5.57 mm (Weibull) |
| Knowles X7R / C0G sintered termination, 0603-2220 | mean ≈ 4 mm / ≈ 7 mm, flat across case size |
| Knowles X7R with Ag-epoxy layer | ≈ 95 % reached the 10 mm machine limit; 5 mm guaranteed |
| AVX FLEXITERM 0603-1206 | > 5 mm vs > 2 mm standard; beyond 5 mm "generally fails open" |
| 0805 0.1 µF, 1-20 flexes to 3 mm | standard 8-9/10 failed, soft 0-1/10 |

All from [dr-04]. Soft termination is the single most effective part-level fix ([[soft-termination-mlcc]]); its humidity caveat (Ag migration) is in [[humidity-reliability-mlcc]]. Other designs: open-mode / floating electrode ([[us-8713770-kemet-flex-crack-voids]]), metal-frame leaded stacks.

> [!warning] Contradiction: case-size sensitivity
> NASA says larger chips crack more easily and some engineers ban ≥ 1210; Knowles measures flat bend capability 0603-2220 and sees no size effect in field data. Thermal-cycling data disagree too (AVX: 0603 worst; Vishay: 1812 worst) [dr-04]. Treat size as vendor- and test-dependent; avoid large cases in high-strain zones anyway.

> [!warning] Contradiction: Pb-free solder
> One study found less flex cracking with Pb-free (more residual compression); another found more (stiffer solder) — both cited by NASA [dr-04].

## Layout rules

- **Orientation:** long axis **parallel** to the bend or break line (Murata position D; Knowles: parallel to the PCB edge). Murata FEM ranking B, D < C < A. Exception: with a disc cutter the stress is diagonal and orientation matters less [dr-04].
- **Keep-out:** 5 mm stress zone (Knowles), ≥ 5.1 mm (AVX), 10 mm "or more" (Murata) from edges, break lines, screw holes and connectors [dr-04].
- **Slots** along the depanel line cut stress ≈ 50 %; **smaller lands** cut stress ≈ 50 % (Knowles).
- Board strain at centre load ε = 3PL / (2Ewh²): thickness h dominates [dr-04].

## Process rules

- **Depaneling:** router (low stress) > disc / jig (medium) > hand or nippers (high, not recommended) (Murata); KYOCERA ranks push-back < slit < V-groove < perforation. Bend toward the component side with the board held close to the jig [dr-04].
- **Strain limits:** Murata cites 500 µε for products that may affect human life and 1 000 µε for consumer products; customers set their own. IPC/JEDEC-9704A gives methods only, no limits. Gauge the empty site with a three-axis rosette [dr-04].
- **Other flex sources:** ICT bed-of-nails and vacuum fixtures, board straightening, connector press-fit, screw and heat-sink torque, snap-fit enclosures. Put support pins next to test probes.

> [!warning] Contradiction: routing
> An old AVX note lists routing as high-stress; Murata rates a router "Low" and recommends it. Treat Murata as current [dr-04].

## Shock, vibration, drop

| Test | Condition |
|---|---|
| AEC-Q200 #13 mechanical shock | MIL-STD-202 M213, SMD Condition C |
| Murata GCM shock | half-sine 1 500 g, 0.5 ms, 18 shocks |
| AEC-Q200 #14 vibration | M204, 5 g, 10-2 000 Hz, 20 min sweeps, 12 per axis |
| Murata GRM vibration (commercial) | 10-55 Hz, 1.5 mm, 2 h per axis |
| Terminal strength | GCM 18 N 60 s; GRM 10 N 10 s |

Vibration damage is board bending at resonance; avoid placing large MLCCs at antinodes. Ultrasonic cleaning can resonate the board. TDK drop data (via NASA): soft termination 0 cracks after 10 000 1 m drops vs 30 % failures after 2 000 for standard [dr-04].

> [!warning] Contradiction: AEC-Q200 shock condition
> Rev E specifies Condition C; Murata's AEC-Q200 spec applies 1 500 g / 0.5 ms, which others label Condition F [dr-04].

## Pick-and-place

Nozzle static load 1-3 N; set the lowest nozzle position at the board surface; support double-sided boards from below; dirty nozzles and worn centering claws raise force (KYOCERA, Murata). Signatures: circular crush in the cover layer (Z-force), mid-bottom tensile cracks when paste supports only the ends, jaw-impact cracks near the top. 90-95 % of placement damage is hidden inside the part [dr-04].

## Coatings, potting, adhesives

- Choose low-shrinkage resins with CTE close to the chip; a silicone under-coat buffers stress; prefer low-hygroscopic resins (hygroscopic ones lower IR); avoid halogen or strong-acid coatings (Murata).
- Coating that flows **under** a leadless part shortens joint fatigue life dramatically (Sandia LCC FEA: 1 020 → 270 cycles to open); underfill raised it to 4 000 [dr-04]. No MLCC-specific data found.
- Flow-solder glue: too much or the wrong type lowers IR or cracks the chip.

## References

- [[mlcc-board-level-reliability-research-notes]] · [[mlcc-standards-measurement-research-notes]]
- [[nasa-cracking-low-voltage-mlcc]] · [[aec-q200-rev-e-2023]] · [[psma-ceramic-capacitor-basics]]
- [[solder-joint-thermal-cycling-mlcc]] · [[soldering-thermal-shock-mlcc]] · [[mlcc-design-rule-checklist]]
