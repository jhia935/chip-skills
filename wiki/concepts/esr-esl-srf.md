---
title: ESR, ESL, and Self-Resonant Frequency
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: high
sources:
  - resources/design-rules/gap-06-measurement-methods.md
  - resources/manufacturing/gap-01-printing-electrode-thickness.md
  - kyocera-avx-esr-esl-decoupling.md
  - psma-ceramic-capacitor-basics.md
  - murata-grm-series-tcc-data.md
  - resources/manufacturing/gap-04-termination-plating.md
tags:
  - paper
---

# ESR, ESL, and Self-Resonant Frequency

A real MLCC is an RLC series network — capacitance with parasitic resistance (ESR) and inductance (ESL). The equivalent circuit and its magnitude:

$$
Z(\omega) \;=\; \sqrt{\text{ESR}^2 + \big(\omega L_\text{ESL} - 1/\omega C\big)^2}
$$

(Source: [[kyocera-avx-esr-esl-decoupling]] Eq. 1.)

## Self-resonant frequency (SRF)
At SRF the capacitive and inductive reactances cancel; total impedance equals ESR (its minimum).
$$
f_\text{SRF} \;=\; \frac{1}{2\pi\sqrt{L_\text{ESL}\cdot C}}
$$
Above SRF the part behaves as an **inductor**.

| Part | Typical SRF |
|---|---|
| 10 µF · 0.5 nH ESL MLCC | ~7 MHz |
| 100 nF · 0.5 nH ESL MLCC | ~22 MHz |
| 10 nF · 0.5 nH ESL MLCC | ~70 MHz |
| 100 µF aluminum electrolytic · 15 nH | ~400 kHz |

## ESR breakdown
Two contributions, dominant in different frequency bands:
- **Dielectric loss** (below SRF): `R_d = tan δ / (ω·C)`. For X7R, `tan δ` ≈ 0.025; for C0G, ≤ 0.0015.
- **Electrode resistance** (above SRF and around minimum): determined by inner-electrode metallurgy, electrode thickness, current path length.

[[psma-ceramic-capacitor-basics]] shows the bulk resistivity ordering: **Cu-BME < Ni-BME < Pd-PME < Ag-PME** for inner electrodes — which is why high-Q RF MLCCs use Cu-BME ([[bme-vs-pme]]).

Electrode thickness and measurement, added 2026-12-09:
- Thinner Ni application (0.65 vs 0.85 µm) raised ESR by 8–39 % in all seven designs of one multi-terminal patent (derived from Murata [us7319582] Table 1; see [[electrode-coverage-and-continuity]] and [[gap-01-printing-electrode-thickness-research-notes]]).
- A 1-port (reflection) VNA measurement is limited to Z > ~0.1 Ω, so the mΩ ESR of large MLCCs needs a 2-port shunt-thru measurement ([keysight-5989-5935] p. 6; see [[s-parameter-de-embedding-mlcc]] and [[gap-06-measurement-methods-research-notes]]).

## ESL geometry
ESL is the inductance of the current loop through the part, terminations, and PCB pads. It depends mostly on **geometry**, weakly on material.

| Construction | Typical ESL |
|---|---|
| Standard 0402 X7R | 0.5–1.0 nH |
| Reverse-geometry (0306, 0204 — long side at the terminal) | 0.2–0.5 nH |
| LICC (low-inductance chip caps, interdigitated 8-terminal) | 0.1–0.3 nH |
| Through-hole leaded ceramic | 5–10 nH |

## Termination contributions to ESR and ESL (verified 2026-12-09)

Patent embodiments and vendor statements, checked against their sources on 2026-12-09 ([[gap-04-termination-plating-research-notes]]). Construction detail on [[soft-termination-mlcc]] and [[termination-and-plating]].

- A thicker conductive-resin (soft-termination) layer raises ESR with a threshold: resin of 80 µm or more failed a 28.5 mΩ ESR limit for every base-electrode thickness tested on a 3.3 × 2.5 mm chip, while 20–50 µm passed (SEMCO patent Table 1, [us11107633]).
- Lower contact probability between conductive filler particles raises the conductive-resin layer's ESR (Murata patent, [us11763988]).
- Coating the electrodes completely with resin leads to higher ESR and losses (TDK vendor article, [tdk-cn-2018]).
- Larger lead-portion spacing on a three-terminal 1608 MLCC raises ESL, from 46.3 pH at 500.7 µm to 57.0 pH at 599.3 µm, so spacing above 500.7 µm makes ≤ 50 pH hard to meet (SEMCO patent data, [us9583267]); transfer to the band length of a two-terminal part is inferred, not shown.
- Shortening the distance between the external electrodes in an LICC layout shortens the current path and loop and so lowers inductance, with no ESL values given; the patent does not attribute this to band width (SEMCO LICC 1005 patent, [us11264176]).
- TDK describes its bottom-only-resin soft termination as giving lower parasitic resistance and inductance, but names no baseline and gives no values (vendor marketing, [digikey-tdk-cnc]).

Open (not confirmed; do not cite as fact): band length → ESL for a standard two-terminal MLCC, termination thickness → ESL, and soft vs standard termination ESL were all searched for and not found.

## Decoupling design rule of thumb
For a digital decoupling cap to keep up with switching transients, [[kyocera-avx-esr-esl-decoupling]] recommends:
$$
\frac{1}{\text{ESR}\cdot C} \gtrsim f_\text{operating}
$$
i.e., the RC time constant must be **shorter** than the switching period.

Adding capacitance does not always reduce ripple — at fixed ESR, the ESR sets the floor. To beat ESR-limited ripple, parallel multiple lower-ESR parts.

## Implications for the simulator
1. The simulator outputs `Z(f)` over the full frequency range, with SRF marked.
2. ESR is decomposed into a frequency-dependent dielectric-loss term and a frequency-flat electrode term. Vendor curves are fit to a 4-element transmission-line-like model for better accuracy ([Equivalent-Circuit Model for High-Capacitance MLCC](https://www.researchgate.net/publication/254059571_Equivalent-Circuit_Model_for_High-Capacitance_MLCC_Based_on_Transmission-Line_Theory)).
3. ESL is mostly a function of case-size + termination geometry — the simulator gets it from a small lookup table keyed by case + construction (standard / reverse / LICC).

## Related design rules
Ripple self-heating from ESR (ΔT < 20 °C): [[ripple-current-self-heating]]. Selection checklist: [[mlcc-design-rule-checklist]].

## References
- [[kyocera-avx-esr-esl-decoupling]]
- [[gap-04-termination-plating-research-notes]]
- [[psma-ceramic-capacitor-basics]]
- [[murata-grm-series-tcc-data]]
