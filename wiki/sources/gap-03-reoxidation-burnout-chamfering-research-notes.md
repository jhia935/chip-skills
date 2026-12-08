---
title: "Gap 03 Research Notes — Re-oxidation, Binder Burnout, Heating-Rate Attribution, Barrel Chamfering, Two-Step Sintering (2026-12-09)"
type: source
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - patent
  - survey
status: complete
importance: high
---

# Gap 03 Research Notes — Re-oxidation, Binder Burnout, Heating Rate, Chamfering, Two-Step Sintering

**Source:** `resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md` (collected and verified 2026-12-09).
**Type:** compiled research notes that look for stated cause→effect directions for the thermal steps other than main sintering, plus barrel chamfering. The notes cite about 35 sources: TDK, Samsung, Taiyo Yuden, KEMET and Rohm patents; PSU (Randall group) papers; the Yan 2013 TU Darmstadt thesis; Liu's NASA papers (repo); KoreaScience and J-STAGE papers. Wiley, Springer, ScienceDirect and the UPenn repository were blocked, so several key papers were read as abstracts only. Patent values are inventor embodiments, not production data.

## Verification outcome (2026-12-09)

Every cited source was re-opened. No snippet was used to verify anything.
- Direction lines (36): 32 verified, 3 corrected, 0 rejected, 1 unverifiable ([lee-2021-jkcs], snippet only).
- NOT FOUND lines (8): 1 verified for its cited text, 7 unverifiable (negative search claims not re-run).
- Contradiction entries (24): between sources 8 verified; against the wiki 10 verified, 4 corrected, 2 unverifiable.
- 1 rejected claim: that [us6171884] settles the MLCC "electrode exposure" item. That patent's device is a piezoelectric PZT ceramic oscillator, not an MLCC.
- Totals: 51 verified, 7 corrected tagged lines plus 10 inline finding/table fixes, 1 rejected, 10 unverifiable.

Only verified or corrected items are written into the wiki as facts. The sentences below are the cause→effect relations carried into concept pages.

## Key claims (verified or corrected)

### Re-oxidation anneal → [[re-oxidation-anneal]]
- Re-oxidation holding temperature that is too low leaves dielectric re-oxidation insufficient, so IR stays low and the high-temperature/accelerated IR life is short (BME BaTiO₃, TDK patent statements, [us7176156][us7276130]).
- Re-oxidation holding temperature above the patent window (above 1100 °C in [us7176156] and the first invention of [us7276130]; above 1200 °C in the second invention of [us7276130]) oxidises the Ni inner electrodes so capacitance falls, and reaction with the dielectric degrades TCC, IR and accelerated life (BME BaTiO₃, patent statements, window not monotonic, [us7176156][us7276130]).
- Re-oxidation PO₂ that is too low makes re-oxidation of the dielectric difficult, while PO₂ above the window oxidises the Ni inner electrodes (BME BaTiO₃, patent statements, window, [us7176156][us7276130]).
- Re-oxidation at higher PO₂ and lower temperature than cofiring gives fewer linear defects, a more homogeneous oxygen content and higher IR than the as-cofired state (KEMET X7R-type Ni-BaTiO₃ MLCC, before/after comparison not a PO₂ sweep, [yang-2004-jap-1]).
- Re-oxidation raises the grain, grain-boundary and electrode-interface resistances together, with the grain-boundary conduction activation energy rising only from 1.27 to 1.30 eV (Ni-BaTiO₃ MLCC impedance, about 1.5× the stated ±0.02 eV uncertainty, [yang-2004-jap-1]).
- Re-oxidation raises the IR of MLCCs with 1.9 µm active layers from 10⁵ to 10¹¹ Ω·cm, i.e. six decades (TDK Ni-electrode MLCC, journal abstract, [iwanaga-2001]).
- Re-oxidation (done or skipped) has no significant effect on HALT IR for CaZrO₃-based BME C0G parts (1206 47 nF and 0805 22 nF, 50 V, HALT 175 °C/400 V; not applicable to BaTiO₃, [escies-bme]).
- Water vapour in the re-oxidation atmosphere makes oxygen incorporation into BaTiO₃-based MLCCs much faster than dry O₂ (abstract, [kessel-2010]).

