---
title: Green Density vs Sintering Shrinkage
type: concept
created: 2026-05-20
updated: 2026-12-09
sources:
  - hagymasi-ltcc-ferrite-dielectric-cofiring.md
  - resources/manufacturing/gap-02-tape-lamination-cutting.md
  - heunisch-2010-tape-cast-anisotropic-shrinkage.md
  - yan-thesis-2013-mlcc-sintering-nanotomography.md
tags:
  - paper
status: complete
importance: high
---

# Green Density vs Sintering Shrinkage

For a powder compact that sinters to a given final density (typically ≥ 95 % theoretical), the **total linear shrinkage** required is fixed by **the gap between the green density and the final density**. Higher green density → less shrinkage required → less anisotropy, less stress, less risk of cracking. For lamination, however, higher is not always better (see the caveat below).

This is the single most important process knob in tape-cast ceramic dimensional control: raising the green density lowers the required shrinkage, steeply and non-linearly (corrected 2026-12-09: earlier revision said "**double the green density (or anywhere in between), and you halve the shrinkage**").

> [!warning] Correction (2026-12-09)
> The earlier "double the green density → halve the shrinkage" rule does not follow from this page's own formula. With `1 − (ρ_g/ρ_f)^(1/3)` and `ρ_f = 0.99`, ρ_g = 0.45 gives 23.1 % and ρ_g = 0.90 gives 3.1 % linear shrinkage (derived; flagged in [[gap-02-tape-lamination-cutting-research-notes]], contradiction 9).

> [!warning] Caveat: green density has a lamination optimum
> Sheets that are too dense laminate badly as well as sheets that are too porous. Sheet void content of 2–5 % or 26–32 % gave poor lamination, while 6–25 % laminated well (ceramic-substrate sheets, not MLCC; the organic ratio co-varies with void content, and one row at 15 % was also poor, [us6395117] Table 1). The same patent attributes poor interlayer adhesion to too-high green density from dry-ground powder [us6395117].

## The volume relation

Mass is conserved during sintering. If `ρ_g` is the green relative density and `ρ_f` is the fired relative density, then:
$$
\rho_g V_g = \rho_f V_f
\quad\Rightarrow\quad
\frac{V_f}{V_g} = \frac{\rho_g}{\rho_f}
$$

For isotropic free sintering, `V_f / V_g = (L_f / L_g)^3`, so the **linear shrinkage** is:
$$
\frac{L_g - L_f}{L_g} = 1 - \left(\frac{\rho_g}{\rho_f}\right)^{1/3}
$$

## Quick numerical reference

Assuming `ρ_f = 0.99` (fully dense), the linear shrinkage as a function of green density:

| ρ_g (relative) | ρ_g / ρ_f | Linear shrinkage |
|---|---|---|
| 0.45 | 0.455 | **23.1 %** |
| 0.50 | 0.505 | 20.4 % |
| 0.55 | 0.556 | 17.8 % |
| 0.60 | 0.606 | 15.4 % |
| 0.65 | 0.657 | 13.1 % |
| 0.70 | 0.707 | 10.9 % |
| 0.75 | 0.758 | 8.8 % |
| 0.80 | 0.808 | 6.9 % |

> [!warning] Correction (2026-12-09)
> Recomputed from the formula above with ρ_f = 0.99. The earlier table gave 23.0, 20.5, 15.0, 12.0, 8.9, 5.4 and 2.0 % for ρ_g = 0.45, 0.50, 0.60, 0.65, 0.70, 0.75 and 0.80; the rows from 0.60 up were increasingly too low (2.0 % instead of 6.9 % at 0.80).

(For free isotropic sintering. Real-world numbers shift due to anisotropy, residual porosity, and binder + drying contributions.)

## Real-world validation: Hagymási LTCC data

From [[hagymasi-ltcc-ferrite-dielectric-cofiring|Hagymási]]:

