---
title: Ni-BaTiO₃ Co-Sintering Interface
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: medium
sources:
  - yan-thesis-2013-mlcc-sintering-nanotomography.md
  - polotai-2007-cr-doping-ni-electrode-mlcc.md
  - sugimura-hirao-2009-batio3-additive-ni-electrode.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
---

# Ni-BaTiO₃ Co-Sintering Interface

Where it goes wrong in BME MLCC manufacturing. Co-sintering Ni inner electrodes with BaTiO₃ dielectric at 1100–1300 °C produces a chemically reactive interface whose dynamics determine whether you end up with a clean, continuous electrode layer or a broken, beaded-up Ni stripe that destroys the active area.

## The interfacial liquid alloy
At 1000–1100 °C under tension, a **thin (~10 nm) liquid (Ni, Ba, Ti) alloy film** forms at every Ni / BaTiO₃ interface. The high-T liquid film:
- Drastically lowers interfacial free energy
- Provides a fast kinetic pathway for mass transport along the interface
- **Accelerates Ni grain coarsening + Rayleigh-instability driven break-up of the Ni layer**

This liquid is the **single biggest driver of electrode discontinuity** in modern thin-layer MLCCs.

Verified 2026-12-09:
- Ni electrode continuity depends strongly and non-linearly on sintering temperature: the (Ni,Ba,Ti) liquid alloy initiates at 1000–1100 °C while the electrodes are under tension, and above 1100 °C under compression it allows some recovery (ultrathin Ni–BaTiO₃ MLCC, nonisothermal to 900–1300 °C, abstract, [polotai-2007-jacers]).
- A faster sintering heating rate thins the interfacial (Ni,Ba,Ti) alloy layer and raises the effective electrode-interface Schottky barrier toward the 1.25 eV theoretical Ni–BaTiO₃ value (ultra-thin Ni–BaTiO₃ MLCC, abstract, electrode-interface barrier not grain-boundary barrier, [polotai-2008-jacers]).

> [!note] Two different barriers
> The electrode-interface (Ni/BaTiO₃ Schottky) barrier above is not the grain-boundary double Schottky barrier φ(0) of Liu's IR-degradation model ([[oxygen-vacancy-migration]]). Statements about one should not be transferred to the other.

## Discontinuity formation (Rayleigh-Plateau in reverse)
Stress-induced instability promotes diffusion **from thinner Ni regions toward thicker ones** (uphill in thickness, downhill in chemical potential because thinner regions are under more tension). The thinning regions accelerate until they break — leaving holes. Holes coalesce, ligaments collapse, and a once-continuous electrode becomes a patchwork.

Loss of electrode continuity reduces the **effective overlap area `A`** in the [[mlcc-capacitance-equation|capacitance equation]] — capacitance drops below spec.

## NiO inhibition of BaTiO₃ grain growth
Conversely, residual NiO (from partial oxidation of the Ni electrode or NiO-doped paste formulations) **inhibits BaTiO₃ grain growth**:
- NiO solubility in BaTiO₃: ~ 0.13 wt% at 1250–1330 °C (ScienceDirect, "Effect of NiO addition on the sintering and grain growth behaviour of BaTiO₃").
- Above this limit, NiO precipitates at GBs → Zener pinning of GB motion → finer BaTiO₃ grains.
- The Ni/NiO ratio in the electrode/dielectric system thus has a **tight, two-sided design window**.

## Shrinkage matching (the other interfacial problem)
Even before any chemical reaction, the two layers shrink at different rates during sintering. Direct dilatometry of Samsung X5R-grade powders from [[yan-thesis-2013-mlcc-sintering-nanotomography|Yan 2013]]:

| Material | Onset T | Max-rate T | Effectively done by |
|---|---|---|---|
| Pure Ni paste | ~450 °C | ~900 °C | ~1150 °C (rate ≈ 0; grain coarsening dominates above 900 °C) |
| BaTiO₃ X5R | ~900–950 °C | ~1150 °C | post-30 min hold at 1150 °C |

The Ni onset is **450 °C below** the BT onset. Pure Ni paste shrinks ~25–35 % linearly between 600 and 1100 °C while the BT skeleton is still rigid; the BT skeleton then shrinks 6–7 % linear between 950 and 1150 °C and another ~5–6 % during a 30-min hold at 1150 °C (~12 % total at the chip level).

Mismatch → in-plane tensile stress on the Ni at intermediate T, then compressive stress on the Ni at peak T (when BT catches up and shrinks the matrix around the now-dense Ni) → cracks, delamination, **or** the Rayleigh-Plateau electrode break-up.

## Process counter-measures
The four levers below operate **independently** — premium paste recipes use multiple at once. See [[metal-electrode-shrinkage-effect]] and [[ni-electrode-paste-formulation]] for the full picture.

0. **Refractory-metal doping of the Ni alloy** (1 wt% Cr, V, Mo, or Re): [[polotai-2007-cr-doping-ni-electrode-mlcc|Polotai 2007]] — Cr segregates to the Ni/BT interface and **chemically suppresses the (Ni, Ba, Ti) alloy layer** at peak T without changing the Ni shrinkage curve. Pure-Ni and Ni-1 wt% Cr pastes have **identical densification curves**, but Cr-doped MLCCs have markedly better electrode continuity at 1200–1250 °C. Caveat: Cr diffuses into adjacent BT grains and creates V_O — modest IR penalty.

