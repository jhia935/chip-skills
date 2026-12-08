---
title: Re-oxidation Anneal (Post-Sinter)
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: medium
sources:
  - resources/literature/gap-05-dielectric-reliability.md
  - escies-bme-mlcc-high-reliability.md
  - nasa-ir-degradation-ni-batio3-2015.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
---

# Re-oxidation Anneal

A controlled-atmosphere thermal step performed **after main sintering** to **partially refill the oxygen vacancies** created during the reducing-atmosphere co-firing of BME MLCCs ([[bme-sintering-atmosphere]]). Trades a small Ni oxidation risk for a major boost in insulation resistance and reliability.

## Process window
- Temperature: examples cluster around 1000 °C (900–1100 °C): Yan thesis 1000 °C in moist Ar (Fig. 2.9 band 900–1100 °C) [yan-2013-thesis]; 1000 °C × 3 h [yoon-2012-teem]; patent examples 1050 °C × 2 h [us7176156] and 1000 °C × 6 h [us6185087]. The range is wider than that: Yang et al. annealed at ~800 °C for 8 h [yang-2004-jap-1], and TDK patents allow 500–1100 °C (≤1200 °C in the second invention of [us7276130]). (corrected 2026-12-09: earlier revision said "typically 900–1100 °C"; that holds for the examples but not for the full published range.)
- PO₂: higher than during sintering but still reducing relative to air. Reported values span about four decades — see the correction below.
- Time: minutes to a few hours depending on dielectric thickness and grain size (limited by O-diffusion path length). Reported holds: 0–20 h in patents (pref. 2–10 h [us7176156], 1–10 h [us7276130], 6–10 h [us6185087]); 3–8 h in papers [yoon-2012-teem][yang-2004-jap-1]. [us7276130] allows heating + cooling with zero hold.
- Cooling: 50–500 °C/h, pref. 100–300 °C/h [us7176156][us7276130]; no source states a consequence of the cooling rate.
- Atmosphere: wet N₂ in TDK patents (wetter 5–75 °C) [us7176156]; moist Ar [yan-2013-thesis]; humid N₂ [us6185087].

> [!warning] Correction (2026-12-09)
> This page said "Typical 10⁻⁸ to 10⁻⁹ atm — enough oxygen activity to react with O vacancies, not enough to oxidize Ni metal." That matches Yang et al. (~10⁻⁸ atm at ~800 °C) [yang-2004-jap-1], but it sits at the lower limits of the TDK patents (≥10⁻³ Pa ≈ 10⁻⁸ atm [us7176156]; ≥10⁻⁴ Pa ≈ 10⁻⁹ atm [us7276130]) and 1–4 decades below their preferred windows (10⁻²–10 Pa and 10⁻¹–10 Pa, derived ≈ 10⁻⁷–10⁻⁴ atm). It is 2–3 decades below the lower limit of [us6185087] (≥10⁻⁶ atm, pref. 10⁻⁵–10⁻⁴ atm). Different formulations and temperatures, so this is a spread rather than a direct conflict. [yoon-2012-teem] states "20 ppm O₂ (pO₂ 10⁻⁹ atm)", which is internally inconsistent (20 ppm at 1 atm = 2 × 10⁻⁵ atm, derived). Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

## Cause → effect (verified 2026-12-09)
- Re-oxidation holding temperature that is too low leaves dielectric re-oxidation insufficient, so IR stays low and the high-temperature/accelerated IR life is short (BME BaTiO₃, TDK patent statements, [us7176156][us7276130]).
- Re-oxidation holding temperature above the patent window (above 1100 °C in [us7176156] and the first invention of [us7276130]; above 1200 °C in the second invention of [us7276130]) oxidises the Ni inner electrodes so capacitance falls, and reaction with the dielectric degrades TCC, IR and accelerated life (BME BaTiO₃, patent statements, window not monotonic, [us7176156][us7276130]).
- Re-oxidation PO₂ that is too low makes re-oxidation of the dielectric difficult, while PO₂ above the window oxidises the Ni inner electrodes (BME BaTiO₃, patent statements, window, [us7176156][us7276130]).
- Re-oxidation at higher PO₂ and lower temperature than cofiring gives fewer linear defects, a more homogeneous oxygen content and higher IR than the as-cofired state (KEMET X7R-type Ni-BaTiO₃ MLCC, before/after comparison not a PO₂ sweep, [yang-2004-jap-1]).
- Re-oxidation raises the grain, grain-boundary and electrode-interface resistances together, with the grain-boundary conduction activation energy rising only from 1.27 to 1.30 eV (Ni-BaTiO₃ MLCC impedance, about 1.5× the stated ±0.02 eV uncertainty, [yang-2004-jap-1]).
- Re-oxidation raises the IR of MLCCs with 1.9 µm active layers from 10⁵ to 10¹¹ Ω·cm, i.e. six decades (TDK Ni-electrode MLCC, journal abstract, [iwanaga-2001]).
- Re-oxidation (done or skipped) has no significant effect on HALT IR for CaZrO₃-based BME C0G parts (1206 47 nF and 0805 22 nF, 50 V, HALT 175 °C/400 V; not applicable to BaTiO₃, [escies-bme]).
- Water vapour in the re-oxidation atmosphere makes oxygen incorporation into BaTiO₃-based MLCCs much faster than dry O₂ (abstract, [kessel-2010]).
- In Yang's 800 °C / 10⁻⁸ atm anneal, oxygen enters from the margins and along the Ni–BaTiO₃ interfaces, and high oxygen-vacancy concentrations remain near the electrode tips [yang-2004-jap-1, §III.B].

