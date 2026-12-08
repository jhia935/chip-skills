# Gap 01: Internal-Electrode Printing Variables → Wet / Green / Fired Electrode Thickness, Continuity, Step Height and ESR
_Collected: 2026-12-09 · raw research notes (immutable source material)_

Scope: evidence for the cause→effect directions the KG lacks around internal-electrode printing. Six gap questions: (1) screen-print variables → wet → dried thickness; (2) gravure variables → transferred thickness and uniformity; (3) dried (green) → fired Ni thickness and what moves the ratio; (4) fired thickness, metal loading, Ni size → continuity (coverage) → capacitance; (5) margin step, blank-pattern thickness → delamination and electrode bending; (6) fired thickness and continuity → sheet resistance → ESR. This note complements `30-electrode-printing.md` and `eq-04-printing.md`. Keys already defined there ([us7641727], [us9001493], [us12300442], [us7063014], [us10449795], [us6485591]) are not repeated except where new content was read.

Method: Google Patents full text and open-access papers via WebFetch; two PDFs saved by WebFetch were read page by page; the Yan thesis was read from the repo copy (`resources/literature/tu-darmstadt-mlcc-sintering-thesis.md`). Patent examples are inventor embodiments, not production data. Several patent pages were cut off at ~100k characters; this is noted per source. All arithmetic marked "derived" is mine.

## Sources
| key | title | publisher/authors | year | tier | URL | access |
|---|---|---|---|---|---|---|
| [us6295196] | Monolithic ceramic electronic component | Murata (Hamaji, Wada, Yamana, Nakamura); priority 1999-07-06 | 2001 | T4 | https://patents.google.com/patent/US6295196B1/en | full text (to 100k of 131k chars) |
| [us10559423] | Multilayer ceramic electronic device | TDK (Koide, Kaneko, Tanaka); priority 2016-12-28 | 2020 | T4 | https://patents.google.com/patent/US10559423B2/en | full text |
| [us7482299] | Dielectric ceramic composition and multi-layer ceramic capacitor | Namics (now TDK); priority 1998-07-29 | 2009 | T4 | https://patents.google.com/patent/US7482299B2/en | full text |
| [us7338854] | Method for manufacturing multilayer ceramic capacitor (absorptive-member thinning) | Samsung Electro-Mechanics; priority 2003-12-05 | 2008 | T4 | https://patents.google.com/patent/US7338854B2/en | full text |
| [jp2006335045] | Screen printing plate and manufacturing method of laminated ceramic electronic component | Murata; filed 2005-06-06 | 2006 | T4 | https://patents.google.com/patent/JP2006335045A/en | full text (Japanese original; paragraph numbers not shown) |
| [us9757970] | Method for manufacturing gravure plate | Murata; priority 2013-10-28 | 2017 | T4 | https://patents.google.com/patent/US9757970B2/en | full text |
| [us10414190] | Printing plate, printing device and method for manufacturing laminated ceramic electronic component (gravure) | Murata; priority 2015-12-21 | 2019 | T4 | https://patents.google.com/patent/US10414190B2/en | full text |
| [us7950326] | Photogravure press and method for manufacturing multilayer ceramic electronic component | Murata; priority 2004-07-08 | 2011 | T4 | https://patents.google.com/patent/US7950326B2/en | full text |
| [us6632524] | Nickel powder, method for preparing the same and paste for electrodes | Mitsui Mining & Smelting; priority 1999-11-22 | 2003 | T4 | https://patents.google.com/patent/US6632524B1/en | full text (to 100k of 107k) |
| [us7319582] | Multilayer capacitor and method of manufacturing the same (multi-terminal, controlled ESR) | Murata; priority 2004-06-03 | 2008 | T4 | https://patents.google.com/patent/US7319582B2/en | full text (to 100k of 104k) |
| [us11735368] | Multilayer ceramic capacitor (electrode–termination connection ratio) | Murata; priority 2020-09-30 | 2023 | T4 | https://patents.google.com/patent/US11735368B2/en | full text (to 100k of 141k) |
| [us11239031] | Multilayer ceramic capacitor (center vs surface electrode thickness) | Taiyo Yuden; priority 2017-08-08 | 2022 | T4 | https://patents.google.com/patent/US11239031B2/en | full text (to 100k of 118k) |
| [us8879237] | Multilayer ceramic electronic component (step absorbing layers in protective layer) | Samsung Electro-Mechanics; priority 2011-12-22 | 2014 | T4 | https://patents.google.com/patent/US8879237B2/en | full text |
| [us7295420] | Multilayer electronic component (step absorption layer overlapping inclined electrode edge) | TDK; priority 2005-03-28 | 2007 | T4 | https://patents.google.com/patent/US7295420B2/en | full text |
| [us12573556] | Multilayer electronic component (compensation-region composition) | Samsung Electro-Mechanics; priority 2022-12-14 | n.d. | T4 | https://patents.google.com/patent/US12573556B2/en | full text (to 100k of 159k; Table 1 values not captured) |
| [us12300442] | Multilayer ceramic capacitor (thick-walled ceramic 40–90 % of electrode) | Murata; priority 2021-07-08 | n.d. | T4 | https://patents.google.com/patent/US12300442B2/en | full text to 100k of 141k; Table 1 not captured |
| [jewell-2015] | Deposition of High Conductivity Low Silver Content Materials by Screen Printing | Jewell, Hamblyn, Claypole, Gethin, *Coatings* 5(2) 172–185 | 2015 | T3 | https://www.mdpi.com/2079-6412/5/2/172 | full text |
| [schmidt-2023] | Process Development of Screen-Printed Magnetic Sheets for Electric Machines via Statistical DoE | Schmidt et al., *Metals* 13(11) 1814 | 2023 | T3 | https://www.mdpi.com/2075-4701/13/11/1814 | full text |
| [xu-2018] | How rheological properties affect fine-line screen printing of pastes | Xu, Willenbacher, *J. Coat. Technol. Res.* (doi 10.1007/s11998-018-0091-2) | 2018 | T3 | https://www.mvm.kit.edu/download/ame/AME_Xu%20Screen%20printing%20and%20rheology%20JCRT18.pdf | full text (pp. 1–6 read) |
| [fakhari-2022] | Mapping the Volume Transfer of Graphene-Based Inks with the Gravure Printing Process | Fakhari, Fernandes, Galindo-Rosales, *Materials* 15(7) 2580 | 2022 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8999982/ | full text |
| [ueyama-2007] | Evaluation of Ni-MLCC and Fabrication of Ni Thin Electrode by used Ni Nano powder | Ueyama, Ando, Koumoto, *Trans. MRS-J* 32[4] 851–854 | 2007 | T3 | https://www.mrs-j.org/pub/tmrsj/vol32_no4/vol32_no4_0851.pdf | full text |
| [yoon-2012] | Control of Connectivity of Ni Electrode with Heating Rates During Sintering and Electrical Properties in BaTiO₃ MLCCs | Yoon, Shin (Samwha), Jeong, Lee, *TEEM* 13(4) 181–184 | 2012 | T3 | https://koreascience.kr/article/JAKO201225841536287.pdf | full text |
| [yan-2013] | Microstructure evolution during sintering of MLCCs (PhD thesis) | Z. Yan, TU Darmstadt / Grenoble | 2013 | T3 | repo: `resources/literature/tu-darmstadt-mlcc-sintering-thesis.md` | full text (local copy) |
| [sugimura-2009] | Effect of a BaTiO₃ nanoparticle additive on the quality of thin-film Ni electrodes in MLCC | Sugimura, Hirao, *J. Ceram. Soc. Jpn.* 117 1039–1043 | 2009 | T3 | https://www.jstage.jst.go.jp/article/jcersj2/117/1369/117_1369_1039/_article | abstract |
| [dolden-2005] | Fundamental investigations into screen printing (PhD thesis, Univ. Leeds) | E. D. Dolden | 2005 | T3 | https://etheses.whiterose.ac.uk/id/eprint/26104/ | abstract (PDF > 10 MB, fetch refused by size) |
| [foulston-2020] | Anilox cell geometry and ink release (EngD thesis, Swansea) | S. Foulston | 2020 | T3 | https://cronfa.swan.ac.uk/Record/cronfa58524/Download/58524__21398__0af1293d900743dc8f4cf29edfb8782c.pdf | snippet (fetch timed out) |
| [tdk-faq-esr] | TDK capacitor FAQ 0038 (ESR vs layer count) | TDK | n.d. | T6 | https://product.tdk.com/en/contact/faq/capacitors-0038.html | blocked (403) |
| [ueyama-jcersj-2002/2003] | Ueyama et al., JCSJ 110 (2002) 870; JCSJ 111 (2003) 600 (green density of Ni films) | J-STAGE | 2002–03 | T3 | https://www.jstage.jst.go.jp/article/jcersj1988/110/1285/110_1285_870/_article/-char/en | blocked (HTTP 502 at fetch time); snippet only |

