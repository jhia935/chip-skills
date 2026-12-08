---
title: Accelerated Life Testing of MLCCs (HALT, extrapolation, FIT)
type: concept
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-03-life-and-humidity-reliability.md
tags: []
status: complete
importance: high
---

# Accelerated Life Testing of MLCCs

How MLCC life tests are designed, how their results are extrapolated to use conditions, and where the extrapolation breaks. The model equations themselves live in [[prokopowicz-vaskas-equation]], [[bme-reliability-model]] and [[weibull-distribution]]; this page is about test practice. Source: [[mlcc-life-humidity-reliability-research-notes]].

## Stress window

- MLCC "HALT" usually means up to ≈ 10 × U_R and 125-200 °C ([[alexander-teverovsky]]). Academic HALT has run 400-600 V at up to 200 °C ([[hernandez-lopez-2018-kemet-x7r-halt]]).
- MIL and space life tests: 125 °C, 2 × U_R. MIL-PRF-123 and -55681 treat doubling the voltage as 8 × acceleration, which implies n = 3 [dr-03].
- Rig: ≈ 20 parts per board, each with a series current-limiting resistor sized so ≥ 95 % of the voltage is on the capacitor; leakage logged in situ (NASA, [[donhang-liu]]).
- Window finding: stress one board hard first, then pick the lowest stress at which all parts fail in reasonable time [dr-03].

## Choosing stress without changing the mechanism

1. **Voltage is the risky lever.** In Teverovsky's thermal-runaway model a 50 V BME part tested at 500 V instead of 100 V doubles the critical barrier height (0.26 → 0.52 eV), creating catastrophic failures "that would never happen at lower voltages". Temperature moves it far less (0.29 → 0.33 eV for 100 → 200 °C) — prefer temperature acceleration [dr-03].
2. **Curie point.** Most HALT data are taken above ≈ 120 °C, in the cubic phase; Ea and β measured there may not hold at 25 °C ([[curie-temperature]]). Liu proposes ranking parts by BX life at 125 °C / 2 × U_R instead of extrapolating to room temperature.
3. **Mode switching** above ≈ 200 °C (Weibull deviation) [dr-03].
4. **Field, not voltage.** Same-rated parts differ ≈ 3× in thickness, so V/U_R acceleration factors do not transfer between them ([[voltage-derating-mlcc]]).

## Failure criteria

| Criterion | Used in |
|---|---|
| Fixed leakage 100 µA | NASA HALST (BME) |
| IR drop 3-4 decades | MIL-PRF-123 PME work |
| IR to 0.5 or 1 MΩ, or 10 % of initial | other literature |
| Leakage 1 decade above its minimum | degradation-rate studies |
| IR drop ≥ 1 decade | Murata PCBT patent |
| DCL > 1 µA | NASA humidity work |

The TTF / degradation-time-constant ratio depends on the threshold and the initial leakage, so fixed-current criteria bias comparisons between parts with different starting IR ([[insulation-resistance]]) [dr-03].

## Statistics

- MTTF = η·Γ(1 + 1/β). **MTTF is a poor metric:** at fixed MTTF 10 000 min, B1 life is 101 min at β = 1 and 3 490 min at β = 4 [dr-03]. Report BX life.
- **Two modes.** BME populations split into slow-degradation and catastrophic failures; fit each with the other as suspensions. At 135 °C / 72 V a single-mode power law predicted 2 111 h; the catastrophic-only fit gave 318.67 h vs 318.28 h measured — a 6.6× over-prediction from mixing modes [dr-03]. One data set can yield 9 different lifetimes (3 mode sets × 3 AF forms).
- Intrinsic wear-out gives β > 20; defect-driven populations give β < 1 from the same mechanism.
- MIL-PRF-123 qualification (125 units, 125 °C, 2 × U_R, 4 000 h, ≤ 2 failures) ≈ B0.8 ≥ 4 000 h [dr-03].

## Extrapolation parameters and their spread

| Source | n | Ea (eV) |
|---|---|---|
| Industry PME summary | ≈ 3 | 1-2 |
| Murata example | 3 | θ = 8 °C doubling ≈ 0.87 eV (derived) |
| Teverovsky | PME ≈ 3; BME 3-9 | — |
| Hernández-López (3 X7R, 140-200 °C) | 1.9-5.5 | 1.01-1.45 |
| Yousefian 2023 (BME X7R) | 5.9-7.1, falls with T | 1.45 → 2.20, rises with V |
| Liu PRB 2013 | — | 1.6 commercial vs 2.8 automotive |

> [!warning] Contradiction: voltage exponent and activation energy
> n = 3 (MIL 2× = 8×, Murata) vs n = 3-9 for BME, and Liu finds the slow mode follows an exponential E-model, not a power law. Ea from 0.87 eV (Murata θ rule) to 2.2 eV. Yousefian calls n "unphysical" because it varies with test conditions [dr-03]. Using n = 3 and a low Ea is conservative for one mode and wrong for the other; fit per part and per mode.

## AEC-Q200 is not a HALT

AEC-Q200 operational life is **rated voltage** at maximum rated temperature for 1 000 h ([[aec-q200-rev-e-2023]]); 2 × U_R is the MIL/ESCC level and some vendor extensions. See the contradiction note in [[prokopowicz-vaskas-equation]].

## FIT from life tests

λ_upper = χ²(CL; 2r + 2) / (2·N·t·AF); FIT = λ × 10⁹ h.

- Zero failures at 60 % CL: χ²/2 = 0.916, so 0.001 %/1 000 h needs 91.6 × 10⁶ unit-hours (230 × 10⁶ at 90 % CL) [dr-03]. TDK's JIS C 5003 coefficient 0.917 matches.
- Vendor FIT at 25 °C, 50 % U_R (Vishay automotive): 0402 X7R 0.013, 0603 X7R 0.101, 1206 X7R 0.130 FIT [dr-03].
- These numbers assume one random-failure mode at benign conditions. **They do not cover cracks or humidity**, where "derating does not help" (NESC) — see [[humidity-reliability-mlcc]], [[board-flex-cracking-mlcc]].

## Screens built on life stress

Voltage conditioning / burn-in (MIL-PRF-123/-32535, ESCC 3009: 2 × U_R, 125 °C, 168 h; NASA BME plan: 4 × U_R, 48-160 h) and PDA limits (3-8 %) — see [[production-test-and-screening-mlcc]], [[mil-prf-123-spec]], [[mil-prf-32535-spec]].

> [!warning] Contradiction: burn-in voltage
> 2 × U_R (MIL, ESCC) vs 4 × U_R (NASA BME plan); Teverovsky warns high-voltage stress can create failure modes absent at use voltage [dr-03].

## References

- [[mlcc-life-humidity-reliability-research-notes]]
- [[nasa-nepp-bme-mlcc-reliability]] · [[nasa-time-dependent-ir-2013-prb]] · [[nasa-ir-degradation-ni-batio3-2015]] · [[hernandez-lopez-2018-kemet-x7r-halt]] · [[escies-bme-mlcc-high-reliability]]
- [[oxygen-vacancy-migration]] · [[dielectric-breakdown]] · [[failure-modes-mlcc]] · [[mlcc-design-rule-checklist]]
