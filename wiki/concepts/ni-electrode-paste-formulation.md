---
title: Ni Electrode Paste Formulation for BME MLCC
type: concept
created: 2026-05-21
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
  - sugimura-hirao-2009-batio3-additive-ni-electrode.md
  - polotai-2007-cr-doping-ni-electrode-mlcc.md
  - yan-thesis-2013-mlcc-sintering-nanotomography.md
  - resources/manufacturing/gap-01-printing-electrode-thickness.md
tags:
  - paper
status: complete
importance: high
---

# Ni Electrode Paste Formulation for BME MLCC

The screen-printing paste that becomes the inner Ni electrode in a finished BME MLCC. A typical industrial Ni paste is engineered along five axes:
1. **Ni powder** — size, shape, surface chemistry.
2. **Dielectric (BT) additive** — size, mass%, dispersion.
3. **Refractory-metal alloy** — Cr, V, Mo, Re for interfacial chemistry.
4. **Organic vehicle** — solvent, binder, dispersant, rheology modifiers.
5. **Anti-oxidation additives** — protect Ni during the BBO → reducing transition.

Each axis trades off **rheology** (printability), **shrinkage** (cofiring stress), **continuity** (electrode coverage after sintering), and **conductivity** (final resistance).

## Reference recipe (industry-typical, [[yan-thesis-2013-mlcc-sintering-nanotomography|Yan thesis]])

| Component | Loading | Role |
|---|---|---|
| Ni powder (~0.2 µm PVD) + BaTiO₃ nano-additive, together | **55 vol% combined**, Ni:BT = 100:7 by weight | Conductive metal + shrinkage retardation / oxidation protection |
| — of which Ni | ≈ 49.8 vol% of paste (≈ 90.6 vol% of solids) — derived | The conductive metal |
| — of which BaTiO₃ (30 nm) | ≈ 5.2 vol% of paste (≈ 9.4 vol% of solids) — derived | Shrinkage retardation + oxidation protection |
| Terpineol (solvent) | 41 vol% | Carrier for screen-printing rheology |
| Resin (binder) | 4 vol% | Green-paste cohesion before drying |

_The Ni / BT split is derived from the 100:7 weight ratio with Ni 8.908 and BT 6.020 g/cm³. Yan's §3.1 text: 55 vol% "of Ni and nano-sized BT powder at a ratio of 100 : 7 by weight", 41 vol% terpineol, 4 vol% resin, totalling 100 vol%._

