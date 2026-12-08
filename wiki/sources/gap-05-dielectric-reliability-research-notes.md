---
title: "Research notes: dielectric microstructure to properties and reliability (gap 05)"
type: source
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/literature/gap-05-dielectric-reliability.md
tags:
  - paper
  - survey
status: complete
importance: high
---

# Research notes: dielectric microstructure → properties and reliability (gap 05)

**Source:** `resources/literature/gap-05-dielectric-reliability.md` (collected 2026-12-09; 36 sources listed, 26 read in full text (2 of them without usable data), 6 abstract-only, 4 snippet-only; fact-checked the same day).

## What it is

A survey of cause→effect evidence for the BaTiO₃ dielectric: (1) shell rare-earth (RE) content and shell fraction → Curie peak, TCC, IR and HALT life; (2) dopant engineering (RE/Mg, Mn) → degradation activation energy, voltage exponent and MTTF; (3) A-site vs B-site Ca; (4) fracture toughness of C0G vs X7R → flex capability; (5) dopant T_C slopes (Zr, Sn, Hf, Sr, Ca, BiYbO₃, NaNbO₃, Pb); (6) core–shell strain and domains; (7) compositional grading and polarization vs grain size. Main sources: Jeon 2014 (KAIST/SEMCO), Chazono 2004 (Taiyo Yuden), SEMCO patent US11869721, Liu PRB 2013 (NASA), Hernández-López 2018 (KEMET parts), He 2026 (B-site Ca), Dawson 2014, Binhayeeniyi 2020, Deluca 2018, Muhammad 2022, Teverovsky 2011/2016/2018 (NASA), Knowles 5 mm board-flex article.

## Verification outcome (2026-12-09)