1. **Add 50 nm BaTiO₃ powder to the Ni paste** (typical 5–20 vol%): delays Ni sintering / shrinkage until the dielectric catches up.

   Quantified retardation (DEM simulations, [[yan-thesis-2013-mlcc-sintering-nanotomography|Yan thesis 2013, Ch. 6]] at relative density D = 0.70):

   | BT-in-Ni vol% | BT particle size | Retarding factor (free-Ni / composite rate) |
   |---|---|---|
   | 0 | — | 1.0 |
   | 5 | 60 nm | ~1.5 |
   | 20 | 300 nm | 2 |
   | 20 | 100 nm | ~4 |
   | 20 | 60 nm | **7** |

   **Smaller inclusions → much stronger retardation per vol%.** Agglomerated nano-BT loses most of the benefit. Industry pastes hit 5–15 vol% nano-BT (10–30 nm), well-dispersed.

2. **Bimodal Ni powder** size distribution: tighter shrinkage profile than monomodal.
3. **Multiple-stage sintering** (Yan et al., "Multiple Stage Sintering to Control Ni Electrode Continuity in Ultra-Thin Ni–BaTiO₃ MLC"): a low-T hold ~1000 °C lets the (Ni, Ba, Ti) liquid drain off before reaching peak T, suppressing Rayleigh-Plateau break-up. **← attribution and mechanism corrected; see callout.**
4. **Fast heating** through the 1000–1100 °C window: kinetically suppresses the interfacial liquid film formation. A faster sintering heating rate over 200–3000 °C/h increases Ni electrode continuity (0805-type, 300 active layers, ultrathin Ni–BaTiO₃ MLCC, abstracts, no best rate named, [polotai-2007-jacers][polotai-2008-isaf]). Raising the sintering heating rate from 120 to 3600 °C/h (1250 °C peak) raised electrode line coverage from 78.3 to 93.0 % (X5R, 1.6 × 0.8 × 0.8 mm, 200 layers, fastest rate tested, [yoon-2012-teem]). See [[sintering-profile-mlcc]].

> [!warning] Correction (2026-12-09): multiple-stage sintering
> Item 3 attributes the multiple-stage sintering paper to "Yan et al.". The paper is Polotai, Yang, Dickey, Randall, "Utilization of Multiple-Stage Sintering to Control Ni Electrode Continuity in Ultrathin Ni–BaTiO₃ Multilayer Capacitors", *J. Am. Ceram. Soc.* 90(12):3811–3817 (2007) [polotai-2007-jacers] (confirmed via Crossref and PSU Pure; the Yan 2013 thesis itself credits it to Polotai). The mechanism given ("a low-T hold ~1000 °C lets the (Ni, Ba, Ti) liquid drain off") is not in the abstract. The abstract says the liquid alloy initiates at 1000–1100 °C while the electrodes are under tension and is the key cause of breaks, with some recovery above 1100 °C; holding at ~1000 °C would therefore seem counter-productive, but that is an inference, not a statement in the paper. The actual stage schedule was not readable (Wiley blocked). Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].
5. **Sintering aids** in the dielectric (BaO-B₂O₃-SiO₂ glass): lowers dielectric sintering T to match Ni shrinkage curve.

## Synchrotron X-ray nano-CT observations
[Nano-CT studies (Acta Mater. 2021)](https://www.sciencedirect.com/science/article/pii/S1359645420310429) image the Ni electrode 3D morphology evolution in-situ during sintering. Confirms that:
- Layer breakup initiates as nm-scale undulation along the Ni/BaTiO₃ interface
- Hole nucleation precedes hole growth (no critical hole size; everywhere is statistically vulnerable)
- Adjacent Ni layers can "sympathetically" break at correlated locations due to coupled stress fields

## Implications for the simulator
- The simulator's effective overlap area `A` should be discounted by an **electrode-continuity factor** (vendor-quality dependent, typically 0.85–0.98 for modern Tier-1, lower for second-tier).
- Sub-µm dielectric parts have **much narrower process windows** because the Ni layer is also sub-µm and Rayleigh-Plateau scales with thickness.
- A simulator option could surface "electrode quality" as an input (0 = pristine, 1 = highly broken) for sensitivity analysis.

## Cross-references
- [[bme-sintering-atmosphere]]
- [[grain-growth-dopant-pinning]]
- [[sintering-kinetics-batio3]]
- [[mlcc-capacitance-equation]]
- [[bme-vs-pme]]
- [[mlcc-manufacturing-process]]

## References (web)
- ScienceDirect "Microstructure evolution during the co-sintering of Ni/BaTiO₃ multilayer ceramic capacitors modeled by discrete element simulations" (J. Eur. Ceram. Soc. 2014)
- Polotai, Yang, Dickey, Randall, "Utilization of Multiple-Stage Sintering to Control Ni Electrode Continuity in Ultrathin Ni–BaTiO₃ Multilayer Capacitors", *J. Am. Ceram. Soc.* 90(12):3811–3817 (2007) [polotai-2007-jacers] (corrected 2026-12-09: earlier revision listed it as "Yan et al.")
- ScienceDirect "Shrinkage behavior and interfacial diffusion in Ni-based internal electrodes with BaTiO₃ additive"
- Polotai, Shay, Yang, Dickey, Randall (Penn State), "Stability of Ni electrodes and Ni-BaTiO₃ interface evolution in ultrathin BME MLCCs", IEEE ISAF 2008 [polotai-2008-isaf]
- Polotai et al., *J. Am. Ceram. Soc.* 91(8):2540–2544 (2008) [polotai-2008-jacers]; Yoon et al., *Trans. EEM* 13(4):181–184 (2012) [yoon-2012-teem]
- [[gap-03-reoxidation-burnout-chamfering-research-notes]]
- ScienceDirect "Effect of NiO addition on the sintering and grain growth behaviour of BaTiO₃"
- ScienceDirect "Microstructural evolution of electrodes in sintering of multi-layer ceramic capacitors (MLCC) observed by synchrotron X-ray nano-CT" (Acta Mater. 2021)
