# MLCC Accelerated Life Testing and Humidity Reliability
_Collected: 2026-12-08 · raw research notes (immutable source material)_

Scope: how MLCC life tests are designed and extrapolated (HALT/HALST, Prokopowicz-Vaskas, Weibull, FIT), how humidity tests (damp heat, THB 85/85, low-voltage HSSLV, HAST/PCBT) work and what they reveal, plus whiskers, Ag/Pd migration, leaching and high-rel screening links. The P-V equation, the BME two-mode model, Weibull basics and IR physics are already in `wiki/concepts/` and are cited, not repeated. NASA PDFs were read page by page; pages that blocked fetching (TDK FAQ, JEDEC, KEMET) are used only through search-result snippets and are marked "(snippet)". Lines marked "derived" are arithmetic done for this note, not source claims.

## Sources
| key | title | publisher | year/rev | tier | URL |
|---|---|---|---|---|---|
| [liu-halst-2013] | Highly Accelerated Life Stress Testing (HALST) of BME MLCCs | D. Liu, NASA GSFC (CARTS International) | 2013 | T3 | https://nepp.nasa.gov/files/24300/CARTS2013_Liu_HALST.pdf |
| [teverovsky-runaway-2017] | A Thermal Runaway Failure Model for Low-Voltage BME Ceramic Capacitors with Defects | A. Teverovsky, ASRC / NASA GSFC (NTRS 20170003045) | 2017 | T3 | https://ntrs.nasa.gov/api/citations/20170003045/downloads/20170003045.pdf |
| [yousefian-apl-2023] | Utilizing time domain electrical methods to monitor MLCCs' degradation | P. Yousefian, S. Rajpoot, C. Randall, Appl. Phys. Lett. 122, 112902 | 2023 | T3 | https://par.nsf.gov/servlets/purl/10478824 |
| [hernandez-halt-2018] | Reliability of X7R MLCCs During High Accelerated Life Testing (HALT) | A. M. Hernández-López et al., Materials 11(10) 1900 | 2018 | T3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6213711/ |
| [teverovsky-thb-2014] | Humidity Testing of PME and BME Ceramic Capacitors with Cracks | A. Teverovsky, J. Herzberger, NASA NEPP (CARTS 2014) | 2014 | T3 | https://ntrs.nasa.gov/api/citations/20140005412/downloads/20140005412.pdf |
| [nesc-hsslv-2011] | Humidity Steady State Low Voltage Testing of MLCCs (based on NESC report) | M. Sampson, J. Brusse, A. Teverovsky, NASA (CARTS'11) | 2011 | T5 | https://ntrs.nasa.gov/api/citations/20110015296/downloads/20110015296.pdf |
| [brock-umd-2009] | Effects of Environmental Stresses on the Reliability of Flexible and Standard Termination MLCCs (MS thesis) | G. Brock Jr., Univ. of Maryland (adv. M. Pecht) | 2009 | T3 | https://api.drum.lib.umd.edu/server/api/core/bitstreams/88ef71dd-dad2-4c8a-9826-b62a035fc60c/content |
| [yoo-coatings-2024] | Effect of Conformal Coating on ECM Behavior of MLCC for Automotives Based on Water Drop Test | Y.-R. Yoo, S. Won, Y.-S. Kim, Coatings 14(3) 359 | 2024 | T3 | https://mdpi.com/2079-6412/14/3/359 |
| [us10453608] | Electronic component (PCBT moisture test of outer-electrode variants) | Murata Manufacturing | 2019 | T4 | https://patents.google.com/patent/US10453608B2/en |
| [murata-faq-accel] | FAQ: acceleration of ceramic capacitor life (Eyring, n, θ) | Murata | accessed 2026-12-08 | T6 | https://www.murata.com/support/faqs/capacitor/ceramiccapacitor/qlty/0010 |
| [murata-faq-humidity] | FAQ: GRM vs GCM/GRT test conditions (humidity loading) | Murata | accessed 2026-12-08 | T6 | https://www.murata.com/en-us/support/faqs/capacitor/ceramiccapacitor/part/0012 |
| [tdk-faq-fit] | FAQ: how is the MLCC failure rate (FIT) estimated (JIS C 5003) | TDK | accessed 2026-12-08 (403; snippet) | T6 | https://product.tdk.com/en/contact/faq/capacitors-0107.html |
| [vishay-pb-auto-2021] | Reliability of Lead (Pb)-Bearing Vishay Automotive Grade MLCCs (doc 45261) | Vishay Vitramon, B. Ward | Rev 2021-03-16 | T5 | https://www.vishay.com/docs/45261/relofpbbearingvisagmlccs.pdf |
| [knowles-catalog-2017] | Knowles MLCC catalog, pp. 7-13 (testing, hi-rel, FIT) | Knowles (Syfer) | 2017 | T1 | https://www.knowlescapacitors.com/getattachment/caad7318-9b18-431d-b657-22aab933e172/C0G-NP0 |
| [kemet-fit-calc] | FIT calculator / FIT for ceramic and tantalum capacitors | KEMET (now YAGEO) | accessed 2026-12-08 (snippet) | T6 | https://www.kemet.com/en/us/design-analysis-tools/fit-calculator.html |
| [kemet-jesd201] | JESD201 Tin Whisker Results Rev B | KEMET | 2014-11-18 (snippet; PDF 404 after move) | T5 | https://www.KEMET.com/content/dam/kemet/lightning/documents/rohs-and-reach/green-product-roadmap/JESD201_Tin_Whisker_Results_Rev_B_18Nov14.pdf |
| [jesd22-a110] | JESD22-A110 Highly Accelerated Temperature and Humidity Stress Test (HAST) | JEDEC (copies at NAVSEA/ATEC) | Rev B (snippet) | T2 | https://www.navsea.navy.mil/Portals/103/Documents/NSWC_Crane/SD-18/Test%20Methods/JESD22A110B.pdf |
| [iec-60068-2-82] | IEC 60068-2-82:2019 Whisker test methods (abstract) | IEC | 2019 (snippet) | T2 | https://webstore.iec.ch/publication/33453 |
| [semco-dew-2024] | Advanced Soft Termination Improves MLCC Robustness in Automotive Dew Tests | SEMCO (B. Blume) via Passive Components blog | 2024-10-07 | T6 | https://passive-components.eu/advanced-soft-termination-improves-mlcc-robustness-in-automotive-dew-tests/ |

Reused from existing notes (not re-fetched): [brusse-whisker-2002] and [teverovsky-cdr35-2017] (`resources/manufacturing/60-termination-and-plating.md`; Brusse paper re-read here); [aec-q200-rev-e] (`resources/design-rules/aec-q200-rev-e-2023.md`); [nepp-mlcc-selection-guide] (`resources/literature/nasa-cracking-low-voltage-mlcc.md`); [liu-ir-tcpmt-2015] (`resources/literature/nasa-ir-degradation-ni-batio3-2015.md`); [liu-prb-2013] (`resources/literature/nasa-time-dependent-ir-2013-prb.md`); [liu-esa-bme-2013] (`resources/literature/escies-reliability-eval-bme-space.md`); [semco-cl31y226-spec] (`eq-09-termination-plating.md`).

## 1. Accelerated life test design

### 1.1 Stress window and what "HALT" means for MLCCs
- MLCC HALT is usually run at up to 10x rated voltage and 125-200 °C [teverovsky-runaway-2017]. Academic HALT has run up to 200 °C at 400-600 V, with chamber temperature kept below 280 °C [hernandez-halt-2018].
- MIL/space life tests run at 125 °C and 2xVR; MIL-PRF-123 and -55681 allow doubling the voltage, which they treat as an 8x acceleration [nepp-mlcc-selection-guide]. That 8x implies n = 3 (2^3 = 8) (derived).
- HALT test boards: 20 parts per board, each with a series current-limiting resistor sized so at least 95 % of the applied voltage sits on the capacitor; leakage is logged in situ until failure [liu-halst-2013]. The academic parallel rig also held up to 20 parts, limited by a 1 mA supply [hernandez-halt-2018].
- Test-window rule: first stress one board at higher V/T to find a window where all parts fail "in a reasonable period" at the lowest stress possible [liu-halst-2013].

### 1.2 Choosing stress without changing the failure mechanism
- Voltage is the risky lever. Simulation for 50 V BME (d = 6 µm, defect r = 30 µm): raising test voltage from 100 V to 500 V raises the critical barrier height for thermal runaway from 0.26 to 0.52 eV. Because normal-quality parts rarely degrade below about 0.5 eV, 125 °C/500 V testing would create catastrophic failures "that would never happen at lower voltages" [teverovsky-runaway-2017].
- Temperature is safer. Raising temperature from 100 to 200 °C at 200 V moves the critical barrier only 0.29 to 0.33 eV (r = 10 µm). The author concludes temperature acceleration is "more adequate" than voltage acceleration, in agreement with Shiota and Randall (cited there) [teverovsky-runaway-2017].
- The Curie point is a second boundary. Most HALT data are taken above the BaTiO3 transition (about 120 °C), so Ea and Weibull β measured there may not hold at 25 °C. Liu proposes judging parts by BX life at 125 °C/2xVR instead of extrapolating to room temperature [liu-halst-2013].
- High temperature can switch modes. Weibull data deviate above about 200 °C, which the authors read as a different failure mode switching on [hernandez-halt-2018].
- Thickness matters. Field, not voltage, drives degradation. Same-rated parts can differ about 3x in dielectric thickness, so V_test/V_rated acceleration factors and derating rules cannot be compared across such parts [teverovsky-runaway-2017].

### 1.3 Failure criteria (IR / leakage thresholds)
| criterion | where used | source |
|---|---|---|
| Fixed leakage 100 µA at all stress levels (keeps resistor drop below 5 % of V) | NASA HALST of BME | [liu-halst-2013][liu-ir-tcpmt-2015] |
| IR drop of 3-4 orders below initial | thick-layer MIL-PRF-123 PME work | [liu-ir-tcpmt-2015] |
| IR down to 500 kΩ, 1,000 kΩ, or 10 % of initial | other literature (review) | [liu-ir-tcpmt-2015] |
| Leakage 1 decade above its minimum (Waser t_ch) | degradation-rate studies | [liu-ir-tcpmt-2015] |
| "Fast rise in current" (breakdown) | academic HALT | [hernandez-halt-2018] |
| DCL > 1 µA | NASA humidity/THB work | [teverovsky-thb-2014] |
| IR drop of 1 decade or more | Murata PCBT (patent) | [us10453608] |
- The ratio of TTF to the slow-degradation time constant τSD depends on the chosen threshold and on initial leakage. Fixed-current criteria therefore bias comparisons between parts with different starting IR [liu-ir-tcpmt-2015].

### 1.4 Statistics: Weibull / mixed modes / BX
- Two-parameter Weibull with MTTF = η·Γ(1+1/β); Γ(1+1/β) ≈ 0.9 for β > 3 [liu-halst-2013] (see `wiki/concepts/weibull-distribution.md`).
- In 4.7 µF/16 V BME parts at 165 °C/72 V (20 units), leakage curves split units into catastrophic and slow-degradation failures. A single Weibull line hides two β-η contours. Each subset is fitted with the other subset treated as suspensions [liu-halst-2013].
- MTTF is a poor metric. With MTTF fixed at 10,000 min, B1 life is 101 min at β = 1, 1,130 min at β = 2, and 3,490 min at β = 4 [liu-halst-2013].
- MIL-PRF-123 qualification: 125 units, 125 °C, 2xVR, 4,000 h; two failures (after 250 h) acceptable for qualification, zero for space. Liu converts this to B0.8 ≥ 4,000 h at 125 °C/2xVR (0.8 % = 1/125) [liu-halst-2013].
- Thermal-runaway simulation: intrinsic wear-out gives β > 20, while defect-driven parts give β < 1 (infant mortality) from the same mechanism [teverovsky-runaway-2017].

### 1.5 Extrapolation: P-V exponent n and Ea and their spread
| source | parts / conditions | n | Ea (eV) |
|---|---|---|---|
| [liu-halst-2013] (industry summary) | PME, P-V | ~3 (avg) | 1-2 typical |
| [murata-faq-accel] | worked example | 3 | θ = 8 °C doubling rule |
| [teverovsky-runaway-2017] | PME vs BME | PME ≈ 3; BME 3 < n < 9 | O-vacancy mobility Ev 0.9-1.1 |
| [hernandez-halt-2018] | 3 X7R compositions, 140-200 °C, 400/600 V | 1.93-5.51 (equal T); 3.26-5.02 (all data) | 1.01-1.45 (400 V); 1.01-1.09 (600 V) |
| [yousefian-apl-2023] | BME X7R, 135-165 °C, 250-375 V | 7.1±0.7 (135 °C), 6.13 (140), 6.5±1.1 (150), 5.9±0.4 (165) | 1.45±0.06 (250 V) rising to 2.20 (350 V); tipping-point fit 1.66±0.09 |
| [liu-prb-2013] (wiki) | commercial vs automotive BME | - | 1.6 vs 2.8 |
- n and Ea are not constants: n falls with temperature and Ea rises with voltage in the same BME population [yousefian-apl-2023]. The authors call n "unphysical", varying with test conditions [yousefian-apl-2023].
- Leakage-current activation energy depends on field (Schottky lowering ~ E^0.5). Barrier heights come out ≈ 0.75 eV for BME and ≈ 1.35 eV for PME, which is why PME leaks less and is less prone to thermal runaway [teverovsky-runaway-2017].
- Murata's θ rule: failure rate doubles every θ °C. Check of the FAQ example: (20/5)^3 × 2^((85-65)/8) × 1,000 h = 64 × 5.66 × 1,000 ≈ 362,039 h ≈ 41 years, matching the FAQ [murata-faq-accel] (derived check). θ = 8 °C near 65-85 °C corresponds to an Arrhenius Ea of about 0.87 eV (derived: Ea = ln2·k·T1·T2/θ).

### 1.6 Known pitfalls (BME two modes, runaway)
- Mixed modes: slow-degradation MTTF follows an exponential E-model, catastrophic MTTF a power law (Table I forms in [liu-halst-2013]; equations in `wiki/concepts/bme-reliability-model.md`).
- Verification at 135 °C/72 V on the same part: the single-mode power law predicts 2,111 h, the catastrophic-only power law 318.67 h, and the measured value is 318.28 h [liu-halst-2013]. (The 6.6x over-prediction is already in `prokopowicz-vaskas-equation.md`.)
- Liu calls MTTF data "highly dependent on the acceleration factors and failure modes", giving 9 possible lifetimes (3 mode sets × 3 AF forms) from one data set [liu-halst-2013].
- Two-stage wear-out: slow degradation first, then thermally dominated catastrophic breakdown (avalanche or thermal runaway) [liu-halst-2013].
- Thermal-runaway model [teverovsky-runaway-2017]:
  - Defects that locally thin the dielectric concentrate the field and V_O·· migration, which creates a hot spot.
  - Runaway is assumed once the hot spot exceeds 1,000 °C (Ni melts at 1,455 °C; ceramic sinters at about 1,250 °C).
  - Thermal time constant is about 11 µs (d = 12 µm, r = 10 µm) and about 0.4 µs (d = 3 µm, r = 3 µm).
  - At 125 °C/200 V, the defect radius needed for failure falls from >40 µm (d = 12 µm) to >10 µm (d = 6 µm) to about 4 µm (d = 3 µm), so thin layers are far more exposed.
  - Leakage rises 2-3 orders of magnitude during normal V_O·· degradation. The model assumes a 4-5 order rise at defects.
  - Cracked 0.33 µF/50 V BME parts: breakdown voltage fell from about 1,050 V to about 300 V after HALT at 125 °C. Virgin parts after 175 °C/200 V/100 h fell to about 900 V. A low-VBR tail showed about 7 % of virgin parts carried defects.
  - Cracked 1 µF/50 V BME parts degraded after about 20 h at 125 °C/100 V; leakage rose more than 2 orders, then tended to stabilize.

### 1.7 FIT / MTTF from life tests
- Constant-rate (exponential) assumption: λ_upper = χ²(CL; 2r+2) / (2·N·t·AF); FIT = λ × 10^9 h.
  - Check: 0.001 %/1,000 h at 60 % CL needs 91.6×10^6 unit-hours with zero failures (e.g. 91,600 parts × 1,000 h); 90 % CL needs 230×10^6 [nepp-mlcc-selection-guide]. These equal χ²(0.6;2)/2 = 0.916 and χ²(0.9;2)/2 = 2.30 (derived).
- TDK (snippet): JIS C 5003 at 60 % CL; λ uses failures, device-hours at stress, and AF = A_V × A_T. Zero-failure coefficient k = 0.917, consistent with 0.916 above. Worked example: 77 pcs, 1,000 h, 125 °C, 1.5×UR gives MTBF ≈ 4,140.9 years at 85 °C, ½UR [tdk-faq-fit].
- KEMET (snippet): the FIT calculator uses MIL-HDBK-217F formulas. Built-in base rates suit MIL parts; commercial users enter a rate from KEMET ALT data. If unknown, it defaults to 50 % VR and maximum rated temperature [kemet-fit-calc].
- Vishay (25 °C, 50 % VR), FIT: 0402 NP0 0.0122 / X7R 0.013; 0603 NP0 0.0308 / X7R 0.101; 0805 X7R 0.072; 1206 X7R 0.130; 1210 X7R 0.092. Worst case 0.130 FIT = MTTF 7.69×10^9 h [vishay-pb-auto-2021].
- Knowles: FIT-vs-temperature curves at 25-100 % VR for 0805 C0G/X7R, based on 16,622,000 component test hours; MTBF(h) = 10^9/FIT [knowles-catalog-2017].
- Vendor FIT numbers assume one random-failure mode and use conditions (25 °C, 50 % VR). They do not cover crack or humidity mechanisms, which "derating does not help" [nesc-hsslv-2011].

## 2. TDDB and the IR-degradation lifetime definition
- No MLCC paper found that labels thin-layer BME failure as "TDDB". The closest statements:
  - PME failures are "likely due to TDDB" (trap generation, percolation): stored energy is released at once and melts a local spot.
  - Heating a sphere of radius about d (≈25 µm, 50 V PME) to 1,000 °C needs about 1.5×10^-4 J, while a 0.33 µF part at 100 V stores about 10x more, so failure is a short circuit.
  - BME degrade gradually because the generated heat can be dissipated, hence "leaky" BME often degrade without catastrophic failure [teverovsky-runaway-2017].
- IR-degradation lifetime as practically defined:
  - TTF at a fixed leakage or IR threshold (§1.3).
  - Or τSD, the characteristic time of exponential leakage growth I = I0·exp(t/τSD), which Liu uses as the slow-mode reliability life [liu-halst-2013][liu-ir-tcpmt-2015].
- Alternative physics-based "tipping point" model: t_crit from a critical space-charge density at the cathode; ln t = C(T) − ln sinh(β′E/T) [yousefian-apl-2023].
- TSDC relaxation energies in BME X7R 1206 1 µF/50 V: 1.49±0.08 eV (transgranular V_O··) and 0.63±0.05 eV (intragranular) [yousefian-apl-2023].
- At 375 V the 135 °C Weibull shows an early-failure subpopulation of about 10 % below about 1 h (read from APL Fig. 4) [yousefian-apl-2023].

## 3. Humidity reliability

### 3.1 Test-condition matrix
| test | T / RH | bias | duration | sample / accept | source |
|---|---|---|---|---|---|
| AEC-Q200 Humidity Bias (#7) | 85 °C / 85 % | rated V AND 1.3-1.5 V through 100 kΩ | 1,000 h; read 24±4 h after (extract shows "244") | 77/lot (<10 cm³), 0 fail | [aec-q200-rev-e] |
| (same) exemption | - | low-V leg may be dropped if internal electrodes contain no silver | - | - | [aec-q200-rev-e] |
| Knowles AEC periodic P4 | 85 °C / 85 % | rated V or 50 V (lesser) and 1.5 V | 1,000 h | 77, 0 fail | [knowles-catalog-2017] |
| Murata GCM/GRT humidity loading | 85±2 °C / 80-85 % | (per spec) | 1,000 h | - | [murata-faq-humidity] |
| Murata GRM humidity loading | 40±2 °C / 90-95 % | rated V (GRM329 sheet, snippet) | 500 h | - | [murata-faq-humidity] |
| IECQ damp heat steady state (BS EN132100 cl. 4.14) | 40 °C / 93 % | 15 parts 0 V, 15 at 5 Vdc, 15 at rated or 50 V | 56 days | 45, 0 fail | [knowles-catalog-2017] |
| MIL-PRF-123 HSSLV | 85 °C / 85 % (40 °C 24 h precondition) | 1.3±0.25 VDC via 100 kΩ | 240 h, dry 3.5 h at 25 °C | 12/lot, 0 fail | [nesc-hsslv-2011] |
| NASA desiccator THB | 22 °C / 85 % | 1.3-100 V step stress, 100 h steps | - | DCL > 1 µA | [teverovsky-thb-2014] |
| JESD22-A110 HAST (snippet) | 130 °C / 85 % (33.3 psia) or 110 °C / 85 % | biased | 96 h or 264 h | 96 h ≈ ≥1,000 h at 85/85 if moisture equilibrates within 24 h | [jesd22-a110] |
| Murata PCBT (patent) | 125 °C / 95 % | 3.2 V | 72 h | 17/variant; fail = IR −1 decade | [us10453608] |
| VW80000 K-15 dew test | 100 % RH condensation | DC (not given) | 5 × 6.5 h = 32.5 h | - | [semco-dew-2024] |
| Vishay automotive (AEC grade 0) | 85 °C / 85 % | rated V; separate 1.5 V leg | 1,000 h each | - | [vishay-pb-auto-2021] |

### 3.2 Low-voltage humidity: why 1.3-1.5 V
- Low-voltage failure (LVF): IR falls from GΩ-range limits to about 0.1 kΩ to >1 MΩ at bias far below rating. Moisture activates it, and its dependence on T and V is unclear. "Derating does not help" and no effective screen exists [nesc-hsslv-2011].
- History: first documented in 1978 (Sperry); MIL-C-123A added LVF avoidance in the 1980s. Old NASA guidance restricted to ≥100 V parts and ≥0.8 mil dielectric at 50 V [nesc-hsslv-2011].
- NESC findings [nesc-hsslv-2011]:
  - 7 potential LVF cases in 1999-2009; zero HSSLV failures on MIL parts in the last 8 years.
  - 12 samples cannot reveal lots with less than 6 % flawed parts. A Fisher test shows a "failed" lot differs from a passed lot only if more than 5 of 12 fail.
  - Zero-failure sample size n = ln(1−CL)/ln(1−p_f). With 12 parts and 0 failures, the lot defect rate is bounded only at ≈7.4 % (60 % CL) or ≈17.5 % (90 % CL) (derived).
  - Recommendations: drop HSSLV as an add-on for MIL QPL parts, keep it with larger samples for new-technology commercial parts, and drop the ≥100 V restriction.
- Today, LVFs are more likely from soldering and handling cracks than from manufacturing defects [nesc-hsslv-2011].

### 3.3 Mechanisms; PME vs BME
- Most field failures are crack-related: moisture and ionic contaminants in a crack short electrodes directly or through electrochemical migration (ECM) and dendrite growth [teverovsky-thb-2014].
- PME (Ag/Pd electrodes) [teverovsky-thb-2014]:
  - Ag dendrites can grow at 40 % RH and 0.4 V; Pd alloying reduces but does not remove the risk.
  - Ag oxides conduct (1e-5 to 1e-3 Ω·cm), so a 10 nm Ag-oxide film in a 100 µm-wide crack with 10 µm spacing gives 1-100 Ω.
  - Drying did not restore IR.
- BME (Ni electrodes) [teverovsky-thb-2014]:
  - Ni ions form complexes with water and CO2 and deposit Ni/C/O at the anode. NiO is ~1e13 Ω·cm, and doped or non-stoichiometric oxide is still 10 to 1e6 Ω·cm, so IR stays above 30 MΩ when dry.
  - Short (kΩ) BME failures come from anodic dissolution of termination metals (Cu, Sn, Pb) migrating into the crack. Ion diffusion D ≈ 5-9×10^-10 m²/s gives more than 7 mil travel in about 1 min.
  - Carbon filaments (~1 µm diameter, likely binder-burnout carbon catalysed by Ni) were found on fractured BME surfaces.
- Test results [teverovsky-thb-2014]:
  - All cracked PME parts failed HSSLV. Only 16 % of 93 cracked BME parts failed, and failed BME IR was about 4 orders higher than failed PME.
  - Cracked BME 1825 1 µF/50 V had no failures at 1.3 V, with failures increasing with voltage. All Mfr C parts failed catastrophically after 100 h at 100 V. "Cracks can be revealed by THB testing at V ≫ 1.3 V."
  - Construction matters: BME_C (cover 340 µm, d 12.5 µm) vs BME_A (cover 110 µm, d 22.5 µm). Larger cover plates fail less when cracks are surface-initiated.
  - Hand soldering at 320 °C without preheat: half of the soldered cracked BME failed, vs 1/10 in a fixture.
- Flex (Ag-epoxy) terminations [brock-umd-2009][nepp-mlcc-selection-guide][nesc-hsslv-2011]:
  - Ag and Pd migration between electrodes was the THB failure mechanism, with more permanent failures than standard terminations [brock-umd-2009].
  - In BME flex-term parts, Ag dendrites grew along the ceramic surface after HSSLV at 1.5 V [nepp-mlcc-selection-guide].
  - The termination structure may give moisture a preferred diffusion path [nesc-hsslv-2011].
- Industry response: SEMCO says Ag migrates fastest, and has moved all new automotive Class II parts (since 2023) to Cu-epoxy soft termination [semco-dew-2024].
- Plating/outer-electrode route (Murata PCBT): 0/17 failures for Cu ≤ 60 vol % in a Cu-glass series, 1/17 to 4/17 at 70-95 vol % Cu, and 16/17 for a comparative example [us10453608]. The underlying patent claims (plating solution or hydrogen entering through gaps) were seen only in snippets; see Gaps.
- MIL BME qualification omits HSSLV because DPA of many virgin BME parts showed no cracks and Ni migration is "insignificant" compared with Ag [liu-esa-bme-2013].

### 3.4 Conformal coating
- THB with acrylic coating vs uncoated: in-situ monitoring showed similar failure statistics; recovery after THB occurred only in standard-termination parts [brock-umd-2009].
- Water-drop ECM test (0.1-0.3 % NaCl, 1.5-12 V):
  - Uncoated MLCC shorted at 215 s (1.5 V, 0.3 % NaCl) by Sn dendrites.
  - Silicone-coated board-mounted MLCC showed no failure. The model: the coating breaks at the anode but the intact cathode coating turns Sn²⁺ into SnO instead of metal [yoo-coatings-2024].

## 4. Tin whiskers, Ag/Pd migration, leaching
- Termination stack in the whiskered parts: fired Ag frit, then electroplated Ni (~5 µm) "to minimize diffusion of silver into the final solderable finish", then Sn or SnPb 5-10 µm [brusse-whisker-2002]. The Ni layer is the leaching barrier.
- Manufacturer immunity claims: Sn grains >5 µm, Sn 5-10 µm, Ni ≥2 µm, anneal; one report of 18 years whisker-free storage at 50 °C [brusse-whisker-2002].
- Counter-case: pure-Sn MLCCs in a hybrid, −40/+90 °C cycling. After 300+ cycles, dense "moss-like" whiskers about 100 µm long (longer at 500 cycles; density up to 800/mm²). No whiskers after 90 °C/400 h storage. The paper reports >200 µm whiskers overall [brusse-whisker-2002].
- Whisker hazards: fusing current 30-75 mA; in vacuum, >~18 V with a few amps can sustain metal-vapor arcs of hundreds of amperes [brusse-whisker-2002].
- JESD201 / JESD22-A121 (snippets): KEMET report lists −55/+85 °C for 1,500 cycles and 30 °C/60 % RH for 4,000 h; its Ni-barrier + 100 % matte Sn ceramic products are reported against Class 2 [kemet-jesd201]. IEC 60068-2-82:2019 adds 85 °C/85 % RH for 1,000 h (instead of 4,000 h damp heat), harmonized with JESD201A [iec-60068-2-82].
- Ag/Pd migration: see §3.3 (PME electrodes, Ag-epoxy terminations).
- Leaching/soldering-heat tests:
  - Resistance to soldering heat per MIL-STD-202 Method 210: Condition D (Vishay table), Condition C (NASA BME plan), Condition B single-wave (Knowles AEC periodic) [vishay-pb-auto-2021][liu-esa-bme-2013][knowles-catalog-2017].
  - Field-failed CDR35 Ni thickness: 6-10 µm and 4-6 µm by manufacturer [teverovsky-cdr35-2017].

## 5. Space / high-rel screening links (brief; see `mil-spec-mlcc-requirements.md`, `gsfc-mlcc-space-spec-requirements.md`)
| screen | condition | catches | source |
|---|---|---|---|
| MIL-PRF-123 / -32535 voltage conditioning | 2xVR, 125 °C, 168 h min (MIL-PRF-123 Group A: 168/264 h); thermal shock 20 cycles before | infant-mortality dielectric defects (V/T-activated) | [nepp-mlcc-selection-guide][knowles-catalog-2017] |
| MIL-PRF-55681 VC | 2xVDCW, 125 °C (or lower per max temp), 100 h; no DPA or thermal shock required | same, weaker | [nepp-mlcc-selection-guide][knowles-catalog-2017] |
| PDA | 55681: 8 %; 123: 3 % overall and 0.1 % in last 48 h (5 %/0.2 % for values beyond the spec) | lot rejection on burn-in fallout | [knowles-catalog-2017] |
| ESCC 3009 / Knowles S02A | 100 % burn-in 2xRV, 125 °C, 168 h; LAT2 = 20 × 1,000 h life; humidity sample 85/85 for 240 h | infant mortality; lot life | [knowles-catalog-2017] |
| NASA BME plan (Liu) | VC 4xVR, 125 °C, 160/96/48 h (levels 1/2/3), 200 pcs; life 2xVR, max T, 4,000/2,000 h, 125(0) | thin-layer BME defects | [liu-esa-bme-2013] |
| M32535 life | T-level 4,000 h qualification + 1,000 h Group B each lot; M-level 1,000 h; sample 123 (vs 25 for 55681) | lot-to-lot reliability | [nepp-mlcc-selection-guide] |
| DPA (EIA-469) | per lot, cross-sections | voids, delamination, margins | [nesc-hsslv-2011][aec-q200-rev-e] |
| HSSLV | §3.1 | cracks/voids in PME; weak for BME | [nesc-hsslv-2011][teverovsky-thb-2014] |
- Mechanical defects vs screens: voids, delamination and cracks are caught by DWV/IR, acoustic microscopy, DPA and HSSLV; soldering cracks by thermal shock and resistance to soldering heat; flex cracks by AEC-Q200-005. The NESC called the effectiveness of all of these "needs to be evaluated" [nesc-hsslv-2011].

## Conflicts
> [!warning] Contradiction: AEC-Q200 operating-life voltage
> `wiki/concepts/prokopowicz-vaskas-equation.md` says AEC-Q200 operational life is "2× rated V × max T for 1000 h". AEC-Q200 Rev E Table 2 #8 says rated voltage at maximum rated temperature for 1,000 h [aec-q200-rev-e]. Vishay ("AEC-Q200: 1000 h, 125 °C, rated voltage") and Liu ("1X Vrated per AEC-Q200") agree with 1x [vishay-pb-auto-2021][liu-esa-bme-2013]. 2xVR is the MIL/ESCC level and some vendor extensions (Vishay 2,000 h/150 °C/2xVR).

> [!warning] Contradiction: burn-in voltage
> MIL-PRF-123/-32535 and ESCC 3009 use 2xVR/125 °C/168 h [nepp-mlcc-selection-guide][knowles-catalog-2017]. Liu's NEPP BME qualification plan uses 4xVR at 125 °C for 48-160 h [liu-esa-bme-2013]. Teverovsky warns that high-voltage stress can create failure modes absent at use voltage [teverovsky-runaway-2017].

> [!warning] Contradiction: is low-voltage humidity testing relevant to BME?
> AEC-Q200 lets parts with silver-free electrodes skip the 1.3-1.5 V leg, and the NASA BME plan drops HSSLV [aec-q200-rev-e][liu-esa-bme-2013]. But 16 % of cracked BME failed HSSLV, BME crack failures grow with voltage (so the 1.3 V leg misses them), and Ag-epoxy flex-term BME grow Ag dendrites at 1.5 V [teverovsky-thb-2014][nepp-mlcc-selection-guide][brock-umd-2009]. "Silver-free electrodes" does not mean silver-free terminations.

> [!warning] Contradiction: voltage exponent n
> MIL 2x = 8x and Murata's example use n = 3 [nepp-mlcc-selection-guide][murata-faq-accel]. BME HALT gives n = 3-9 [teverovsky-runaway-2017], 5.9-7.1 depending on T [yousefian-apl-2023], and 1.93-5.51 [hernandez-halt-2018]. Liu finds slow-degradation MTTF fits an exponential E-model, not a power law at all [liu-halst-2013]. With n = 3 on BME, the low-voltage extrapolation is wrong, and the error direction depends on the mode mix.

> [!warning] Contradiction: temperature acceleration
> Murata's θ = 8 °C doubling rule is about 0.87 eV (derived) [murata-faq-accel]. BME HALT literature gives 1.0-2.2 eV [hernandez-halt-2018][yousefian-apl-2023], and the wiki cites 1.6 eV commercial vs 2.8 eV automotive [liu-prb-2013]. Lower Ea gives a shorter (more conservative) use-level life.

> [!warning] Contradiction: conformal coating benefit
> Acrylic coating did not change THB failure statistics [brock-umd-2009], whereas silicone coating prevented dendritic shorts in water-drop tests [yoo-coatings-2024]. The tests differ (bulk humidity vs liquid electrolyte), so this is not a like-for-like conflict.

> [!warning] Unverified: TDK k-table
> A snippet gave k = 1.55 for two failures at 60 % CL [tdk-faq-fit]. The chi-square value χ²(0.6;6)/2 is ≈3.1 (derived), so either the snippet mislabels the row or TDK uses a different convention. The page returned 403.

## Gaps / unverified
- IEC 60384-21/-22 damp-heat clause (5.14) and endurance conditions could not be read (preview PDF binary). The 40 °C/93 % RH, 21- or 56-day forms are known only via Knowles (56 days).
- JESD201 class whisker-length limits and the high-T/RH storage condition (55 or 60 °C / 85-87 % RH?) are not verified. KEMET JESD201 PDFs returned 404 after the YAGEO migration.
- JESD22-A110 table values come from search snippets (NAVSEA copy 403). No MLCC vendor HAST qualification data found; only the Murata patent PCBT.
- The TDK FIT equations (A_V, A_T constants) and KEMET calculator constants were not obtained (403 / snippet only). Samsung FAQ equations exist only as images.
- No peer-reviewed TDDB study of sub-µm BME layers found; §2 relies on Teverovsky's PME inference and the APL review.
- Hernández-López part ratings and sizes and Weibull η values are not in the text.
- Yousefian HALT part identity (same 1206 1 µF/50 V as TSDC?) is not explicit.
- The plating-residue / H₂-ingress IR mechanism is from patent snippets only; no controlled study read. Solder-leaching rates and a leach-test standard for Ag or Ag/Pd terminations were not found.
- Thermal runaway from bulk self-heating in large, high-C parts during HALT: no source; only the defect hot-spot model found.
- Life-test IR pass limits for MIL-PRF-123/-32535 were not collected (see MIL notes).
- The SEMCO and Murata datasheet humidity details (40 °C/90-95 %/500 h at rated V; ±12.5 % ΔC on CL31 X7S) are from snippets, not re-read.
