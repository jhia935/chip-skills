---
title: Tetragonality (c/a Ratio) of BaTiO₃
type: concept
created: 2026-05-27
updated: 2026-12-09
sources:
  - yoon-kim-2020-batio3-tetragonality-dc-bias.md
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - paper
status: draft
importance: medium
---

# Tetragonality (c/a Ratio) of BaTiO₃

The ratio of the long lattice parameter `c` to the short parameter `a` of the **tetragonal phase** of [[batio3|BaTiO₃]]. In the cubic (paraelectric) phase above T_C, `c = a` and `c/a = 1`. Below T_C, the tetragonal distortion has `c > a` and `c/a > 1`. For room-temperature single-crystal BaTiO₃, `c/a ≈ 1.011`.

In MLCC ceramics, the **actual c/a** of the dielectric is reduced from the single-crystal ideal by:

- **Fine grain size**: nano-grain ceramics show smaller c/a (the surface-pinned domain walls don't allow full tetragonal strain to develop).
- **Excess Ba (A/B > 1)**: shifts c/a toward 1.
- **High measurement temperature** (approaching T_C): c/a → 1 at T_C.
- **Dopants** (Sn, Zr, Ca on B-site; rare earths): mostly reduce c/a.

## Why tetragonality matters for MLCC engineering

[[yoon-kim-2020-batio3-tetragonality-dc-bias|Yoon, Kim, & Kim 2020]] established **lower c/a → better DC-bias dielectric performance**:

- **Higher ε_r under high DC bias**: more headroom for the field-aligned dielectric response along the c-axis.
- **Flatter `f_V(V_DC)` curve**: slower saturation under bias.
- **Smaller [[field-induced-curie-shift|field-induced T_C shift]]**: stiffer/less responsive Landau expansion.

The trade-off: at zero bias, lower c/a typically means **lower peak ε_r** at T_C. So there's a Pareto curve between zero-bias capacitance and bias-robustness, with c/a as the slider.

## Quantitative scale

| State | c/a |
|---|---|
| Cubic (above T_C, paraelectric) | 1.000 |
| Single-crystal BaTiO₃ at room T | ~1.011 |
| Coarse-grain ceramic (~5 µm) at room T | ~1.010 |
| Fine-grain ceramic (~200 nm) at room T | ~1.005–1.007 |
| Near nano-grain limit (~50 nm) | ~1.001 (approaching cubic) |

The fine-grain X7R operating range (200–260 nm per [[an-2026-grain-boundary-segregation-dc-bias|An 2026]]) corresponds to `c/a ≈ 1.005–1.007` — the sweet spot for combined ε_r and bias robustness.

## Measuring c/a in a fired chip

- Kyocera measures the lattice constants of the fired dielectric by XRD both on the intact layer (Vbulk) and on grains ground from 30 split capacitor bodies to about ≤ 1 µm (Vpowder), with lattice constants taken from the 2θ = 44-46° window ((002)/(200) region; stated for the ceramic samples, with capacitors "measured in the same manner") and Rietveld refinement cited where cubic and tetragonal phases coexist; the radiation and instrument are not given in the text read ([us7365958]).
- In that patent the claimed ratio Vbulk/Vpowder is ≥ 1.005 (examples of the invention ≥ 1.0056, comparatives ≤ 1.0048), and c/a is 1.0059-1.0089 for the invention versus 1.0012-1.0039 for the comparative examples ([us7365958]; corrected 2026-12-09 in the source note: 1.0056 is the example minimum, not the claim).
- Because the patent finds the intact-layer and ground-grain cell volumes differ, a c/a measured on crushed chips may not equal the in-chip value; the gap-06 note infers that grinding relaxes residual stress, but the patent does not state the c/a bias explicitly.
- Raman (the ~307 cm⁻¹ band) as a tetragonality probe in MLCC sections was seen only in search snippets and is not confirmed as a quantitative c/a method.

## Cross-references

- [[batio3]] — host material
- [[curie-temperature]] — c/a → 1 at T_C
- [[field-induced-curie-shift]] — c/a sets the shift magnitude
- [[dc-bias-derating]] — c/a sets `f_V` shape
- [[nano-grain-batio3-epsilon-r]] — grain-size scaling of c/a
- [[core-shell-batio3]] — shell has higher c/a than core
- [[yoon-kim-2020-batio3-tetragonality-dc-bias]] — central source
- [[cubic-tetragonal-transition]] — phase transition that establishes finite c/a
- [[epsilon-r-from-dopant-composition]] — dopants modulate c/a
- [[mlcc-failure-analysis-techniques]] — other fired-chip structure measurements

## References

- [[yoon-kim-2020-batio3-tetragonality-dc-bias]]
- [[gap-06-measurement-methods-research-notes]]
