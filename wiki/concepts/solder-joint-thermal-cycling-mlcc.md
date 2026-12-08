---
title: Solder-Joint Thermal-Cycling Fatigue (MLCC)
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

# Solder-Joint Thermal-Cycling Fatigue (MLCC)

Over many temperature cycles the CTE mismatch between an MLCC and its board works the solder joint until the fillet cracks (Pb-free) or the chip cracks at the termination. Source: [[mlcc-board-level-reliability-research-notes]].

## CTE mismatch

| Material | CTE (ppm/K) |
|---|---|
| BaTiO₃ MLCC | 9.5-11.5 (one X7R measured 9.6 and 12.4 by direction or phase) |
| FR-4 in-plane | ≈ 17-18 (out-of-plane ≈ 55) |
| Copper | 17.6 |
| Sn-Pb solder | ≈ 25-27 |
| Alumina | 6.7 |

ΔL = L · ΔCTE · ΔT. Derived example: a 4.5 mm 1812 on FR-4 (ΔCTE ≈ 7 ppm/K) over −55/+125 °C (180 K) → ≈ 5.7 µm the joint must absorb each cycle [dr-04]. Longer parts see larger joint strain. On FR-4 the board expands more than the chip; on alumina the chip expands more, loading the joint the other way and leaving the chip in tension. Murata also warns against boards with very different CTE (fluororesin, single-layer glass-epoxy).

> [!warning] Contradiction: FR-4 CTE
> Values found are ≈ 18 (AVX) and 17.0 in-plane (Sandia FEA); laminate-specific data were not collected [dr-04].

## Test conditions

| Test | Condition |
|---|---|
| AEC-Q200 Rev E #4 (JESD22-A104) | 1 000 cycles, −55 °C to max operating (≤ 125 °C), ≥ 15 min dwell, ≤ 1 min transfer, unpowered, 77 parts |
| AEC-Q200 history | separate thermal-shock test dropped in Rev D; temperature cycling judged sufficient |
| Murata GCM (automotive) | 1 000 cycles mounted, 30 min dwells, ΔC ±10 % |
| Murata GRM (commercial) | **5 cycles**, ΔC ±7.5 % |
| MIL-PRF-55681 / -123 | 5 / 100 cycles |
| NASA recommendation | ≥ 300 cycles on mounted parts, then DWV and IR |

The gap between a commercial 5-cycle test and an automotive 1 000-cycle test is one reason AEC-qualified parts cost more ([[aec-q200-rev-e-2023]]).

## Results

- **AVX, −55/+125 °C, standard termination:** no failures to 1 000 cycles; at 3 000 cycles 0603 ≈ 10 %, 1206 ≈ 2 %, 0805 ≈ 1 %, 1210 ≈ 0.7 %. FLEXITERM: 0 failures, no ESR change at 3 000 [dr-04].
- **Vishay, SAC solder, 3 000 cycles:** shear strength left — metallic termination 0603 ≈ 74 %, 1206 ≈ 58 %, 1812 ≈ 23 %; polymer termination ≈ 85 / 75 / 50 %. Dominant failure: Pb-free fillet cracking; worse for larger bodies [dr-04].
- **KEMET, −55/+165 °C:** Soft termination slows shear-strength decay under −55/+165 °C temperature cycling compared with standard termination (KEMET CARTS 2009, [prymak-carts-2009]; verified 2026-12-09); the comparison points were 1 000 and 2 000 cycles [dr-04].
- NASA summary: regular terminations start failing after ≈ 1 000 cycles, soft terminations none at 3 000; some 2220 pass 1 000 and fail by 3 000.

Size dependence conflicts between vendors (AVX: 0603 worst; Vishay: 1812 worst) — see [[board-flex-cracking-mlcc]].

## Fillet and solder volume

- Too much paste → tall fillet → more stress into the chip; too little → weak adhesion (Murata).
- Reflow: solder ≥ 0.2 mm up the chip end. Flow: fillet top below chip thickness. Hand: concave fillet ≥ 25 % of chip height [dr-04].
- Pb-free (liquidus > 200 °C) raises crack risk vs eutectic Sn-Pb (KYOCERA).
- Larger external-electrode band length or area increases board adhesion strength by enlarging the solder contact (SEMCO LICC 1005 patent, [us11264176]); on a three-terminal 1608 part bands under 73.4 µm high gave adhesion defects (SEMCO patent, [us9583267]) (verified 2026-12-09, [[gap-04-termination-plating-research-notes]]). Fired-Cu or plating thickness → joint strength: not found.
- No published Coffin-Manson / Engelmaier constants for MLCC joints on FR-4 were found; a Sn-Pb Solomon law was used in Sandia FEA only.

## Design rules (g)

1. For wide ΔT (automotive, outdoor, power), prefer smaller cases or split C across several parts; consider soft termination for ≥ 1206 in high-cycle environments.
2. Control paste volume — stencil aperture is a reliability parameter ([[mlcc-pcb-layout-rules]]).
3. Avoid coating that flows into the stand-off gap of leadless parts; underfill or keep coating on top.
4. Qualify with mounted cycling at the product's ΔT, ≥ 1 000 cycles, and check IR/DWV, not only ΔC.

## References

- [[mlcc-board-level-reliability-research-notes]] · [[gap-04-termination-plating-research-notes]] · [[soft-termination-mlcc]] · [[termination-and-plating]] · [[soldering-thermal-shock-mlcc]] · [[mlcc-design-rule-checklist]]