## Findings by gap

### Q1. Screen printing: screen, squeegee, paste → wet print → dried (green) thickness

**Mesh thickness (MLCC Ni electrode).**
- [jp2006335045], Background (after the FIG. 8 prior-art description): "このスクリーン印刷法により印刷されるペーストの膜厚は、通常スクリーンメッシュの厚みに比例する" (printed paste film thickness is usually proportional to screen-mesh thickness). Stated as general knowledge, no data in that sentence.
- [jp2006335045], Examples (stainless wire 18 µm, mesh pressed to 30 µm; emulsion protrudes 2 µm below mesh; films measured after drying; 300-layer MLCC, fired 1100–1300 °C):

| case | mesh at opening (µm) | non-opening total (mesh + emulsion, µm) | dried film center (µm) | dried film edge (µm) |
|---|---|---|---|---|
| Example 1 | 30 center / 25 periphery | 27 | 1.5 | 1.8 |
| Comparative 1 | 30 uniform | 32 | 1.5 | 2.3 |
| Comparative 2 | 25 uniform | 27 | 1.2 | 1.8 |

  - Derived: Comp. 2 vs Comp. 1, center 1.2/1.5 = 0.80 for mesh 25/30 = 0.83; consistent with the proportionality sentence (two points only).
  - Derived: same 30 µm opening-center mesh, non-opening stack 32 → 27 µm lowers edge thickness 2.3 → 1.8 µm with the center unchanged at 1.5 µm (corrected 2026-12-09: was "same 30 µm opening mesh"; Ex. 1 also has a thinner 25 µm mesh at the opening periphery, so this pair is confounded. Claim 1 is the thinner non-opening mesh; the thinner periphery is dependent claim 2. Example 2, non-opening thinning only, is described without numbers). The patent's mechanism: less paste contacts the opening side walls, so less is pulled up on peel-off ("saddle"). The emulsion layer is at least the mesh thickness ("少なくともスクリーンメッシュの厚み分だけは、乳剤膜（レジスト膜）が形成される").
- [us6295196], Example 1 (Ni paste, screen print): "By adjusting the thickness of the screen pattern," dried films of 1.2, 1.0, 0.6, 0.3 and 0.15 µm were made. Mesh and emulsion values not given.

**Mesh count / opening / theoretical ink volume (comparable thick-film Ag, not MLCC).**
- [jewell-2015] §2: "The film thickness in screen printing is predominantly dictated by the mesh characteristics of the screen". Table 2 (12 µm stencil, 200 µm lines): theoretical ink volume (TIV) falls with mesh ruling: polyester 48 → 120 threads/cm gives 45 → 16 cm³/m²; stainless 57 → 125 threads/cm gives 55 → 24 cm³/m². (1 cm³/m² = 1 µm equivalent wet layer, derived unit identity.)
- [jewell-2015] §3.2.1 / §3.2.2, Figs. 3 and 6: cured line cross-section falls with mesh ruling, by ~50–60 % for polymer inks (49 % Ag: 1100 → 560 µm²) and "typically reductions of 30% to 40%" for pastes (polyester 2800 → 1900 µm²).
- [schmidt-2023] §2.1.2: "the real ink volume is between 10 and 20 percent less than the theoretical one." §3.3, Table 4: a 3D mesh with ~45 % more TIV gave ~47–50 % thicker dried green layers (Fe paste, ~70–100 µm layers).
- [dolden-2005] abstract: the mesh is only about half filled with ink before printing; print thickness is governed by "the geometry of the mesh (dictated by thread count and diameter)" and, to a lesser extent, fluid properties; the process is "relatively insensitive" to many press settings. Direction for each variable not in the abstract.

**Squeegee speed, snap-off, pressure, print mode (comparable thick film).**
- [schmidt-2023] §3.1 (DoE 1): dried layer thickness and green weight rise with squeegee speed (60 → 240 mm/s); "The green part weight increases approximately linearly with the squeegee velocity." §3.2 (DoE 2): "The influence of the squeegee speed and the interactions can therefore be neglected". The paper contradicts itself between DoEs.
- [schmidt-2023] §3.1: take-off (snap-off) 2 → 3 mm raised weight "by about 25%"; the authors say "The settings high speed and high take-off increase the layer thickness" (no thickness number) (corrected 2026-12-09: was "also leads to an increase in the layer thickness", not found verbatim in the fetched text).
- [schmidt-2023] §3.2: flood-print mode raised mean thickness "from 70 µm to 80 µm".
- [schmidt-2023] §2.1.2 (general text, not tested): "A small squeegee angle reduces the pressure and thus increases the amount of paste that is pressed through the screen." §3.4 (DoE 4): angle 55° vs 60° not significant (p = 0.287).
- Squeegee pressure as a measured variable: only a solar-cell patent snippet ("lower squeegee pressure leaves more Al paste") was seen. (snippet) Not used.

**Paste viscosity / solids → wet and dried thickness.**
- [us7338854] Background (SEMCO, FIG. 1): electrode thickness "is determined by adjusting the viscosity of the paste 25 or the number of the meshes of the screen 30"; these adjustments "are limited, it is difficult to thin the internal electrodes 20". No direction stated. Invention: an absorptive member pressed on the wet print removes part of it: printed 1.2 µm → 0.6–0.8 µm (paste 5,000–20,000 cps = 5–20 Pa·s, derived; pressure up to 500 g/cm² ≈ 49 kPa, derived; separation 40–60 cm/s; faster separation left < 50 % of thickness).
- [schmidt-2023] §3.1: the authors expected a roller mill to give "a lower viscosity of the paste and thus to a higher layer thickness"; not confirmed by their data (omitting the mill raised weight ~15 %, attributed to sedimentation).
- [jewell-2015] Table 1 (row "Dry film for each 1 μm wet"): 0.66 µm dry per 1 µm wet for 85–89 wt % solids pastes vs 0.175 µm for 51–55 wt % polymer inks.
- [xu-2018] Abstract: fine-line electrode width relates to "the reciprocal product of yield stress and high shear viscosity" (ZnO model pastes; 360 mesh/inch, 16 µm wire, 17 µm EOM, 300 mm/s, snap-off 1.6 mm, 75 N/cm). Width only; thickness not reported in pp. 1–6.

