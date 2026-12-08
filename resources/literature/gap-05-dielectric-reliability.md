# Gap 05: Dielectric Microstructure to Properties and Reliability (core-shell, dopants, mechanics)
_Collected: 2026-12-09 · raw research notes (immutable source material)_

Scope: evidence for cause-to-effect directions that the KG is missing in the dielectric-microstructure area. Seven gap questions: (1) shell rare-earth (RE) content and shell fraction to Curie peak, TCC, DC bias, IR, HALT life; (2) shell/dopant engineering to degradation activation energy (E_k / Ea), voltage exponent n, MTTF, including the RE/Mg ratio and Mn; (3) A-site vs B-site Ca to T_C, εr, HALT life; (4) dielectric fracture toughness to flex/bend capability; (5) dopant T_C slopes (Zr, Sn, Hf, Sr, Ca down; Bi, NaNbO₃, Pb up or broadening); (6) shell RE or core-shell CTE mismatch to residual stress, domains, εr or aging; (7) compositional grading (staggered T_C) and polarization vs grain size.

Method notes:
- Sources were read with WebFetch. PDFs that WebFetch could not parse were converted locally with `pdftotext` and read as text. Where I read the text myself, quotes are copied from it. Where only the WebFetch summarizer saw the page (marked "via WebFetch"), the quote is as the summarizer returned it.
- "DERIVED" means arithmetic I did on numbers the source gives, shown in the text. "INFERRED" means not stated by any source read. Patent examples are inventor embodiments, not production data.
- No wiki or KG file was edited. Contradictions with the wiki give the path and line number as of this date.

## Sources

| key | title | publisher/authors | year | tier | URL | access |
|---|---|---|---|---|---|---|
| [hernandez-lopez-2018] | Reliability of X7R MLCCs During HALT | Hernández-López et al., *Materials* 11:1900 | 2018 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6213711/ | full text (via WebFetch) |
| [nakamura-murata-mm17] | Development of Dielectric Materials for Monolithic Ceramic Capacitors… (*metamorphosis* 17) | Nakamura, Yao, Ikeda, Sano (Murata) | n.d. (cites 1999, 2011 papers) | T6 | https://corporate.murata.com/more_murata/techmag/metamorphosis17/paper/02 | full text (via WebFetch) |
| [sakabe-2002] | Dielectric Properties of Fine-Grained BaTiO₃ Ceramics Doped with CaO | Sakabe, Wada, Hiramatsu, Tonogaki (Murata), *JJAP* 41:6922 | 2002 | T3 | https://iopscience.iop.org/article/10.1143/JJAP.41.6922 | abstract |
| [yoon-2010-jmr] | Resistance degradation behavior of Ca-doped BaTiO₃ | Yoon, Kang, Kwon, Hur (SEMCO), *JMR* 25:2135 | 2010 | T3 | https://www.cambridge.org/core/journals/journal-of-materials-research/article/resistance-degradation-behavior-of-cadoped-batio3/86743DAF2856D63A36C3FD941AD154B9 | abstract |
| [he-2026-microstructures] | Enhanced DC-bias stability and reliability in BaTiO₃ ceramics via B-site Ca doping… | He Z. et al., *Microstructures* 6:2026034 | 2026 | T3 | https://www.oaepublish.com/articles/microstructures.2025.66 | full text (via WebFetch) |
| [dawson-2014] | A-site strain and displacement in Ba₁₋ₓCaₓTiO₃ and Ba₁₋ₓSrₓTiO₃ and the consequences for the Curie temperature | Dawson, Sinclair, Harding, Freeman, *Chem. Mater.* 26:6104 (accepted version) | 2014 | T3 | https://eprints.whiterose.ac.uk/95861/1/Dawson_2014.pdf | full text (pdftotext) |
| [berenov-2016] | Effect of ionic radii on the Curie temperature in Ba₁₋ₓ₋ᵧSrₓCaᵧTiO₃ | Berenov, Le Goupil, Alford, *Sci. Rep.* 6:28055 | 2016 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4914972/ | full text (via WebFetch) |
| [park-1991] | Effects of A-site Sr and B-site (Ca) substitution on the dielectric properties of BaTiO₃ ceramics | Park, Oh, Kim (KIST), *J. Korean Ceram. Soc.* 28:689 | 1991 | T3 | https://koreascience.or.kr/article/JAKO199111920024708.page?lang=en | abstract (garbled digit) |
| [jiang-2021] | Structure and enhanced dielectric temperature stability of BaTiO₃-based ceramics by Ca ion B site-doping | Jiang et al., *J. Materiomics* 7:295 | 2021 | T3 | https://scholars.cityu.edu.hk/en/publications/structure-and-enhanced-dielectric-temperature-stability-of-batios/ | abstract (UOW copy blocked 403) |
| [binhayeeniyi-2020] | Energy Conversion Capacity of Barium Zirconate Titanate | Binhayeeniyi et al., *Materials* 13:315 | 2020 | T3 | https://www.mdpi.com/1996-1944/13/2/315 | full text (via WebFetch) |
| [li-2010-bjp] | Dielectric and piezoelectric properties of Ba(ZrₓTi₁₋ₓ)O₃ lead-free ceramics | Li, Xu, Chu, Fu, Zang, *Braz. J. Phys.* 40:353 | 2010 | T3 | https://www.redalyc.org/pdf/464/46415798018.pdf | full text (pdftotext) |
| [ren-2017] | Large nonlinear dielectric behavior in BaTi₁₋ₓSnₓO₃ | Ren et al., *Sci. Rep.* 7:6693 | 2017 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5532241/ | full text (via WebFetch) |
| [brault-2023] | Synthesis of a stable high-concentration BaHfₓTi₁₋ₓO₃ sol-gel… | Brault et al., *Materials* 16:7452 | 2023 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC10707173/ | full text (via WebFetch) |
| [peng-2026] | Simultaneous X8R stability… peak-shifting and relaxor modification in BaTiO₃-based ceramics | Peng, Wu, Li, *Ceramics* 9:115 | 2026 | T3 | https://www.mdpi.com/2571-6131/9/10/115 | full text (via WebFetch) |
| [deluca-2018] | Remarkable impact of low BiYbO₃ doping levels on the local structure and phase transitions of BaTiO₃ | Deluca et al., *J. Mater. Chem. A* 6:5443 | 2018 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5885797/ | full text (via WebFetch) |
| [muhammad-2022] | Enhanced thermal stability… NaNbO₃-modified BaTiO₃-BiMg₁/₂Ti₁/₂O₃ ceramics for X9R | Muhammad et al., *Crystals* 12:141 | 2022 | T3 | https://www.mdpi.com/2073-4352/12/2/141 | full text (via WebFetch) |
| [song-2017] | Compositionally graded multilayer ceramic capacitors | Song et al., *Sci. Rep.* 7:12353 | 2017 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC5617893/ | full text (via WebFetch) |
| [jili-2024] | Microstructure and dielectric properties of gradient composite BaₓSr₁₋ₓTiO₃ MLCCs | Jili, Gao, Chen, Zhang, *Micromachines* 15:470 | 2024 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC11052127/ | full text (via WebFetch) |
| [jeon-2014-jac] | Effects of core/shell volumetric ratio on the dielectric-temperature behavior of BaTiO₃ | Jeon, Yoon, Kim, Kang (KAIST + SEMCO), *J. Adv. Ceram.* 3:76 | 2014 | T3 | https://www.sciopen.com/article/10.1007/s40145-014-0096-y | full text (sciopen PDF, pdftotext; Springer copy blocked by cookie redirect) |
| [jeon-kang-2013-apl] | Coherency strain enhanced dielectric-temperature property of rare-earth doped BaTiO₃ | Jeon, Kang, *APL* 102:112915 | 2013 | T3 | https://www.osti.gov/biblio/22162801 | abstract (KAIST PDF returned only "Loading…") |
| [jeon-kang-oxid] | Oxidation-induced strain relaxation… core/shell BaTiO₃ (exact title not confirmed) | Jeon, Kang (KAIST record 10203/205500) | n.d. | T3 | https://koasas.kaist.ac.kr/handle/10203/205500 | snippet only (page did not render) |
| [tan-2024-apa] | Stability and reliability of BaTiO₃-based MLCCs with high dielectric by rare-earth doping: an insight from domain-engineering | Tan et al., *Appl. Phys. A* 130:601 | 2024 | T3 | https://doi.org/10.1007/s00339-024-07767-2 | snippet |
| [chazono-2004] | Effect of Rare Earth Oxide, Ho, on dc Electrical Degradation for Ni-MLCC | H. Chazono (Taiyo Yuden), *Trans. MRS-J* 29:1067 | 2004 | T3 | https://www.mrs-j.org/pub/tmrsj/vol29_no4/vol29_no4_1067.pdf | full text (pdftotext, OCR-quality text) |
| [us11869721] | Dielectric ceramic composition and capacitor component | Samsung Electro-Mechanics, US11869721B2 | n.d. | T4 | https://patents.google.com/patent/US11869721B2/en | full text (via WebFetch, two passes) |
| [chun-2024-ceramint] | Effective rare-earth doping on semiconductor behavior for BaTiO₃-based automotive MLCCs | Chun et al., *Ceram. Int.* 50:42963 (doi 10.1016/j.ceramint.2024.08.142) | 2024 | T3 | https://www.bohrium.com/paper-details/effective-rare-earth-doping-on-semiconductor-behavior-for-batio3-based-automotive-mlccs/1055831735486382127-2093 | snippet (bohrium WAF blocked) |
| [yoon-2013-jmr] | Influence of Dy on the dielectric aging and TSDC in Dy and Mn-codoped BaTiO₃ MLCC | Yoon, Lim, Kim, Kim (SEMCO), *JMR* 28:3252 | 2013 | T3 | https://www.cambridge.org/core/journals/journal-of-materials-research/article/influence-of-dy-on-the-dielectric-aging-and-thermally-stimulated-depolarization-current-in-dy-and-mncodoped-batio3-multilayer-ceramic-capacitor/51746764955DCB489D131F11BD308FBB | abstract |
| [liu-prb-2013] | Time-dependent IR degradation in Ni-BaTiO₃ MLCCs (PRB manuscript) | D. Liu, NASA GSFC | 2013 | T3 | resources/literature/nasa-time-dependent-ir-2013-prb.md | full text (existing raw note) |
| [teverovsky-2011] | Why ceramic capacitors fracture during manual soldering… (NEPP ETW slides) | A. Teverovsky, NASA GSFC | 2011 | T3 | https://ntrs.nasa.gov/api/citations/20110023455/downloads/20110023455.pdf | full text (pdftotext) |
| [teverovsky-2016-mech] | Mechanical Testing of MLCCs (NEPP task report) | A. Teverovsky, NASA GSFC (NTRS 20170003684; title page dated 2016) | 2016 | T3 | https://ntrs.nasa.gov/api/citations/20170003684/downloads/20170003684.pdf | full text (pdftotext) |
| [teverovsky-2018] | Cracking problems in low-voltage chip ceramic capacitors | A. Teverovsky, NASA GSFC | 2018 | T3 | resources/literature/nasa-cracking-low-voltage-mlcc.md | full text (existing raw note) |
| [knowles-5mm] | Technical Article: 5 mm board flex | Knowles Precision Devices | n.d. | T6 | https://www.knowlescapacitors.com/getattachment/Products/Capacitors/SMDCap/Technical-Article-5mm-Board-Flex-(002).pdf?lang=en-US | full text (pdftotext) |
| [tan-2015-srep] | Unfolding grain size effects in barium titanate ferroelectric ceramics | Tan et al., *Sci. Rep.* 5:9953 | 2015 | T3 | resources/literature/srep-batio3-grain-size-unfolding.md | full text (existing raw note) |
| [tan-2018-bts] | The origin of grain size effects in Ba(Ti₀.₉₆Sn₀.₀₄)O₃ perovskite ceramics | Tan, Viola, Koval et al., arXiv:1809.05325 | 2018 | T3 | https://arxiv.org/pdf/1809.05325 | full text (pdftotext) |
| [zhao-2004-prb] | Grain-size effects on the ferroelectric behavior of dense nanocrystalline BaTiO₃ ceramics | Zhao, Buscaglia et al., *PRB* 70:024107 | 2004 | T3 | https://iris.cnr.it/handle/20.500.14243/21893 | snippet (repository 403) |
| [yousefian-randall] | Quality assessment and lifetime prediction of BME MLCCs | Yousefian, Randall (NSF PAR 10478823) | n.d. | T3 | https://par.nsf.gov/servlets/purl/10478823 | full text; no dopant data (checked, not used) |
| [liu-carts-2014] | A general reliability model for Ni-BaTiO₃ MLCCs | D. Liu, CARTS 2014 | 2014 | T3 | https://nepp.nasa.gov/files/25994/2014-562-Liu-Final-web-CARTS2014-paper-TiO3BME-TN14691.pdf | full text; no dopant data (checked, not used) |