> [!warning] Correction (2026-12-09)
> The earlier revision listed "Ni powder (~0.2 µm PVD) | 55 vol%" and "BaTiO₃ nano-additive (30 nm) | 7 wt% of Ni, ≈ 5–10 vol% of paste" as separate rows, which adds BT on top of 55 vol% Ni and totals more than 100 vol%. [yan-2013] §3.1 gives 55 vol% for Ni and BT combined (gap-01 contradiction #3, verified 2026-12-09).

Yan's electrodes were **1.2 µm thick as screen-printed** (stage not stated), and the green-chip electrode before BBO was **~1 µm thick** ([[yan-thesis-2013-mlcc-sintering-nanotomography|Yan]] §3.1–3.2, SEMCO 0603/1206 samples, 2.5 µm sheets).

> [!warning] Correction (2026-12-09)
> The earlier revision said: "After printing, drying, and BBO removal of organics, the green Ni electrode is ~1.2 µm thick." [yan-2013] gives 1.2 µm as the screen-printed thickness and ~1 µm for the green chip before BBO; no source states 1.2 µm after BBO (gap-01 contradiction #4, verified 2026-12-09).

**Print → dried → fired thickness.** No measured wet → dried pair for an MLCC Ni paste was found (gap-01, 2026-12-09). Dried → fired ratios (0.67–0.70 and 0.89–0.91 in two patents) are on [[metal-electrode-shrinkage-effect]].

## Axis 1: Ni powder

### Particle size
| Era | Ni powder size | Dielectric layer | Notes |
|---|---|---|---|
| Legacy (PME 1980s) | 1–3 µm | 5–15 µm | Pd / Ag-Pd electrodes |
| Early BME (1990s–2000s) | 0.4 µm | 2–3 µm | First-generation Ni-MLCC |
| Modern BME (2010s+) | **0.1–0.3 µm** | **0.5–1.0 µm** | Submicron Ni from CVD or PVD; modern thin-layer parts |
| Cutting-edge (2020s) | ~0.05 µm | ~0.4 µm | High-V_cv parts; Murata, SEMCO |

Smaller Ni → faster sintering, lower onset T → need stronger additive retardation to keep shrinkage curve matched to BT.

Measured size effects (gap-01, verified 2026-12-09):
- Ni particle size has a coverage optimum: below ~10 nm thin spots and pinholes lower coverage, and above ~200 nm planar paste films are hard to form; preferred ~10–200 nm (Murata patent, [us6295196]). See [[electrode-coverage-and-continuity]].
- Smaller Ni particles lower the green density of the printed electrode film, which the authors say may increase electrode shrinkage because more resin-covered surface burns away (100 nm Ni, [ueyama-2007] §3.1, hedged "may").
- Higher dried-film density reduces the paste thickness needed for a given fired electrode and the volume change during firing; fatty-acid-treated Ni powders gave the densest dried films, 5.4–5.6 g/cm³, in a 4.2–5.6 g/cm³ set (Mitsui patent, 0.55–0.88 µm Ni, ethyl-cellulose / terpineol vehicle, [us6632524] Table 1).

### Shape and surface
- **Spherical Ni** (PVD route, e.g., Shoei Chemical Tokyo): preferred for printability and uniform packing.
- **Filamentary or irregular Ni**: worse packing, more anisotropic shrinkage.
- **Surface oxide layer** (NiO native, ~2–5 nm): must be controlled — too much gives a buffer against early oxidation but raises contact resistance; too little risks fast Ni oxidation during BBO.

### Bimodal distribution
A mix of two Ni size populations (e.g., 0.2 µm + 50 nm) can tighten the shrinkage curve, raise green density, and improve electrode continuity. Used by several Japanese suppliers.

## Axis 2: BaTiO₃ nano-additive

The dominant tool for retarding Ni sintering. From [[sugimura-hirao-2009-batio3-additive-ni-electrode|Sugimura-Hirao 2009]] and [[yan-thesis-2013-mlcc-sintering-nanotomography|Yan DEM]]:

| Loading (mass% of Ni) | BT size | Effect |
|---|---|---|
| 0 | — | Catastrophic Ni break-up at peak T |
| 5 | 30–60 nm | Marginal; some retardation |
| **10** | **30 nm** | **Industry sweet spot — > 75 % Ni film coverage** |
| 10 | 50–100 nm | Insufficient retardation; need higher mass% |
| 15 | 30 nm | Diminishing returns; conductivity starts dropping (unsourced, see warning) |
| 20+ | 30 nm | Percolation threshold approached; resistance rises (unsourced, see warning) |

> [!warning] Correction (2026-12-09)
> The 15 and 20+ mass% rows above say "conductivity starts dropping" and "percolation threshold approached; resistance rises". The [sugimura-2009] abstract mentions neither conductivity nor resistance, and no other source read supports these rows (gap-01 contradiction #5, verified 2026-12-09). What the data do show is a **coverage** drop: raising BT co-material from 10 to 25 wt % of Ni lowered coverage from 95 to 69 % and MTTF from 8 to 2 h (TDK patent, 1.0 µm electrodes, 0.5 µm dielectric, [us10559423] Table 4). Treat the conductivity/percolation wording as unsourced until a resistance measurement is found.

Additional BT-additive evidence (gap-01, verified 2026-12-09):
- Smaller BT additive particles need less additive for the same Ni film coverage, and 30 nm BT gave coverage above 75 % (thin-film Ni electrodes in MLCC, [sugimura-2009] abstract).
- Less BT additive means less BT absorbed into the dielectric layer and less dielectric-layer thickening (thin-film Ni electrodes in MLCC, [sugimura-2009] abstract).
- In [us10559423] the claimed co-material range is 0.1–40 wt % of Ni (preferably 1–20); 10 / 15 / 20 / 25 wt % of Ni equals 12.9 / 18.2 / 22.8 / 27.0 vol % of solids (derived in the gap-01 notes).

**Smaller is dramatically better per gram**. The DEM result from Yan Ch. 6:
- 20 vol% / 60 nm BT in Ni → retarding factor **7×** at D = 0.70.
- 20 vol% / 300 nm BT in Ni → retarding factor only **2×**.

**Dispersion matters too**: agglomerated nano-BT loses most of the retardation benefit — well-dispersed inclusions are required.

The BT additive matches the dielectric BT composition (same dopant blend, same RE-doped core-shell formulation) so that as Cr/Mn/Y diffuse from the additive into the surrounding dielectric they reinforce rather than degrade the [[core-shell-batio3|core-shell]] chemistry.

## Axis 3: Refractory-metal dopants

Modify interfacial chemistry **without changing the shrinkage curve** ([[polotai-2007-cr-doping-ni-electrode-mlcc|Polotai 2007]]).

| Dopant | Typical loading | Mechanism | Trade-off |
|---|---|---|---|
| **Cr** | 0.5–1.5 wt% | Segregates to Ni/BT interface; chemically suppresses the (Ni, Ba, Ti) liquid alloy → reduces Rayleigh-Plateau break-up at peak T | Cr diffuses into BT and creates V_O → modest IR penalty |
| V | 0.5–2 wt% | Similar interfacial segregation effect; less aggressive on BT defect chemistry than Cr | Slightly weaker continuity improvement |
| Mo | 0.5–1 wt% | High-melting refractory; suppresses Ni grain coarsening at peak T | Reduces electrode conductivity slightly |
| Re | 0.3–1 wt% | The most refractory option; Re segregates without diffusing into BT | Expensive; mostly research-stage |

A typical premium BME paste uses **both** a nano-BT additive (shrinkage retardation) and a small Cr or V loading (interfacial chemistry). The two levers are independent and additive.

## Axis 4: Organic vehicle

The printable wet paste is ~50 vol% solids + ~50 vol% organics. Components:

| Component | Typical wt% of paste | Role |
|---|---|---|
| Terpineol (or texanol, butyl carbitol acetate) | 30–45 % | Primary solvent; evaporates during drying |
| Ethyl cellulose | 1–5 % | Binder for green-paste cohesion |
| Polymeric dispersant | 1–3 % | Stabilizes Ni-BT suspension against agglomeration |
| Rheology modifier (e.g., polyacrylate) | 0.5–2 % | Tunes thixotropy for screen-printing |

The organic vehicle must:
- Evaporate cleanly between drying (60–100 °C) and BBO (250–500 °C).
- Not leave carbon residue that could oxidize Ni.
- Match the wetting behavior of the dielectric green tape so the printed pattern is sharp.

## Axis 5: Anti-oxidation additives

BBO happens at 200–600 °C in a **mildly oxidizing** atmosphere (Ar + 1 % O₂; corrected 2026-12-09: this figure is a carry-over from a 17-4 PH stainless-steel powder study, Zissel et al. 2025, not an MLCC source; the MLCC sources read use air [us6185087][us7176156][yoon-2012-teem][yan-2013-thesis], see [[gap-03-reoxidation-burnout-chamfering-research-notes]]) — see [[binder-burnout-debinding]] and [[bme-sintering-atmosphere]]. The Ni is exposed to oxygen at exactly the temperature where Ni → NiO is thermodynamically favored. Two strategies:

1. **Nano-BT coating** ([[sugimura-hirao-2009-batio3-additive-ni-electrode|Sugimura-Hirao]]) — the BT additive physically coats Ni grains, raising effective oxidation onset by 100–200 °C.
2. **Reducing organic vehicle** — some pastes use reducing-agent additives (e.g., polyols) that scavenge O₂ during BBO.

## Paste shrinkage curve

A free-paste pellet (without dielectric constraint) sintered in reducing atmosphere shows:
- Onset T: ~450 °C (for ~0.2 µm Ni with no additive); ~600–700 °C with 10 mass% nano-BT.
- Max-rate T: ~900 °C without additive; ~1000 °C with additive.
- Final density: ~95 % theoretical Ni density.
- Total linear shrinkage: ~25–35 % for high-organic-vehicle paste, less for low-organic / pressed pellets.

This curve is the input to the [[skorohod-olevsky-viscous-sintering|SOVS]] model for the bilayer / multilayer constrained-sintering prediction.

## Implications for the simulator

A simulator that takes "Ni paste recipe" → "shrinkage trajectory" needs at minimum:

| Input | Determines |
|---|---|
| Ni particle size | Shrinkage onset T, max-rate T |
| Ni vol% in dried paste | Green density, fired density, final conductivity |
| BT additive size + mass% | Retarding factor (looks up the [[yan-thesis-2013-mlcc-sintering-nanotomography|Yan]] table) |
| Refractory-metal dopant flag | Continuity-improvement flag (independent of shrinkage) |
| Print thickness | h_Ni in the bilayer model |

These map directly into `η_Ni(T)`, `ρ_g,Ni` in the SOVS or simpler Bordia-Scherer model.

## Cross-references

- [[metal-electrode-shrinkage-effect]] — the parent concept.
- [[ni-batio3-cosintering-interface]] — what happens at the Ni/BT interface at peak T.
- [[bordia-scherer-composite-sintering]] — analytical retardation framework.
- [[skorohod-olevsky-viscous-sintering]] — full continuum model.
- [[cu-electrode-mlcc]] — Cu paste analogue.
- [[binder-burnout-debinding]] — BBO oxidation challenge.
- [[bme-sintering-atmosphere]] — reducing-atmosphere requirement.
- [[electrode-coverage-and-continuity]] — measured coverage vs thickness, Ni size, co-material.
- [[internal-electrode-printing]] — how the paste is printed.

## References

- [[sugimura-hirao-2009-batio3-additive-ni-electrode]] — empirical 30 nm / 10 mass% sweet spot.
- [[polotai-2007-cr-doping-ni-electrode-mlcc]] — Cr-1 wt% interfacial-chemistry effect.
- [[yan-thesis-2013-mlcc-sintering-nanotomography]] — quantitative DEM retardation curves.
- [[gap-01-printing-electrode-thickness-research-notes]] — recipe and 1.2 µm corrections; Ni size and co-material data.
- Kang, Joo, Cha, Jung, Paik, "Shrinkage behavior and interfacial diffusion in Ni-based internal electrodes with BaTiO₃ additive", *Ceram. Int.* 34 (2008) 1487 — independent confirmation.
