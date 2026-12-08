---
title: Oxygen-Vacancy Migration & IR Degradation
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: high
sources:
  - nasa-ir-degradation-ni-batio3-2015.md
  - nasa-nepp-bme-mlcc-reliability.md
  - escies-bme-mlcc-high-reliability.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
---

# Oxygen-Vacancy Migration & IR Degradation

The dominant **slow-degradation** failure mechanism in [[bme-vs-pme|BME]] MLCCs. Oxygen vacancies (V_O••) are created when BaTiO₃ is fired in the reducing atmosphere needed to keep Ni electrodes from oxidizing. Under DC bias they electromigrate toward the cathode, accumulate at grain boundaries, and progressively lower the Schottky barrier height — capacitor leakage rises until breakdown.

## Why oxygen vacancies exist in BME parts
1. Co-firing of Ni inner electrode and BaTiO₃ dielectric requires reducing atmosphere (~10⁻¹⁰ to 10⁻¹² atm PO₂) to keep Ni metallic.
2. Reducing atmosphere drives the oxidation equilibrium `2 O²⁻ ↔ O₂ + 4e⁻ + 2 V_O••` toward the right.
3. The resulting V_O•• concentration creates donor-like behavior and free electrons, which is countered by **acceptor doping** (Mg, Mn) — but never fully eliminates the vacancies.

## What [[re-oxidation-anneal]] does
After main sintering, a lower-temperature anneal (~900–1100 °C) in slightly higher PO₂ refills some vacancies near grain boundaries. Limits: (1) can't be too oxidizing or Ni electrodes start to oxidize, (2) penetration depth limited by O-diffusion kinetics. Modern thin-layer parts have shorter diffusion paths but more critical V_O budget.

## Migration kinetics & IR degradation
Under DC field at elevated T, V_O•• migrate toward the cathode. They pile up at grain boundaries, **reducing the Schottky depletion-barrier height** (Heywang-Jonker model). [[donhang-liu|Liu (2015)]] proposes:
$$
\phi(t) \;=\; \phi(0)\, e^{-2 K t}, \quad K = K_0 \, e^{-E_k / k T}
$$
- `φ(t)`: instantaneous barrier height after time t
- `K`: temperature-dependent degradation rate (Arrhenius)
- `K ∝ 1/MTTF`

**Counterintuitive design trade-off**: too low `φ(0)` → too much electronic leakage; too high → faster IR degradation through V_O trapping at grain boundaries. Optimum is moderate. (corrected 2026-12-09: earlier revision said "too high → fast electromigration"; Liu says the opposite about migration — a low φ(0) favours continuous electromigration without trapping, a high φ(0) favours trapping at the grain boundary, which lowers the barrier faster [liu-2015-nasa].)

Verified statements (2026-12-09):
- A higher grain-boundary barrier φ(0) gives a higher IR because it suppresses electronic carrier conduction across the barrier (Ni-BaTiO₃ MLCC, Liu's model, [liu-2015-nasa][liu-2013-prb]).
- A higher grain-boundary barrier φ(0) makes oxygen-vacancy trapping at grain boundaries energetically favourable and so speeds IR degradation, while a lower φ(0) lets vacancies migrate through without trapping, so the best reliability is at a moderate φ(0) (Ni-BaTiO₃ MLCC, model-based from Liu's Eq. 12 and three vendor lots, not a measured φ(0) sweep, [liu-2015-nasa][liu-2013-prb]).
- In Liu's model the degradation rate `K = K₀·exp(−E_k/kT)` contains no φ(0) term; Liu concludes that higher IR does not always give a larger MTTF, while a smaller K always does, and that reliability "will not be improved simply by increasing the insulation resistance" [liu-2015-nasa].
- Liu's φ(0) ≈ 1.30 eV is the as-produced grain-boundary conduction activation energy from Yang et al. (JAP 96:7500–7508, Part II, Table I; Part I gives the same 1.30 eV after re-oxidation, up from 1.27 eV as co-fired) [yang-2004-jap-2][yang-2004-jap-1].

> [!warning] Contradiction: is a higher barrier better?
> - [liu-2015-nasa] (model, grain-boundary φ(0)): a **moderate** φ(0) gives the best reliability; higher φ(0) raises IR but favours V_O trapping and faster IR degradation.
> - [yousefian-2024-rev] (review, grain-boundary barriers): grain-boundary double Schottky barriers and the acceptor-rich shell space charge impede oxygen-vacancy migration during degradation and so lengthen lifetime (BaTiO₃ and core-shell MLCC dielectrics, qualitative, no upper limit discussed).
> - [polotai-2008-jacers] and [yoon-2012-teem] (**electrode-interface** barrier, not grain-boundary): faster sintering heating thins the (Ni,Ba,Ti) alloy layer and raises the effective Ni–BaTiO₃ interface Schottky barrier toward 1.25 eV; Yoon reports a lower HALT failure rate at higher heating rate and attributes it to this (attribution, not a measured barrier).
> The positions partly concern different barriers. Liu's optimum is model-based on three vendor lots; the others do not discuss an upper limit. No measured φ(0)-vs-MTTF sweep was found. Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

## Rare-earth-doping countermeasure
Y, Ho, Dy, Er, Yb, Tb, La substitute at Ba or Ti sites and pin O-vacancies, slowing electromigration. First-principles calculations confirm reduced O-diffusion coefficient in doped vs undoped BaTiO₃ ([[core-shell-batio3]]). This is the **chemistry** behind the modern [[core-shell-batio3|core-shell microstructure]].

## CaZrO₃ alternative
[[cazro3|CaZrO₃-based]] BME C0G is intrinsically reduction-resistant — Ca and Zr bind O strongly in the perovskite. The reoxidation anneal is "for refinement, not necessity" per [[escies-bme-mlcc-high-reliability]]. IR drops far less with temperature than in BaTiO₃ systems, and may even **rise** above 120 °C.

## Implication for the simulator
- IR(t) is the right observable for BME reliability prediction, not just TTF.
- Use Arrhenius temperature acceleration on `K` to project lifetime; Eₐ here is in the 1.0–1.7 eV range for typical BME.
- For Class I BME (CaZrO₃), this whole degradation path is much slower — and high-T (>125 °C) operation safer.

## Cross-references
- [[bme-reliability-model]]
- [[bme-sintering-atmosphere]]
- [[re-oxidation-anneal]]
- [[core-shell-batio3]]
- [[cazro3]]
- [[bme-vs-pme]]

## References
- [[nasa-ir-degradation-ni-batio3-2015]]
- [[nasa-nepp-bme-mlcc-reliability]]
- [[escies-bme-mlcc-high-reliability]]
- [[gap-03-reoxidation-burnout-chamfering-research-notes]] — keys [liu-2015-nasa], [liu-2013-prb], [yousefian-2024-rev], [polotai-2008-jacers], [yoon-2012-teem], [yang-2004-jap-1], [yang-2004-jap-2]
