---
title: Class II MLCC Aging
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: high
sources:
  - vishay-x7r-cap-drift-dc-bias.md
  - psma-ceramic-capacitor-basics.md
  - murata-grm-series-tcc-data.md
  - mlcc-standards-measurement-research-notes.md
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - paper
---

# Class II MLCC Aging

Class II/III MLCCs lose capacitance **logarithmically** over time after they cool below the [[curie-temperature]] (~125 °C for [[batio3]]). The cause is gradual re-orientation of ferroelectric domains seeking a lower-energy configuration. Class I (paraelectric) parts do not exhibit this — no domains.

## The log law
$$
C(t) \;=\; C_0 \cdot \left[1 - \tfrac{A_\text{age}}{100} \cdot \log_{10}\left(\tfrac{t}{t_\text{ref}}\right)\right]
$$
With:
- `A_age` — aging rate constant in **% per decade-hour**
- `t_ref` — reference time after de-aging (typ. 1 h)

| Class | Typical A_age |
|---|---|
| C0G / NP0 | ≈ 0 |
| X7R       | 1–2 %/decade |
| X5R       | ~5 %/decade |
| Y5V       | 5–7 %/decade |

**Reading**: a 1.5 %/decade X7R loses 1.5 % between 1 h and 10 h, another 1.5 % between 10 h and 100 h, and so on. By 100 000 h (~11 years) that is ~7.5 % total.

> [!warning] Contradiction: X7R aging rate
> Sources give different X7R figures: KEMET 2001 typical 1.0 %/decade ([kemet-appnotes-2001]); Knowles typical "0.8% to 2.0% per decade hour" and "expected to age less than 2.5%/decade hour" ([knowles-blog-p9]); TDK uses 3 % in a sorting example and states that aging "is formulation dependent" ([tdk-maloy-2016]); KEMET C1075 specifies < 3.0 % max (dr-01). KEMET 2001 gives Z5U 5.0 %/decade. No single X7R value applies; use the part's datasheet rate.

[[psma-ceramic-capacitor-basics]] shows the X7R limit specified as **1.5 %/decade-hour** with the reference at 1 h post heat.

## De-aging
Aging is **fully reversible** by heating above `T_c` (typically 150 °C × 1 h). Cooling resets the domain ensemble to its randomized post-Curie state, and the aging clock restarts. This is also how datasheet-spec measurements are normalized (1 day or 24 h after last heat).

De-aging conditions differ by standard and vendor ([[mlcc-measurement-conditions]]):

| Source | Heat | Measure after | Tolerance referred to |
|---|---|---|---|
| [[iec-60384\|IEC 60384-22]] | 1 h at upper category temperature (or higher per detail spec) | 24 ± 1 h | 1 000 h of ageing |
| Samsung CL | 150 °C, 1 h | 48 ± 4 h | — |
| Würth | 150 °C, 1 h | 24 ± 2 h | — |
| Murata | ≥ 125 °C | 24 h | — |
| KEMET (current datasheets) | — | — | 48 h or 1 000 h by part |
| KEMET (2001 catalog) | 150 °C ½ h or 125 °C 2 h | ≥ 10 h | 1 000 h or 100 days |

> [!warning] Contradiction: de-aging temperature
> The IEC default (upper category temperature) is 85 °C for an X5R part, below the BaTiO₃ Curie point, so it may not fully de-age unless the detail spec raises it; vendors use 125–150 °C ([[mlcc-standards-measurement-research-notes]]).

> [!warning] Correction (2026-12-09)
> The KEMET row earlier listed no de-aging recipe. KEMET's 2001 application notes give "150°C for one-half hour or 125°C for two hours" and a delay of "at least 10 hours" before measuring ([kemet-appnotes-2001] p. 37). Source: [[gap-06-measurement-methods-research-notes]].

TDK recommends de-aging at 150 °C for 1 h and recording the time of last heat (TOLH), and refers tolerance to 1000 h after TOLH ([tdk-maloy-2016]).

## Aging at production sort

- Class 2 parts are sorted at an age shorter than the 1000 h reference, so vendors shift the sort limits by the aging rate: TDK's example sorts a ±10 % part at +13/−7 % for a 3 %/decade material, and states that parts can read above the upper tolerance limit before 1000 h ([tdk-maloy-2016]).
- KEMET (2001) states that manufacturers use aging rates to set factory test limits so that capacitance is within tolerance after either 1000 h or 100 days ([kemet-appnotes-2001] p. 38).
- What sets TOLH at sort (termination firing, plating, or a bake) was not found. See [[production-test-and-screening-mlcc]].

## What aging does NOT mean
- It is **not** chemical degradation or wear-out — the part is electrically healthy.
- It is **not** the same as [[dc-bias-aging]], which is a much larger, time-dependent drift caused by **continuous DC bias** and can be 5–10× faster than natural aging ([[vishay-x7r-cap-drift-dc-bias]]).
- It does **not** affect reliability (insulation resistance, lifetime).

## Implication for simulator
In `simulator-model.md` § 3.4, `f_age(t)` is the multiplicative correction on `C₀`. For Class II parts the simulator must know `A_age` per material (datasheet value). At any operating point with non-zero DC bias, the **effective** aging rate is the natural rate **plus** the [[dc-bias-aging]] component, which depends on field and temperature.

## References
- [[vishay-x7r-cap-drift-dc-bias]]
- [[psma-ceramic-capacitor-basics]]
- [[murata-grm-series-tcc-data]]
- [[gap-06-measurement-methods-research-notes]] — sort offsets, KEMET de-aging, aging-rate spread