Every Direction/DERIVED line and every contradiction was re-checked against the original sources. 71 tags: **54 verified, 10 corrected, 1 rejected, 6 unverifiable**.
- Direction/DERIVED lines: 37 verified (4 only in part), 7 corrected, 5 unverifiable.
- Source-vs-source contradictions (9): 8 verified, 1 unverifiable.
- Contradictions with this wiki (12): 9 verified, 3 corrected, 1 sub-claim rejected (Hf slope: the source is consistent with the wiki's −3.5 °C/mol%).

Unverifiable on the check date (PMC reCAPTCHA / nature.com redirect): Berenov 2016 (A-site Ca and Sr values), Ren 2017 (Sn values); also the Pb snippet, the Jeon–Kang oxidation snippet and the Tan 2024 snippet. Corrections: units of the US11869721 Dy₂O₃ column, Hernández-López fit ranges, the He 2026 A-site Ca slope (+0.8 not +1.25 °C/mol%), the BiYbO₃ falling-branch slope (−2.0 not −1.5 K/mol%), the Brault Hf T_C definition, and removal of "broadened εr(T)" from the Song 2017 claim. This wiki uses only verified or corrected items. Keys below are the note's keys; [dean-2016-jmca], [zhao-2024-crystals], [killeen-2026-apl], [us9023748] and [zaitouni-2019-arxiv] are the sources named in the note's Verification section (Dean, Foeller, Reaney, Sinclair, *J. Mater. Chem. A* 2016, doi 10.1039/C5TA09573E; Zhao, Bai, Li, Ji, *Crystals* 14:488, 2024; Killeen, Dean, Sinclair et al., *APL* 128:032902, 2026; US9023748B2; Zaitouni et al., arXiv:1905.08025).

## Dopant T_C slopes (verified or corrected values)

| Dopant / site | Direction | Slope or shift | Conditions | Key | Status |
|---|---|---|---|---|---|
| Zr → Ti (B) | ↓ | −8.5 °C/mol% (x ≤ 0.08); −9.2 °C/mol% (x ≤ 0.05) | sol-gel bulk ceramics, 1300 °C, grains 10–30 µm, Tm at 1 kHz; one series | [binhayeeniyi-2020] | verified (single source) |
| Sn → Ti (B) | ↓ | ≈ −6.8 K/mol% (x ≤ 0.10) | Ba₀.₉Sr₀.₁Ti₁₋ₓSnₓO₃ ceramics, Tm | [zaitouni-2019-arxiv]; direction [song-2017] | corrected (substitute source) |
| Hf → Ti (B) | ↓ | ≈ −2 to −3 °C/mol% (110 °C ε peak) or −4 to −5 (101 °C extrapolated Tc) | one composition, x = 0.05, bulk pellet 1500 °C; external BT T_C 120–125 °C | [brault-2023]; direction [peng-2026] | corrected |
| Sr → Ba (A) | ↓ | ≈ −3.0 °C/mol% | x_Sr 0.2–0.3, values cited from another paper | [jili-2024]; direction [dawson-2014] | verified in part |
| Ca → Ba (A) | ↑ slight, then ↓ | +0.8 to +0.9 °C/mol% up to ≈ 8 mol%; falls above | bulk ceramics | [dawson-2014], [he-2026-microstructures] | corrected |
| Ca → Ti (B) | ↓ steep | ≈ −17 °C/mol% (≤ 4 %); ≈ −16 to −20 (≤ 2 %) | bulk ceramics; B-site solubility ≈ 4 % | [he-2026-microstructures], [park-1991] | verified |
| BiYbO₃ (A+B) | ↑ then slight ↓ | +10 K at 0.5 mol% (≈ +20 K/mol%); then −2.0 K/mol% to 2 mol% | bulk ceramics, 10 kHz | [deluca-2018] | corrected |
| NaNbO₃ (A+B) | ↓ | 1 mol% NN–BT peak ≈ 100 °C vs BT 125 °C; −6.6 °C/mol% Tm in BT–BMT–NN | solid solution / ternary | [dean-2016-jmca], [muhammad-2022] | verified |

## Key claims (verified or corrected)

### Shell fraction and shell RE (Q1)
- In (Mg,Y)-doped BaTiO₃ with grain size held constant, raising the shell volume fraction lowers εr near T_C, raises εr below room temperature and rotates the TCC curve clockwise (discs, 1 kHz, [jeon-2014-jac]).
- Shell fraction has a non-monotonic optimum for TCC flatness in (Mg,Y)-BaTiO₃ + SiO₂ ceramics: best at a shell thickness of about one third of the core radius (core ≈ 38 % of grain volume) and worse once the shell exceeds about two thirds of the grain volume ([jeon-2014-jac]).
- Thickening the high-Y shell lowers Tm, the temperature of maximum permittivity, in (Mg,Y)-BaTiO₃ ceramics with Y ≈ 2.5 at% in the shell and ≈ 0 in the core ([jeon-2014-jac]).
- In an Mg-co-doped X5R-type Ni-MLCC (100BT + 0.5MgO + 0.1MnO + 1.5BaSiO₃), raising Ho from 0 to 0.5 atom% raises the low-temperature (shell) εr peak from about −40 °C to a 50–60 °C plateau, while the core peak stays at 125 °C for every Ho level ([chazono-2004]).
- In the same X5R-type Ni-MLCC, batch Ho sets HALT life (150 °C, 18 V/µm) in a threshold pattern: zero characterized life up to 0.1 atom%, improved at 0.5 atom% and longest above 0.8 atom%, with the gain above about 0.7 atom% tied to Ho at the grain boundary because shell Ho saturates below about 1 atom% ([chazono-2004]).
- Higher Ho lets a higher DC field be applied before IR degradation at 150 °C in the X5R-type Ni-MLCC (qualitative; e.g. stable at 24 V/µm for 1.2 atom% Ho, [chazono-2004] Fig. 5).
- Ho above 0.8 atom% lowers εr in the X5R-type Ni-MLCC, which the author ascribes to grain growth inhibited by Ho at the grain boundary ([chazono-2004]).
- Doubling Dy₂O₃ from 1.00 to 2.00 per 100 mol BaTiO₃ (Dy 2 → 4 mol) at RE/Mg 15–20 lowers εr by about 18 % (2812–2834 → 2295–2313) and makes TCC about 1–2 percentage points more negative at −55 °C and 125 °C (patent embodiments, 3216 chips, ≈ 2 µm layers, [us11869721]).
- At equal RE/Mg, the higher Dy₂O₃ level gives slightly lower MTTF at 150 °C and 42 V/µm: 139 → 121 h at RE/Mg 20 and 112 → 105 h at RE/Mg 15.04 (patent embodiments, [us11869721]).
- [chazono-2004] states, citing its ref. 12, that a thicker shell can bring a longer HALT life, and adds that its own result is "not simply" a thicker-shell effect (secondary statement).

### Dopants → E_k, n, MTTF (Q2)
- Raising the RE/Mg atom ratio raises MTTF at 150 °C and 42 V/µm: from 56 h (RE/Mg 10) to 139 h (RE/Mg 20) at Dy₂O₃ 1.00, and from 77 h (13.33) to 121 h (20) at Dy₂O₃ 2.00 (patent embodiments, ≈ 2 µm X7S design, [us11869721]); the claims require RE/Mg ≥ 15, i.e. Mg/RE ≤ 0.067.
- Raising Mn + V (MnO₂ = V₂O₅ = 0.025 → 0.50 mol, Mg = 0, Dy₂O₃ 1.00) gives a non-monotonic MTTF of 34, 114, 168, 123 and 75 h at 150 °C and 42 V/µm, peaking at about 0.6 mol on a V-atom basis (basis inferred) (patent embodiments, [us11869721]).
- The same Mn + V increase lowers εr monotonically from 5836 to 2156 and flattens TCC at 125 °C from −25.6 % to −11.6 % (patent embodiments, [us11869721]).
- For two Ni-BaTiO₃ MLCCs from the same manufacturer, E_k is about 2.58 eV for the automotive 0.47 µF 50 V 0805 part (6.39 µm, grain 0.377 µm; Table VI prints 2.590 eV and a fit of the Table III MTTF data gives 2.575 eV) and about 1.61–1.62 eV for the commercial 4.7 µF 16 V 0805 part (2.49 µm, grain 0.230 µm) ([liu-prb-2013]).
- The 2.81 eV value for the automotive part comes only from the Fig. 4 fit line, which does not pass through the Table III points (residual 0.37 in ln(1/MTTF) at 428 K), so it should not be used ([liu-prb-2013], derived).
- [liu-prb-2013] attributes no part of the E_k gap to dopant chemistry; the two parts also differ in dielectric thickness (6.39 vs 2.49 µm) and grain size (0.377 vs 0.230 µm).
- In three KEMET-made Y-doped X7R MLCCs (7.5 µm, 68 layers), the degradation activation energy at 400 V is 1.06 eV at ≈ 0 % A-site Ca, 1.45 eV at ≈ 2.8 mol% and 1.25 eV at ≈ 8.1 mol%, so Ea is non-monotonic in Ca, with differing fit ranges (MLCC-2 fit at 20–70 °C) ([hernandez-lopez-2018]).
- In the same three parts, the voltage exponent n (all conditions) is 4.46, 3.26 and 5.02 at ≈ 0, 2.8 and 8.1 mol% Ca ([hernandez-lopez-2018]).

### A-site vs B-site Ca (Q3)
- Ca on the A (Ba) site raises T_C of BaTiO₃ slightly, by about +0.8 to +0.9 °C per mol% up to about 8 mol% (403 → 410 K at 8 mol% per [dawson-2014] citing older work; 129 → 134 °C over x ≤ 6 % in [he-2026-microstructures]; bulk ceramics), and T_C falls again above about 8 mol% ([dawson-2014]).
- Ca on the B (Ti) site lowers T_C of BaTiO₃ by about 17 °C per mol% (129 → 60 °C at 4 mol%, the B-site solubility limit; bulk ceramics, [he-2026-microstructures]), consistent with about 16–20 °C per mol% within 2 mol% Ca ([park-1991], abstract).
- B-site Ca up to 4 mol% cuts the DC-bias permittivity loss at 30 kV/cm from 60 % (BaTiO₃) to 15 % (BaTi₀.₉₆Ca₀.₀₄O₃) (bulk ceramics, [he-2026-microstructures]).
- A-site Ca content gives non-monotonic HALT life at 140 °C and 400 V in the three KEMET Y-doped X7R parts: 37 h at ≈ 0 %, < 1 s at ≈ 2.8 mol% and 3.5 h at ≈ 8.1 mol% ([hernandez-lopez-2018]).

> [!warning] Contradiction
> **A-site Ca and degradation.** [yoon-2010-jmr] (SEMCO, abstract) finds no distinct effect of Ba-site Ca (x = 0–0.1) on resistance degradation; [sakabe-2002] and [nakamura-murata-mm17] (Murata) report that Ca substitution "remarkably"/"significantly" improves life; [hernandez-lopez-2018] finds strongly non-monotonic life.
> **Ti-site Ca.** [yoon-2010-jmr]: Ti-site Ca (y = 0–0.015) causes significant resistance degradation. [sakabe-2002]: Ti-site acceptor Ca contributes to the longer life. [he-2026-microstructures] calls the question "a subject of debate".
> **[hernandez-lopez-2018] internal.** Its conclusion says Ca "reduces the activation energy", but its Table 3 gives the lowest Ea (1.06 eV) to the Ca-free part; the paper partly acknowledges this through a compensating larger ln(A).

### Fracture toughness and flex (Q4)
- C0G MLCCs reach a mean board bend of about 7 mm before ΔC > 10 % versus about 4 mm for Class II (X7R) parts (sintered termination, 0603–2220, 30 pcs per group, [knowles-5mm]).
- C0G (BP) MLCC dielectric has higher indentation fracture toughness than X7R (BX): 1.46 MPa·m^0.5 average (n = 2) versus 1.08 (PME BX, n = 12) and 0.95 (BME X7R, n = 6) ([teverovsky-2016-mech]).
- C0G (BP) 1812 MLCCs have about twice the flexural strength of X7R (BX): 250–450 MPa versus 150–275 MPa ([teverovsky-2016-mech]; also "close to double" in [knowles-5mm]).
- Across X7R lots, fracture toughness and hardness show no correlation with fracture probability in the TSD-350 solder-dip thermal-shock test (e.g. K1C 1.16 vs 1.10 MPa·m^0.5 lots fractured 55 % vs 0 %, [teverovsky-2011]).
- Higher fracture toughness is stated only qualitatively to resist crack extension and make parts "more reliable"; no bend or flex data are tied to Kc ([teverovsky-2018], [teverovsky-2016-mech]).

> [!warning] Contradiction
> **C0G fracture toughness.** [teverovsky-2011] reports 2.81 ± 0.32 MPa·m^0.5 for one C0G part (22 nF 50 V); [teverovsky-2016-mech] reports 1.33 and 1.59 (avg 1.46) for PME BP and cites NPO ≈ 1.4–1.5 by IFT. The 2.8 value is a single-part outlier.

### Core–shell strain, domains, aging (Q6)
- Ho- and Er-doped core/shell grains have coherent interfaces with few misfit dislocations and a broad, frequency-dispersive εr(T), whereas Dy-doped grains are semi-coherent with many misfit dislocations and show a peak with poor temperature stability ([jeon-kang-2013-apl], abstract).
- Raising Dy content in Dy–Mn co-doped BaTiO₃ MLCCs lowers the aging rate, attributed to fewer Mn defect dipoles (the Mn TSDC peak disappears) ([yoon-2013-jmr], abstract, no numbers).
- Fine-grained (0.2 µm) Ca-doped BaTiO₃ without core–shell shows high εr and stable TCC, attributed to interfacial stress at grain boundaries ([sakabe-2002], abstract).

### Grading and grain size (Q7)
- Compositional grading of BTS–BCN layers (Sn 0.01–0.08, staggered T_C) generates an internal bias field ([song-2017]); the paper reports no ε(T) or ΔC(T) data for the graded MLCC (corrected 2026-12-09).
- A graded BaₓSr₁₋ₓTiO₃ stack (x = 0.5–0.8, two layers each) keeps 20–28 % tunability at 15 kV/cm over 30–100 °C, versus 3–11 % for a single x = 0.5 composition ([jili-2024]).
- Raising grain size from 0.8 to 12.5 µm in conventionally sintered Ba(Ti₀.₉₆Sn₀.₀₄)O₃ raises Pr from 7.9 to 14.5 µC/cm² while Pmax stays nearly flat (20.4 → 21.3 µC/cm²) ([tan-2018-bts]).
- In pure BaTiO₃, Pr decreases with grain size in conventionally sintered ceramics but increases in SPS ceramics, so the direction depends on the processing route ([tan-2015-srep]).

> [!warning] Contradiction
> **Shell εr-peak direction with RE.** [jeon-2014-jac]: Tm moves down with a thicker high-Y shell. [chazono-2004]: the shell peak moves up as Ho rises to 0.5 atom% (Ho as A-site donor cancelling V_O from Mg). Systems differ (0.5 % Mg vs Y–Mg–SiO₂ at 2–4 mol%); both kept.
> **Zr slope.** [binhayeeniyi-2020] gives −8.5 to −9.2 K/mol%; an unverified snippet gives 4.1 °C/mol% (MLCC paper) and another ≈ 10 °C/mol% (BT–CaTiO₃ composite). Processing route, T_C definition and grain size differ.

## Wiki corrections made from this source (2026-12-09)

- [[class-specific-tc-engineering]]: Zr −4.1 → −8.5 to −9.2 °C/mol%; Sn −4.0 → ≈ −6.8; A-site Ca "≈ neutral / −0.5" → +0.8 to +0.9 (≤ 8 %); B-site Ca row added (−17); BiYbO₃ "0.005 mol%" → 0.5 mol% and "+2000" → ≈ +20 K/mol%; X9R "T_C ~180 °C" → Tm ≈ 0 °C with a broad relaxor peak; NaNbO₃ recast as a T_C-lowering peak broadener.
- [[x8r-x8l-x9r-high-temperature-dielectrics]], [[cubic-tetragonal-transition]], [[dielectric-class-comparison]], [[curie-temperature]]: NaNbO₃ "raises T_C" → lowers T_C (peak broadener); X8R "Sr/Zr-shifted" wording corrected; heavy-RE "lateral shift" statement qualified.
- [[x7r-dielectric]]: Zr/Sr shift of T_C and "~75–100 °C" peak corrected; E_k 2.8 → ≈ 2.58 eV; C0G-vs-X7R toughness and bend data added.
- [[defect-chemistry-batio3]], [[nasa-time-dependent-ir-2013-prb]]: E_k 2.8 → ≈ 2.58 eV; "vendor / dopant-pairing" attribution removed (same manufacturer); BME B spec and 165 °C MTTF fixed.
- [[core-shell-batio3]], [[dopant-site-occupancy-batio3]]: Mg/RE 0.5–2 vs patent RE/Mg ≥ 15 recorded as a contradiction; shell-fraction optimum and RE evidence added.
- [[bi-lone-pair-doping]], [[deluca-2018-biybo3-batio3-doping]], [[yabuta-2017-bi-mn-batio3-tetragonality]], [[cazro3-x8r-batio3-2015]]: BiYbO₃ unit fixed (0.5 mol%, not 0.005 mol%).
- [[x9r-batio3-bimg-nanbo3-2022]]: "engineered up to ~200 °C" removed; Tm 91 → −40 °C added.
- [[hernandez-lopez-2018-kemet-x7r-halt]]: unsupported T_C reduction and failure mechanisms removed; Ea, n and HALT data added.
- [[song-2017-compositionally-graded-mlcc]]: "broadens the Curie peak" qualified (no ε(T) data reported).
- Also updated: [[bme-reliability-model]], [[epsilon-r-from-dopant-composition]], [[relaxor-ferroelectric]], [[x5r-dielectric]], [[c0g-npo-dielectric]], [[grain-growth-dopant-pinning]].

## Still open (not confirmed; not written as fact elsewhere)

- **Unverifiable on 2026-12-09:** A-site Ca −1.2 K/mol% at 10–22 % and Sr −3.25 K/mol% ([berenov-2016], blocked); Sn −7 to −10 °C/mol% at x = 0.11–0.20 ([ren-2017], blocked); Pb +4.0 °C/mol% (snippet only); oxidation temperature → residual strain → shell domains ([jeon-kang-oxid], snippet only); "higher shell proportion helps stability and IR" ([tan-2024-apa], snippet only); Dy/Mg 1 → 10 gives MTTF × 280 ([chun-2024-ceramint], snippet only).
- **Not found:** shell RE content or shell fraction → DC-bias derating with numbers; Curie-peak width vs shell RE in numbers; any source explaining the 1.6 vs 2.6 eV E_k gap by dopant or re-oxidation chemistry; Mg/RE or Mn → E_k or n; εr vs A-site Ca with numbers; a source linking fracture toughness itself (rather than strength) to flex deflection; core–shell CTE mismatch → residual stress numbers; a numerical graded-vs-ungraded TCC comparison; Ps vs grain size.
- **INFERRED (not encoded):** "vendor differences in E_k trace to dopant pairing and re-oxidation completeness"; the Kc ratio C0G/X7R (≈ 1.4–2.2) vs bend ratio (1.75) as a causal link; the V-atom counting basis of the US11869721 Mn + V limits.
- **Two-phase NaNbO₃ composites:** only [us9023748] asserts a higher Curie peak, without measured T_C; undetermined.
- **Second primary source for the Zr slope** (Hennings 1982, Kuang 2009) not read.
- **Source-internal issues noted:** Teverovsky 2011 slide 10 calls the X7R CTE anisotropy "~10 %" but its averages give 29 %; [jili-2024] T_C formula does not match its own quoted values; He 2026 gives BT activation energy 1.40 eV (Introduction) vs 1.0 eV (Results).

## Concepts
- [[class-specific-tc-engineering]] · [[curie-temperature]] · [[core-shell-batio3]] · [[dopant-site-occupancy-batio3]] · [[bme-reliability-model]] · [[defect-chemistry-batio3]]
- [[x7r-dielectric]] · [[x5r-dielectric]] · [[c0g-npo-dielectric]] · [[x8r-x8l-x9r-high-temperature-dielectrics]] · [[dielectric-class-comparison]]
- [[bi-lone-pair-doping]] · [[relaxor-ferroelectric]] · [[epsilon-r-from-dopant-composition]] · [[grain-growth-dopant-pinning]] · [[cubic-tetragonal-transition]]

## References
_Original source: `resources/literature/gap-05-dielectric-reliability.md`_
