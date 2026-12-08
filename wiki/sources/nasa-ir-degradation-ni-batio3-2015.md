---
title: "NASA / Liu — Insulation Resistance Degradation in Ni-BaTiO₃ MLCCs (IEEE TCPMT 2015)"
type: source
created: 2026-05-19
updated: 2026-12-09
sources:
  - resources/literature/nasa-ir-degradation-ni-batio3-2015.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
status: complete
importance: high
---

# NASA / Liu — Insulation Resistance Degradation in Ni-BaTiO₃ MLCCs

**Source:** `resources/literature/nasa-ir-degradation-ni-batio3-2015.md` (PDF: `resources/literature/pdf/nasa-ir-degradation-ni-batio3-2015.pdf`)
**Author:** Donhang (David) Liu ([[donhang-liu]]), ASRC Federal Space and Defense, work for NASA Goddard
**Venue:** *IEEE Transactions on Components, Packaging and Manufacturing Technology* Vol. 5 No. 1, January 2015

## Summary

The mechanistic companion to Liu's 2013/2014 framework papers. Identifies **oxygen vacancy migration to grain boundaries** as the dominant IR-degradation mechanism in [[bme-vs-pme|BME]] MLCCs and proposes a quantitative model where the Schottky double-depletion barrier height `φ(t)` decreases exponentially:
$$
\phi(t) = \phi(0)\, e^{-2Kt}, \quad K = K_0\, e^{-E_k/kT}
$$
The Arrhenius pre-factor `K` is inversely proportional to MTTF. Counterintuitively, an **intermediate barrier height** gives the best reliability: too low `φ(0)` → too much electronic carrier conduction → degraded IR; too high → oxygen vacancies are trapped at grain boundaries, which speeds IR degradation. (corrected 2026-12-09: earlier revision said "too high → fast oxygen-vacancy electromigration and rapid barrier collapse"; the paper says a smaller φ(0) "will energetically be favorable to the continuous electromigration of V_O•• without being trapped at a grain boundary", so a high φ(0) favours trapping, not faster migration. The optimum statement itself is unchanged. Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].)

The paper also concludes that "higher IR values may not always result in a larger MTTF, but a slower IR degradation rate (smaller K) will always have this effect"; K contains no φ(0) term. Its φ(0) ≈ 1.30 eV is taken from Yang et al. ref. 4 (JAP 96:7500–7508, Part II), whose Table I gives the as-produced grain-boundary activation energy 1.30 ± 0.02 eV. Liu's ref. 3 gives Part I's pages as 2492–2499; the correct pages are 7492–7499.

## Experimental design

Three commercial AEC-Q200 BME 0.47 µF / 50 V / 0805 parts (Manufacturers A, B, C) examined under HALST.

| Sample | Layers | Dielectric thickness | Avg grain | V/grain @ 250V/175°C |
|---|---|---|---|---|
| Mfr A (AA47450) | 98 | 6.39 µm | 0.38 µm | 14.75 |
| Mfr B (AB47450) | 100 | 5.80 µm | 0.33 µm | 14.13 |
| Mfr C (AC47450) | 103 | 8.10 µm | 0.40 µm | 12.45 |

V/grain values are tightly clustered (12.5–14.8) confirming the **"voltage per grain boundary" invariant** that Liu first identified in his 2013 work with Murata [[accelerated-life-testing-mlcc|HALT]] data.

## Key physics
- **Heywang-Jonker model**: double Schottky depletion layers at grain boundaries explain the positive temperature coefficient of resistance (PTCR) in donor-doped BaTiO₃ and the high resistivity of the grain-boundary network.
- **Rare-earth doping** (Y, Ho, La, Yb, Tb) reduces O-vacancy diffusion coefficient and improves IR. The dopant atoms sit at grain boundaries and trap O-vacancies.
- **Re-oxidation anneal** after reducing-atmosphere firing fills some O-vacancies, but never all of them — residual vacancy concentration is the BME-specific reliability liability.

## TTF criterion
Liu uses **leakage current = 100 µA** as the failure threshold. Older work used IR drop of 3–4 orders of magnitude (MIL-PRF-123); thin-layer parts have to use absolute current limits because IR drops much further from a higher initial value.

## Historical anchor
MIL-PRF-123 required `d_min = 25 µm` for V_r > 50 V. Modern thin-layer BME is **sub-2 µm** — over 12× thinner. The N-amplifier + thinner d combination is what drives the IR-degradation problem.

## Related source pages
- [[gap-03-reoxidation-burnout-chamfering-research-notes]] — φ(0) contradiction with barrier-is-better sources

## Concepts discussed
- [[oxygen-vacancy-migration]]
- [[bme-reliability-model]]
- [[core-shell-batio3]]
- [[bme-sintering-atmosphere]]
- [[re-oxidation-anneal]]

## Entities mentioned
- [[donhang-liu]]
- [[nasa-nepp]]
- [[batio3]]

## References
_Original source: `resources/literature/nasa-ir-degradation-ni-batio3-2015.md`_
