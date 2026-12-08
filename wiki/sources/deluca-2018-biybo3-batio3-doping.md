---
title: "Deluca et al. 2018 — Low-Level BiYbO₃ Doping of BaTiO₃: Impact on Curie Temperature and Phase Transitions"
type: source
created: 2026-05-27
updated: 2026-12-09
sources:
  - deluca-2018-biybo3-batio3-doping.md
  - resources/literature/gap-05-dielectric-reliability.md
tags:
  - paper
status: complete
importance: high
---

# Deluca et al. 2018 — Remarkable Impact of Low BiYbO₃ Doping Levels on the Local Structure and Phase Transitions of BaTiO₃

**Source**: Deluca, M., et al. (2018). **Remarkable impact of low BiYbO₃ doping levels on the local structure and phase transitions of BaTiO₃**. *Journal of Materials Chemistry A*, **6** (13), 5443–5451.
DOI: [10.1039/c7ta11096k](https://doi.org/10.1039/c7ta11096k)
Open access via [PMC5885797](https://pmc.ncbi.nlm.nih.gov/articles/PMC5885797/).

## Summary

A demonstration that **small amounts (0.5–2 mol%, x = 0.005–0.02 in Ba₁₋ₓBiₓTi₁₋ₓYbₓO₃) of BiYbO₃** in [[batio3|BaTiO₃]] **raise the Curie temperature by ~10 K** and dramatically reshape the lower-temperature phase transitions. The mechanism is **local lattice strain from Bi³⁺'s stereochemically active lone-pair electrons** at low concentrations, which produces **coexisting local crystal symmetries** over a wide temperature range. This is one of the foundational mechanisms used in [[x8r-x8l-x9r-high-temperature-dielectrics|X8R / X9R]] formulations where you need to push T_C upward without massively perturbing the bulk lattice.

## Key Points — quantitative T_C shifts

| x (mole fraction) | BiYbO₃ (mol%) | T_C (°C, 10 kHz) | ΔT_C from undoped |
|---|---|---|---|
| 0 | 0 (undoped BaTiO₃) | **124** | — |
| 0.005 | 0.5 | **134** | **+10 K** |
| 0.01 | 1 | 133 | +9 K |
| 0.02 | 2 | 131 | +7 K |

- BiYbO₃ addition raises T_C of BaTiO₃ by about 10 K at x = 0.005 (0.5 mol%), about +20 K per mol% on the first step (bulk ceramics, [deluca-2018]).
- Further BiYbO₃ from 0.5 to 2 mol% lowers T_C slightly, by about 2.0 K per mol% (134 → 131 °C, bulk ceramics, [deluca-2018]).
- A La–Yb control at 1 mol% lowers T_C to about 106 °C (−18 K) ([deluca-2018]).

The shift **peaks at 0.5 mol% and slightly reverses** above it. This is opposite to most ferroelectric-dopant slopes which scale linearly with concentration.

> [!warning] Correction (2026-12-09)
> Earlier revisions of this page read x as mol% ("0.005 mol%", "≤ 0.02 mol%", "trace doping"). The paper never defines x, but its Fig. 7 caption labels the x = 0.01 sample "1 mol% doped BiYbO3", so x is a mole fraction and x = 0.005 is 0.5 mol%. The first-step slope is ≈ +20 K/mol%, not +2000; the falling branch is −2.0 K/mol%. See [[gap-05-dielectric-reliability-research-notes]].

## Key Points — lower-T phase transitions

The tetragonal → orthorhombic (T-O) transition temperature **shifts dramatically downward**:

- Undoped: ~12 °C
- BiYbO₃ at x = 0.005 (0.5 mol%): ~−18 °C
- BiYbO₃ at x = 0.01 (1 mol%): **~−37 °C** (a 49 K downshift)

So the **operating-range tetragonal phase is dramatically widened** by 0.5–1 mol% BiYbO₃ — the part stays in its useful ferroelectric phase across a much broader temperature range. This is a separate-and-complementary effect from the T_C upshift.

## Key Points — mechanism

**Bi³⁺ stereochemically active lone-pair**: Bi³⁺ has a 6s² lone pair that hybridizes with surrounding O 2p orbitals. The hybridization creates strong **local lattice distortion** without requiring large concentration. At 0.5 mol% Bi, each Bi pulls its local octahedral environment off-symmetry, producing local polar regions even far above the bulk T_C.

The result is **coexistence of multiple local crystal symmetries over a wide T range** — analogous to the [[polar-nanoregions-pnr|PNR]] microstructure but driven by a different mechanism (lone-pair-induced strain vs random-site disorder).

## Implications for MLCC class engineering

1. **Low-level BiYbO₃ is an efficient T_C-shifter** — 0.5 mol% gives a 10 K upshift (≈ +20 K/mol%), about the magnitude of 1.1–1.2 mol% Zr (−8.5 to −9.2 K/mol%, [binhayeeniyi-2020]) but in the opposite direction (corrected 2026-12-09: earlier revision said "0.005 mol% … comparable to several mol% of Zr or Sr"). For X8R/X8L parts targeting T_C ~140-150 °C, trace Bi-based dopants are the modern approach.
2. **Combined T-O suppression** is a bonus: BiYbO₃-doped X7R-class compositions retain their useful tetragonal ε_r down to −37 °C without the typical T-O dielectric anomaly disrupting the TCC envelope.
3. **Pb-free**: Bi³⁺ accomplishes the same T_C-up function as Pb²⁺ (legacy PbTiO₃-doped compositions) without the environmental restrictions. This is why Bi-based shifters are central in post-2010 X8R/X9R formulations.

## Entities Mentioned

- [[marco-deluca]] — first author *(stub)*
- [[batio3]] — host material

## Concepts Discussed

- [[class-specific-tc-engineering]] — central topic
- [[gap-05-dielectric-reliability-research-notes]] — unit check of x (2026-12-09)
- [[field-induced-curie-shift]] — sibling effect (electrical analog of this chemical shift)
- [[curie-temperature]] — primary observable
- [[polar-nanoregions-pnr]] — related microstructure mechanism
- [[bi-lone-pair-doping]] — the active mechanism *(stub)*
- [[dopant-site-occupancy-batio3]] — how Bi³⁺ and Yb³⁺ partition between A and B sites
- [[x8r-x8l-x9r-high-temperature-dielectrics]] — applies this dopant strategy
- [[ferroelectric-domain-wall]] — under lone-pair-driven local distortion

## Notable Quotes

> "Stereochemically active lone-pair electrons of Bi³⁺ induce lattice strain that produces coexisting local crystal symmetries across wide temperature ranges, effectively controlling permittivity temperature dependence and the Curie temperature."

> "The tetragonal-to-orthorhombic transition shifts dramatically towards lower temperatures from ~12 °C (undoped) to ~−37 °C at x = 0.01."

## References

_Royal Society of Chemistry, J. Mater. Chem. A. Open access via PMC._