## What it does
1. **Refills O vacancies**, entering from the margins and along the Ni–BaTiO₃ interfaces [yang-2004-jap-1]. Measured effect on the grain-boundary barrier is small: the GB activation energy rises 1.27 → 1.30 eV [yang-2004-jap-1].
2. **Improves IR** — by six decades (10⁵ → 10¹¹ Ω·cm) for 1.9 µm active layers [iwanaga-2001].
3. **Slows the [[oxygen-vacancy-migration]] electromigration** by reducing the carrier (vacancy) concentration. (Not checked in the 2026-12-09 gap-03 review.)
4. Leaves a significant residual V_O population even after the anneal [liu-2015-nasa].

> [!warning] Correction (2026-12-09)
> Item 1 said "Refills O vacancies near grain boundaries — the high-vacancy zones are where Schottky depletion layers form. Filling them raises the barrier height φ(0)." The only measurement found is the small GB activation-energy rise 1.27 → 1.30 eV [yang-2004-jap-1]; no source shows a large φ(0) increase from re-oxidation.
> Item 2 said "Improves IR by 1–3 orders of magnitude vs an as-fired-only part." No source was found for 1–3 orders; [iwanaga-2001] reports six decades for 1.9 µm layers.
> Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

## Limits
- Cannot fill all vacancies: penetration is O-diffusion-limited. Bulk grain interiors retain higher V_O concentrations.
- Modern thin-layer parts (sub-2 µm dielectric) have shorter diffusion paths and benefit more.
- CaZrO₃-based [[cazro3|Class I BME]] formulations are **inherently reduction-resistant** — the re-oxidation step is "for refinement, not necessity" ([[escies-bme-mlcc-high-reliability]]); HALT IR was robust with or without re-oxidation [escies-bme]. BaTiO₃ Class II formulations require it.

## Defect / process pitfalls
- **Over-oxidation**: Ni inner electrode partially oxidizes → ESR rises, capacitance drops, in extreme cases electrode delaminates. TDK patents state the capacitance drop for holding T or PO₂ above the window and add degraded TCC, IR and accelerated life from reaction with the dielectric [us7176156][us7276130]; the ESR and delamination parts are not in those sources.
- **Under-oxidation** (holding T or PO₂ too low): IR stays low and accelerated life is short [us7176156][us7276130]. (corrected 2026-12-09: earlier revision said "residual V_O too high → IR scatter, accelerated DC-bias aging"; no source was found for the DC-bias-aging link, so it is unsourced.)
- **Non-uniform**: temperature or PO₂ gradient across the furnace produces electrical-parameter scatter across the lot.

## Implications for the simulator
- A part's post-reoxidation barrier height `φ(0)` (a key parameter in [[oxygen-vacancy-migration|Liu's IR-degradation model]]) is set in this step, but higher is not simply better: in Liu's model a higher φ(0) raises IR yet favours V_O trapping at grain boundaries, and the best reliability is at a moderate φ(0) [liu-2015-nasa]. The rate `K = K₀·exp(-E_k/kT)` contains no φ(0) term; Liu concludes reliability "will not be improved simply by increasing the insulation resistance" [liu-2015-nasa].
- The simulator may treat reoxidation efficacy as a knob on the empirical `E_k` (1.6 eV commercial, ~2.58 eV automotive — see [[nasa-time-dependent-ir-2013-prb]]). (Corrected 2026-12-09: an earlier revision said 2.8 eV and called it a vendor-quality knob; both parts are from the same manufacturer, 2.81 eV is only a figure fit line, and no source ties the difference to re-oxidation; see [[gap-05-dielectric-reliability-research-notes]].)

> [!warning] Correction (2026-12-09)
> The first bullet said "For two BME parts with otherwise identical microstructure, the one with the better reoxidation has a higher `φ(0)` and slower `K = K₀·exp(-E_k/kT)`." This contradicts [liu-2015-nasa]: K is independent of φ(0) in the model, and a higher φ(0) favours V_O trapping (faster IR degradation). Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

## Open questions (unconfirmed)
- Snippet only, unverifiable: raising re-ox PO₂ from 10⁻⁶ to 10⁻⁴ atm lowers V_O and raises the BaTiO₃–Ni interface barrier 1.30 → 1.82 eV [huang-2023]; an atmosphere that avoids Ni oxidation raises BDV and IR [lee-2021-jkcs].
- [us11784004] sets re-ox EMF "slightly higher than" the Ni/NiO equilibrium, but the EMF sign convention is undefined in the read text.
- No re-ox temperature/time sweep with measured IR, MTTF, C, DF was found; no quantified re-ox time → V_O or IR relation; no source on cooling-rate effects.

## Cross-references
- [[bme-sintering-atmosphere]]
- [[oxygen-vacancy-migration]]
- [[mlcc-manufacturing-process]]
- [[sintering-profile-mlcc]]
- [[bme-vs-pme]]
- [[cazro3]]

## References
- [[escies-bme-mlcc-high-reliability]]
- [[nasa-ir-degradation-ni-batio3-2015]]
- [[nasa-time-dependent-ir-2013-prb]]
- [[gap-03-reoxidation-burnout-chamfering-research-notes]] — keys [yang-2004-jap-1], [iwanaga-2001], [kessel-2010], [yoon-2012-teem], [yan-2013-thesis], [us7176156], [us7276130], [us6185087], [escies-bme], [liu-2015-nasa]