Access count: full text 26 (incl. 2 checked without usable data), abstract 6, snippet 4. Blocked or unreadable during this run: link.springer.com J. Adv. Ceram. (cookie redirect), nature.com Sci. Rep. 14:616 (cookie redirect), pubs.rsc.org (403: c6ra27628h, d4tc01762e, d3ra07576a), ias.ac.in Pramana (403), HAL hal-01215795 (Anubis), ro.uow.edu.au (403), KAIST koasas (JS "Loading…"), bohrium (WAF), PMC11339827 (reCAPTCHA), UiTM repository (timeout), iris.cnr.it (403), sciopen JAC.2026.9221319 PDF (over 10 MB, not read), Google Patents US9050799B2 (404).

## Findings by gap

### Q1. Shell RE content and shell fraction → Curie peak, TCC, DC bias, IR, HALT life

**[chazono-2004]** (Taiyo Yuden; X5R-type Ni-MLCC, 100BT + 0.5MgO + x·HoO₃/₂ + 0.1MnO + 1.5BaSiO₃, x = 0 to 2.0 atom%, ~0.35 µm hydrothermal BT, ~5 µm green sheets, 21 layers, fired 1280 °C reducing; HALT 150 °C, 18 V/µm)
- Section 3, Fig. 1: two εr peaks for x = 0, at about −40 °C and 125 °C. "The former peak was shifted towards a higher temperature as the Ho amount increased and then was constant at about 50-60°C for samples with x > 0.5, while the latter peak was constant for all x values." The 125 °C peak is read by the author as the core.
- Section 3: the low-T (shell) peak shift is ascribed to Ho on the A-site removing oxygen vacancies created by Mg; "The incorporation of Mg in the shell phase lowers the TC peak due to the oxygen vacancy formation."
- Section 3, Fig. 3: Ho in the shell was "identical" for 0.7 and 1.5 atom% batches; excess Ho went to the grain boundary (GB). Author's estimate: saturated Ho in shell "should be less than 1 atom%".
- Section 3: "The sample with x > 0.8 showed the decrease in ε", ascribed to grain growth inhibited by Ho at the GB.
- Fig. 6 and Conclusion: HALT characterized lifetime was zero for x = 0, 0.04 and 0.1; "The lifetime was improved as the Ho amount was increased to 0.5 atom%. However, it was shorter compared with those for the sample with more than 0.8 atom% Ho." Numbers are only in the figure (not read as values).
- Section 3: "The thicker shell can bring about a longer lifetime at HALT" (citing the author's ref. 12). The author adds this is "not simply" a thicker-shell effect: the x = 1.2 sample carried a higher, non-linear (coefficient 1.8) leakage current, read as tunnelling through Ho-rich GBs.
- Fig. 5: higher Ho let higher DC field be applied before degradation (e.g. 0.5 µA stable at 24 V/µm for 1.2 atom% Ho at 150 °C).

**[jeon-2014-jac]** (KAIST with SEMCO; (Mg,Y)-doped BT + SiO₂; set 1: 0.6/0.3/0.1 µm BT with 2/3/4 mol% Y₂O₃ and MgO + 2 mol% SiO₂, grain size held at 0.58–0.65 µm; set 2: 0.6 µm BT + 4Y₂O₃-4MgO-2SiO₂, sintered 1350 °C wet H₂ 0.5–10 h; reoxidized 1050 °C; discs, 1 kHz, 1 Vrms)
- Abstract: "the temperature stability of the dielectric properties was generally improved with a reduction of the volumetric shell ratio regardless of the grain and core sizes."
- Section 3 (Fig. 4): "as the shell fraction increases under a constant core/shell grain size, the dielectric permittivity decreases remarkably in the high-temperature region (near TC) while it increases in the low-temperature region". The TCC curve "rotates clockwise"; the 0.1BT sample (highest shell fraction) had the worst stability and its Curie peak vanished.
- Section 3: "the maximum temperature (Tm) at which the maximum dielectric permittivity appears to be shifted towards low temperature with shell thickening", attributed to a thicker high-Y layer; Y rises with distance from the core (Fig. 5); "Tm decreases with increased Y doping" (citing refs 10, 27). Y in the shell ≈ 2.5 at%, core ≈ 0 (Fig. 3, TEM-EDS).
- Core volume fractions: 43.8 % (0.6BT) to 3.7 % (0.1BT) in set 1; 71.2 % (BT-0.5) to 26.5 % (BT-4) in set 2. Only BT-0.5 and BT-1 met X7R. BT-1 (core ≈ 38 %) was best: "a shell thickness of about one third of the core radius appears to be an optimum thickness". Abstract: shell ratio "should be optimized so as not to exceed a specific limit, for our case two thirds of the grain volume".
- DERIVED: shell thickness r_c/3 means grain radius 4r_c/3 and shell fraction 1 − (3/4)³ = 0.578 (core 42 %), consistent with the reported ~38 % core optimum. [verified 2026-12-09]

**[us11869721]** (SEMCO patent, inventor embodiments; 3216 test chips, 20 layers, fired dielectric ≈ 2.0 µm; MTTF at 150 °C, 42 V/µm, 40 pcs; X7S target)
- Table 1/2, Dy₂O₃ 1.00 vs 2.00 (per 100 mol BT; column header "Dy2O3"; corrected 2026-12-09: was "the description speaks of RE \"mol\", so the basis is not certain" — claim 9 limits RE to "1.5 mole or more and 4.0 mole or less" per 100 mol BT and the listed RE/Mg equals 2×Dy₂O₃/MgCO₃ (e.g. 2×1.00/0.10 = 20.00), so the column is Dy₂O₃ formula units: 1.00 = 2.0 mol Dy, 2.00 = 4.0 mol Dy; RE/Mg is an atom (at%/at%) ratio, claim 6) at fixed Mn 0.1 + V₂O₅ 0.1, RE/Mg 15–20:
  - εr 2812–2834 (Dy 1) vs 2295–2313 (Dy 2).
  - TCC at −55 °C: −13.5 to −14.5 % vs −15.7 to −16.7 %.
  - TCC at 125 °C: −18.5 to −19.8 % vs −20.6 to −20.8 %.
- DERIVED: doubling RE lowered εr by (2834−2313)/2834 ≈ 18 % and made TCC about 1–2 percentage points more negative at both ends. MTTF at equal RE/Mg: 139 vs 121 h (RE/Mg 20) and 112 vs 105 h (RE/Mg 15.04). [verified 2026-12-09] (pairwise: 2812→2313 −17.7 %, 2834→2302 −18.8 %)

**[tan-2024-apa]** (snippet only): "the higher 'shell' proportion of 'core-shell' structure in Dy-doping was beneficial for improving the dielectric stability and insulation resistance degradation." Not usable alone.

**[nakamura-murata-mm17]** (Murata; T6): Fig. 2, at 150 °C and 10 kV/mm, "samples with a large number of grain boundaries last a longer time until the insulation resistance is reduced" (5.4 to 8.1 GBs across the layer). Also, Gd at about 20 at% "easily forms a solid solution in BaTiO3, and the Curie point was shifted to the low-temperature side" (BTL low-loss material, εr 300).

Directions:
- Direction: STATED — shell volume fraction ↑ (constant grain size or constant core) → εr near T_C ↓, εr below RT ↑, TCC curve rotates clockwise [jeon-2014-jac, Figs. 4, 7]. [verified 2026-12-09]
- Direction: STATED, non-monotonic optimum — shell fraction → TCC flatness: best at shell thickness ≈ r_core/3 (core ≈ 38 %), worse when the shell exceeds about 2/3 of grain volume [jeon-2014-jac]. [verified 2026-12-09]
- Direction: STATED — shell thickening (higher-Y shell) → Tm ↓ [jeon-2014-jac]. Opposing case STATED in an Mg-co-doped X5R system: Ho ↑ (to 0.5 atom%) → low-T shell peak ↑ from −40 °C to a 50–60 °C plateau, core peak fixed at 125 °C [chazono-2004]. See Contradictions. [verified 2026-12-09]
- Direction: STATED, threshold — batch Ho ↑ → HALT life: zero up to 0.1 atom%, rising to 0.5, highest above 0.8 atom%; the gain above ~0.7 atom% is tied to Ho at the GB, not more Ho in the shell (shell Ho saturates) [chazono-2004]. [verified 2026-12-09]
- Direction: STATED (qualitative) — Ho ↑ → higher DC field tolerated before IR degradation at 150 °C [chazono-2004, Fig. 5]. [verified 2026-12-09]
- Direction: STATED — Ho > 0.8 atom% → εr ↓ [chazono-2004]. DERIVED: Dy₂O₃ 1 → 2 per 100 mol BT (= Dy 2 → 4 mol) → εr −18 %, TCC more negative at −55 and 125 °C [us11869721 Tables 1–2]. [corrected 2026-12-09: was "RE 1 → 2 (patent units)"; units resolved from claim 9 and the RE/Mg arithmetic; values verified]
- Direction: STATED (secondary) — "thicker shell → longer HALT life" [chazono-2004 citing its ref. 12]; snippet-level support in [tan-2024-apa]. Not encodable from the primary text read. [verified 2026-12-09 for the Chazono text and its ref. 12 citation; tan-2024-apa part unverifiable: snippet only]
- Direction: NOT FOUND — shell RE content or shell fraction → DC-bias derating with numbers. Only B-site Ca data were found (Q3). The wiki's He 2022 / Hwang 2024 pages were not re-read here.
- Direction: NOT FOUND — Curie-peak width vs shell RE in numbers (only figure shapes).

### Q2. Shell/dopant engineering → E_k (Ea), voltage exponent n, MTTF; RE/Mg, Mn

**[liu-prb-2013]** (existing raw note, resources/literature/nasa-time-dependent-ir-2013-prb.md)
- Lines 96–111: "Two commercial Ni-BaTiO3 MLCCs from the same manufacturer". BME A: automotive (AEC-Q200), 0.47 µF 50 V 0805, 98 layers, 6.39 µm, grain 0.377 µm. BME B: commercial, 4.7 µF 16 V 0805, 261 layers, 2.49 µm, grain 0.230 µm.
- Table VI (line 583–584): E_k = 2.590 eV (A) and 1.623 eV (B).
- Fig. 4 fit lines (lines 561, 568): slopes −32.616 and −18.727 (×1000 K).
- Lines 551–552: smaller K gives "a larger value of MTTF for the automotive-grade BME MLCC BME A than for BME B."
- The paper gives no dopant or formulation data and no causal attribution of the E_k difference to chemistry. Line 594 defines E_k only as "the activation energy required for V_O•• to migrate and to be neutralized near the depletion layer at grain boundaries".
- DERIVED, Table III MTTF data (k = 8.617×10⁻⁵ eV/K): [verified 2026-12-09] (recomputed: A slope −29.88 → 2.575 eV; B −18.73 → 1.614 eV; Fig. 4 A slope 32.616 → 2.811 eV)
  - BME A (428/438/448 K; 546.0/136.8/24.11 h): least-squares slope −29.88 ×1000 K, so E_k = 2.575 eV.
  - BME B (408/428/438/448 K; 384.75/50.50/16.63/6.46 h): slope −18.73, so E_k = 1.614 eV.
  - The Fig. 4 slope for A converts to 32.616×1000×8.617×10⁻⁵ = 2.81 eV. So Table VI and Table III give about 2.58–2.59 eV for A; only the figure's fit line gives 2.81 eV. B is consistent (1.61–1.62 eV).

**[hernandez-lopez-2018]** (KEMET-made Y-doped X7R, 7.5 µm, 68 layers; Ca at A-site per the authors)
- Table 3, Ea (eV) at 400 V / 600 V:
  - MLCC-1 (Ca ≈ 0.01 mol%): 1.06 / 1.01.
  - MLCC-2 (≈ 2.8 mol%): 1.45 / 1.08.
  - MLCC-3 (≈ 8.1 mol%): 1.25 / 1.09.
- Fit ranges differ: MLCC-2 was fit at 20–70 °C (both voltages); MLCC-1 at 140–200 °C (400 V) and 120–200 °C (600 V); MLCC-3 at 110–200 °C (400 V) and 90–180 °C (600 V) (corrected 2026-12-09: was "the others at 90–200 °C"). The paper itself says the larger MLCC-2 Ea is compensated by a larger ln(A) in the MTTF calculation.
- Table 4, n (all conditions): 4.46 / 3.26 / 5.02. n (T₁ = T₂): 5.51 / 4.95 / 1.93.
- Conclusions (via WebFetch): "the presence of cations, which was Ca in this case, reduces the activation energy". This does not match the paper's own Table 3, where the Ca-free part has the lowest Ea. Logged under Contradictions.

**[us11869721]** (SEMCO patent; MTTF at 150 °C, 42 V/µm; Dy₂O₃ column 1.00 or 2.00; MgCO₃ 0.10–0.30; Mn+V fixed)
- RE/Mg series, Table 1 → Table 2:
  - Dy 1.00: RE/Mg 20.00 → 139 h; 15.04 → 112 h; 10.00 → 56 h (fail).
  - Dy 2.00: RE/Mg 20.00 → 121 h; 15.04 → 105 h; 13.33 → 77 h (fail).
- Claims 6, 9 and 19 set RE/Mg ≥ 15. Description (via WebFetch): below 15, MTTF "may be lowered to be less than 100 hours".
- Mn + V series (Mg = 0, Dy 1.00; MnO₂ = V₂O₅ = 0.025/0.05/0.20/0.34/0.50 mol). The description's limit "0.15 mole or more and 1.02 mole or less" matches if Mn + V is counted per V atom (MnO₂ + 2·V₂O₅), giving 0.075/0.15/0.60/1.02/1.50. This counting is my inference: it reproduces both limits and the "0.3 mole" stated for the 2-x series.
  - MTTF: 34, 114, 168, 123, 75 h.
  - εr: 5836, 3025, 2531, 2234, 2156.
  - TCC at 125 °C: −25.6, −13.2, −12.5, −12.8, −11.6 %.
  - RC (ΩF): 356, 1568, 2567, 1238, 845.

**[chun-2024-ceramint]** (snippet of abstract, automotive MLCC prototypes): "MTTF more than 280 times as the Dy/Mg ratio increased from 1.0 to 10.0". Barrier height at the Ni/BT interface falls with voltage, "resulting in a decrease in activation energy". Snippet only; it agrees in direction with [us11869721].

**[chazono-2004]**: Ho at the GB changes the conduction mechanism and raises HALT life (Q1). No Ea given.

**[he-2026-microstructures]** gives conduction activation energies from impedance, not degradation E_k: BT 1.0, A-site Ca 4 % 1.1, B-site Ca 4 % 1.23, N₂-fired B-site Ca 1.27 eV (via WebFetch).

Directions:
- Direction: STATED (patent embodiments) — RE/Mg ↑ (10 → 20) → MTTF ↑ (56 → 139 h at Dy 1.00; 77 → 121 h at Dy 2.00) [us11869721]. Snippet-level agreement: Dy/Mg 1 → 10 gives MTTF ×280 [chun-2024-ceramint]. [verified 2026-12-09 for us11869721 Table 2 (2-3 and 2-6 marked X); chun-2024-ceramint part unverifiable: snippet only, bohrium WAF]
- Direction: STATED (patent embodiments), non-monotonic — Mn + V ↑ → MTTF peaks at about 0.6 mol (V-atom basis), falling on both sides (34 → 168 → 75 h) [us11869721]. Mn alone not separated from V. [verified 2026-12-09] (MTTF 34/114/168/123/75 h; V-atom counting MnO₂ + 2·V₂O₅ = 0.075/0.15/0.60/1.02/1.50 reproduces both claimed limits — still an inference)
- Direction: STATED (patent embodiments) — Mn + V ↑ → εr ↓ monotonic (5836 → 2156); TCC at 125 °C flatter (−25.6 → −11.6 %) [us11869721]. [verified 2026-12-09]
- Direction: STATED (single study, three parts) — A-site Ca vs Ea is non-monotonic: Ea highest at 2.8 mol% (1.45 eV at 400 V), lowest at 0 % (1.06 eV); n lowest at 2.8 % [hernandez-lopez-2018, Tables 3–4]. Confounded by different fit ranges. [verified 2026-12-09] (the paper attributes the MLCC-2 Ea excess to a compensating larger ln(A))
- Direction: NOT FOUND — any study that explains the 1.6 vs 2.6–2.8 eV E_k gap by dopant chemistry or re-oxidation. [liu-prb-2013] reports the two values for one maker's automotive and commercial parts and attributes nothing to chemistry. The difference is confounded with dielectric thickness (6.39 vs 2.49 µm) and grain size (0.377 vs 0.230 µm).
- Direction: NOT FOUND — Mg/RE ratio or Mn → E_k or n (no Ea-vs-ratio data read; [chun-2024-ceramint] mentions Ea only vs voltage).
- Direction: INFERRED (not encoded) — "vendor differences in E_k trace to dopant pairing and re-oxidation completeness" (wiki claim; no source read states it).

### Q3. A-site vs B-site Ca (and Ca content) → T_C, εr, HALT life

T_C:
- [dawson-2014], Introduction (citing Mitsui & Westphal 1961 and Sinclair & Attfield 1999): "Tc rises from 403K for undoped BaTiO3 to 410K for 8 mol% Ca concentration and then decreases up to the solid solution limit." Their empirical model gives "a peak at x=0.08 of 413 K and then a gradual decline". BCT solid-solution limit 24 mol%.
- [berenov-2016], Table 2 (ceramics, 1450 °C, grains 30–65 µm): Ba₀.₉Ca₀.₁TiO₃ 411 K, Ba₀.₇₈Ca₀.₂₂TiO₃ 397 K. Text (via WebFetch): "Ca doping on A-site results in first slight increase of TC with up to 8% Ca doping followed by a decrease" (the 8 % is cited, not measured).
- [he-2026-microstructures] (via WebFetch): BT 129 °C; A-site BCT: "the Tc increases slightly from 129 °C (BT) to 134 °C as the Ca concentration increases" (corrected 2026-12-09: was quoted as "rises slightly to 134 °C"; the x at which 134 °C is reached is not stated — series is x = 2, 4, 6 %, so most likely x = 6); B-site BaTi₀.₉₆Ca₀.₀₄O₃ "decreases sharply to 60 °C". B-site solubility "x~0.04". BTC6 63 °C (over the solubility limit; hexagonal phase).
- [park-1991] abstract (garbled digit): Ti-site Ca lowered T_C at about 20 °C per mol% (Sr = 0) and 16 °C per mol% (Sr = 0.08), within 2 mol% Ca. The "20" is reconstructed from "2$0^{\circ}C$". Ca addition decreased c/a and kept resistivity high after reducing firing.
- [jiang-2021] abstract: B-site Ca (x ≤ 0.05) improves low-temperature dielectric stability; no T_C numbers.
- DERIVED:
  - A-site, 0 → 8 mol%: (410−403)/8 = +0.9 K/mol% [dawson-2014]. [verified 2026-12-09]
  - A-site, 10 → 22 mol%: (397−411)/12 = −1.2 K/mol% [berenov-2016]. [unverifiable: PMC returned reCAPTCHA and nature.com a cookie redirect on 2026-12-09; values not re-read]
  - A-site, 0 → 6 mol%: (134−129)/6 = +0.8 °C/mol% [he-2026-microstructures] (corrected 2026-12-09: was "0 → 4 mol%: +1.25 °C/mol%"; the paper does not tie 134 °C to x = 4; +1.25 is an upper bound only if 134 °C were reached at 4 %).
  - B-site, 0 → 4 mol%: (60−129)/4 = −17 °C/mol% [he-2026-microstructures], consistent with [park-1991] ~16–20 °C/mol%. [verified 2026-12-09]

εr and DC bias:
- [hernandez-lopez-2018]: room-T capacitance "was similar for the three compositions" (~0.1 µF).
- [he-2026-microstructures]: BTC4 εr ≈ 2200 at RT, 1 kHz. DC-bias capacitance loss |α| at 30 kV/cm "decreasing from 60% (BT) to 15% (BTC4)".

HALT / degradation:
- [hernandez-lopez-2018] Table 2, 140 °C / 400 V: MLCC-1 (≈ 0 % Ca) 37 h, MLCC-2 (≈ 2.8 %) < 1 s, MLCC-3 (≈ 8.1 %) 3.5 h. The paper cites Nakamura et al.: time to failure rose with Ca up to 8 mol%, stayed constant to 12 mol%, then fell. It speculates on CaTiO₃ segregation.
- [yoon-2010-jmr] (SEMCO; abstract): Ba-site Ca x = 0–0.1 gave "no distinct difference" in degradation; lattice shrinkage "has little influence". Ti-site Ca y = 0–0.015: "an increase in y caused a significant resistance degradation in both coarse and fine-grained specimens". Conclusion: V_O from Ti-site acceptor Ca governs degradation.
- [sakabe-2002] (Murata; abstract): (Ba₁₋ₓCaₓ)ₘTiO₃, x = 0–0.10, m = 1.003–1.009, grains 0.2 µm. Failure time "remarkably improved with Ca doping"; Ca²⁺ on Ba sites and as acceptor on Ti sites.
- [nakamura-murata-mm17] (via WebFetch): partial Ca for Ba "enabled a significant improvement in reliability"; mechanism "surmised" as suppressed V_O electromigration through lattice shrinkage (150 °C, 20 kV/mm; no numbers).
- [he-2026-microstructures] Introduction: B-site Ca effect on reliability "remains a subject of debate". Early work reported B-site Ca "markedly reduces the activation energy".

Directions:
- Direction: STATED, non-monotonic — A-site Ca ↑ → T_C slight ↑ to ≈ 8 mol% (≈ +7 K), then ↓ [dawson-2014][berenov-2016]; DERIVED +0.8 to +0.9 K/mol% below 8 % (+1.25 only as an upper bound), −1.2 K/mol% at 10–22 %. [corrected 2026-12-09: was "+0.9 to +1.25 K/mol%"; dawson-2014 (403 → 410 K at 8 %) verified; he-2026 gives 129 → 134 °C over x = 2–6 % without naming the x; berenov-2016 unverifiable (PMC reCAPTCHA)]
- Direction: STATED — B-site Ca ↑ → T_C ↓ steeply: −17 °C/mol% (DERIVED from 129 → 60 °C at 4 %) [he-2026-microstructures], about −16 to −20 °C/mol% [park-1991, abstract]. [verified 2026-12-09]
- Direction: STATED — B-site Ca ↑ (to 4 %) → DC-bias capacitance loss ↓ (60 → 15 % at 30 kV/cm) [he-2026-microstructures]. [verified 2026-12-09] (the paper calls |α| the DC-bias stability coefficient, i.e. relative permittivity change under bias)
- Direction: STATED, non-monotonic (three parts, one study) — A-site Ca content → HALT life: 37 h (≈ 0 %) → < 1 s (2.8 %) → 3.5 h (8.1 %) [hernandez-lopez-2018]. [verified 2026-12-09]
- Direction: STATED, conflicting — A-site Ca → degradation: no distinct effect [yoon-2010-jmr] vs "significant improvement" [nakamura-murata-mm17][sakabe-2002]. [verified 2026-12-09]
- Direction: STATED, conflicting — Ti-site Ca ↑ → resistance degradation ↑ [yoon-2010-jmr] vs Ti-site acceptor Ca credited for longer life [sakabe-2002]. See Contradictions. [verified 2026-12-09]
- Direction: NOT FOUND — εr vs A-site Ca content with numbers.

### Q4. Fracture toughness (C0G vs X7R) → flex/bend capability

Measured toughness:
- [teverovsky-2011] slide 11 (indentation, one lot per row): X7R parts K1C 0.91–1.55 MPa·m^0.5; one C0G part (22 nF 50 V) 2.81 ± 0.32. Text: "X7R dielectrics had K1C values in the range from 0.9 to 1.55 MPa-m0.5, whereas capacitors with COG dielectric had a much larger value, 2.8 MPa-m0.5."
- [teverovsky-2011] slide 12 (TSD-350 solder-dip thermal shock, X7R lots): "No correlation between the probability of fracturing and hardness or fracture toughness." Slide 9: two 1825 X7R lots with K1C 1.16 vs 1.10 MPa·m^0.5 fractured 55 % vs 0 %.
- [teverovsky-2016-mech] Table III-2 / Fig. III-9 (IFT):
  - PME BX average 1.08 (n = 12, SD 0.20); PME BP (C0G) 1.46 (n = 2: 1.33, 1.59); BME X7R 0.95 (n = 6).
  - "As expected, on average, BP capacitors have higher Kc values, 1.46 MPa×m0.5, compared to BX capacitors. No statistically significant difference was found between PME and BME capacitors."
  - The same report's literature review: "Kc for X7R varied from 0.7 to 1.2 MPa×m0.5 and for NPO it was ~1.4 MPa×m0.5" (Freiman & Pohanka). AVX IFT: NPO 1.4–1.5, X7R 0.6–1.2, Z5U 0.85. Koripella (four-point bend, precracked): X7R and Z5U ~0.8 (no electrodes) / 1.0 (with electrodes); C0G 1.0 / 1.5.

Strength and the toughness-to-cracking statements:
- [teverovsky-2016-mech], flexural strength (MOR, 1812): BX 150–275 MPa vs BP 250–450 MPa; "The strength of BP capacitors was approximately two times greater than for BX capacitors."
- [teverovsky-2016-mech] p. ~43: "tougher materials that can resist crack extension would be more reliable".
- [teverovsky-2018] (raw note line 2323): "capacitors using materials with higher fracture toughness can better resist cracks' extension and would be more reliable." This is a general statement; no flex data are tied to Kc.

Bend data:
- [knowles-5mm] Section 3.1: field data show Class I C0G "seldom feature in 'cracking incidents'". Mean bend (sintered termination, ΔC > 10 %, 30 pcs per group, 0603–2220): "Class I C0G/NP0 (1B/CG) is typically 7mm while Class II dielectrics have a mean value of typically 4mm."
- [knowles-5mm] Section 4.2.2: "Class I C0G/NP0 (1B/CG) has close to double the mechanical strength of Class II X7R". The document attributes the difference to "mechanical strength" and never mentions fracture toughness.

Directions:
- Direction: STATED — dielectric class C0G vs X7R → bend capability: C0G ≈ 7 mm vs X7R ≈ 4 mm mean [knowles-5mm]; C0G seldom in field cracking incidents [knowles-5mm]. [verified 2026-12-09]
- Direction: STATED — C0G (BP/NP0) Kc > X7R (BX) Kc: averages 1.46 vs 1.08 (PME) and 0.95 (BME X7R) [teverovsky-2016-mech]; one C0G part 2.81 vs X7R 0.91–1.55 [teverovsky-2011]. [verified 2026-12-09]
- Direction: STATED — C0G flexural strength ≈ 2× X7R [teverovsky-2016-mech][knowles-5mm]. [verified 2026-12-09]
- Direction: STATED, qualitative only — higher Kc → better resistance to crack extension, "would be more reliable" [teverovsky-2018][teverovsky-2016-mech]. No bend or flex data linked to Kc. [verified 2026-12-09]
- Direction: STATED, null — Kc (and hardness) vs thermal-shock (TSD-350) fracture probability across X7R lots: no correlation [teverovsky-2011, slide 12]. [verified 2026-12-09] (the two lots are CDR35 0.1 µF 100 V, K1C 1.16 vs 1.10)
- Direction: NOT FOUND — a source that links fracture toughness itself (rather than strength) to flex/bend deflection. DERIVED ratios only, which are not a causal link: Kc ratio C0G/X7R ≈ 1.46/1.0 ≈ 1.4–1.5 [teverovsky-2016-mech], or 2.81/1.25 ≈ 2.2 [teverovsky-2011], vs bend ratio 7/4 = 1.75 [knowles-5mm]. INFERRED only; not for encoding.

### Q5. Dopant T_C slopes (direction and magnitude)

Sr (A-site):
- [berenov-2016] Table 2: Ba₀.₈Sr₀.₂ 343 K, Ba₀.₆₈Sr₀.₃₂ 304 K, Ba₀.₆₅Sr₀.₃₅ 294 K; "T_C decreases linearly with Sr doping." [dawson-2014]: "Tc decreases with increasing Sr2+ concentration".
- [jili-2024] (citing its ref. 24): Ba₀.₈Sr₀.₂TiO₃ ≈ 70 °C, Ba₀.₇Sr₀.₃TiO₃ ≈ 40 °C.
- DERIVED: (294−343)/15 = −3.27 K/mol% and (304−343)/12 = −3.25 K/mol% [berenov-2016]; (40−70)/10 = −3.0 °C/mol% [jili-2024]. [arithmetic verified 2026-12-09; berenov-2016 Table 2 values unverifiable (PMC reCAPTCHA, nature.com cookie redirect); jili-2024 values verified but are cited from its ref. 24, not measured]

Zr (B-site):
- [binhayeeniyi-2020] Table 1 (sol-gel, 1300 °C, grains 10–30 µm, 1 kHz Tm): x = 0 → 399 K, 0.01 → 392, 0.03 → 370, 0.05 → 353, 0.08 → 331.
- [li-2010-bjp] p. 354: "The Tc shifts to lower temperature while T2 shifts to higher temperature with the increase of Zr content". Transitions merge at x = 0.10. No T_C values in text. Pr max 9.0 µC/cm² at x = 0.05.
- DERIVED: (331−399)/8 = −8.5 K/mol%; 0 → 5 %: −9.2 K/mol% [binhayeeniyi-2020]. [verified 2026-12-09] (Table 1 Tm at 1 kHz: 399/392/370/353/331 K; sol-gel, 1300 °C, grains 10–30 µm)
- Snippet only (not verified): "4.1 °C per mol% of ZrO₂" for Ba(Ti₁₋ᵧZrᵧ)O₃, y ≤ 0.10, from an MLCC-oriented paper whose title and full text I could not confirm; ~10 °C/mol% in a BT-CaTiO₃ composite (ScienceDirect abstract snippet).

Sn (B-site):
- [ren-2017] Table 1 (1450 °C, 10–20 µm grains, 10 kHz): single C→R transition at 42 °C (x = 0.11), 13 °C (0.15), −36 °C (0.20). Quote via WebFetch: these compositions "display only one phase transition from the cubic phase to rhombohedra phase at 42, 13 and −36 °C, respectively."
- [song-2017] Fig. 1 caption (via WebFetch): "The Curie temperature of BTS-BCN is gradually decreased" as Sn rises from 0.01 to 0.08; the T-O peak moves up; εmax up to ~7110 at x = 0.08.
- [tan-2018-bts]: the Ba(Ti₀.₉₆Sn₀.₀₄)O₃ series exists, but T_C was not extracted.
- DERIVED: −7.25 °C/mol% (0.11 → 0.15) and −9.8 °C/mol% (0.15 → 0.20) [ren-2017]. Using an external BT T_C ≈ 120–125 °C (not from [ren-2017]): about −7 °C/mol% from 0 to 0.11. [arithmetic verified 2026-12-09; ren-2017 Table 1 unverifiable: PMC reCAPTCHA, nature.com cookie redirect]

Hf (B-site):
- [brault-2023] Section 3.2.4: BaHf₀.₀₅Ti₀.₉₅O₃ "Tc = 101 °C" (corrected 2026-12-09: this value is from extrapolating the inverse permittivity to zero (Curie–Weiss-type), on a 1500 °C / 4 h bulk pellet; the same section reports the permittivity peaks at 55 and 110 °C, the latter assigned to the tetragonal–cubic transition). The Introduction says T_C "is lowered with the doping rate".
- [peng-2026]: Hf⁴⁺ used to shift "the Curie point to near room temperature" (BaTi₀.₈Hf₀.₂O₃ host).
- DERIVED, cross-source: with an external BT T_C of 120–125 °C, the slope is about −2 to −3 °C/mol% using the 110 °C permittivity peak, or −4 to −5 °C/mol% using the 101 °C extrapolated value. One composition only; weak. (corrected 2026-12-09: was "about −4 to −5 °C/mol%", which mixed an extrapolated Tc with peak-defined T_C values)

Ca: see Q3.

Bi-based (Deluca, BiYbO₃):
- [deluca-2018] Experimental: batch formula Ba₁₋ₓBiₓTi₁₋ₓYbₓO₃ with x = 0, 0.005, 0.01, 0.02 (the paper never defines x explicitly; the Fig. 7 caption labels the x = 0.01 sample "1 mol% doped BiYbO3", so x is a mole fraction and x = 0.005 = 0.5 mol% — checked 2026-12-09). T_C (10 kHz): ~124, ~134, ~133, ~131 °C. Results: "the Curie temperature, TC, increases slightly from ∼124 °C for undoped BT to ∼134 °C for x = 0.005". La-Yb control (y = 0.01): T_C ~106 °C. T-O anomaly falls from ~12 °C to ~−18 °C (x = 0.005) and ~−37 °C (x = 0.01).
- DERIVED: +10 K at 0.5 mol% BiYbO₃ = +20 K/mol% at the first step, then −2.0 K/mol% from 0.5 to 2 mol% (134 → 131) (corrected 2026-12-09: was "−1.5 K/mol%"; −3 K over 1.5 mol% = −2.0). La-Yb at 1 mol%: −18 K.

NaNbO₃ (in BT-BMT):
- [muhammad-2022] Table 2, 0.5BT-(0.5−x)BMT-xNN: Tm ≈ 91 °C (x = 0.10), < 66 (0.15), < 28 (0.20), 0 (0.25), −40 °C (0.30). Fig. 5 text: Tm "drastically decreased from 91 to −40 °C, with an increase in x from 0.10 to 0.30."
- The X9R composition (x = 0.25) has Tm = 0 °C and εr ≈ 630 ±15 % from −70 to 220 °C.
- The BMT effect on T_C is not quantified; the Introduction gives only a general remark on Bi-based perovskites "broadening of Tc".
- DERIVED: (−40 − 91)/20 = −6.6 °C per mol% NN in this ternary. [verified 2026-12-09] (slope is for NN replacing BMT at fixed 0.5BT, not NN added to BT)

Pb:
- No primary source with (Ba,Pb)TiO₃ T_C values was read; PMC11339827 hit a reCAPTCHA. Snippets only: Tc "increases linearly" with Pb (2019 sol-gel abstract); (Ba₀.₃₅Pb₀.₆₅)TiO₃ 360 °C and (Ba₀.₂Pb₀.₈)TiO₃ 420 °C.
- DERIVED from snippet: +4.0 °C/mol% (65 → 80 % Pb). Not for encoding. [unverifiable: snippet only; arithmetic (420−360)/15 = +4.0 correct]

Grain size (context):
- [tan-2015-srep] Table 1: T_C rises slightly with grain size, e.g. 120.2 → 122.3 °C (CS, 1.3 → 32 µm) and 120.8 → 125.5 °C (SPS-nano, 0.6 → 9.6 µm).
- [zhao-2004-prb] (snippet): T_C falls as grain size drops from 1200 to 50 nm.

Directions:
- Direction: STATED + DERIVED — Sr ↑ → T_C ↓, −3.0 to −3.3 K/mol% [berenov-2016][jili-2024]. [verified 2026-12-09 in part: direction stated by dawson-2014 and jili-2024; −3.0 °C/mol% from jili-2024 rests on values it cites (ref. 24); berenov-2016 −3.25 to −3.27 unverifiable: PMC reCAPTCHA]
- Direction: STATED + DERIVED — Zr ↑ → T_C ↓, −8.5 to −9.2 K/mol% for x ≤ 0.08 in one sol-gel series [binhayeeniyi-2020]. The magnitude conflicts with the wiki's −4.1 (see Contradictions); a second primary source is needed. [verified 2026-12-09] (single source; see Contradictions with the wiki, item 2)
- Direction: STATED + DERIVED — Sn ↑ → T_C ↓, about −7 to −10 °C/mol% at x = 0.11–0.20 [ren-2017]; qualitative for 0.01–0.08 [song-2017]. [unverifiable 2026-12-09 for the ren-2017 numbers: PMC reCAPTCHA, nature.com cookie redirect. Direction verified in song-2017 (Fig. 1 caption). Magnitude corroborated by a different source: Ba0.9Sr0.1Ti1−xSnxO3, Tm 362/349/326/294 K at x = 0/0.02/0.05/0.10 (Zaitouni et al., arXiv:1905.08025, Table 3) = −6.8 K/mol%]
- Direction: STATED (direction) — Hf ↑ → T_C ↓ [brault-2023][peng-2026]; magnitude DERIVED only cross-source (about −2 to −3 °C/mol% from the 110 °C peak; −4 to −5 from the 101 °C extrapolated Tc). [corrected 2026-12-09: was "about −4 to −5 °C/mol%"; brault-2023 101 °C is an extrapolated Tc, the permittivity peak is at 110 °C; direction verified]
- Direction: STATED + DERIVED, non-monotonic — BiYbO₃ ↑ → T_C ↑ +10 K at 0.5 mol%, then slight ↓ to +7 K at 2 mol% (−2.0 K/mol% over 0.5 → 2 mol%) [deluca-2018]. T-O transition ↓ strongly. [verified 2026-12-09: x = 0.005 is 0.5 mol% (Fig. 7 caption "1 mol% doped BiYbO3" for x = 0.01); the derived falling-branch slope is corrected from −1.5 to −2.0 K/mol% in the findings]
- Direction: STATED — NaNbO₃ ↑ (in BT-BMT) → Tm ↓ (91 → −40 °C), εr ↓, X9R flatness via a broad relaxor peak, not via a high T_C [muhammad-2022]. [verified 2026-12-09] (solid solution 0.5BT–(0.5−x)BMT–xNN; εr(RT) 850 → 565; γ 1.32–1.54 "relaxor-like"; no Curie temperature above 100 °C reported for any composition)
- Direction: STATED (A-site Ca, non-monotonic) and STATED (B-site Ca, strong decrease) — see Q3. [see Q3 tags]
- Direction: NOT FOUND (primary) — Pb ↑ → T_C ↑ slope. Snippets only.

### Q6. Shell RE / core-shell mismatch → residual stress, domains → εr or aging

- [jeon-kang-2013-apl] abstract (OSTI): Dy-doped core/shell grains had a semi-coherent interface with many misfit dislocations and poor temperature stability, with a peak. Ho- and Er-doped grains had a coherent interface, few dislocations, and a broad, frequency-dispersive curve. "Coherency at the core/shell interface is critical to improve the temperature stability". The authors attribute this to coherency strain forming polar nano-regions in the shell. No lattice-misfit numbers were read.
- [jeon-2014-jac] Section 3 (end): reduced shell thickness "may also contribute to enhanced temperature stability by increasing the probability of maintaining coherency at the interface", citing ref. 29 = the APL paper.
- [jeon-kang-oxid] (snippet only): in Y-doped samples, raising the oxidation temperature raised the fraction of grains with ferroelectric domains in the shell from 18 to 54 %, lowered residual strain, and worsened dielectric-temperature behavior. Dy-doped samples stayed poor at all oxidation temperatures. The authors name residual strain as the prime factor.
- [sakabe-2002] abstract: fine-grained (0.2 µm) Ca-doped BT without core-shell showed high εr and stable temperature dependence, attributed to "interfacial stress due to the grain boundary".
- [yoon-2013-jmr] abstract: "The increase of Dy concentration significantly decreased the aging rate". Increasing Dy caused "a disappearance of the thermally stimulated depolarization current peak associated with the defect dipole of Mn, which was observed in low Dy-concentration specimens". Mechanism: Dy "decreases the concentration of the defect dipoles". This route is defect dipoles, not stress.
- [teverovsky-2011] slide 10: X7R CTE across plates (12.4 ppm/K) is about 10 % above CTE along the plates (9.6 ppm/K) (note 2026-12-09: the slide says "~10% greater", but its own averages give 12.4/9.6 = 1.29, i.e. ~29 %; internal inconsistency in the source), "likely due to built-in compressive stresses". This is chip-level anisotropy, not core-shell.

Directions:
- Direction: STATED (abstract) — RE species → interface coherency: Dy semi-coherent with misfit dislocations; Ho, Er coherent. Coherency strain → PNRs in shell → better εr(T) stability [jeon-kang-2013-apl]. [verified 2026-12-09] (OSTI abstract only)
- Direction: STATED (snippet only, not encodable) — oxidation temperature ↑ → residual strain ↓ → more shell domains → worse temperature stability (Y-doped) [jeon-kang-oxid]. [unverifiable: snippet only; KAIST page did not render]
- Direction: STATED (abstract) — Dy content ↑ (Dy-Mn co-doped) → aging rate ↓, via fewer Mn defect dipoles [yoon-2013-jmr]. No numbers read. [verified 2026-12-09] (abstract; no numbers)
- Direction: STATED (abstract, qualitative) — GB interfacial stress → high εr and stable TCC in fine-grain Ca-doped BT [sakabe-2002]. [verified 2026-12-09] (abstract: high εr and stable TCC "provided by interfacial stress due to the grain boundary", no core–shell)
- Direction: NOT FOUND — core-shell CTE mismatch → residual stress (any number). Shell RE concentration → aging rate via stress. Residual stress → εr with numbers.

### Q7. Compositional grading (staggered T_C) and polarization vs grain size

Graded stacks:
- [song-2017] (BTS-BCN, Sn 0.01–0.08; "two layers of eight compositions… consecutively stacked up (total 48 layers)"; ~40 µm layers, 50–200 nm grains).
  - Maximum C 348 nF near 25 °C; tan δ < 2.5 % over −55 to 125 °C; tunability ~70 % at 50 kV/cm.
  - Grading "resulted in generation of internal bias field" (no magnitude).
  - No ΔC% over temperature and no single-composition control were reported (via WebFetch).
- [jili-2024] (BaₓSr₁₋ₓTiO₃, x = 0.5/0.6/0.7/0.8, two layers each, ~30 µm, Pt electrodes).
  - Graded stack: εr ≈ 1270 (abstract; ~1200 in Section 3), ΔC/C₂₅ = 11.7 % (Table 4; range not clearly stated). No Curie peak above 25 °C.
  - Tunability at 100 kV/cm: 68.85 % (graded) vs 57.49 % (x = 0.5) and 85.48 % (x = 0.8).
  - At 15 kV/cm the graded part stays at 20–28 % over 30–100(110) °C, vs 3–11 % for x = 0.5.
  - The paper states T_C = 360x + 40 °C, which does not match its own quoted values. Internal inconsistency.

Polarization vs grain size:
- [tan-2018-bts] (Ba(Ti₀.₉₆Sn₀.₀₄)O₃, conventional sintering): "The values of Pmax and Pr of BTS1160 (average grain size 0.8µm) are 20.4 μC/cm2 and 7.9 μC/cm2, respectively." From 0.8 to 12.5 µm, "Pmax slightly increases from 20.4 μC/cm2 to 21.3 μC/cm2, and Pr sharply increases to 14.5 μC/cm2". In the same series, permittivity in ferroelectric phases "increases with decreasing the average grain size down to 0.8μm".
- [tan-2015-srep] (pure BT; numbers only in Fig. 3):
  - CS ceramics: "both Pmax and Pr decrease with increasing grain size".
  - SPS-micro: Pr "slightly increases and gradually saturates for grain sizes larger than 2 mm [µm]; meanwhile it dramatically decreases when the grain size is below 2 mm [µm]".
  - SPS-nano: Pr "dramatically increases for grain sizes larger than 4.5 mm [µm]".
  - εr peaks near 1 µm (5800 at 0.9 µm for SPS-nano, Table 1). The "mm" is an OCR rendering of µm in the raw note.
- [li-2010-bjp]: Pr vs Zr content peaks at 9.0 µC/cm² at x = 0.05 (composition, not grain size).
- [zhao-2004-prb] (snippet): tetragonality, transition heat, T_C and εr all fall as grain size goes from 1200 to 50 nm.

Directions:
- Direction: STATED (qualitative) — compositional grading (staggered T_C) → internal bias field [song-2017]. Graded BST → flatter tunability vs temperature than single x = 0.5 (20–28 % vs 3–11 % at 15 kV/cm) [jili-2024]. [corrected 2026-12-09: dropped "and broadened εr(T)" for song-2017, which reports no ε(T) or ΔC(T) for the graded MLCC (only C max 348 nF near 25 °C and tan δ < 2.5 % over −55 to 125 °C); jili-2024 part verified]
- Direction: NOT FOUND — a numerical TCC comparison of a graded vs ungraded MLCC of the same chemistry.
- Direction: STATED with numbers — grain size ↑ (0.8 → 12.5 µm, BTS4) → Pr ↑ (7.9 → 14.5 µC/cm²), Pmax ≈ flat (20.4 → 21.3) [tan-2018-bts]. [verified 2026-12-09]
- Direction: STATED, process-dependent — pure BT Pr vs grain size: decreases with grain size in CS ceramics, increases in SPS ceramics [tan-2015-srep]. No single direction can be encoded without the processing route. [verified 2026-12-09]
- Direction: NOT FOUND — spontaneous polarization Ps (as opposed to Pmax or Pr) vs grain size in ceramics with numbers.

## Parameter ranges

| parameter | value / range | conditions | source | status |
|---|---|---|---|---|
| Y in shell (TEM-EDS) | ≈ 2.5 at%; core ≈ 0 | (Mg,Y)-BT, 1300–1350 °C wet H₂ | [jeon-2014-jac] | stated |
| Optimum shell thickness | ≈ r_core/3; core vol ≈ 38 % best; shell ≤ 2/3 grain vol | same | [jeon-2014-jac] | stated |
| Shell fraction at t = r_c/3 | 0.578 | geometry | — | derived |
| Ho saturation in shell | < 0.5–1 atom% of batch | X5R-type, 0.5 MgO | [chazono-2004] | stated (author estimate) |
| Ho for HALT benefit | life = 0 at ≤ 0.1 atom%; best ≥ 0.8 atom% | 150 °C, 18 V/µm | [chazono-2004] | stated |
| Shell εr peak position vs Ho | −40 °C (0 Ho) → 50–60 °C (x ≥ 0.5); core peak 125 °C | same | [chazono-2004] | stated |
| RE/Mg (patent) | ≥ 15 claimed; MTTF 56 → 139 h for 10 → 20 | 150 °C, 42 V/µm, 2 µm, 3216 | [us11869721] | stated (embodiment) |
| Mn + V (V-atom basis) | 0.15–1.02 mol claimed; MTTF optimum ≈ 0.6 mol (168 h) | same | [us11869721] | stated; basis inferred |
| Dy/Mg | 1 → 10 gives MTTF × > 280 | automotive prototypes | [chun-2024-ceramint] | snippet |
| E_k, automotive BME A | 2.590 (table) / 2.81 (fig.) / 2.575 (my fit) eV | 0.47 µF 50 V 0805, 6.39 µm | [liu-prb-2013] | stated / derived |
| E_k, commercial BME B | 1.623 (table) / 1.614 (fig. and my fit) eV | 4.7 µF 16 V 0805, 2.49 µm | [liu-prb-2013] | stated / derived |
| Ea vs A-site Ca (400 V) | 1.06 / 1.45 / 1.25 eV at 0 / 2.8 / 8.1 mol% | Y-X7R, 7.5 µm | [hernandez-lopez-2018] | stated |
| n vs A-site Ca (all conditions) | 4.46 / 3.26 / 5.02 | same | [hernandez-lopez-2018] | stated |
| HALT life vs A-site Ca | 37 h / < 1 s / 3.5 h | 140 °C, 400 V | [hernandez-lopez-2018] | stated |
| dT_C/dx A-site Ca | +0.8 to +0.9 K/mol% (≤ 8 %) (corrected 2026-12-09: was "+0.9 to +1.25"); −1.2 K/mol% (10–22 %, berenov-2016, unverifiable) | ceramics | [dawson-2014][berenov-2016][he-2026-microstructures] | derived |
| dT_C/dx B-site Ca | −17 °C/mol% (0–4 %); ≈ −16 to −20 (abstract) | B-site solubility ≈ 4 % | [he-2026-microstructures][park-1991] | derived / stated |
| dT_C/dx Sr | −3.0 to −3.3 K/mol% | 20–35 % Sr | [berenov-2016][jili-2024] | derived |
| dT_C/dx Zr | −8.5 to −9.2 K/mol% | x ≤ 0.08, sol-gel | [binhayeeniyi-2020] | derived |
| dT_C/dx Sn | −7.3 to −9.8 °C/mol% | x = 0.11–0.20 (C-R transition) | [ren-2017] | derived |
| T_C BaHf₀.₀₅Ti₀.₉₅O₃ | 101 °C (extrapolated); ε peak 110 °C (corrected 2026-12-09: definition added) | sol-gel powder, bulk pellet 1500 °C | [brault-2023] | stated |
| ΔT_C BiYbO₃ | +10 K at 0.5 mol%; +7 K at 2 mol% (x is mole fraction, checked 2026-12-09) | 1300 °C, 2 h | [deluca-2018] | stated |
| dTm/dx NaNbO₃ (BT-BMT-NN) | −6.6 °C/mol% (91 → −40 °C, x 0.10 → 0.30) | 0.5BT base | [muhammad-2022] | derived |
| Kc X7R / BX | 0.7–1.55 MPa·m^0.5 (avg 0.95 BME, 1.08 PME) | IFT | [teverovsky-2011][teverovsky-2016-mech] | stated |
| Kc C0G / BP / NPO | 1.33–1.59 (avg 1.46, n = 2); 1.4–1.5 (lit.); 2.81 (one part) | IFT | [teverovsky-2016-mech][teverovsky-2011] | stated |
| MOR 1812 | BX 150–275 MPa; BP 250–450 MPa | 3/4-point bend | [teverovsky-2016-mech] | stated |
| Mean bend to ΔC > 10 % | C0G ≈ 7 mm; X7R ≈ 4 mm | sintered termination, 0603–2220, 90 mm span | [knowles-5mm] | stated |
| Pr, BTS4 | 7.9 → 14.5 µC/cm² for 0.8 → 12.5 µm | conventional sintering | [tan-2018-bts] | stated |
| B-site Ca DC bias | |ΔC| 60 % (BT) → 15 % (4 % Ca) at 30 kV/cm | ceramics | [he-2026-microstructures] | stated |

## Contradictions

Between sources:
1. **Shell εr-peak direction with RE.** [jeon-2014-jac]: Tm moves down with a thicker high-Y shell, and "Tm decreases with increased Y doping". [chazono-2004]: the shell peak moves up (−40 → 50–60 °C) as Ho rises to 0.5 atom%, explained by Ho (A-site donor) cancelling V_O from Mg. The systems differ (Mg 0.5 % co-doping vs Y-Mg-SiO₂ at 2–4 mol%). Both kept. [verified 2026-12-09]
2. **Shell fraction vs stability and IR.** [jeon-2014-jac]: less shell (down to an optimum) gives better TCC. [tan-2024-apa] (snippet): a higher shell proportion in Dy-doped samples helped stability and IR degradation. The snippet is not enough to judge. [unverifiable: tan-2024-apa side is snippet only]
3. **Effect of A-site Ca on degradation.** [verified 2026-12-09]
   - [yoon-2010-jmr]: no distinct effect for 0–10 % Ba-site Ca; lattice shrinkage of little influence.
   - [nakamura-murata-mm17] and [sakabe-2002] (Murata): Ca substitution "significantly"/"remarkably" improved reliability, surmised via lattice shrinkage.
   - [hernandez-lopez-2018]: strongly non-monotonic life with Ca.
4. **Ti-site Ca.** [yoon-2010-jmr]: Ti-site Ca accelerates resistance degradation. [sakabe-2002]: Ti-site acceptor Ca contributes to the improved life. [he-2026-microstructures] calls it "a subject of debate". [verified 2026-12-09]
5. **Internal inconsistency in [hernandez-lopez-2018].** The conclusion says Ca "reduces the activation energy", but Table 3 shows the Ca-free part with the lowest Ea (1.06 vs 1.45 / 1.25 eV at 400 V). Fit ranges also differ (MLCC-2 at 20–70 °C). The conclusions give 36 h, Table 2 gives 37 h. [verified 2026-12-09] (the paper does discuss the compensating ln(A), so the conflict is partly acknowledged; 36 h in Conclusions vs 37 h in Table 2 confirmed)
6. **Internal inconsistency in [liu-prb-2013] for BME A E_k.** Table VI gives 2.590 eV; the Fig. 4 fit line converts to 2.81 eV; a least-squares fit of the Table III MTTF values gives 2.575 eV (derived). BME B is consistent at 1.61–1.62 eV. [verified 2026-12-09] (new 2026-12-09: Table VI's own K values imply 2.575 eV for A, not the 2.590 printed; the Fig. 4 line for A does not pass through the Table III points — residual 0.37 at 428 K)
7. **C0G fracture toughness.** [teverovsky-2011]: 2.81 MPa·m^0.5 (one 22 nF part). [teverovsky-2016-mech]: PME BP 1.33/1.59, and literature NPO 1.4–1.5 by IFT or ~1.0–1.5 by Koripella's bend method. The 2.8 value is an outlier from one part. [verified 2026-12-09]
8. **Zr slope.** [binhayeeniyi-2020] data give −8.5 to −9.2 K/mol%. An unverified snippet gives 4.1 °C/mol% (MLCC paper) and another about 10 °C/mol% (BT-CT composite). Unresolved; the processing route (sol-gel vs solid state), the T_C definition (Tm at 1 kHz) and grain size differ. [verified 2026-12-09 for binhayeeniyi-2020; the 4.1 and ~10 °C/mol% snippets remain unverifiable]
9. **[jili-2024] internal.** Its T_C formula does not match its own quoted BST T_C values; εr is quoted as 1270 and ~1200. [verified 2026-12-09] (the formula is cited to its ref. 2, a BST thin-film paper)

With the existing wiki (line numbers as of 2026-12-09):
1. `wiki/concepts/class-specific-tc-engineering.md:65, 82, 94, 131, 136` and `wiki/sources/deluca-2018-biybo3-batio3-doping.md:22, 29, 33, 40, 46`. These state BiYbO₃ at "0.005 mol%" and a slope of "+2000" °C/mol%. [deluca-2018] uses x = 0.005 as a mole fraction in Ba₁₋ₓBiₓTi₁₋ₓYbₓO₃, i.e. 0.5 mol% (captions say "1 mol% BiYbO3" for x = 0.01). The slope is ≈ +20 K/mol% (derived), not +2000. The "~1000× leverage" (line 136) does not hold. [verified 2026-12-09] (wiki lines read; deluca-2018 Fig. 7 caption makes x = 0.01 "1 mol%")
2. `wiki/concepts/class-specific-tc-engineering.md:72, 126` (Zr −4.1 °C/mol% "canonical"), `:73, 127` (Sn "similar to Zr", −4.0) and `:128` (Hf −3.5). [corrected 2026-12-09: Zr conflict verified (binhayeeniyi-2020); Sn conflict holds on a substitute source; Hf conflict rejected — the source is consistent with −3.5]
   - Zr: [binhayeeniyi-2020] gives about −8.5 to −9.2 K/mol%.
   - Sn: [ren-2017] gives about −7 to −10 °C/mol% (unverifiable 2026-12-09: blocked); a different source, Zaitouni et al. arXiv:1905.08025 (Ba0.9Sr0.1Ti1−xSnxO3), gives −6.8 K/mol%, so the wiki's "~ −4.0" is still too small (corrected 2026-12-09: was "faster than either Zr value", which is not true against −8.5 to −9.2 for Zr).
   - Hf: one point, about −2 to −3 from the 110 °C ε peak, or −4 to −5 from the extrapolated 101 °C; this does not contradict the wiki −3.5 (corrected 2026-12-09: was "about −4 to −5 (derived cross-source)").
   - The wiki cites "BZT canonical literature" with no specific source.
3. `wiki/concepts/class-specific-tc-engineering.md:63, 129`. These say A-site Ca is "≈ neutral" and "~ −0.5 (small)" at low %. [dawson-2014], [berenov-2016] and [he-2026-microstructures] say T_C rises slightly (+0.8 to +0.9 K/mol%) up to about 8 mol%, then falls. The wiki has no B-site Ca row; B-site Ca is about −17 °C/mol%. [corrected 2026-12-09: magnitude was "+0.9 to +1.25"; conflict confirmed with dawson-2014 and he-2026; berenov-2016 unverifiable]
4. `wiki/concepts/x8r-x8l-x9r-high-temperature-dielectrics.md:38`. It says NaNbO₃ "shifts Curie up". [muhammad-2022] measures Tm falling from 91 to −40 °C as NN rises from 10 to 30 %. Related lines that conflict with the measured Tm = 0 °C at the X9R composition (x = 0.25): [verified 2026-12-09 and strengthened: see Verification 2a — BT–NN solid solution lowers T_C (Dean et al. 2016, 1 % NN → peak ≈ 100 °C vs BT 125 °C); in an NN–Gd X8R core–shell ceramic NN lowers the shell T_C (Zhao et al. 2024); only a patent on unreacted two-phase BT + NN composites asserts a higher Curie peak, with no measured T_C]
   - `wiki/concepts/class-specific-tc-engineering.md:110` (X9R T_C target "~180 °C" for BT-BMT-NN). [verified 2026-12-09] (muhammad-2022 reports no T_C, only Tm = 0 °C at x = 0.25)
   - `wiki/sources/x9r-batio3-bimg-nanbo3-2022.md:71` ("engineered up to ~200 °C"). [verified 2026-12-09]
5. `wiki/concepts/x8r-x8l-x9r-high-temperature-dielectrics.md:23, 42` (X8R as "Sr/Zr-shifted" BaTiO₃, "Sr-Zr substitution to lower the bulk Curie a bit") and `wiki/concepts/x7r-dielectric.md:36, 64` (Zr/Sr shift T_C, broadened peak "~75–100 °C in modern X7R"). [verified 2026-12-09]
   - These conflict with the same page's own lines 36 and 40 (Zr, Sr lower T_C, "wrong direction").
   - They conflict with the correction already at `wiki/concepts/curie-temperature.md:49`.
   - They conflict with [chazono-2004]: the core peak stays at ~125 °C for all Ho levels in an X5R-type BME formulation.
   - Wiki-internal conflict plus source evidence; no source read supports Zr/Sr in X7R/X8R to shift T_C.
6. E_k "2.8 eV" appears at: [corrected 2026-12-09: all six wiki locations confirmed; one line number fixed (nasa source page :46 → :45); Table VI 2.590 and "same manufacturer" confirmed]
   - `wiki/concepts/x7r-dielectric.md:67`
   - `wiki/concepts/defect-chemistry-batio3.md:85`
   - `wiki/concepts/prokopowicz-vaskas-equation.md:27`
   - `wiki/concepts/re-oxidation-anneal.md:41`
   - `wiki/concepts/accelerated-life-testing-mlcc.md:60`
   - `wiki/sources/nasa-time-dependent-ir-2013-prb.md:49, 69`

   It follows the Fig. 4 fit line; the paper's Table VI says 2.590 eV (see source contradiction 6). Other problems at these lines: [verified 2026-12-09]
   - `defect-chemistry-batio3.md:85` calls it a "vendor" difference traced to "dopant pairing and re-oxidation completeness". The source says both parts are "from the same manufacturer" and gives no chemistry; the parts also differ in d (6.39 vs 2.49 µm) and grain size. [verified 2026-12-09] (raw note line 96: "from the same manufacturer")
   - `wiki/sources/nasa-time-dependent-ir-2013-prb.md:45` (corrected 2026-12-09: was ":46") describes both parts as "0.47 µF / 50 V / 0805". BME B is 4.7 µF 16 V (raw note line 111). [verified 2026-12-09]
   - Same page, line 50, puts "50.5 h at 165 °C". Table III gives 50.50 h at 428 K = 155 °C and 16.63 h at 438 K = 165 °C. [verified 2026-12-09] (Table III and the text: 16.63 h = 998.04 min at 165 °C / 72 V)
7. `wiki/concepts/core-shell-batio3.md:57` ("Mg / RE molar ratio: typically 0.5–2.0 (acceptor-rich side)") and `wiki/concepts/dopant-site-occupancy-batio3.md:56` ("Mg/RE … typically 1–2"). [us11869721] claims RE/Mg ≥ 15 (Mg/RE ≤ 0.067) with MTTF rising with RE/Mg. [chun-2024-ceramint] (snippet) reports MTTF ×280 from Dy/Mg 1 to 10. Neither source read supports an acceptor-rich "sweet spot" (`core-shell-batio3.md:43`). [verified 2026-12-09] (definition checked: claim 6 is at% RE / at% Mg and the tables use Dy atoms / Mg atoms, the same basis as an elemental Mg/RE molar ratio; RE/Mg ≥ 15 is Mg/RE ≤ 0.067. Caveat: patent embodiments for one 2 µm X7S design; Mg = 0 samples also appear, so this shows the wiki's "typical" range is not universal rather than that industry uses ≥ 15)
8. `wiki/concepts/core-shell-batio3.md:33, 63` (the shell "smooths the Curie peak", flat εr(T) from the shell) gives no limit. [jeon-2014-jac] shows the relation is non-monotonic: beyond about r_core/3 shell thickness, or with the shell above 2/3 of grain volume, TCC gets worse. [verified 2026-12-09]
9. `wiki/concepts/core-shell-batio3.md:56` ("RE in shell ~3–10 mol%"). [jeon-2014-jac] measures Y ≈ 2.5 at% in the shell. [chazono-2004] estimates Ho saturation in the shell below 1 atom%. The bases (at% of what, mol% of what) are not clearly comparable; flagged, not resolved. [verified 2026-12-09] (both values re-read; bases still not comparable)
10. `wiki/concepts/board-flex-cracking-mlcc.md:22` (C0G ≈ 2.8 MPa·m^½). This comes from a single part [teverovsky-2011]; [teverovsky-2016-mech] gives 1.33–1.59 for C0G/BP (avg 1.46). The wiki line also does not note the null result: no correlation between Kc and thermal-shock fracture across X7R lots. [verified 2026-12-09] (wiki cites dr-04, whose line 63 takes 2.8 from teverovsky-2011; dr-04 line 149 does record the null result)
11. `wiki/sources/hernandez-lopez-2018-kemet-x7r-halt.md:47` ("modest T_C reduction" from A-site Ca). The paper reports no T_C, and A-site Ca slightly raises T_C up to 8 % [dawson-2014][berenov-2016]. Line 65 gives mechanisms ("oxygen-vacancy clustering", "re-stabilize via a different defect-compensation mechanism") that the paper text read here does not state; it only speculates on CaTiO₃ segregation. [verified 2026-12-09] (paper reports no T_C; the CaTiO₃ remark is a speculation about the Nakamura Ea trend)
12. `wiki/concepts/curie-temperature.md:40` ("heavy rare-earth doping flattens and shifts the Curie peak laterally — the basis of X8R"). The sources read give conflicting directions for RE on the shell peak (see source contradiction 1). Heavy Gd (~20 at%) shifts the Curie point down [nakamura-murata-mm17]. None of these sources shows RE raising the core T_C for X8R. [verified 2026-12-09]

## Still open

- Q1: shell RE or shell fraction → DC-bias derating with numbers. Searched "core-shell shell fraction DC bias", "defect-engineered core-shell DC bias" (2026 ScienceDirect paper, paywalled, not read). He 2022 and Hwang 2024 (already in wiki) were not re-read. Chazono HALT life values exist only in Fig. 6.
- Q2: no source explains the E_k gap (1.6 vs 2.6–2.8 eV) by dopant or re-oxidation chemistry. No data on Mg/RE or Mn → E_k or n. Searched "Mn content activation energy degradation BaTiO3 MLCC", "Mg/rare-earth ratio HALT activation energy", "rare earth Dy Ho Y comparison activation energy". Okino et al. JJAP 1994 (small-radius RE → longer HALT life, cited by [chazono-2004]) was not accessible. Full text of [chun-2024-ceramint] was blocked.
- Q3: Nakamura et al. (Ca up to 8 mol% raises TTF; cited by [hernandez-lopez-2018] and the Murata page; JJAP 1999) was not read. Zhuang, Harmer, Smyth, Newnham, *Mater. Res. Bull.* 22:1329 (1987, octahedral Ca and T_C) gave title only. The [park-1991] slope digit needs the PDF.
- Q4: no source links fracture toughness itself to flex deflection. Searched vendor app notes (KEMET, TDK, Murata, AVX, Knowles). Knowles uses "mechanical strength". Koripella 1991 (IEEE CHMT 14:718) was not read directly. Wereszczak 1998 was not read.
- Q5:
  - Zr needs a second primary source (Hennings et al. 1982 JACerS; Kuang et al. 2009 Scripta, 0 ≤ x ≤ 0.12, title only; HAL hal-01215795 blocked; ias.ac.in Pramana 403; RSC d3ra07576a 403).
  - Pb: no primary T_C data read (PMC11339827 reCAPTCHA; UiTM "minimum Pb addition" timeout).
  - Hf: only one composition read (RSC c6ra27628h 403).
  - BiScO₃ and BMT alone: not found.
- Q6: core-shell CTE mismatch or residual stress numbers not found. Searched "residual strain core/shell grains BaTiO3", "coherency strain Dy Ho Er misfit". The KAIST full texts of [jeon-kang-2013-apl] and [jeon-kang-oxid] did not render. The Yoon 2013 aging numbers are not in the abstract.
- Q7: no numerical graded-vs-ungraded TCC comparison found. Ps (as opposed to Pr, Pmax) vs grain size not found. Zhao 2004 PRB full text blocked (iris.cnr.it 403). The JAC 2026 Y/Mg/Mn gradient core-shell PDF (sciopen 10.26599/JAC.2026.9221319) exceeded the fetch size limit.

## Verification (2026-12-09)

Fact-check of every `Direction: STATED/DERIVED` line, the DERIVED arithmetic and every Contradictions entry, against the original sources. WebFetch only. PDFs were re-read with `pdftotext` from the raw server bytes that WebFetch saved (Jeon 2014, Chazono 2004, Dawson 2014, Li 2010, Teverovsky 2011 and 2016, Knowles, Tan 2018). PMC returned a reCAPTCHA and nature.com a cookie redirect for Berenov 2016 and Ren 2017 on this date; these were not worked around. Hernández-López, Brault and Jili were read on PMC or on the publisher's own MDPI page.

### Counts

| result | Direction / DERIVED lines | source contradictions (9) | wiki contradictions (12) | total |
|---|---|---|---|---|
| verified | 37 (4 only in part: Q1 thicker-shell line, Q2 RE/Mg line, Sr DERIVED line, Sr Direction line) | 8 | 9 | 54 |
| corrected | 7 | 0 | 3 | 10 |
| rejected | 0 | 0 | 1 sub-claim (Hf, in wiki item 2) | 1 |
| unverifiable | 5 (Berenov A-site Ca value, Ren Sn DERIVED, Ren Sn Direction, Pb snippet, Jeon–Kang oxidation snippet) | 1 (item 2, Tan 2024 snippet) | 0 | 6 |

### Corrections and rejections

- Q1 Direction (Ho / RE line): "RE 1 → 2 (patent units)" becomes Dy₂O₃ 1 → 2 per 100 mol BT, i.e. Dy 2 → 4 mol. Claim 9 (RE 1.5–4.0 mol) and the RE/Mg arithmetic (2×Dy₂O₃/MgCO₃) fix the basis. The patent finding is corrected to match.
- Q2 finding: the Hernández-López fit ranges were wrong ("others at 90–200 °C"). Exact ranges are now given, and the paper's own ln(A) compensation argument is noted.
- Q3 finding: the He 2026 quote was not verbatim and was tied to x = 4 %. The paper gives 129 → 134 °C "as the Ca concentration increases" over x = 2–6 %. The A-site slope becomes +0.8 to +0.9 K/mol% (Direction line, parameter table and wiki item 3). +1.25 K/mol% is an upper bound only.
- Q5 BiYbO₃ DERIVED: the falling branch is −2.0 K/mol%, not −1.5. (134 → 131 °C is −3 K over 1.5 mol%.)
- Q5 Hf: Brault's 101 °C is an extrapolated inverse-permittivity Tc; the permittivity peak is at 110 °C. The slope becomes −2 to −3 K/mol% from the peak (−4 to −5 from the extrapolation). The "Hf faster than wiki −3.5" part of wiki item 2 is rejected.
- Q7 Direction: "broadened εr(T)" is removed from the Song 2017 claim. The paper reports no ε(T) or ΔC(T) for the graded MLCC.
- Wiki item 2, Sn: "faster than either Zr value" is false against Zr −8.5 to −9.2. The Ren numbers are unverifiable (blocked). A substitute source (Zaitouni et al., arXiv:1905.08025, Ba0.9Sr0.1Ti1−xSnxO3) gives −6.8 K/mol%, so the wiki's ~−4.0 is still too small.
- Wiki item 6: the NASA source page line is :45, not :46. Everything else in item 6 is confirmed.

### Checks 2a–2e

- **2a NaNbO₃.**
  - (i) Solid solution: NN lowers T_C. In Dean, Foeller, Reaney, Sinclair, *J. Mater. Chem. A* 2016 (doi 10.1039/C5TA09573E), 1 % NNBT has its permittivity peak at 100 °C, "due to a decrease in Tc associated with Na- and Nb-doping", vs BT 125 °C. 2.5 % NNBT has only a broad maximum at 60 °C. In muhammad-2022 (BT–BMT–NN, NN replacing BMT), Tm falls from 91 to −40 °C and no composition has a Curie temperature above 100 °C.
  - (ii) X8R core–shell: Zhao, Bai, Li, Ji, *Crystals* 14:488 (2024), BT–xNN–Gd₂O₃, meets X8R at 5 mol% NN + 0.20 mol% Gd₂O₃. NN "can significantly reduce the Curie temperature of the shell phase". The high-T peak sits near 135 °C at 4–6 mol% NN, and no undoped-BT baseline is reported. Dean 2016 uses an NN-doped shell, which has a lower T_C, around an undoped BT core.
  - Killeen, Dean, Sinclair et al., *APL* 128:032902 (2026), get X8R from an NN-rich relaxor filler (Tmax −135 °C) plus a BCT matrix. They say the gain is a broader peak, "as opposed to an increase in Tc".
  - The only "raise" support is patent US9023748B2 (Holy Stone, 2012 priority). It covers an unreacted two-phase BT + NaNbO₃ composite, states that "the temperature of Curie peak will shift to the higher temperature", and reports no measured T_C.
  - **Verdict:** "NaNbO₃ raises T_C for X8R" is wrong for solid solutions and for NN-doped core–shell X8R. It is at most undetermined for two-phase composites (one patent assertion, no data).
  - The 2026-12-08 wording in `wiki/concepts/cubic-tetragonal-transition.md:55` and `wiki/comparisons/dielectric-class-comparison.md:45, 105` ("Bi-based or NaNbO₃ additions raise T_C") is half right. The Bi part is supported (BiYbO₃ +10 K at 0.5 mol%). NaNbO₃ should be listed as a shell-T_C-lowering peak broadener, as `class-specific-tc-engineering.md:47` already does.
- **2b BiYbO₃:** confirmed. x = 0.005 is a mole fraction, 0.5 mol%: the paper does not define x, but its Fig. 7 caption calls x = 0.01 "1 mol% doped BiYbO3". The first-step slope is +20 K/mol%, not +2000. The "~1000× leverage" claim fails.
- **2c slopes:**
  - Zr: −8.5 K/mol% (x ≤ 0.08), −9.2 K/mol% (x ≤ 0.05). Binhayeeniyi 2020 Table 1 (sol-gel, 1 kHz Tm), verified.
  - Sn: about −7 K/mol%, from the substitute source (x ≤ 0.10, 10 % Sr base). Ren is blocked.
  - Sr: −3.0 °C/mol% (x_Sr 0.2–0.3), from Jili's cited values. Direction confirmed by Dawson. Berenov's −3.25 is blocked.
  - B-site Ca: −17 °C/mol% (≤ 4 %, the solubility limit; He 2026) and ~−20/−16 °C/mol% (≤ 2 %; Park 1991 abstract), verified.
  - A-site Ca: +0.9 K/mol% to 8 % (Dawson, citing older work), +0.8 (He, x ≤ 6 %), verified. The decline above 8 % rests on Dawson's model and statement; Berenov is blocked.
- **2d E_k:**
  - Table VI prints 2.590 eV for BME A, but its own K values imply 2.575 eV. A least-squares fit of Table III also gives 2.575 eV.
  - The Fig. 4 line (slope 32.616 → 2.81 eV) does not fit the Table III points: residual 0.37 in ln(1/MTTF) at 428 K.
  - BME B is consistent at 1.61–1.62 eV.
  - Both parts are "from the same manufacturer" (raw note line 96), so "vendor differences" in the wiki is wrong.
  - Use 2.58–2.59 eV, not 2.8.
- **2e RE/Mg:** the patent ratio is atoms of RE over atoms of Mg. Claim 6 is at%/at%, and the tables give 2×Dy₂O₃/MgCO₃: Dy₂O₃ 1.00 with MgCO₃ 0.10 is listed as 20.00. That is the same basis as an elemental molar Mg/RE ratio, inverted. RE/Mg ≥ 15 is Mg/RE ≤ 0.067, against the wiki's 0.5–2 (or 1–2). The contradiction is real.
  - Caveat: these are inventive embodiments for one 2 µm X7S design. The Mg-free (RE/Mg = ∞) samples are also in range, so the patent shows the wiki range is not universal. It does not set an industry norm.

### New issues found

- Teverovsky 2011 slide 10: "~10 %" CTE anisotropy conflicts with its own averages (12.4 vs 9.6 ppm/K, i.e. 29 %).
- Liu PRB 2013: Table VI's 2.590 eV is inconsistent with its own K columns (2.575 eV); see 2d.
- Brault 2023: "Tc = 101 °C" is an extrapolated value; any slope that mixes it with peak-defined T_C values is biased by about 9 K.
- He 2026: the Introduction gives a BT activation energy of ~1.40 eV, while the Results give 1.0 eV (internal).
- The Mn + V V-atom counting in [us11869721] is still an inference, though it reproduces both claimed limits exactly.
