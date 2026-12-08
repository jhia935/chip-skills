---
title: BME MLCC Reliability Model
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: high
sources:
  - nasa-nepp-bme-mlcc-reliability.md
  - nasa-batio3-mlcc-failure-mechanisms.md
  - resources/literature/gap-05-dielectric-reliability.md
tags:
  - paper
---

# BME MLCC Reliability Model

The state-of-the-art reliability model for base-metal-electrode ([[bme-vs-pme]]) MLCCs is the framework synthesized by David (Donhang) Liu at NASA Goddard NEPP, summarized in [[nasa-nepp-bme-mlcc-reliability]]. It cleanly separates structure, stress acceleration, and statistical distribution.

## General form
$$
R(t) \;=\; \underbrace{\varphi(N, d, \bar r, S)}_{\text{structure}} \,\times\, \underbrace{AF(V, T)}_{\text{acceleration}} \,\times\, \underbrace{\gamma(t)}_{\text{Weibull}}
$$

### Structure factor `φ(N, d, r̄, S)`
$$
P \;=\; 1 - \left(\tfrac{\bar r}{d}\right)^\alpha \qquad \varphi \;=\; P^N
$$
where `r̄` is the average BaTiO₃ grain size, `d` the dielectric thickness, `N` the active layer count. `α ≈ 6` for V ≤ 50 V, `α ≈ 5` for V > 50 V — fitted from accelerated life-test data on commercial BMEs.

**Key insight — the N amplifier**: Whole-chip reliability is the per-layer reliability raised to the N-th power. Even tiny defects in per-layer reliability are devastating at modern N > 250.

| Per-layer reliability `Ri` (5 yr) | Whole-chip `Rt` at N=20 | N=200 | N=500 |
|---|---|---|---|
| 0.99999 | 0.99980 | 0.99800 | 0.99501 |
| 0.99990 | 0.99800 | 0.98020 | 0.95123 |
| 0.99900 | 0.98019 | 0.81865 | 0.60638 |
| 0.99000 | 0.81791 | 0.13398 | 0.00657 |

(Source: [[nasa-batio3-mlcc-failure-mechanisms]] Table I.)

### Acceleration factor `AF(V, T)`
**PME — single-mode** Prokopowicz–Vaskas:
$$
\frac{t_1}{t_2} = \left(\frac{V_2}{V_1}\right)^n \exp\!\left[\frac{E_a}{k}\!\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]
$$
With `n ≈ 3` and `1 < E_a < 2` eV typical.

**BME — two-mode**: oxygen-vacancy electromigration creates a slow-degradation tail that the PME single-mode model misses.
- **Catastrophic** (power-law): `η(V,T) = C / V^n · exp(Ea₁/kT)`
- **Slow degradation** (exponential field dependence): `η(E,T) = C' · exp(−b·E) · exp(Ea₂/kT)`

### Distribution `γ(t)`
Two-parameter Weibull:
$$
\gamma(t) = e^{-(t/\eta)^\beta} \qquad \text{MTTF} = \eta \cdot \Gamma(1 + 1/\beta)
$$
For β > 3, MTTF ≈ 0.9 η.

## Why grain size matters
Liu shows that MTTF scales as `(d/r̄)^n` when voltage and grain size are both fixed (Eq. 11). The "voltage per grain boundary" is the truly invariant quantity: parts with the same `V/(d/r̄)` have nearly identical MTTF regardless of total `d`. This experimental finding (data courtesy of Murata) is the foundation of the structural factor `(r̄/d)^α`.

## Chip-size effect (small)
Effective single-dielectric-layer area scales by **6.76×** going from 0402 to 0805, and **103×** going to 2220 — see table in [[case-size-geometry]]. The single-layer reliability degrades only modestly: `R_i(xy) = R_i(0402)^S`. Larger chips also use thicker `d`, which compensates for the area increase, so **overall MLCC reliability is roughly chip-size independent**.

## Dielectric chemistry → E_k, n, MTTF (evidence checked 2026-12-09)
The model above carries chemistry only through fitted constants. What the sources read for [[gap-05-dielectric-reliability-research-notes|gap 05]] say about those constants:
- For two Ni-BaTiO₃ MLCCs from the same manufacturer, E_k is about 2.58 eV for the automotive 0.47 µF 50 V 0805 part (6.39 µm) and about 1.61–1.62 eV for the commercial 4.7 µF 16 V 0805 part (2.49 µm) ([liu-prb-2013]); the 2.8 eV value quoted elsewhere is only the paper's Fig. 4 fit line, and the paper links neither value to chemistry.
- Raising the RE/Mg atom ratio raises MTTF at 150 °C and 42 V/µm: from 56 h (RE/Mg 10) to 139 h (RE/Mg 20) at Dy₂O₃ 1.00 per 100 mol BT, and from 77 h (13.33) to 121 h (20) at Dy₂O₃ 2.00 (patent embodiments, ≈ 2 µm X7S, [us11869721]).
- Raising Mn + V (MnO₂ = V₂O₅ = 0.025 → 0.50 mol, Mg = 0) gives a non-monotonic MTTF of 34, 114, 168, 123 and 75 h at 150 °C and 42 V/µm, peaking at about 0.6 mol on a V-atom basis (basis inferred) (patent embodiments, [us11869721]).
- In an Mg-co-doped X5R-type Ni-MLCC, batch Ho sets HALT life at 150 °C and 18 V/µm in a threshold pattern: zero characterized life up to 0.1 atom%, improved at 0.5 atom% and longest above 0.8 atom% ([chazono-2004]).
- In three KEMET-made Y-doped X7R MLCCs (7.5 µm, 68 layers), the degradation activation energy at 400 V is 1.06, 1.45 and 1.25 eV at ≈ 0, 2.8 and 8.1 mol% A-site Ca, with differing fit ranges (MLCC-2 fit at 20–70 °C) ([hernandez-lopez-2018]).
- In the same three parts, the voltage exponent n (all conditions) is 4.46, 3.26 and 5.02, and HALT life at 140 °C and 400 V is 37 h, < 1 s and 3.5 h ([hernandez-lopez-2018]).
- Not found: any source giving E_k or n as a function of Mg/RE, Mn or shell fraction, or explaining the 1.6 vs 2.6 eV E_k gap by dopant or re-oxidation chemistry.

## Implications for the simulator
1. The structure factor `(1 − (r̄/d)^α)^N` is a sharp cliff: as `d` approaches `r̄`, reliability falls off precipitously. This sets a hard floor on the achievable `d`.
2. For BME, MTTF projections via P-V alone over-predict lifetime at low voltages. The two-mode model is necessary for accurate consumer-rated parts.
3. The simulator should expose `(N, d, r̄)` as user inputs and surface `R_t(t)` and MTTF as outputs.

## Test practice
How HALT windows, failure criteria and two-mode fits are run in practice, and the spread of n and Ea across studies: [[accelerated-life-testing-mlcc]].

## References
- [[nasa-nepp-bme-mlcc-reliability]] (Liu, EEE Parts Bulletin, 2013)
- [[nasa-batio3-mlcc-failure-mechanisms]] (Liu & Sampson, CARTS 2012, Outstanding Paper)
- [[gap-05-dielectric-reliability-research-notes]] — dopant → E_k, n, MTTF evidence; E_k re-check (2026-12-09)
- [[nasa-time-dependent-ir-2013-prb]] — E_k per part
