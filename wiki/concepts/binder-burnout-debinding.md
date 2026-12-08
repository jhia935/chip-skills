---
title: Binder Burnout / Debinding
type: concept
created: 2026-05-20
updated: 2026-12-09
status: complete
importance: medium
sources:
  - heunisch-dellert-roosen-2010-anisotropic-shrinkage.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
---

# Binder Burnout / Debinding

The first thermal step in MLCC firing: **remove the organic binder** from the green-tape stack at 200–600 °C, before [[bme-sintering-atmosphere|peak-temperature sintering]] begins. Done wrong, it cracks the chip or leaves residual carbon that ruins the dielectric; done right, it cleanly volatilizes 5–15 wt% of binder + plasticizer over hours.

## Why binder is added in the first place
Tape casting requires a liquid slurry that becomes a flexible solid sheet. The slurry recipe is roughly:
- BaTiO₃ powder (60–75 wt%)
- **Binder polymer** (5–10 wt%) — typically poly(vinyl butyral) (PVB), poly(methyl methacrylate) (PMMA), or polyvinyl alcohol (PVA)
- Plasticizer (2–5 wt%) — typically polyethylene glycol (PEG), dibutyl phthalate (DBP)
- Dispersant (0.5–2 wt%) — fish oil, polyacrylate
- Solvent (15–25 wt%) — toluene/ethanol mix or water

After tape casting + drying, the solvent evaporates but the binder + plasticizer + dispersant stay. They must come out **before** the ceramic can sinter — at sintering temperature they'd carbonize and trap as graphite inclusions.

## The challenge: cracking + atmosphere control
Binder polymer in green tape is ~5–10 vol%. Removing this volume while the ceramic powder is still cold (not yet sintered) means **internal voids form** that the surrounding ceramic must accommodate. Plus the polymer evolves gas at decomposition:
- PVB → butyraldehyde + ethanol + acetic acid + smaller fragments
- PMMA → methyl methacrylate monomer + smaller fragments
- All routes ultimately produce CO, CO₂, H₂O, low-molecular-weight hydrocarbons

If gas evolves faster than it can diffuse out → **bubbles → bloating → cracks**.

## Kinetic model
The standard treatment uses **zero- or first-order Arrhenius kinetics** for polymer pyrolysis:
$$
\frac{d\alpha}{dt} \;=\; A \cdot (1-\alpha)^n \cdot \exp\!\left(-\frac{E_a}{RT}\right)
$$
- `α` = fractional binder conversion (0 → 1)
- `n` = reaction order (typically 0 or 1)
- `A`, `E_a` = Arrhenius parameters

For **PVB** specifically (the most common MLCC binder):
- `E_a` ≈ 150–250 kJ/mol depending on additives and atmosphere
- Decomposition peak at ~ 300–450 °C
- The kinetics differ between polymer-alone and polymer-in-ceramic-composite