**Wet → dried for Ni paste: no measured pair found.** Derived bound only, from [yan-2013] §3.1 recipe ("55 vol. % of Ni and nano-sized BT powder ... with 41 vol. % terpineol ... and 4 vol. % resin"): if all solvent loss shows up as thickness loss and the dried film has no extra pores, dried/wet = (55 + 4)/100 = 0.59. Any porosity in the dried film raises the ratio. Assumption-dependent; not a source value.

Direction lines:
- Direction: STATED — screen-mesh thickness ↑ → printed paste film thickness ↑ (≈ proportional) [jp2006335045 background; two-point table consistent]. [verified 2026-12-09]
- Direction: STATED — mesh + emulsion thickness at the non-opening ↑ → edge ("saddle") thickness ↑, center unchanged [jp2006335045 Ex. 1 vs Comp. 1]. [corrected 2026-12-09: Ex. 1 vs Comp. 1 is confounded: Ex. 1 also thins the mesh at the opening periphery (25 vs 30 µm). The patent credits both the thinner non-opening total (claim 1) and the thinner periphery mesh (claim 2); Example 2 (non-opening only) has no numbers. Direction holds as the patent's claim, not as an isolated one-variable result]
- Direction: STATED (comparable Ag thick film) — mesh ruling (threads/cm) ↑ → TIV ↓ → printed cross-section ↓ [jewell-2015 Table 2, Figs. 3, 6]. [verified 2026-12-09]
- Direction: STATED (comparable Fe thick film) — TIV ↑ → dried layer thickness ↑, roughly in proportion [schmidt-2023 §3.3]. [verified 2026-12-09]
- Direction: STATED but CONTRADICTORY (comparable thick film) — squeegee speed ↑ → thickness ↑ (DoE 1) vs no significant effect (DoE 2) [schmidt-2023]. [verified 2026-12-09]
- Direction: STATED (comparable thick film) — snap-off 2 → 3 mm → deposited weight ↑ ~25 % [schmidt-2023]. [verified 2026-12-09]
- Direction: NOT FOUND — squeegee pressure → thickness (measured); only a general mechanism sentence [schmidt-2023 §2.1.2] and a snippet. [verified 2026-12-09]
- Direction: NOT FOUND — paste viscosity → wet thickness for Ni paste. SEMCO names viscosity as a control without direction [us7338854]; [schmidt-2023] gives only an unverified expectation. [verified 2026-12-09]
- Direction: DERIVED (comparable thick film) — paste solids ↑ → dried/wet thickness ratio ↑ (0.66 vs 0.175) [jewell-2015 Table 1]. [corrected 2026-12-09: was "STATED"; Table 1 gives the two values but the paper states no solids→ratio rule, and the two materials (polymer ink vs paste) differ in binder system as well as solids]
- Direction: NOT FOUND — wet → dried ratio for an MLCC Ni paste. [unverifiable: absence claim; not re-searched]

### Q2. Gravure: cell geometry, speed, doctor blade, viscosity → transferred thickness and uniformity

- [us9757970] Background: "the cell depth in gravure rolls has fallen to 30 μm or less" as electrode films thinned. Detailed description (FIGS. 7, 8): printed thickness correlates with cell average depth, "an extremely high correlation of R2=0.93 between the average depth and the application thickness", while plate (engraving) depth correlated at "R2=0.06". Axes are % of target, no absolute µm; the sign of the slope is not written in the text read.
- [us10414190] Third Embodiment: for graphic width ≤ 100 µm the cell volume is small, so the transferred amount is small and film thickness "tends to be small" (paraphrase of a long sentence); for wide patterns "a thickness of coated film of a central portion tends to be insufficient". Preferred cell depth 5–50 µm, cell width 50–200 µm, bank width 3–30 µm (corrected 2026-12-09: these are from the First Embodiment, not the Third; the Third Embodiment gives only groove depth 1.5–3× the other cells). Background: conventional conductive paste "about 1 to 40 Pa·s", recently "0.01 to 80 Pa·s". No measured thickness values.
- [us7950326] (Murata) FIG. 4: the saddle phenomenon means "the thickness of the paste film is greater in a peripheral portion thereof than in a center portion"; remedy: make "the open areas of the cells 17(A) lying in the peripheral portion smaller" (wider walls). Prior art JP 9-76459 used shallower peripheral cells "in order to ensure a uniform thickness of an outer peripheral portion". Background: with high-viscosity conductive paste in the Patent Document 2 design (cuts narrower than walls), "flow of the printing paste between the adjacent cells is limited" (cell traces remain, film not smooth). In a separate paragraph, oblique stringiness makes strings from several locations merge, and "This leads to variations in the thickness of the paste film." (corrected 2026-12-09: was presented as one chain, viscosity → limited flow → thickness variation; "This" refers to the merged strings.) Wall 5–20 µm, cut gap 20–40 µm, paste 0.1–40 Pa·s.
- [fakhari-2022] §4.2, Fig. 10 (2D axisymmetric CFD of one cell lifting off a flat substrate; not a press): "the larger the velocity the higher the value of the volume fraction"; "reducing the length scale below 250 μm results in a severe drop of the volume fraction"; shear-thinning inks transfer less than Newtonian ("the largest values of volume fraction are achieved by the Newtonian ink at all lengthscales").
- [foulston-2020] (snippet; anilox/flexo, not gravure): "the shallower cell depth released a higher proportion of the ink"; higher printing speed reduced release (shorter engagement, faster filament extension). (snippet)
- Doctor blade: no MLCC source found. General gravure snippets only (blade bevel/angle sets residual wiped film). (snippet)

Direction lines:
- Direction: STATED — cell volume ↓ (narrow patterns) → transferred paste ↓ → film thinner [us10414190]. [verified 2026-12-09]
- Direction: STATED (correlation only, sign not written) — cell average depth ↔ application thickness, R² = 0.93 [us9757970]. [verified 2026-12-09]
- Direction: STATED — smaller peripheral cell open area or shallower peripheral cells → less edge thickening → more uniform film [us7950326; prior art JP 9-76459 as cited there]. [verified 2026-12-09]
- Direction: INFERRED — higher paste viscosity → less flow between cells → larger thickness variation [us7950326 background]. [corrected 2026-12-09: was "STATED". The source says high-viscosity conductive paste in the Patent Document 2 design (cuts narrower than walls) has limited inter-cell flow, so cell traces remain and the film is not smooth. The "variations in the thickness of the paste film" sentence is in a different paragraph and refers to merged oblique strings, not to viscosity]
- Direction: CONTRADICTORY between sources — print speed ↑ → transferred fraction ↑ (CFD, single cell) [fakhari-2022] vs speed ↑ → ink release ↓ (anilox experiments, snippet) [foulston-2020]. No MLCC paste data. [unverifiable: [fakhari-2022] PMC page returned a reCAPTCHA bot check (blocked); [foulston-2020] fetch timed out again, snippet only]
- Direction: STATED (CFD, comparable inks) — cell length scale ↓ below ~250 µm → transferred fraction ↓ sharply [fakhari-2022]. [unverifiable: [fakhari-2022] PMC page blocked by reCAPTCHA]
- Direction: NOT FOUND — doctor-blade angle/pressure → MLCC electrode thickness; wall width → absolute thickness in µm. [unverifiable: absence claim; not re-searched]

### Q3. Dried (green) electrode thickness → fired Ni thickness; dependence on Ni size, metal loading, co-material

**Measured dried/printed vs fired pairs.**

| source | stage measured before firing | pre-fire (µm) | fired (µm) | fired/pre (derived) | conditions |
|---|---|---|---|---|---|
| [us6295196] Ex. 1 | "conductive paste films after drying" | 1.2 / 1.0 / 0.6 / 0.3 / 0.15 | 0.8 / 0.7 / 0.4 / 0.2 / 0.1 | 0.667 / 0.700 / 0.667 / 0.667 / 0.667 | Ni 5–250 nm, 42 wt % Ni paste, no ceramic in paste; 3 µm or 1 µm layers; 1000–1200 °C 2 h |
| [us6295196] Ex. 1 (dielectric, same patent) | green sheet | 4.2 / 1.4 | 3 / 1 | 0.714 / 0.714 | same |
| [us10559423] Ex. 1 / 4 / 10 | printed pattern ("thickness after sintering") | 0.50 / 0.45 / 1.10 | 0.45 / 0.40 / 1.00 | 0.900 / 0.889 / 0.909 | Ni 0.1 µm, 10 wt % BT (0.03 µm) on Ni, screen printed; dielectric 0.55 → 0.5 µm (0.909, derived) |
| [us7338854] FIGS. 4–5 | printed, wet (corrected 2026-12-09: was "wet/dry not stated"; paste is "in a gel state before drying" and thinning is done before full drying) | 1.2 (conventional); 1.2 then thinned to ~0.6 | 1.21; 0.635 (single section; corrected 2026-12-09: the patent does not say the FIG. 4–5 sections are fired) | ~1.0; ~1.06 (not a valid fired/pre-fire ratio: section stage not stated, and wet 1.2 µm → 1.21 µm fired is not physically plausible) | SEMCO; one cross-section each; which embodiment is in FIG. 5 not stated |
| [yan-2013] §3.1, §3.2, Fig. 3.14 | "Electrodes (1.2-μm-thick) were made with deposition of nickel paste ... using screen-printing"; green chip before BBO "~1 µm-thick electrode" | 1.2 (print), ~1 (green chip) | Fig. 3.14 axis spans 0.76–0.90 µm during the 1150 °C dwell | 0.63–0.75 vs 1.2 (derived from axis range, not read data points) | SEMCO 1206/0603, 2.5 µm sheets, 2 % H₂/Ar |
| [us7482299] step (3) | target only | — | "the printing thickness is normally such that the thickness of the internal electrode after firing is 0.8 to 1.2 μm" | — | Namics; Ni 0.2 µm; dry 80–100 °C 5–10 min |
| [ueyama-2007] §3.3 | not given | — | "about 0.6 µm after sintered" | — | 100 nm Ni + BT resinate, 10-layer 3216, 1315 °C |

- [yan-2013] §3.2 (Fig. 3.14 text): electrode thickness "decreases with sintering of chips at first (densifying phase), but this trend reverses after a holding temperature of ~15 min", i.e. the fired thickness is non-monotonic in dwell time (swelling after densification).

**What moves the ratio.**
- Dried-film density: [us6632524] (fatty-acid section): with higher dried film density, "the thickness of the paste required for obtaining an electrode having a desired thickness can be reduced", which "results in the reduction of the volume change during firing". Table 1 (0.55–0.88 µm Ni, 100 parts powder / 8 EC / 100 terpineol / 12 BC, dried 60 °C 30 min + 120 °C 60 min): tap density 3.21–5.13 g/cm³, dried film density 4.2–5.6 g/cm³; fatty-acid-treated powders gave the highest values (5.4, 5.6). Derived: 5.6/8.908 = 0.63 relative to Ni density, ignoring binder mass.
- Ni particle size: [ueyama-2007] §3.1: "Green density of the electrode film decreases as decrease in Ni particle size." Because the share of resin-covered surface rises as Ni gets smaller, "the shrinkage of electrode films may increase because of burn away of the resin" (hedged "may"). Fig. 2 (free disks, 100 nm Ni): without BT, shrinkage ≈ 17 % at 600 °C and ≈ 25 % from 800 °C; with BT resinate, ≈ 7 % at 600 °C rising to ≈ 25 % at 1300 °C (read from plot; approximate).
- Ceramic co-material: [sugimura-2009] abstract: with less BT additive, "the BaTiO3 absorbance by the dielectric layer was reduced" and "the increasing of dielectric layer thickness could also be minimized". So part of the paste's BT leaves the electrode and adds to the dielectric. Effect on fired electrode thickness: not stated.
- Green density in DEM: [yan-2013] §7.5 varies Ni green density (0.40–0.60) at fixed thickness but reports discontinuity, not fired thickness.

Direction lines:
- Direction: STATED (data) — dried thickness ↑ → fired thickness ↑, near-constant ratio within one patent: 0.67–0.70 [us6295196]; 0.89–0.91 [us10559423]. [verified 2026-12-09; caveat: [us6295196] says the dried films "corresponded to" the fired thicknesses, i.e. paired design values, not independent per-sample measurements]
- Direction: DERIVED — fired/pre-fire electrode ratio ≈ fired/green dielectric ratio within the same patent (0.67–0.70 vs 0.71 in [us6295196]; 0.89–0.91 vs 0.91 in [us10559423]). [verified 2026-12-09: arithmetic re-done; same caveat as above — the [us6295196] ratios may be nominal]
- Direction: STATED — dried film density ↑ → paste thickness needed for a given fired electrode ↓ and firing volume change ↓ [us6632524] (implies fired/dried ratio closer to 1; ratio values not given). [verified 2026-12-09]
- Direction: STATED (hedged "may") — Ni particle size ↓ → green density of electrode film ↓ → electrode shrinkage ↑ [ueyama-2007]. [verified 2026-12-09]
- Direction: STATED — BT additive amount ↑ → more BT absorbed into dielectric → dielectric thicker [sugimura-2009]. Effect on electrode thickness: INFERRED (electrode loses solids volume) — not encoded. [verified 2026-12-09: abstract phrases it as "by decreasing the amount of BaTiO3 additives" → absorbance reduced → dielectric thickening minimized]
- Direction: STATED (non-monotonic) — dwell time at 1150 °C: electrode thickness ↓ then ↑ after ~15 min [yan-2013 Fig. 3.14]. [verified 2026-12-09]
- Direction: NOT FOUND — paste metal loading (wt % Ni) → fired/dried ratio, with numbers. [unverifiable: absence claim; not re-searched]

### Q4. Fired thickness, Ni size, metal loading, co-material → continuity (coverage) → capacitance

**Thickness → coverage.**
- [us10559423] Tables 1–2 (Ni 0.1 µm, 10 wt % BT, td 0.5 µm unless noted; coverage %, by heating rate in °C/s):

| rate | te 0.45 µm | te 0.40 µm | te 0.60 | te 0.80 | te 1.00 |
|---|---|---|---|---|---|
| 10 | 75 (Comp. 1) | 69 (Comp. 2) | — | — | 85 (Comp. 10) |
| 25 | 82 | 77 | — | — | — |
| 50 | 85 | 81 | — | — | — |
| 100 | 95 | 90 | 95 | 95 | 95 |

  Derived: 0.45 → 0.40 µm costs 4–6 points of coverage at every heating rate; 0.6–1.0 µm at 100 °C/s shows no change (95 %). Heating rate ↑ → coverage ↑ at every thickness. MTTF (160 °C, 5 V/µm) falls with thicker electrodes at 100 °C/s: 15 h (0.6) → 9 h (0.8) → 8 h (1.0); text: "reliability was improved provided that the internal electrode layer had a thickness of 0.6 μm or less."
- [us6295196] Table 4 (coverage by peel-off + image analysis): thickness confounded with Ni size, raw-powder size and firing temperature. 0.8 µm electrodes on 3 µm layers delaminated 45–80 %; text: delamination from "a difference in shrinkage factors" above ~0.7 µm when the ceramic layer is ~3 µm or less. Below ~0.2 µm, Ni "reacts with the ceramic", oxidizes, and 0.1 µm samples delaminated 80–100 %.
- [yan-2013] §1.2: "a reduction in the paste attachment results in a decreased coverage rate of the metal electrode following the firing process" (citing [sugimura-2009]). §7.7 (DEM, BT layers 2.4 µm thick (corrected 2026-12-09: was "BT 2.4 µm", which reads as particle size), pure Ni, 15 °C/min 700–1050 °C): "the thinner the electrode thickness, the larger the electrode discontinuity" — 24.3 / 8.0 / 4.6 / 2.3 % at 0.2 / 0.4 / 0.6 / 1.0 µm (matches wiki).

**Ni particle size → coverage (non-monotonic).**
- [us6295196] Description: below ~10 nm "thin spots and pinholes occur, resulting in a decrease in coverage and electrode disconnection"; above ~200 nm "it is difficult to form planar conductive paste films". Ex. 1: 250 nm Ni (A21) "the coverage was decreased and reliability was decreased"; 5 nm Ni (A13) "the coverage was decreased and delamination occurred slightly". Data, 0.2 µm electrodes, 3 µm layers: 5 nm 67 %, 15 nm 95 %, 100 nm (raw 200 nm) 73 %; 0.7 µm electrodes: 250 nm 75 %, 180 nm 80 %, 50 nm 95 % (firing temperature also differs: 1200 / 1170 / 1100 °C).

**Co-material content → coverage.**
- [us10559423] Table 4 (te 1.0 µm, td 0.5 µm, 100 °C/s): co-material 10 / 15 / 20 / 25 wt % (of Ni) → coverage 95 / 93 / 87 / 69 %; dielectric-layer thickness σ 73 / 86 / 97 / 146 nm (corrected 2026-12-09: was "electrode thickness σ"; the column is "Thickness variation of dielectric layers σ [nm]"); MTTF 8 / 6 / 5 / 2 h. The 25 wt % row is Comp. Ex. 31. Derived vol % of solids (Ni 8.908, BT 6.020 g/cm³ from [yan-2013] Table 3.2): 12.9 / 18.2 / 22.8 / 27.0 vol %.
- [sugimura-2009] abstract: "The use of 30 nm BaTiO3 particles resulted in a high Ni film coverage larger than 75%"; "Using larger particle sizes, a greater amount of BaTiO3 additive was needed in order to obtain the same Ni film coverage."
- [ueyama-2007] Conclusions: with BT resinate, Ni electrodes were made "with good continuity, i.e., no electrode breaking was observed" (~0.6 µm fired, 100 nm Ni, 10 layers).

**Coverage → capacitance.**
- [yoon-2012] Table 1 (0402, 200 layers, 1.8 µm green sheets, 0.2 µm BT, 1250 °C, 1 kHz):

| heating rate (°C/h) | line coverage (%) | C (µF) | DF (%) |
|---|---|---|---|
| 120 | 78.3 | 0.93 ± 0.02 | 6.82 |
| 900 | 81.7 | 1.00 ± 0.02 | 6.69 |
| 1800 | 88.1 | 1.04 ± 0.03 | 6.49 |
| 3600 | 93.0 | 1.04 ± 0.04 | 6.33 |

  Text: "the larger line coverage gives a larger electrode area, resulting in larger capacitance and a smaller dissipation factor. However, the capacitance did not improve significantly with line coverage." Derived: coverage 78.3 → 93.0 is ×1.188; C ×1.118 (0.93 → 1.04); 1800 → 3600 °C/h coverage +5.6 % with no C change. Grain size also changes with heating rate (confounded).
- [yan-2013] §1.1 (p. 11): "An average discontinuity of 15% causes around 20% capacitance loss." Derived: loss/discontinuity = 1.33, i.e. more than proportional. No measurement shown in that sentence.
- [us7319582] Table 2 (Murata multi-terminal, 2.0 × 1.25 × 0.55 mm, target 0.047 µF): share of parts at ≤ 90 % of nominal C, for 0.65 vs 0.85 µm "application thickness": samples 3 and 4 (no dummy electrodes) 3.1 % / 3.5 % at 0.65 µm vs 0.6 % / 0.5 % at 0.85 µm; samples 1, 2, 5, 6 were 0 % at both.

Direction lines:
- Direction: STATED (data) — fired electrode thickness ↓ (0.45 → 0.40 µm) → coverage ↓ 4–6 points [us10559423]; null (plateau) for 0.6–1.0 µm at 95 % [us10559423]. [verified 2026-12-09]
- Direction: STATED — paste attachment (print amount) ↓ → fired coverage ↓ [yan-2013 citing sugimura-2009]; DEM: thickness ↓ → discontinuity ↑ [yan-2013 §7.7]. [verified 2026-12-09]
- Direction: STATED (threshold) — electrode > ~0.7 µm on ≤ 3 µm layers → delamination; < ~0.2 µm → Ni oxidation/delamination [us6295196]. [verified 2026-12-09]
- Direction: STATED (non-monotonic, optimum) — Ni particle size: too small (5 nm) and too large (≥ 200–250 nm) both lower coverage; preferred ~10–200 nm [us6295196]. [verified 2026-12-09]
- Direction: STATED (data) — co-material 10 → 25 wt % of Ni → coverage 95 → 69 %, dielectric-layer thickness scatter ↑, MTTF ↓ [us10559423 Table 4]. [corrected 2026-12-09: was "thickness scatter"; σ in Table 4 is "Thickness variation of dielectric layers", not electrode thickness. 25 wt % is Comp. Ex. 31]
- Direction: STATED — smaller BT additive → less additive needed for the same coverage [sugimura-2009]. [verified 2026-12-09]
- Direction: STATED — coverage ↑ → C ↑, but sub-proportional and with a plateau [yoon-2012]; STATED (no data) more-than-proportional C loss vs discontinuity [yan-2013]. See Contradictions. [verified 2026-12-09]
- Direction: DERIVED — thinner application (0.65 vs 0.85 µm) → more low-C parts in two of six designs [us7319582]. [verified 2026-12-09]
- Direction: NOT FOUND — paste metal loading (wt % Ni) → coverage with numbers. [unverifiable: absence claim; not re-searched]

### Q5. Margin step, blank-pattern thickness → delamination and electrode bending

- [jp2006335045] Abstract/Background: the problem is a pattern "in which the circumference domain of a printed pattern rises"; thicker edges can deform electrodes in lamination and crack in firing. Example 1 MLCC had no "内部電極の変形やクラック" (electrode deformation or cracks); comparatives were not evaluated for defects.
- [us7295420] Background: "Such a step induces a crack or delamination at the time of baking." If misprinting puts the absorption layer on the electrode top ("a step absorption layer gets onto an upper surface of an internal electrode"), delamination follows. Table 1 (electrode and absorption layer both 1 µm): overlap L2 −30 / −5 µm (gap) → voids present, moisture test 200 / 700 h; 5–55 µm → no voids, no delamination, 1500–2600 h; 60 / 70 / 90 µm → delamination present, 300 / 250 / 200 h. Text: "delamination occurs when the overlap dimension L2 is set to 60 μm or above."
- [us8879237] (SEMCO): step-absorbing layers in the margin portion of the protective (cover) layers. Table 1 bands (⊚ < 0.5 %, ◯ 0.5–3 %, × > 3 % delamination): layer thickness 0.3 µm → × at all stack ratios 40–100 %; 0.5 µm → ⊚ at ≥ 80 %, ◯ at 70 %, × at ≤ 60 %; 1 µm → ⊚ at ≥ 70 %, ◯ 50–60 %, × at 40 %; 2 µm → ⊚ at ≥ 60 %; 3 µm → ⊚ at ≥ 50 %, ◯ at 40 %. Text: delamination rate "was very low" at thickness ≥ 0.5 µm.
- [us12573556] (SEMCO) Background: "the step difference may cause the dielectric layer and the internal electrode to be bent"; a margin compensation sheet can lower BDV: "a break down voltage (BDV) characteristic may be deteriorated due to a difference in grain density". Its remedy is a composition (Mn/Si/Dy:Ti) ratio of > 1 to 1.9× in the compensation region. td, te ≤ 0.35 µm.
- [us12300442] Ex. 1: ceramic paste "about 60% of the thickness of the internal electrode" (electrode ~0.6 µm); claimed 40–90 %. Reasons for the limits and Table 1 values were not in the captured text.
- Green margin made thicker by design (claim in the wiki, see Contradictions): no source found.

Direction lines:
- Direction: STATED — uncompensated electrode step → electrode/dielectric bending → cracks or delamination [us7295420; us12573556; us9001493 and us7641727 per 30-electrode-printing.md]. [verified 2026-12-09: "bent" is stated only in [us12573556]; [us7295420] states step → crack or delamination without bending]
- Direction: STATED (window/optimum) — blank-pattern overlap onto the electrode slope: gap → voids and poor moisture life; 5–55 µm → none; ≥ 60 µm → delamination [us7295420]. [verified 2026-12-09]
- Direction: STATED (data, threshold) — cover-margin step-absorbing layer thickness ↑ (0.3 → 3 µm) and stacking ratio ↑ → delamination ↓; 0.3 µm fails at any ratio [us8879237]. [verified 2026-12-09]
- Direction: STATED — printed-edge rise (saddle) ↑ → electrode deformation in lamination / cracks in firing (qualitative) [jp2006335045]. [verified 2026-12-09]
- Direction: STATED — margin compensation sheet → grain density difference → BDV ↓ [us12573556]. [verified 2026-12-09 (source hedges with "may")]
- Direction: NOT FOUND — blank-pattern thickness as a % of electrode thickness → defect rate (numbers) for active layers; [us12300442] Table 1 not read. [verified 2026-12-09]

### Q6. Fired Ni thickness / continuity → sheet resistance → ESR

- [us7319582] Table 1 (Ni electrodes, 2.0 × 1.25 × 0.55 mm multi-terminal, 0.047 µF; ESR frequency not stated): ESR at 0.65 vs 0.85 µm "application thickness", all seven designs higher at 0.65 µm: 150/135, 100/75, 125/100, 90/65, 130/110, 135/125, 85/61 mΩ. Derived ratio ESR(0.65)/ESR(0.85) = 1.08–1.39. The patent aims for a high, controlled ESR: "this desired value can be achieve if the thickness of the internal electrodes according to Sample 1 is about 0.65 μm". No sentence states the thickness–ESR rule.
- [us11735368] (Murata): thin electrodes develop pores; pores at the electrode–termination junction reduce contact, and poor connectivity "may increase" ESR. Target connection ratio ≥ ~90 %. No ESR numbers.
- [us11239031] (Taiyo Yuden): center electrodes ≥ 1.2× thicker than surface electrodes; ESR is suppressed "because the average length of the crystal grains" of the center electrodes is larger. Table 3 grain lengths 0.36–0.92 µm; ESR pass/fail only (NG ≥ 50 mΩ at 1 MHz).
- [jewell-2015] §3.2.2 (Ag paste, not MLCC): "the sheet resistance increases with mesh ruling", which the paper ties to thinner films. §3.2.1 (polymer ink) has a garbled sentence saying the opposite (see Contradictions).
- [tdk-faq-esr]: blocked. Search snippet: inner electrodes modeled as resistors in parallel, so more layers → lower ESR. (snippet)

Direction lines:
- Direction: DERIVED (data, one patent) — Ni application thickness 0.85 → 0.65 µm → ESR ↑ 8–39 % [us7319582 Table 1]. [verified 2026-12-09]
- Direction: STATED — electrode–termination connectivity ↓ (pores in thin electrodes) → ESR ↑ ("may") [us11735368]. [verified 2026-12-09]
- Direction: STATED — longer Ni grains in the center electrodes → ESR ↓ (pass/fail data, NG ≥ 50 mΩ at 1 MHz); INFERRED — thicker center electrodes → ESR ↓ [us11239031]. [corrected 2026-12-09: was "STATED — longer Ni grains / thicker center electrodes → ESR ↓". The thickness ratio (≥ 1.2×) is given only as a preference "in order to suppress increasing of the ESR"; the examples vary grain length, not electrode thickness]
- Direction: STATED (comparable Ag thick film) — mesh ruling ↑ → sheet resistance ↑ (with cross-section ↓); INFERRED — film thickness ↓ → sheet resistance ↑ [jewell-2015 §3.2.2]. [corrected 2026-12-09: was "STATED — film thickness ↓ → sheet resistance ↑". §3.2.2 states "the sheet resistance increases with mesh ruling"; thickness is the co-varying quantity, and the only sentence naming film thickness (§3.2.1) is garbled and says the opposite]
- Direction: INFERRED — sheet resistance R_s = ρ/t for the fired Ni layer, and in-plane coverage loss raising R_s. Not stated in any MLCC source read; not to be encoded. [verified 2026-12-09: correctly labelled INFERRED; no source claimed]
- Direction: NOT FOUND — measured Ni electrode sheet resistance (Ω/sq) in an MLCC vs thickness or coverage. [unverifiable: absence claim; not re-searched]

## Parameter ranges
| parameter | value / range | source key | notes |
|---|---|---|---|
| Dried → fired Ni ratio | 0.67–0.70 | [us6295196] | 5 pairs, 1.2 → 0.8 µm to 0.15 → 0.1 µm; Ni-only paste |
| Printed → fired Ni ratio | 0.89–0.91 | [us10559423] | 3 pairs, 0.45–1.10 µm printed; 10 wt % BT co-material |
| Printed → fired Ni ratio | ~1.0 | [us7338854] | single SEM section; stage of "printed" not stated [corrected 2026-12-09: print is wet; the patent does not say the FIG. 4 section is fired, so do not use as a fired ratio] |
| Printed → fired Ni ratio | 0.63–0.75 | [yan-2013] | derived from 1.2 µm print and Fig. 3.14 axis range |
| Fired Ni electrode target | 0.8–1.2 µm (1998-era) | [us7482299] | 2.5–3.5 µm dielectric |
| Fired Ni electrode preferred | 0.2–0.7 µm (3 µm layers) | [us6295196] | delamination > 0.7, Ni oxidation < 0.2 |
| Fired Ni electrode preferred | ≤ 0.6 µm for td ≤ 0.5 µm | [us10559423] | MTTF-based |
| Coverage preferred | ≥ 70 % | [us10559423] | |
| Ni particle size preferred | ~10–200 nm | [us6295196] | non-monotonic coverage |
| Co-material in paste | 0.1–40 wt % of Ni (pref. 1–20); coverage falls 95 → 69 % from 10 → 25 wt % | [us10559423] | 12.9–27.0 vol % of solids (derived) |
| Dried Ni film density | 4.2–5.6 g/cm³ | [us6632524] | 0.55–0.88 µm Ni; on polyimide |
| Screen mesh (MLCC example) | 18 µm SUS wire, 25–30 µm mesh, 2 µm emulsion below mesh | [jp2006335045] | dried film 1.2–1.5 µm center |
| Theoretical ink volume | 16–55 cm³/m² (= µm) | [jewell-2015] | 48–125 threads/cm, 12 µm stencil |
| Real / theoretical ink volume | 0.8–0.9 | [schmidt-2023] | paste residue in mesh |
| Dry / wet thickness (Ag thick film) | 0.66 (paste), 0.175 (polymer ink) | [jewell-2015] | per 1 µm wet |
| Absorptive thinning | 1.2 → 0.6–0.8 µm; paste 5–20 Pa·s; ≤ 500 g/cm² | [us7338854] | separation 40–60 cm/s |
| Gravure cell depth | ≤ 30 µm (≤ 15 µm "particularly effective"); 5–50 µm | [us9757970]; [us10414190] | |
| Gravure bank width | 3–30 µm; wall 5–20 µm | [us10414190]; [us7950326] | |
| Gravure paste viscosity | 1–40 Pa·s (0.01–80 recent); 0.1–40 Pa·s | [us10414190]; [us7950326] | |
| Blank-pattern overlap window | 5–55 µm OK; ≥ 60 µm delamination | [us7295420] | 1 µm electrode and blank layer |
| Cover step-absorbing layer | ≥ 0.5 µm and ≥ 50–80 % stacking ratio | [us8879237] | 0.3 µm fails |
| Coverage vs C (0402, 200 layers) | 78.3–93.0 % → 0.93–1.04 µF | [yoon-2012] | heating rate 120–3600 °C/h |
| ESR vs application thickness | 61–150 mΩ; 0.65 µm > 0.85 µm in 7/7 | [us7319582] | multi-terminal design |

## Contradictions

1. **Dried/printed → fired ratio differs by source.** 0.67–0.70 [us6295196] vs 0.89–0.91 [us10559423] vs ~1.0 [us7338854] vs 0.63–0.75 (derived) [yan-2013]. Different eras, pastes (no co-material vs 10 wt % BT), layer thickness (3 µm vs 0.5 µm), and possibly different "before" stages (dried vs printed vs green chip). Do not pick one value. A search-tool summary claimed the [us6295196] ratio "falls off faster for the thinner ones"; the fetched table gives 0.667 for four of five pairs, so that summary was wrong. [corrected 2026-12-09: drop the [us7338854] "~1.0" from this comparison: the print was wet and the patent does not say the FIG. 4–5 sections are fired. Also, the [us6295196] pairs are stated as "corresponded to" (paired design values), so its 0.667 may be nominal rather than measured. The 0.67–0.70 vs 0.89–0.91 difference itself is confirmed in both patents]
2. **Coverage → capacitance scaling.** [yoon-2012] measured a sub-proportional C gain with a plateau (+18.8 % coverage, +11.8 % C). [yan-2013] p. 11 states a more-than-proportional loss (15 % discontinuity → ~20 % C loss). The wiki models A_eff ∝ (1 − disc), i.e. exactly proportional: `wiki/concepts/electrode-overlap-and-registration.md` lines 55 and 59–63. Neither source supports exact proportionality. [verified 2026-12-09: wiki lines 55 and 59–63 confirmed (the (1 − disc) factor and the A_eff formula); [yoon-2012] Table 1 and [yan-2013] p. 11 line 1394 confirmed; note that the [yoon-2012] coverage–C link is confounded by grain size, and [yan-2013] gives no data for its sentence]
3. **Yan paste recipe misread in the wiki.** [yan-2013] §3.1 (repo line 2087): "55 vol. % of Ni and nano-sized BT powder at a ratio of 100 : 7 by weight with 41 vol. % terpineol ... and 4 vol. % resin". So 55 vol % is Ni + BT combined (55 + 41 + 4 = 100). The wiki adds BT on top of 55 vol % Ni: `wiki/concepts/ni-electrode-paste-formulation.md` lines 31–32 (Ni 55 vol %, BT "≈ 5–10 vol% of paste", totals > 100 %) and `wiki/concepts/layer-thickness-and-metal-ceramic-ratio.md` lines 97–101 (Ni 55 + BT ≈ 3 + 41 + 4 = 103 vol %). The derived "metal vol % ∈ [50, 65]" at line 120 rests on that reading. [verified 2026-12-09: repo line 2087–2088 quote confirmed; wiki ni-electrode-paste-formulation.md lines 31–32 and layer-thickness-and-metal-ceramic-ratio.md lines 97–101 and 120 say what is claimed]
4. **"Green electrode after BBO ~1.2 µm."** `wiki/concepts/ni-electrode-paste-formulation.md` line 36 says the 1.2 µm is after printing, drying and BBO. [yan-2013] §3.1 gives 1.2 µm as the screen-printed thickness, without a stage, and §3.2 calls the green-chip electrode before BBO "~1 µm-thick". No source states 1.2 µm after BBO. [verified 2026-12-09: wiki line 36 confirmed; [yan-2013] repo lines 2094–2095 (1.2-μm-thick, screen-printed) and 2514–2515 (green chips before BBO, "~1 µm-thick electrode") confirmed]
5. **Co-material excess: coverage vs conductivity.** `wiki/concepts/layer-thickness-and-metal-ceramic-ratio.md` lines 113–118 and `ni-electrode-paste-formulation.md` lines 68–69 say that above 15–20 % BT "conductivity starts dropping" and that resistance rises past percolation. The [sugimura-2009] abstract does not mention conductivity or resistance. [us10559423] Table 4 supports the direction for coverage (95 → 69 % at 10 → 25 wt %, i.e. 12.9 → 27.0 vol % of solids, derived) but not for resistance. [verified 2026-12-09: wiki lines confirmed (layer-thickness file lines 117–118 carry the conductivity/resistance rows under the header at 113); [sugimura-2009] abstract confirmed to mention neither conductivity nor resistance; [us10559423] Table 4 values confirmed]
6. **Green margin "slightly thicker" by design.** `wiki/concepts/dielectric-shrinkage-in-mlcc-stack.md` line 144 says vendors make the margin region of the green sheet thicker. No source found; the step-compensation sources read use blank-pattern printing, cover-layer absorbing layers, or high-viscosity covers. [verified 2026-12-09: wiki line 144 says this; "no source found" is an absence claim and was not re-searched]
7. **Gravure speed direction.** CFD [fakhari-2022]: speed ↑ → transfer ↑. Anilox experiments [foulston-2020] (snippet): speed ↑ → release ↓. Different geometry and regime; unresolved. [unverifiable: [fakhari-2022] PMC page blocked by reCAPTCHA; [foulston-2020] fetch timed out again (snippet only)]
8. **Within-source inconsistencies.** [schmidt-2023]: squeegee speed significant in DoE 1, negligible in DoE 2. [jewell-2015] §3.2.1 polymer sentence says sheet resistance falls with mesh ruling, §3.2.2 says it rises; thickness data favour "rises". [us10559423] gives te as "0.05 to 0.30 μm, more preferably 0.3 to 0.6 μm" (inconsistent range). [verified 2026-12-09: all three inconsistencies confirmed in the source text]
9. **Resolution (not a contradiction).** `wiki/concepts/step-height-compensation.md` lines 31–32 flags as unconfirmed that filled-in margin dielectric may lower BDV. [us12573556] Background states this directly (grain-density difference → BDV deteriorates). [verified 2026-12-09: wiki lines 31–32 confirmed; [us12573556] Background confirmed ("may be deteriorated due to a difference in grain density", hedged "may")]

## Still open
- Wet → dried thickness for an MLCC Ni paste (any measured pair). Searched: "wet thickness" "dry thickness" nickel paste internal electrode; "emulsion thickness" internal electrode nickel paste.
- Production mesh count / emulsion / squeegee settings for sub-µm Ni electrodes. Only [jp2006335045] (30 µm mesh, 18 µm wire) and older single examples exist.
- Squeegee pressure → thickness, measured. The [dolden-2005] thesis likely has data, but the PDF exceeded the fetch size limit.
- Gravure: doctor-blade conditions and print speed → MLCC electrode thickness; absolute µm vs cell depth (Murata [us9757970] figures are % of target). Searched: gravure "cell depth" electrode thickness nickel paste; doctor blade pressure angle printed thickness.
- Paste Ni loading (wt %) → fired/dried ratio and → coverage, with numbers. Searched: "dry film density" coverage; Ni paste solid content continuity.
- J-STAGE Ueyama papers (JCSJ 110 (2002) 870; 111 (2003) 600), which report green density of Ni films vs Ni size and BT resinate (max 5.7 g/cm³ at 1 mass %, snippet): pages returned HTTP 502.
- Blank-pattern thickness as % of electrode → defect rate ([us12300442] Table 1 not captured; page truncated).
- Measured Ni inner-electrode sheet resistance (Ω/sq) vs thickness or coverage in an MLCC; explicit vendor ESR model with electrode thickness (KEMET/Prymak model not found in fetchable form; TDK FAQ blocked).
- Margin bowing in fired parts and "thicker green margin" compensation: no source.

## Verification (2026-12-09)

Checked by re-opening each cited source: Google Patents full text via WebFetch (pages past 100k characters read with an offset where needed), the MDPI papers, the [ueyama-2007] and [yoon-2012] PDFs (scans read page by page), the J-STAGE abstract of [sugimura-2009], and the repo copy of [yan-2013]. The wiki pages named in Contradictions were opened at the cited lines.

**Direction lines (45):** verified 32 · corrected 6 · rejected 0 · unverifiable 7.
- Unverifiable: 2 lines whose sources were blocked or timed out (Q2 print speed and Q2 cell length scale: [fakhari-2022] PMC reCAPTCHA; [foulston-2020] timeout, snippet only) plus 5 pure "NOT FOUND" absence claims with no source to re-open (Q1 wet→dried Ni, Q2 doctor blade, Q3 metal loading, Q4 metal loading, Q6 Ω/sq). "NOT FOUND" lines that cite a specific sentence (Q1 squeegee pressure, Q1 viscosity, Q5 [us12300442]) were checked against that sentence and counted as verified.

**Contradictions (9):** verified 7 (#2, #3, #4, #5, #6, #8, #9) · corrected 1 (#1) · unverifiable 1 (#7, blocked).

**Parameter ranges spot-check (23 of 23 rows read against source):** all match except the [us7338854] "~1.0" printed → fired row (corrected). The [us10559423] co-material row is confirmed: both "0.1 to 40 wt %, preferably 1 to 20 wt %" (relative to base-metal solids) and "0.1 to 20 pts.wt. with respect to 100 pts.wt." appear in the text.

**Corrections**
1. Q1 [jp2006335045] mesh + emulsion → edge thickness: Ex. 1 vs Comp. 1 is confounded by the thinner 25 µm mesh at the opening periphery in Ex. 1; the patent credits both features; Example 2 (non-opening only) has no numbers.
2. Q1 [jewell-2015] solids → dried/wet ratio: STATED → DERIVED; two material types, no stated rule.
3. Q2 [us7950326] viscosity → thickness variation: STATED → INFERRED; the "variations in the thickness" sentence refers to merged oblique strings in a separate paragraph, not to limited flow of viscous paste.
4. Q4 [us10559423] Table 4 σ is dielectric-layer thickness variation, not electrode thickness variation (finding and Direction line fixed).
5. Q6 [us11239031] thicker center electrodes → ESR ↓ is design intent only; the examples vary grain length, not thickness. Split into STATED (grain length) and INFERRED (thickness).
6. Q6 [jewell-2015] stated relation is mesh ruling ↑ → sheet resistance ↑; thickness → sheet resistance is inferred from co-varying cross-section.
7. Q3 table and Parameter ranges [us7338854]: the print is wet (thinned before drying), and the patent does not say FIG. 4–5 sections are fired; ~1.0 ratio should not be used as a fired ratio. Contradiction #1 corrected to match.
8. Findings text: [schmidt-2023] take-off quote replaced with the verbatim sentence; [us10414190] cell/bank dimensions are from the First Embodiment; [yan-2013] §7.7 "2.4 µm" is BT layer thickness.

**Rejections:** none.

**New issues found**
- [us6295196] Ex. 1 links dried and fired thicknesses with "corresponded to", so the five 0.667–0.700 pairs (and the 0.714 dielectric pairs) look like paired design values, not independent measurements. The DERIVED electrode-vs-dielectric ratio match may follow from that, not from physics.
- [us7319582] Table 1 column labels were reconstructed by the fetch tool from a flattened layout; the ESR numbers match the note, but which design feature belongs to which sample rests on that reconstruction. The 0.65/0.85 µm values are confirmed as "application thickness".
- [us10559423]: the 0.6 µm sentence sits past character 100,000 of the page; the quoted words "reliability was improved provided that the internal electrode layer had a thickness of 0.6 μm or less" are verbatim, and the sentence continues "preferably 0.45 μm or less".
- [yan-2013] Table 3.2 pellets use Ni:BT = 10:1 by weight, while the §3.1 paste is 100:7; anyone reusing Table 3.2 densities for the paste should note the difference.