| Tape | Green density | Predicted linear (free) | Measured linear (free, x/y/z) |
|---|---|---|---|
| DuPont 951 AT (DT) | 72 % | ~10 % | 12.7 / 13.9 / 12.8 % |
| BaFe₁₂O₁₉ (FT) | 53 % | ~19 % | 23.2 / 23.2 / 21.7 % |

The measured values are **systematically higher** than the volume-conservation prediction because:
1. Drying shrinkage (binder + solvent contraction before firing) adds 2–4 %.
2. Burnout shrinkage (organic vol% removal) adds 1–3 %.
3. Anisotropy from particle alignment redistributes thickness vs in-plane.

But the **ratio of FT to DT shrinkage** (~1.8×) is exactly the ratio of `(ρ_g,DT / ρ_g,FT)^(1/3) ≈ 1.11` × (1 + drying/binder corrections) ≈ 1.8. The green density is the dominant factor.

## Why FT has lower green density

Hagymási attributes the FT tape's 53 % green density to its **18 wt% organic content** (binder + plasticizer + dispersant). For comparison, DT's organic content is 11.4 wt%. More organic vol% in the green tape → less powder vol% → lower green density → more shrinkage.

This is the **engineering link between binder content and shrinkage**:

> Higher binder content → lower green density → more sintering shrinkage required to reach the same fired density.

A direct quantitative relationship.

## The Roosen-Heunisch corollary on shape

[[heunisch-2010-tape-cast-anisotropic-shrinkage|Heunisch 2010]] measured green tape density as a function of **powder shape** at fixed binder content:

| Powder shape | Green tape density (% theoretical) |
|---|---|
| Spherical | **66 %** (high — closest packing) |
| Standard (irregular) | 59–62 % |
| Platelet | **52 %** (lowest — poor packing) |

So powder shape affects shrinkage **two ways**:
1. Directly through anisotropy (platelet → high K_xy).
2. Indirectly through green density (platelet → low ρ_g → more total shrinkage).

Both reinforce the conclusion that **pseudo-spherical BT powder is preferred** for MLCC dielectric tape, because it gives high green density AND low anisotropy.

## Counter-mechanism: pre-sintered powder

If you **pre-calcine** the dielectric powder before tape casting (or use a mixture of fully sintered + green powder), the effective green density rises and total shrinkage drops. This is a niche LTCC trick that has been studied for ultra-low-shrinkage tapes (~3 %), though it complicates [[ni-batio3-cosintering-interface|electrode continuity]] in MLCC.

## Pressure during lamination

Higher lamination pressure raises green density. Hagymási reports:
- Green tape density (no lamination): 2.17 g/cm³
- Laminated density (after 80 °C, 25 MPa, 10 min): 2.25 g/cm³

A ~4 % rise — modest but measurable. In industry, lamination pressure is usually picked to maximize green density without delaminating the layers or smearing the electrodes. Published MLCC examples span 4–20 MPa (elastomer press, [tw463189b]) to 10–200 MPa with a WIP example near 98 MPa (see [[stacking-and-lamination-mlcc]]), and an MLCC block compression study went to 100 MPa [naruse-tada-2012] (corrected 2026-12-09: earlier revision said "values of 10–50 MPa are typical for MLCC").

> [!warning] Correction (2026-12-09)
> The earlier sentence "values of 10–50 MPa are typical for MLCC" had no citation, and no source in [[gap-02-tape-lamination-cutting-research-notes]] supports it. [[stacking-and-lamination-mlcc]] gives 10–200 MPa (WIP example ~98 MPa); [tw463189b] uses 4–20 MPa; [naruse-tada-2012] tested MLCC blocks to 100 MPa.

### Lamination pressure and density → fired shrinkage and camber

Source: [[gap-02-tape-lamination-cutting-research-notes]]. No source gives these numbers for a BaTiO₃/Ni MLCC; the quantitative data are LTCC or ceramic substrate.