### Grain-boundary barrier φ(0) → [[oxygen-vacancy-migration]]
- A higher grain-boundary barrier φ(0) gives a higher IR because it suppresses electronic carrier conduction across the barrier (Ni-BaTiO₃ MLCC, Liu's model, [liu-2015-nasa][liu-2013-prb]).
- A higher grain-boundary barrier φ(0) makes oxygen-vacancy trapping at grain boundaries energetically favourable and so speeds IR degradation, while a lower φ(0) lets vacancies migrate through without trapping, so the best reliability is at a moderate φ(0) (Ni-BaTiO₃ MLCC, model-based from Liu's Eq. 12 and three vendor lots, not a measured φ(0) sweep, [liu-2015-nasa][liu-2013-prb]).
- Grain-boundary double Schottky barriers and the acceptor-rich shell space charge impede oxygen-vacancy migration during degradation and so lengthen lifetime (BaTiO₃ and core-shell MLCC dielectrics, qualitative review, no upper limit discussed, [yousefian-2024-rev]).
- A faster sintering heating rate thins the interfacial (Ni,Ba,Ti) alloy layer and raises the effective electrode-interface Schottky barrier toward the 1.25 eV theoretical Ni–BaTiO₃ value (ultra-thin Ni–BaTiO₃ MLCC, abstract, electrode-interface barrier not grain-boundary barrier, [polotai-2008-jacers]).

### Binder burnout → [[binder-burnout-debinding]]
- Binder-burnout heating at 7 °C/min to 200 °C or 6 °C/min to 250–300 °C in air causes delamination (BaTiO₃-based Ni-MLCC, threshold from abstract, [paik-2003]).
- Binder-burnout cumulative pore surface area depends on burnout temperature rather than heating rate, with the minimum at 300 °C and 3 °C/min (BaTiO₃-based Ni-MLCC, abstract, [paik-2003]).
- A higher binder-burnout heating rate raises internal gas pressure and produces severe defects at the temperature of maximum binder decomposition rate, which external centrifugal pressure suppresses (layered green sheets, material and MLCC not named in abstract, [kinemuchi-2006]).
- An excessive initial binder-burnout heating rate generates gas faster than it can escape, and voids or pores form once a critical pressure is exceeded (MLCC thesis background, textbook-level, no data, [yan-2013-thesis]).
- A higher temperature or longer dwell in the second binder burnout (800 °C, 1 h) pre-sinters the Ni and increases electrode discontinuity (Ni/BaTiO₃ MLCC, DEM-simulation argument, [yan-2013-thesis]).
- Insufficient binder removal leaves residual carbon that causes cracks and other structural defects during main firing (BME MLCC, TDK patent statement, [us7276130]).
- Residual carbon from Ni-paste debinding may cause harsher local reduction of the BaTiO₃ and so lower IR (Ni-BaTiO₃ MLCC, stated as a hypothesis "may be", [yang-2004-jap-1]).
- Binder-removal PO₂ that is too low reduces the binder-removal effect, while PO₂ that is too high tends to oxidise the Ni internal electrodes (BME MLCC, TDK patent statement, air in the example, [us7176156]).
- Lower debinding pO₂ leaves binder decomposition incomplete, while debinding in air at 350 °C removed the binder completely with only little Ni oxidation (KNNLT piezoelectric multilayer with Ni electrodes and PVB, not MLCC, abstract, [alkanj-2023]).

### Sintering heating rate → [[sintering-profile-mlcc]] · [[ni-batio3-cosintering-interface]]
- A faster sintering heating rate over 200–3000 °C/h increases Ni electrode continuity (0805-type, 300 active layers, ultrathin Ni–BaTiO₃ MLCC, abstracts, no best rate named, [polotai-2007-jacers][polotai-2008-isaf]).
- A faster sintering heating rate over 200–3000 °C/h reduces the temperature dependence of capacitance and the BaTiO₃ grain size (ultra-thin Ni–BaTiO₃ MLCC, abstract, [polotai-2008-jacers]).
- Ni electrode continuity depends strongly and non-linearly on sintering temperature: the (Ni,Ba,Ti) liquid alloy initiates at 1000–1100 °C while the electrodes are under tension, and above 1100 °C under compression it allows some recovery (ultrathin Ni–BaTiO₃ MLCC, nonisothermal to 900–1300 °C, abstract, [polotai-2007-jacers]).
- Raising the sintering heating rate from 120 to 3600 °C/h (1250 °C peak) raised electrode line coverage from 78.3 to 93.0 %, capacitance from 0.93 to 1.04 µF (+11.8 %, derived; flat between 1800 and 3600 °C/h), lowered DF from 6.82 to 6.33 %, raised breakdown voltage and lowered the HALT failure rate (X5R, 1.6 × 0.8 × 0.8 mm, 200 layers, monotonic over four points with no optimum found, [yoon-2012-teem]).
- A faster simulated heating rate lowers the simulated Ni electrode discontinuity and the density reached at a given temperature (Ni/BaTiO₃ multilayer, DEM simulation not experiment, [yan-2013-thesis]).
- A firing heating rate that is too fast may cause delamination and other defects, with 50–500 °C/h preferred (BME MLCC, TDK patent statement, [us7276130]).

### Barrel chamfering → [[barrel-chamfering-mlcc]]
- Longer rotary-barrel time increases the corner radius, from R 0.08 mm at 6 h to R 0.13 mm at 12 h at 78 rpm (2.0 × 1.25 × 0.6 mm chip, Ag70Pd30 electrodes, firing state at the barrel step implied not stated, patent example, [us5712758]).
- Raising the corner-radius ratio a/T from 0 to 0.01 removes chipping, and raising it above 0.07 makes the chip topple on the board (Samsung 0603, ≥500 layers of ~1 µm, polished green, patent Table 1, window, [us9613752]).
- Raising the ridge-radius ratio Rb/Ra to 3.0 or more cut chipping to 0 %, against 10–80 % at Rb/Ra 1.91–2.72 (Taiyo Yuden MLCC, L 1.0 × W 0.5 mm, patent examples, [us11037731]).
- Barrel chamfering a green body with an attached side margin thins the side margin near the ridge (Taiyo Yuden MLCC, patent statement, [us10622152]).
- Rounding the corners improves termination-ink coverage (MLCC thesis background, no data, [yan-2013-thesis]).
- Dry centrifugal barrel polishing for 60 min reliably exposes the internal electrodes at the end surfaces (Murata MLCC, 2.0 × 1.2 × 1.2 mm, patent example, [us6367134]).

### Two-step sintering → [[two-step-sintering]]
- Two-step sintering in a reducing atmosphere, compared with conventional sintering of the same composition, gives finer and more uniform grains, a thinner shell, about 50 % higher breakdown strength and about 400 % longer DC endurance at 185 °C (bulk BaTiO₃ ceramics described as for MLCC use, not MLCC chips with Ni electrodes, abstract, [zhao-2015-tss]).

## Contradictions recorded (verified)
- [yoon-2012-teem] states "20 ppm O₂ (pO₂ 10⁻⁹ atm)" for re-oxidation; 20 ppm at 1 atm is 2 × 10⁻⁵ atm (derived), so the paper is internally inconsistent.
- [yoon-2012-teem] calls 1.6 × 0.8 mm chips "0402 series"; that is EIA 0603 (metric 1608).
- [yan-2013-thesis] §7.4 text gives simulated discontinuity 15.44 → 1.73 % (1 → 50 °C/min); the Fig. 7.6 caption gives 14.55 → 1.13 %.
- [yan-2013-thesis] cites ref. [41] for residual carbon, but [41] is Jean & Chang 1997 on camber; "these authors" refers to Polotai [40].
- [liu-2015-nasa] cites [yang-2004-jap-1] as pp. 2492–2499; the correct pages are 7492–7499.
- Re-oxidation PO₂: [yang-2004-jap-1] used ~10⁻⁸ atm, while TDK/KEMET patents prefer about 10⁻⁷–10⁻⁴ atm (derived) [us7176156][us7276130][us6185087] — a 1–4 decade spread across different formulations, not a direct conflict.
- Fast heating: [yoon-2012-teem] and [polotai-2007-jacers] find faster better up to 3000–3600 °C/h; [us7276130] prefers 50–500 °C/h and warns of delamination. No source tests both regimes.
- φ(0): [liu-2015-nasa] (moderate optimum of the grain-boundary barrier) vs [yousefian-2024-rev], [polotai-2008-jacers], [yoon-2012-teem] (a barrier blocks V_O, no upper limit discussed). Partly different barriers: grain-boundary vs electrode interface.

## Corrections made to the wiki from this source
- Heating-rate attribution: 3600 °C/h and 93 % coverage belong to Yoon et al. 2012 (Trans. EEM 13(4):181–184), not to Polotai and not to "Yan et al."; Polotai 2007/2008 tested 200–3000 °C/h and name no best rate ([[sintering-profile-mlcc]], [[ni-batio3-cosintering-interface]]).
- The "Ar + 1 vol % O₂ / 74 % binder removal / ~1600 ppm O pickup" figures match only a 17-4 PH stainless-steel binder-jetting study (Zissel, Bernardo, Forêt, Hryha, Powder Metall. 68(1):3–15, 2025, doi:10.1177/00325899241307824: Ar + 1 vol.% O₂, 300 °C, 2 h, ~74 % binder removal, 1617 ppm O pickup by the powder). No MLCC source uses that atmosphere; MLCC sources read use air for the first burnout ([[binder-burnout-debinding]], [[bme-sintering-atmosphere]], [[mlcc-manufacturing-process]], [[sintering-profile-mlcc]]).
- Re-oxidation IR gain "1–3 orders" → six decades in [iwanaga-2001]; re-oxidation PO₂ "10⁻⁸–10⁻⁹ atm" sits at the TDK patents' lower limits and 2–3 decades below [us6185087]'s lower limit ([[re-oxidation-anneal]]).
- "Higher φ(0) → fast electromigration" and "better re-oxidation → higher φ(0) and slower K" corrected against Liu ([[oxygen-vacancy-migration]], [[nasa-ir-degradation-ni-batio3-2015]], [[re-oxidation-anneal]]).
- Barrel-chamfering electrode exposure is stated by [us6367134] ([[barrel-chamfering-mlcc]]).

## Open questions (not verified — do not cite as fact)
- Snippet-only: [huang-2023] reports that raising re-oxidation PO₂ from 10⁻⁶ to 10⁻⁴ atm lowers V_O and raises the BaTiO₃–Ni interface barrier from 1.30 to 1.82 eV (~1.2 µm layers, ~47 µF); [lee-2021-jkcs] reports that a re-oxidation atmosphere that prevents Ni oxidation raises breakdown voltage and IR. Both unverifiable (Springer blocked).
- [us11784004] (Samsung) sets re-oxidation EMF relative to the Ni/NiO equilibrium, but its sign convention is not defined and its wording is self-contradictory ("oxidizing" vs "reducing atmosphere which may be an oxidizing atmosphere").
- [opitz-2003] (oxygen diffusion mainly along Ni electrodes) and [kaneda-2011] (in-situ impedance diffusion coefficients) are abstract-level; no quantified re-ox time → V_O or IR relation was found.
- NOT FOUND (absence claims, searches not re-run): re-ox cooling rate or final cooling rate → V_O, IR, aging, domains; re-ox conditions → DF or aging rate; barrel rpm, G or media ratio → corner radius or chipping for MLCC; two-step sintering T1 hold duration in MLCC; cooling rate → tetragonality in MLCC; a >100 °C/min cracking threshold.
- [us6171884] (Murata) gives a barrel media-size rule (media diameter < 2× the longest body edge) and media/abrasive effects on corner radius and electrode-end exposure, but its device is a PZT ceramic oscillator with sealing substrates and thin-film terminations. It is not MLCC evidence; its use to close the MLCC electrode-exposure item was rejected.
- [wang-2006-tss] T1/T2 and the 35 nm BaTiO₃ grain size were seen only in snippets.
- [tseng-2024-ate] (CFD of MLCC binder burnout): abstract unavailable, so the wiki's description of its mechanism is unchecked.
- Polotai 2007's actual multi-stage schedule and Polotai's best heating rate remain unknown (Wiley blocked).
- Direct φ(0)-vs-MTTF measurement across processes: none found.

## Concepts updated
[[re-oxidation-anneal]] · [[bme-sintering-atmosphere]] · [[binder-burnout-debinding]] · [[sintering-profile-mlcc]] · [[two-step-sintering]] · [[ni-batio3-cosintering-interface]] · [[barrel-chamfering-mlcc]] · [[oxygen-vacancy-migration]] · [[mlcc-manufacturing-process]] · [[sintering-kinetics-batio3]] · [[nasa-ir-degradation-ni-batio3-2015]]

## References
_Original source: `resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md` (full citation table with DOIs and access status in its "Sources" section)._