A 2024 numerical paper (*Appl. Thermal Eng.* 2024, doi:10.1016/j.applthermaleng.2024.125330) modeled the BBO process with **multiphase CFD**: polymer in the green-tape core dissolves into monomer-rich liquid, diffuses through the powder skeleton, and evaporates from the surface. The diffusion-limited regime sets the **maximum safe heating rate**. (Unchecked as of 2026-12-09: the paper's abstract is not available [tseng-2024-ate], so this description could not be verified.)

## Atmosphere control
A subtle and important constraint: BME parts can't fully oxidize the binder because that would oxidize the Ni inner electrodes too. The compromise:
- **Pure inert (Ar / N₂)**: binder pyrolysis is incomplete; leaves residual carbon
- **Slightly oxidizing (Ar + 0.5–2 vol % O₂)**: best combination — burns binder to CO + CO₂, but Ni stays metallic *(no MLCC source found for this band; see correction below)*
- **Air**: cleanest binder removal but oxidizes Ni

Best published result for BME ([[bme-sintering-atmosphere|see atmosphere page]]): **Ar + 1 vol % O₂ at 200–600 °C** gives 74 % binder removal with only ~1600 ppm O pickup on Ni surfaces. **← non-MLCC carry-over; see correction.**

> [!warning] Correction (2026-12-09): non-MLCC carry-over
> The "Ar + 1 vol % O₂ … 74 % binder removal … ~1600 ppm O pickup on Ni surfaces" result is **not from an MLCC source**. The numbers match, in meaning, a 17-4 PH stainless-steel binder-jetting study: Zissel, Bernardo, Forêt, Hryha, *Powder Metall.* 68(1):3–15 (2025), doi:10.1177/00325899241307824 — Ar + 1 vol.% O₂ at 300 °C for 2 h gave ~74 % binder removal and 1617 ppm oxygen pickup **by the stainless-steel powder**. "200–600 °C" and "on Ni surfaces" are not in that source. This page's frontmatter source (Heunisch 2010, alumina tapes) contains none of these numbers. No MLCC source was found that uses Ar + 1 vol % O₂ (or the 0.5–2 vol % band) for debinding; the MLCC patents and papers read use **air** for the first burnout [us6185087][us7176156][yoon-2012-teem][yan-2013-thesis]. The original text is kept above for traceability. Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

### Atmosphere cause → effect (verified 2026-12-09)
- Binder-removal PO₂ that is too low reduces the binder-removal effect, while PO₂ that is too high tends to oxidise the Ni internal electrodes (BME MLCC, TDK patent statement, PO₂ range 10⁻⁴⁵–10⁵ Pa with air in the example, [us7176156]).
- Lower debinding pO₂ leaves binder decomposition incomplete, while debinding in air at 350 °C removed the binder completely with only little Ni oxidation (KNNLT piezoelectric multilayer with Ni electrodes and PVB, not MLCC, abstract, [alkanj-2023]).
- Insufficient binder removal leaves residual carbon that causes cracks and other structural defects during main firing (BME MLCC, TDK patent statement, [us7276130]).
- Residual carbon from Ni-paste debinding may cause harsher local reduction of the BaTiO₃ and so lower IR (Ni-BaTiO₃ MLCC, stated as a hypothesis "may be", [yang-2004-jap-1]).

## Industrial profile
Typical BME binder burnout segment of the firing recipe:
1. **Heat to 200 °C at 1–3 °C/min** in Ar + 1 vol% O₂. *(Atmosphere is a non-MLCC carry-over — see correction above; MLCC sources read use air.)*
2. **Slow hold and ramp to 400 °C at 0.5–1 °C/min** — the danger zone where most of the binder volatilizes; slow rate gives diffusion time.
3. **Final binder removal 400 → 600 °C at 1–3 °C/min** — temperature high enough to thermally decompose residues without exceeding Ni oxidation onset.
4. **Atmosphere transition 600 → 1000 °C** — switch from mildly oxidizing to reducing for the upcoming sinter.

Total binder-burnout segment: typically **2–4 hours**.

> [!note] Reported MLCC burnout conditions (2026-12-09)
> The profile above has no cited source. Published MLCC examples found in gap-03 use air and much longer holds: 260 °C × 40 h in air [yoon-2012-teem]; 120–230 °C × 30 h and 230 °C × 34 h, then a second burnout at 800 °C × 1 h [yan-2013-thesis]; patent range 5–300 °C/h (derived 0.083–5 °C/min), hold 180–400 °C for 0.5–24 h, example 32.5 °C/h to 260 °C × 8 h in air [us7176156]; ≥24 h burnout for a PVB binder system [kim-1987-jkcs].

## Heating rate and hold: cause → effect (verified 2026-12-09)
- Binder-burnout heating at 7 °C/min to 200 °C or 6 °C/min to 250–300 °C in air causes delamination (BaTiO₃-based Ni-MLCC, threshold from abstract, [paik-2003]).
- Binder-burnout cumulative pore surface area depends on burnout temperature rather than heating rate, with the minimum at 300 °C and 3 °C/min (BaTiO₃-based Ni-MLCC, abstract, [paik-2003]).
- A higher binder-burnout heating rate raises internal gas pressure and produces severe defects at the temperature of maximum binder decomposition rate, which external centrifugal pressure suppresses (layered green sheets, material and MLCC not named in abstract, [kinemuchi-2006]).
- An excessive initial binder-burnout heating rate generates gas faster than it can escape, and voids or pores form once a critical pressure is exceeded (MLCC thesis background, textbook-level, no data, [yan-2013-thesis]).
- A higher temperature or longer dwell in the second binder burnout (800 °C, 1 h) pre-sinters the Ni and increases electrode discontinuity (Ni/BaTiO₃ MLCC, DEM-simulation argument, [yan-2013-thesis]).

Not found (searches not re-run): separate heating-rate effects below vs above 200 °C; a Ni-oxidation onset temperature during MLCC burnout; residual-carbon numbers for MLCC.

## Defect modes (firing-stage failures from BBO)
| Defect | Symptom | Root cause |
|---|---|---|
| Bloating / blistering | bumps on chip surface | gas evolves too fast for diffusion |
| Through-thickness crack | parallel-plate crack | thermal gradient + binder gas pressure mismatch |
| Delamination | layers separate at electrode interface | shear stress from gas evolution at the Ni/dielectric interface; observed at ≥6–7 °C/min burnout heating in air [paik-2003] |
| Residual carbon (black core) | discolored dielectric center, raised DF | atmosphere too reducing or heating too fast; low PO₂ reduces binder removal [us7176156]; residual carbon → cracks in main firing [us7276130] |
| Ni oxidation (NiO scale) | raised ESR, capacitance drop | atmosphere too oxidizing or held at 400–600 °C too long; high binder-removal PO₂ oxidises Ni [us7176156] |

The defect-mode catalog in [[failure-modes-mlcc]] traces back to binder-burnout process windows for many cases that look like sintering defects.

## Binder content vs shrinkage in the green tape

A higher binder loading directly raises **drying** and **burnout** shrinkage contributions. From the standard tape-casting recipe in [[heunisch-2010-tape-cast-anisotropic-shrinkage|Heunisch 2010]]:
- 4.73 wt% PVB binder + 4.47 wt% plasticizer (≈ 9 wt% organics) → ~3–4% drying shrinkage + ~1–3% burnout shrinkage before sintering even begins.
- Sintering then contributes another 6–12% linear (per [[yan-thesis-2013-mlcc-sintering-nanotomography|Yan 2013]] dilatometry of BT MLCC chips).

**Total green-to-fired linear shrinkage** is roughly additive across the three stages:
| Stage | Linear shrinkage | Set by |
|---|---|---|
| Drying | 2–4% | binder + solvent + plasticizer fraction |
| Burnout | 1–3% | binder + plasticizer fraction (organic vol%) |
| Sintering | 6–12% | green density (powder vol%); 12% for typical Samsung X5R 1206 [[yan-thesis-2013-mlcc-sintering-nanotomography|Yan]] |

Higher binder loading → more drying + burnout shrinkage **and** weaker green tape (because powder vol% is lower at fixed slurry total). Most MLCC houses hold the organic fraction at ~8–10 wt% and tune solids loading to land the total green-to-fired shrinkage at the design point. See [[green-tape-shrinkage-anisotropy]] for the full breakdown.

**Binder MW** (within typical PVB ranges 19–150 × 10³ g/mol) has only a minor effect on shrinkage anisotropy — particle shape and tape thickness matter much more (Heunisch 2010).

## Implications for the simulator
- Binder-burnout is **before** the simulator's nominal "operating point" — but it affects the **defect density** `r` in [[bme-reliability-model|reliability factor `(r̄/d)^α`]] by leaving residual pores or carbon inclusions.
- Recipes that under-debind: higher `r` → worse reliability at fixed nominal layer thickness.
- Total green-to-fired shrinkage (drying + burnout + sintering) is what the simulator's case-size and layer-count budget must use — not just the sintering shrinkage in isolation. See [[green-tape-shrinkage-anisotropy]].
- Vendor "process quality" parameters in the simulator should include implicit assumptions about binder-burnout quality.

## Cross-references
- [[mlcc-manufacturing-process]]
- [[bme-sintering-atmosphere]]
- [[sintering-profile-mlcc]]
- [[failure-modes-mlcc]]
- [[bme-reliability-model]]
- [[constrained-sintering-mlcc]]
- [[green-tape-shrinkage-anisotropy]]

## References
- "Numerical investigations of the binder burnout process during the MLCC manufacturing", *Appl. Thermal Eng.* 2024, doi:10.1016/j.applthermaleng.2024.125330
- "Optimal Heating Strategies of Polymer Binder Burnout Process Using Dynamic Optimization", *Ind. Eng. Chem. Res.* (2005)
- "Determination of Binder Decomposition Kinetics for Specifying Heating Parameters in Binder Burnout Cycles", *JECS* (academic paper)
- "Kinetic study of the polymeric binder burnout in green low temperature co-fired ceramic tapes", *J. Thermal Analysis* — PVB kinetics with alumina/mullite/silica composites
- "Binder Removal and Microstructure with Burnout Condition in BaTiO₃ Based Ni-MLCCs" (BME-specific) — Paik, Kang, Jung, Kim, *Ceram. Int.* (2003) 939–946 [paik-2003]
- [[gap-03-reoxidation-burnout-chamfering-research-notes]] — keys [paik-2003], [kinemuchi-2006], [kim-1987-jkcs], [alkanj-2023], [us7176156], [us7276130], [yang-2004-jap-1], [yan-2013-thesis], [yoon-2012-teem]; origin of the Ar + 1 vol % O₂ figures (Zissel et al. 2025, stainless steel)