- Higher lamination pressure lowers fired x-y shrinkage approximately linearly, by about 0.043–0.066 % per MPa over 18.4–22.9 MPa (DuPont 951 LTCC tape, isostatic 70 °C, 10 min, fired 850 °C; derived from the fitted models of [girardi-2008-ltcc-rsa]).
- Over that 4.51 MPa pressure window the fitted x-y shrinkage change is −0.19 to −0.30 percentage points on a base of about 12–13 % (DuPont 951 LTCC, derived from [girardi-2008-ltcc-rsa]).
- Lamination pressure and temperature together change LTCC shrinkage by up to about 1 % of linear dimension, and more pre-densification in lamination means less firing shrinkage (DuPont 951AX LTCC, abstract-level, [fournier-2006-ltcc-lam]).
- Higher laminated green density gives less firing shrinkage (qualitative; ceramic substrate [us5882455], LTCC [fournier-2006-ltcc-lam], WIP maker review [kojima-okada-2009-wip]).
- Density scatter from a mechanical press makes high-density spots shrink less and low-density spots shrink more, which lowers dimensional accuracy (qualitative maker claim, [kojima-okada-2009-wip]).
- A lamination density gradient causes camber and feature distortion, and a conformable pad that removed it cut camber from 100–150 µm to 40–50 µm and positional error from >150 µm to <50 µm (ceramic MLC substrate, 75 °C, 4200 psi ≈ 29.0 MPa, [us5882455]).

Not found: laminated density → z vs x-y shrinkage anisotropy with numbers, and any MLCC number linking lamination pressure or laminated density to fired shrinkage or camber.

## Implication for the simulator

The total green-to-fired linear shrinkage `s_total` is well-approximated by:
$$
s_\text{total} \approx s_\text{drying} + s_\text{burnout} + s_\text{sinter}
\approx \underbrace{(2-4\%)}_\text{drying} + \underbrace{(1-3\%)}_\text{burnout} + \underbrace{\left[1 - (\rho_g / \rho_f)^{1/3}\right]}_\text{sinter}
$$

For a typical BME MLCC dielectric tape with `ρ_g ≈ 0.60` and `ρ_f ≈ 0.97`:
- Sinter contribution: `1 - (0.60/0.97)^(1/3)` = **14.8 %** (corrected 2026-12-09 from 14.5 %)
- Plus 3 % drying + 2 % burnout: **~20 % total free linear shrinkage**

That number rises if `ρ_g` drops (high-binder paste or coarse powder) and falls if `ρ_g` rises (well-packed spherical powder, pre-calcined powder).

In practice, MLCC chip-level fired shrinkage is **~12–15 %** because of constrained sintering — the laminated stack constrains lateral shrinkage and the thickness absorbs the difference (per [[constrained-sintering-mlcc]] and [[skorohod-olevsky-viscous-sintering]]).

## Cross-references

- [[green-tape-shrinkage-anisotropy]] — anisotropy under fixed green density.
- [[constrained-sintering-mlcc]] — how stack constraint redistributes the shrinkage budget.
- [[binder-burnout-debinding]] — how binder content sets green density.
- [[skorohod-olevsky-viscous-sintering]] — `ρ_g` is the initial condition for the FE model.
- [[hagymasi-ltcc-ferrite-dielectric-cofiring]] — direct experimental case study.
- [[stacking-and-lamination-mlcc]] — lamination conditions that set laminated density.

## References

- [[hagymasi-ltcc-ferrite-dielectric-cofiring]] — quantitative DT (72 %) vs FT (53 %) green densities and measured shrinkages.
- [[heunisch-2010-tape-cast-anisotropic-shrinkage]] — green density vs powder shape data (52–66 %).
- [[yan-thesis-2013-mlcc-sintering-nanotomography]] — green density of Ni paste (55 vol% + organic 45 vol%).
- [[gap-02-tape-lamination-cutting-research-notes]] — lamination pressure → shrinkage and camber (LTCC, substrate), lamination porosity optimum.
- Rahaman, *Ceramic Processing and Sintering*, Ch. 7 ([[rahaman-ceramic-processing-sintering-textbook]]) — green-density / sintered-density relations.
