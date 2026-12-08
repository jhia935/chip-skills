# MLCC Rating Standards and Measurement Conditions (IEC 60384-1/-21/-22/-14, JIS C 5101, EIA-198)
_Collected: 2026-12-08 · raw research notes (immutable source material)_

Scope: which standards define MLCC ratings (capacitance, tan δ, IR, voltage proof, climatic tests, endurance, bending, ageing) and the measurement conditions behind a datasheet number, plus how vendor "measurement conditions" map onto them. IEC texts are paywalled, so the IEC numbers come from official previews (TOC, scope, clause 4), an IEC committee draft (CDV) preview, the Japanese IDT translations hosted as HTML (JIS C 5101-21/-22:2014 = IEC 60384-21/-22:2011; JIS C 5101-1:2019 = IEC 60384-1:2016), an instrument maker's reproduction of the IEC tables, and vendor datasheets that quote clauses. Second-hand items are marked (S). Complements `aec-q200-rev-e-2023.md`, `mil-spec-mlcc-requirements.md`, `gsfc-mlcc-space-spec-requirements.md`, `iec-60384-9-1-2005-sample.md` and `resources/manufacturing/80-test-sort-and-packaging.md` (production sort conditions); those keys are reused, not repeated.

## Sources
| key | title | publisher | year/rev | tier | URL |
|---|---|---|---|---|---|
| [iec-60384-1-2021-toc] | IEC 60384-1 Ed. 6.0 Fixed capacitors, Part 1: Generic specification (preview: TOC, foreword) | IEC (via VDE Verlag preview) | 2021-07 | T2 | https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iec60384-1%7Bed6.0%7Db.pdf |
| [jis-c5101-1-2019] | JIS C 5101-1:2019 (IDT IEC 60384-1:2016 Ed. 5), full text | JSA / kikakurui.com mirror | 2019 | T2 | https://kikakurui.com/c5/C5101-1-2019-01.html |
| [iec-60384-21-2024-pv] | IEC 60384-21 Ed. 4.0 Class 1 SMD MLCC (preview: clauses 1-4.2.5, Tables 1-3) | IEC (via SIST/iTeh preview) | 2024 | T2 | https://cdn.standards.iteh.ai/sist-preview/109716/4638cb4ab09e470d960124accd4bdc92/IEC-60384-21-2024.pdf |
| [jis-c5101-21-2014] | JIS C 5101-21:2014 (IDT IEC 60384-21:2011 Ed. 2), full text (some table cells lost in HTML) | JSA / kikakurui.com | 2014 | T2 | https://kikakurui.com/c5/C5101-21-2014-01.html |
| [jis-c5101-21-2026-pv] | JIS C 5101-21:2026 (IDT IEC 60384-21:2024), preview: TOC, preface | JSA | 2026-08-20 | T2 | https://webdesk.jsa.or.jp/preview/pre_jis_c_05101_021_000_2026_j_ed10_ch.pdf |
| [iec-60384-22-2024-pv] | IEC 60384-22 Ed. 4.0 Class 2 SMD MLCC (preview: TOC, list of tables, foreword, scope) | IEC (via SIST EN sample, iTeh) | 2024-06 | T2 | https://cdn.standards.iteh.ai/samples/75821/522f82b731e94f00beac88e596afced1/SIST-EN-IEC-60384-22-2024.pdf |
| [iec-cdv-60384-22-2023] | IEC CDV 60384-22 (40/3056/CDV), draft of Ed. 4 (preview: clauses 3-5.5) | IEC TC40 (via oSIST prEN, iTeh) | 2023 | T2 (draft) | https://cdn.standards.iteh.ai/samples/75821/1c764045721949d7ab727fe01b799447/oSIST-prEN-IEC-60384-22-2023.pdf |
| [jis-c5101-22-2014] | JIS C 5101-22:2014 (IDT IEC 60384-22:2011 Ed. 2), full text (most table cells lost in HTML) | JSA / kikakurui.com | 2014 | T2 | https://kikakurui.com/c5/C5101-22-2014-01.html |
| [iec-60384-22-2011-abs] | IEC 60384-22:2011 webstore abstract ("1 MHz reduced to 1 kHz for 100 pF") (S, search snippet only) | IEC | 2011 | T2 | https://webstore.iec.ch/en/publication/1991 |
| [iec-60384-14-2025-toc] | IEC 60384-14:2023+AMD1:2025 CSV, EMI-suppression / safety capacitors (preview: scope, TOC) | IEC (via VDE Verlag preview) | 2025 | T2 | https://assets.vde-verlag.de/iec-normen/preview-pdf/info_iec60384-14%7Bed5.1%7Den.pdf |
| [eia-198-1f] | EIA-198-1-F Ceramic Dielectric Capacitors Classes I, II, III and IV, Part I (catalog listing, scope) (S) | ECIA (listing at DIN Media / GlobalSpec) | 2002-11 | T2 | https://www.dinmedia.de/en/standard/eia-198-1-f/61720389 |
| [ecia-index] | ECIA EIA standards index, 1.2.2 Capacitors (EIA-198-2-E, EIA-521-A) (S, search snippet; PDF 404 on fetch) | ECIA | n.d. | T2 | https://www.ecianow.org/assets/docs/EIAStandards/1.2.2_Capacitors.pdf |
| [hioki-lcr-2016] | LCR Application Guide, ch. 1 MLCC (reproduces IEC 60384-21/-22 setting tables) | Hioki E.E. (via TestEquity) | 2016 | T6 | https://assets.testequity.com/te1/Documents/pdf/hioki/hioki-lcr-app-guide-2016.pdf |
| [murata-meas-prec] | Precautions for measuring the capacitance of chip MLCCs | Murata | n.d. (accessed 2026-12-08) | T6 | https://www.murata.com/en-global/products/capacitor/ceramiccapacitor/library/solution/insufficient |
| [murata-faq-0039] | FAQ: leakage-current specification values for DC (IR spec examples) | Murata | n.d. | T6 | https://www.murata.com/en-us/support/faqs/capacitor/ceramiccapacitor/char/0039 |
| [murata-faq-0007] | FAQ: why the nominal capacitance value cannot be obtained | Murata | n.d. | T6 | https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/char/0007 |
| [wurth-885012206095] | WCAP-CSGP 0603 X7R 100 nF 50 V datasheet (885012206095) | Würth Elektronik | rev 002.000, 2021-01-03 | T1 | https://www.we-online.com/components/products/datasheet/885012206095.pdf |
| [kemet-x7r-c1075] | KEMET X7R SMD datasheets (C1075 HT etc.): aging rate, referee time, IR/DWV wording (S, search snippets) | KEMET (via Mouser) | n.d. | T1 | https://www.mouser.com/datasheet/2/447/KEM_C1075_X7R_HT_SMD-3700833.pdf |
| [johanson-safety] | Safety Certified Application Notes (X/Y ratings, impulse test) | Johanson Dielectrics | n.d. | T6 | https://johansondielectrics.com/tech-notes/safety-certified-application-notes |
| [techoverflow-xy] | X1/X2/Y1/Y2/Y4 impulse withstand voltage calculator (IEC 60384-14) | TechOverflow | 2019-08-07 | T6 | https://techoverflow.net/2019/08/07/x1-x2-y1-y2-y4-impulse-withstand-rating-voltage-calculator-iec-60384-14/ |

Reused from existing notes (already in the repo): [samsung-cl-ds] = `resources/market/samsung-cl-series-mlcc-ds.md` (Samsung CL general reliability test table); [kemet-c1100-cas] = `resources/market/kemet-c1100-cas-smd.md` (KEMET C1100 CAS X1/Y2 safety MLCC, 2025-07-31); [murata-simsurfing] = `resources/market/murata-simsurfing-mlcc-conditions.md`; [tdk-faq-0008] and [digikey-mlcc-meas] from `resources/manufacturing/80-test-sort-and-packaging.md`; [epci-zednicek-2019] = `epci-high-cv-mlcc-bias-aging.md`; [vishay-x7r-drift] = `vishay-x7r-cap-drift-dc-bias.md`; [mil-spec-repo] = `mil-spec-mlcc-requirements.md`.

## 1. Standards map (who defines what)

| Layer | IEC | Japan (IDT) | US / industry | Notes |
|---|---|---|---|---|
| Generic spec (test methods, atmospheres) | IEC 60384-1 Ed. 6 (2021) | JIS C 5101-1:2023 (cited by JIS C 5101-21:2026) | EIA-198-2-E (test methods, Apr 2014) (S) | [iec-60384-1-2021-toc] [jis-c5101-21-2026-pv] [ecia-index] |
| Sectional, Class 1 SMD MLCC | IEC 60384-21 Ed. 4 (2024) | JIS C 5101-21:2026 | EIA-198-1-F (Class I, 2002) | [iec-60384-21-2024-pv] [jis-c5101-21-2026-pv] [eia-198-1f] |
| Sectional, Class 2 SMD MLCC | IEC 60384-22 Ed. 4 (2024-06) | JIS C 5101-22 (draft aligned to IEC 60384-22:2024; 2014 edition = IEC 60384-22:2011) | EIA-198-1-F (Class II/III) | [iec-60384-22-2024-pv] [jis-c5101-22-2014] |
| EMI-suppression / safety (X, Y) | IEC 60384-14:2023+AMD1:2025 | JIS C 5101-14 | UL 60384-14, CSA E60384-14 | [iec-60384-14-2025-toc] [kemet-c1100-cas] |
| Application guide | — | — | EIA-521-A "Application Guide for MLCC – Electrical" (Dec 2013) (S) | [ecia-index] |
| Leaded Class 2 ceramic (not SMD) | IEC 60384-9 / -9-1 | JIS C 5101-9 | — | see `iec-60384-9-1-2005-sample.md` |

- IEC 60384-22 scope: unencapsulated SMD multilayer ceramic, Class 2, metallized pads or soldering strips, for printed boards or hybrid substrates; EMI-suppression capacitors excluded (go to -14) [iec-60384-22-2024-pv]. IEC 60384-21 has the same scope for Class 1 "with a defined temperature coefficient" [iec-60384-21-2024-pv].
- Ed. 4 of -22 (2024) replaced Ed. 3 (2019): restructured to ISO/IEC Directives Part 2; 25 °C reference temperature added to Tables 5, 9, 10, 12, 14, 17 and Tables C.1-C.3; deflection D for "very robust designs" added in 5.9.1; Annex C made normative; clause D.5 added so the blank detail spec IEC 60384-22-1 is withdrawn [iec-60384-22-2024-pv].
- JIS C 5101-21:2026 is IDT to IEC 60384-21:2024 (4th ed.), gazetted 2026-08-20; it replaces JIS C 5101-21:2021 and abolishes the blank detail spec JIS C 5101-21-1:2006 [jis-c5101-21-2026-pv]. It adds clause 5.19 "accelerated damp heat, steady state (if applicable)" [jis-c5101-21-2026-pv].
- EIA-198-1-F (Part I, Nov 2002) characterizes ceramic capacitors by type designators, dielectric classes, marking and test sequences; test methods are in Part II (EIA-198-2-E) (S) [eia-198-1f] [ecia-index]. EIA class codes (X7R, C0G, …) are covered in wiki `eia-rs-198-dielectric-classes`.
- IEC 60384-1 Ed. 6 (2021) renumbered all test methods (Annex X cross-reference) [iec-60384-1-2021-toc]. Vendor tables still cite Ed. 5 numbers (e.g. "IEC 60384-21/22 4.5.3" for IR, "4.8" bending, "4.9" soldering heat) [kemet-c1100-cas]; map with care.

### IEC 60384-1 Ed. 6 test-method clauses relevant to MLCC [iec-60384-1-2021-toc]
| Group | Clause | Test |
|---|---|---|
| General | 5.2 / Table 1 | Standard atmospheric conditions; referee conditions |
| General | 5.3, 5.5 | Drying; mounting (SMD only) |
| Electrical | 6.1 / Table 2 | Insulation resistance (measuring voltage table) |
| Electrical | 6.2 | Voltage proof |
| Electrical | 6.3, 6.4 | Capacitance; tan δ and ESR |
| Electrical | 6.6, 6.7, 6.8 | Impedance; SRF and inductance; variation of capacitance with temperature |
| Mechanical | 7.3, 7.7, 7.8 | Robustness of terminations; shear test; substrate bending test |
| Environmental | 8.1, 8.2, 8.3 | Rapid change of temperature; climatic sequence; damp heat steady state |
| Environmental | 8.5, 8.9 | Endurance; accelerated damp heat steady state "for multilayer ceramic capacitors only" |
| Assembly | 9.1, 9.2, 9.4 | Resistance to soldering heat; solderability; component solvent resistance |
| Safety | 10.1 | Passive flammability |

## 2. General test conditions (IEC 60384-1, via JIS C 5101-1:2019 = Ed. 5)
- Standard atmospheric conditions for testing: 15-35 °C, 25-75 % RH, 86-106 kPa [jis-c5101-1-2019].
- Referee conditions: 20 °C, 101.3 kPa (humidity cell illegible in the HTML) [jis-c5101-1-2019].
- Recovery: default 1-2 h; surface-mount parts after soldering heat (24 ± 2) h [jis-c5101-1-2019].
- Drying: (55 ± 2) °C, ≤20 % RH, (96 ± 4) h [jis-c5101-1-2019].
- IR electrification time default (60 ± 5) s [jis-c5101-1-2019].
- Generic capacitance frequencies (non-electrolytic): CN ≤ 1 nF: 100 kHz, 1 MHz or 10 MHz; 1 nF < CN ≤ 10 µF: 1 kHz or 10 kHz; CN > 10 µF: 50 (60) Hz or 100 (120) Hz; tolerance ±20 %; instrument accuracy 10 % of the tolerance or 2 %, whichever smaller [jis-c5101-1-2019]. The sectional specs (-21/-22) override this (Section 3).
- Damp heat steady state default (40 ± 2) °C, (93 ± 3) % RH [jis-c5101-1-2019].
- Endurance: duration and voltage multiple left to the sectional/detail spec; informative guidance 1 000 h or 2 000 h standard, 8 000 h extended with an intermediate measurement at 2 000 h [jis-c5101-1-2019].
- Accelerated damp heat recommended durations 168 h, 504 h or 1 000 h [jis-c5101-1-2019].
- SMD mounting substrate: glass-epoxy 1.6 ± 0.20 mm or 0.8 ± 0.10 mm; alumina ≥ 0.635 ± 0.05 mm [jis-c5101-1-2019].
- Climatic sequence: dry heat at UCT 16 h; damp heat cyclic Db first cycle 55 °C, 24 h; cold at LCT 2 h [jis-c5101-1-2019].

## 3. Capacitance and tan δ measurement conditions

### Class 1 (IEC 60384-21)
| CN | Frequency | Voltage | Source |
|---|---|---|---|
| ≤ 1 000 pF | 1 MHz (100 kHz allowed; 1 MHz referee) | ≤ 5 Vrms | [jis-c5101-21-2014] [hioki-lcr-2016] |
| > 1 000 pF | 1 kHz (100 kHz allowed; 1 kHz referee) | ≤ 5 Vrms | [jis-c5101-21-2014] [hioki-lcr-2016] |
- tan δ measured under the same conditions, instrument accuracy ≤ 3 × 10⁻⁴; post-test tan δ ≤ 2 × the initial limit [jis-c5101-21-2014].
- Vendor practice: Samsung CL ≤ 1 000 pF 1 MHz ± 10 %, > 1 000 pF 1 kHz ± 10 %, 0.5-5 Vrms [samsung-cl-ds]; KEMET 1.0 ± 0.2 Vrms at 1 MHz ± 10 % / 1 kHz ± 10 % with the same 1 000 pF split [kemet-c1100-cas]. Q limits: Q ≥ 1 000 for C ≥ 30 pF; Q ≥ 400 + 20C for C < 30 pF [samsung-cl-ds] [kemet-c1100-cas].

### Class 2 (IEC 60384-22), as reproduced by Hioki [hioki-lcr-2016]
| CN | UR | Frequency | Voltage |
|---|---|---|---|
| ≤ 100 pF | all | 1 MHz | 1.0 ± 0.2 Vrms |
| 100 pF < C ≤ 10 µF | ≥ 6.3 V ("6.3 V or more") | 1 kHz | 1.0 ± 0.2 Vrms |
| 100 pF < C ≤ 10 µF | ≤ 6.3 V ("6.3 V or less") | 1 kHz | 0.5 ± 0.2 Vrms |
| > 10 µF | all | 100 Hz or 120 Hz | 0.5 ± 0.2 Vrms |
- The "voltage" is the voltage across the sample, i.e. open-terminal voltage divided by output resistance and DUT impedance; DC bias not applied [hioki-lcr-2016].
- JIS C 5101-22:2014 Table 7 confirms columns "frequency / measuring voltage Vrms / referee voltage" and a "100 Hz or 120 Hz" row; cell values lost [jis-c5101-22-2014]. Capacitance is judged "assuming 1 000 h of ageing" unless the detail spec says otherwise (Annex B) [jis-c5101-22-2014].
- tan δ (2011 ed.): accuracy ≤ 1 × 10⁻³; limit 0.035 max for all subclasses, or the detail-spec value; post-test ≤ 2× [jis-c5101-22-2014]. Ed. 4 (2024) has a Table 5 "Tangent of loss angle limits" with 20 °C and 25 °C variants [iec-60384-22-2024-pv].
- IEC 60384-22:2011 change note: "measuring frequency of 1 MHz reduced to 1 kHz for 100 pF" (S) [iec-60384-22-2011-abs] (see Conflicts).

### Vendor statements of Class 2 conditions
| Vendor | ≤ 10 µF | > 10 µF | Source |
|---|---|---|---|
| Samsung CL | 1 kHz ± 10 %, 1.0 ± 0.2 Vrms | 120 Hz ± 20 %, 0.5 ± 0.1 Vrms | [samsung-cl-ds] |
| TDK (general spec) (S) | 1 kHz, 1.0 ± 0.2 Vrms (1 000 pF < C ≤ 10 µF); 1 MHz for C ≤ 1 000 pF | 120 Hz, 0.5 ± 0.2 Vrms | [tdk-faq-0008] |
| Murata (SimSurfing data) | 1 kHz; 1 Vrms if UR ≥ 10 V, 0.5 Vrms if UR ≤ 6.3 V | 120 Hz, 0.5 Vrms | [murata-simsurfing] |
| Murata (example parts) | GRM188R60J106K (10 µF 6.3 V): 1 ± 0.1 kHz / 0.5 ± 0.1 Vrms; GRM188B11H103K: 1 ± 0.1 kHz / 1.0 ± 0.2 Vrms | — | [murata-meas-prec] |
| Würth WCAP-CSGP | 1 ± 0.2 Vrms, 1 kHz ± 10 %, 25 °C; general test conditions +20 °C, 35 % RH | — | [wurth-885012206095] |
| KEMET X7R | 1.0 ± 0.2 Vrms, 1 kHz ± 10 % | 120 Hz ± 10 Hz, 0.5 ± 0.1 Vrms (S) | [kemet-c1100-cas] [kemet-x7r-c1075] |
- Murata points to JIS C 5101-1 (1998) sub-clause 4.7 for the nominal-value conditions [murata-faq-0007].

## 4. Temperature characteristic codes (IEC vs EIA)
- Class 1 (IEC 60384-21:2024 Table 2, reference 20 °C): α and tolerance defined from the capacitance change between 20 °C and 85 °C; e.g. 0 ± 30 ppm/K = subclass 1B, letter code "CG" (≈ EIA C0G); −750 ± 120 = 1B "UJ"; −1 000 and −1 500 ± 250 = 1F; SL = +140 ≥ α ≥ −1 000 (1C, not inspected) [iec-60384-21-2024-pv]. Table 3 gives the permitted ΔC in parts per 1 000 at −55…+125 °C (e.g. CG at +125 °C: −3.15/+3.15 ‰) [iec-60384-21-2024-pv]. 25 °C reference values are in Annex B [iec-60384-21-2024-pv].
- Class 1 preferred tolerances: E6 ±20 % (M), E12 ±10 % (K), E24 ±5/±2/±1 % (J/G/F); for CN < 10 pF ±2/±1/±0.5/±0.25/±0.1 pF (G/F/D/C/B) [iec-60384-21-2024-pv].
- Class 2 (IEC CDV 60384-22 Table 3, reference 20 °C, ΔC without DC bias): 2B ±10 %, 2C ±20 %, 2D +20/−30 %, 2E +22/−56 %, 2F +30/−80 %, 2R ±15 %; with-DC-bias limits left to the detail spec [iec-cdv-60384-22-2023].
- Class 2 temperature-range digit: 0 = −55/+150, 1 = −55/+125, 2 = −55/+85, 3 = −40/+85, 4 = −25/+85, 6 = +10/+85 °C; example "2C1" = ±20 % over −55…+125 °C [iec-cdv-60384-22-2023]. Mapping X7R ≈ 2R1 and X5R ≈ 2R2 is an inference from the tables, not stated in the source.
- Class 2 preferred tolerances: Z (−20/+80 %), S (−20/+50 %), M (±20 %), K (±10 %), from E3/E6/E12 [iec-cdv-60384-22-2023].
- IEC uses 20 °C as the TC reference and added 25 °C (Annex C, normative in Ed. 4); EIA codes use 25 °C [iec-60384-22-2024-pv] [iec-cdv-60384-22-2023].

## 5. Ratings: climatic category, rated and category voltage
- Preferred climatic categories (both -21 and -22): LCT −55, −40, −25, −10, +10 °C; UCT +70, +85, +100, +125 °C (+150 °C added for Class 2); damp heat steady state (40 °C, 93 % RH) duration 4, 10, 21 or 56 days [iec-60384-21-2024-pv] [iec-cdv-60384-22-2023] [jis-c5101-22-2014]. Category code format follows IEC 60068-1:2013 Annex A [iec-60384-21-2024-pv].
- Rated voltage UR from ISO 3 R5 series (R10 if needed); DC + peak AC (or p-p AC, whichever greater) must not exceed UR [iec-60384-21-2024-pv] [iec-cdv-60384-22-2023].
- Rated temperature TR = UCT if UCT ≤ 125 °C [iec-60384-21-2024-pv] [iec-cdv-60384-22-2023].
- Category voltage UC = UR when UCT ≤ 125 °C, except high-volumetric Class 2 parts with UR ≤ 16 V and TR = 85 °C: UC at 125 °C = 0.63 × UR (2.5→1.6, 4→2.5, 6.3→4, 10→6.3, 16→10 V; Table 1) [iec-cdv-60384-22-2023]. Endurance then splits into Table 15 (UC = UR) and Table 16 (UC ≠ UR) [iec-60384-22-2024-pv].

## 6. Insulation resistance
- Test voltage: ≤ UR for UR ≤ 1 kV (UR as referee); 1 kV for UR > 1 kV; 60 ± 5 s; charging current ≤ 0.05 A; source R × CN ≤ 1 s [jis-c5101-22-2014] [jis-c5101-21-2014].
- Post-test IR limits, IEC 60384-22:2011 (via JIS 2014): after climatic sequence / damp heat ≥ 1 000 MΩ or Ri·CN ≥ 25 s, whichever smaller; after endurance ≥ 2 000 MΩ or 50 s [jis-c5101-22-2014].
- Post-test IR limits, IEC 60384-21:2011 (via JIS 2014): after climatic sequence / damp heat ≥ 2 500 MΩ or 25 s; after endurance ≥ 4 000 MΩ or 40 s [jis-c5101-21-2014].
- Initial IR limit (4.5.3.3) not legible in either JIS HTML (see Gaps).

| Vendor | Initial IR limit | Test condition | Source |
|---|---|---|---|
| Samsung CL | 10 000 MΩ or 500 MΩ·µF (smaller); UR < 16 V: 10 000 MΩ or 100 MΩ·µF | UR, 60-120 s | [samsung-cl-ds] |
| Murata GRM033R61H102 (1 nF 50 V) | ≥ 10 000 MΩ | UR, 1 min, ≤ 50 mA, normal temp | [murata-faq-0039] |
| Murata GRM188R60J106ME47 (10 µF 6.3 V X5R) | ≥ 50 ΩF (≈ 5 MΩ) | same | [murata-faq-0039] |
| Würth 885012206095 (100 nF 50 V X7R) | ≥ 5 GΩ (= 500 s × 100 nF) | VR for 120 s max | [wurth-885012206095] |
| KEMET C0G / X7R (CAS series) | 1 000 MΩ·µF or 100 GΩ / 500 MΩ·µF or 10 GΩ (smaller) | 500 V, 60 s, < 50 mA | [kemet-c1100-cas] |
| KEMET X7R commercial (S) | 1 000 MΩ·µF or 100 GΩ (lower) | UR, 120 ± 5 s, 25 °C | [kemet-x7r-c1075] |
| MIL-PRF-123 | +25 °C: 100 000 MΩ or 1 000 MΩ·µF; +125 °C: 10 000 MΩ or 100 MΩ·µF | — | [mil-spec-repo] |
- "ΩF" = s = MΩ·µF; limit = min(fixed R, τ/C), so large-C parts are governed by τ [murata-faq-0039].
- Post-damp-heat vendor limits are lower: Samsung 500 MΩ or 25 MΩ·µF after moisture resistance with bias; 1 000 MΩ or 50 MΩ·µF after humidity steady state and after high-temperature resistance [samsung-cl-ds] (match the IEC 25 s / 50 s form above).

## 7. Voltage proof (DWV)
- IEC 60384-21/-22 (2011): 1 min for qualification, 1 s for lot-by-lot; charging current ≤ 0.05 A; R1·CX ≤ 1 s; requirement no breakdown or flashover; test-voltage table (Table 8/9) cells lost in HTML [jis-c5101-21-2014] [jis-c5101-22-2014]. Ed. 4 lists "Table 6 – Test voltages" [iec-60384-22-2024-pv].
- Vendor: Samsung Class 1 300 % UR, Class 2 250 % UR, 1-5 s, < 50 mA [samsung-cl-ds]; Würth 250 % VR, 5 s, < 50 mA [wurth-885012206095]; KEMET X7R 250 % UR, 5 ± 1 s, ≤ 50 mA (S) [kemet-x7r-c1075].
- Generic IEC 60384-1 voltage-proof setup: voltmeter ≥ 10 000 Ω/V; charging capacitor ≥ 10 × specimen C [jis-c5101-1-2019].

## 8. Mechanical and assembly tests
| Test | IEC 60384-21/-22 (2011, via JIS) | Vendor practice |
|---|---|---|
| Substrate bending | D = 1, 2 or 3 mm, 1 bend, jig radius 5 mm (230 mm radius allowed for D ≤ 2 mm in -21), hold 5 s; 0.8 mm board for ≤ 1005M; ΔC under bend ≤ 5 % (Class 1), ≤ 10 % (Class 2) [jis-c5101-21-2014] [jis-c5101-22-2014]. Ed. 4 adds D for "very robust designs" [iec-60384-22-2024-pv] | Samsung 1 mm, 1.0 mm/s, R = 230 jig, supports drawn at 45 ± 1 mm, 5 s hold; ΔC ±5 % or ±0.5 pF (C1), ±12.5 % (X5R/X7R/X6S), ±30 % (Y5V) [samsung-cl-ds]; KEMET 1 mm at 1 mm/s; ΔC ±3 % or ±2 pF (C0G), ±12.5 % (X7R) [kemet-c1100-cas] |
| Shear / adhesion | push force 1, 2, 5 or 10 N [jis-c5101-22-2014] | Samsung 500 gf (200 gf for 0201), 10 ± 1 s [samsung-cl-ds]; Würth 2 N (0201), 5 N (0402/0603), 10 N (> 0603), 10 ± 1 s [wurth-885012206095]; KEMET 10 N, 10 ± 1 s [kemet-c1100-cas] |
| Resistance to soldering heat | bath (1608M-3216M): preheat 110-140 °C 30-60 s, 260 ± 5 °C 10 ± 1 s; SnPb reflow 235 ± 5 °C 10 ± 1 s [jis-c5101-22-2014] | Samsung 270 ± 5 °C 10 ± 1 s, preheat 80-100 °C/150-180 °C 60 s each, ΔC ±7.5 % (X5R/X7R), measure after 24 ± 2 h [samsung-cl-ds]; KEMET 260 ± 5 °C 10 ± 1 s [kemet-c1100-cas] |
| Solderability | SnPb 235 ± 5 °C 2 ± 0.2 s; SAC 245 ± 5 °C 3 ± 0.3 s [jis-c5101-22-2014] | Samsung SAC 245 ± 5 °C 3 ± 0.3 s, SnPb 235 ± 5 °C 5 ± 0.5 s, ≥ 75 % coverage [samsung-cl-ds] |
| Rapid change of temperature | 5 cycles, 30 min at each extreme; Class 2 only if UCT ≥ 110 °C [jis-c5101-22-2014] | Samsung/KEMET 5 cycles LCT/25 °C/UCT/25 °C, 30/2-3/30/2-3 min; ΔC ±7.5 % X7R [samsung-cl-ds] [kemet-c1100-cas] |

## 9. Damp heat and endurance
- Damp heat steady state: 40 °C, 93 % RH, 4/10/21/56 days by climatic category; no voltage unless the detail spec says so (Class 2: voltage applied to half the samples if specified; voltage proof at UR within 15 min after) [jis-c5101-21-2014] [jis-c5101-22-2014]. Class 1 post-test ΔC ≤ 2 % or 1 pF (3 % or 1 pF for SL) [jis-c5101-21-2014].
- Accelerated damp heat (MLCC-specific, IEC 60384-1 8.9 / -21/-22 5.19): 85 ± 2 °C, 85 ± 3 % RH; 168, 500 or 1 000 h; bias 50 V or UR (lower) through 100 kΩ (half) or 6.8 kΩ (half) series resistors; initial check at 1.5 ± 0.1 V; pass = IR ≥ 0.1 × initial [jis-c5101-21-2014] [jis-c5101-22-2014] [iec-60384-1-2021-toc].
- Endurance: at UCT (Table 17) or, when UC ≠ UR, at TR plus TB (100, 125, 150 °C); voltage and hours not legible / left to detail spec in the 2011 text [jis-c5101-21-2014] [jis-c5101-22-2014]. Post-test tan δ ≤ 2 × initial, IR per Section 6 [jis-c5101-22-2014].
- Vendor endurance: Samsung 1 000 +48/−0 h at max operating temperature, 200 % UR (150 % or 100 % UR for listed high-CV parts), ≤ 50 mA; ΔC ±12.5 % (X5R/X7R), ±25 % (X6S), ±30 % (Y5V) [samsung-cl-ds]. AEC-Q200 uses rated voltage, see `aec-q200-rev-e-2023.md`.
- Vendor humidity: Samsung 40 ± 2 °C, 90-95 % RH, 500 +12/−0 h, unbiased and at UR (moisture resistance) [samsung-cl-ds]; KEMET CAS 40 ± 2 °C, 90-95 % RH, 500 +24/−0 h at 250 VAC [kemet-c1100-cas]. Both are shorter and lower-RH than the IEC 21-day 93 % RH severity.

## 10. Class 2 ageing and the reference ("de-aged") measurement
- IEC special preconditioning (5.2): 1 h at UCT "or at such higher temperature as may be specified in the detail specification", then (24 ± 1) h recovery at standard atmosphere; purpose is to put the part in a defined state regardless of history; heating above Curie point "de-ages" [iec-cdv-60384-22-2023] [jis-c5101-22-2014].
- IEC 60384-22 Annex B (normative): ageing constant k = % capacitance loss per decade (e.g. 1 h → 10 h); the capacitance tolerance is referred to a standard ageing time of 1 000 h [jis-c5101-22-2014] [iec-60384-22-2024-pv].
- Vendor de-aging recipes: Samsung 150 °C +0/−10 °C 1 h, then 48 ± 4 h before initial and final measurements [samsung-cl-ds]; Würth 150 ± 10 °C 1 h, measure after 24 ± 2 h; none for Class 1 [wurth-885012206095]; DigiKey checklist 150 °C +0/−10 °C 1 h, 24 ± 2 h [digikey-mlcc-meas]; Murata "after 24 hours of heat treatment at 125 °C or higher" [murata-meas-prec].
- Referee time: KEMET indexes capacitance (incl. tolerance) to 48 h or 1 000 h depending on part; X7R aging < 3.0 %/decade-hour max for C1075 (S) [kemet-x7r-c1075]; EPCI notes 48 h / 1 000 h as common reference points with readings 24 h after last heat [epci-zednicek-2019].
- 150 °C for 1 h fully restores capacitance lost to DC-bias drift as well as ageing in Vishay's X7R tests [vishay-x7r-drift].

## 11. IEC 60384-14 (safety X/Y) — brief
- Scope: capacitors and RC units for AC mains ≤ 1 000 V AC (RMS), ≤ 100 Hz; also DC supplies ≤ 1 500 V DC; overvoltage categories from IEC 60664-1; includes a schedule of safety tests for national approval stations [iec-60384-14-2025-toc]. Clauses: 3.2.1/3.2.2 classification of X and Y; 5.13 damp heat (DHSS) with humidity grading; 5.14 impulse voltage; 5.15 endurance (separate for X and Y); 5.18 passive flammability [iec-60384-14-2025-toc].
- Peak impulse (≤ 1 µF): X1 4 kV, X2 2.5 kV, Y1 8 kV, Y2 5 kV, Y4 2.5 kV; above 1 µF X/Y2 values scale as Up(≤1 µF)/√(C/1 µF), Y1/Y4 fixed (T6, edition not stated) [techoverflow-xy]. Impulse 1.2/50 µs, 10 impulses of alternating polarity; X1, X2, Y2 typically rated 250 VAC with 1 500 VAC DWV [johanson-safety].
- MLCC example (KEMET CAS, X1/Y2 and X2 250 VAC, TÜV/ENEC + UL 60384-14 + CSA E60384-14): DWV X 1 075 VDC (4.3 UR), Y 1 500 VAC, 60 s, ≤ 50 mA; impulse 5 kV ×3 before endurance; endurance 125 ± 3 °C 1 000 h at 1.25 UR (X, 312.5 VAC) or 1.70 UR (Y, 425 VAC) with 1 000 Vrms for 0.1 s each hour; active flammability 20 discharges at 2.5 kV (X2) / 5 kV (X1/Y2); passive flammability category C [kemet-c1100-cas].

## 12. Why measured values disagree with the datasheet
- AC level: Class 2 capacitance falls when the applied AC is below the spec level; Murata states it decreases below 0.5 Vrms [murata-meas-prec]. With ALC off, a high-C DUT pulls the meter voltage down (voltage divider with the source resistance) so the reading is low; fix = ALC on, meter able to deliver the level, verify terminal voltage [murata-meas-prec] [tdk-faq-0008].
- Size of the effect: example 10.08 µF with ALC at 1.0 Vrms vs 7.24 µF with ALC off (level sagged to 0.2 Vrms) (S) [tdk-faq-0008].
- Arithmetic: a 10 µF part is 16 Ω at 1 kHz, 100 µF is 13 Ω at 120 Hz; Hioki 3506-10 output resistance 20 Ω (1 Ω only on ≥ 2.2 mF ranges at 1 kHz) [hioki-lcr-2016]. Inference (not in source): 1 V open-circuit into 20 Ω + 16 Ω reactive gives ≈ 0.62 V across the DUT, outside the 1.0 ± 0.2 V window.
- Which level applies: 10 µF 6.3 V X5R is specified at 0.5 Vrms by Murata [murata-meas-prec] and by the IEC/Hioki "≤ 6.3 V" row [hioki-lcr-2016], but Samsung/TDK use 1.0 Vrms up to 10 µF regardless of UR [samsung-cl-ds] [tdk-faq-0008]. The same part measured at 1.0 Vrms reads higher than at 0.5 Vrms (direction from [murata-meas-prec] AC-level statement; magnitude not quantified).
- Ageing clock: a part measured long after its last heat (reflow, bake) reads below the de-aged value by k × log10(t/t_ref); tolerance is referred to 1 000 h (IEC) or 48/1 000 h (KEMET), so incoming inspection 24 h after a 150 °C bake can read above nominal and shelf stock below it [jis-c5101-22-2014] [kemet-x7r-c1075]. Rates: see wiki `aging-class-2`.
- Frequency: C ≤ 100 pF at 1 MHz vs 1 kHz, and > 10 µF at 120 Hz vs 1 kHz, give different numbers; the spec frequency is part of the rating [hioki-lcr-2016] [murata-faq-0007].
- Mounted vs unmounted: IEC tolerance applies to the unmounted part [jis-c5101-22-2014]; humidity results apply unmounted, since mounting and coating change climatic behaviour [iec-60384-21-2024-pv].

## Conflicts
- De-aging temperature: IEC "UCT (or higher per detail spec), 1 h, recovery 24 ± 1 h" [iec-cdv-60384-22-2023] [jis-c5101-22-2014] vs Samsung 150 °C, 1 h, 48 ± 4 h [samsung-cl-ds] vs Würth/DigiKey 150 °C, 1 h, 24 ± 2 h [wurth-885012206095] [digikey-mlcc-meas] vs Murata ≥ 125 °C, 24 h [murata-meas-prec]. For an X5R (UCT 85 °C) the IEC default sits below the BaTiO3 Curie point (~125 °C, wiki `aging-class-2`), so it may not fully de-age unless the detail spec raises it (inference).
- Reference time for tolerance: IEC 60384-22 Annex B 1 000 h [jis-c5101-22-2014] vs KEMET 48 h or 1 000 h by part [kemet-x7r-c1075] vs "24 h after last heat" practice [epci-zednicek-2019].
- Class 2 measuring voltage for C ≤ 10 µF at UR ≤ 6.3 V: 0.5 ± 0.2 Vrms [hioki-lcr-2016] / 0.5 ± 0.1 Vrms [murata-meas-prec] vs 1.0 ± 0.2 Vrms [samsung-cl-ds] [tdk-faq-0008].
- > 10 µF voltage tolerance: 0.5 ± 0.2 Vrms [hioki-lcr-2016] [tdk-faq-0008] vs 0.5 ± 0.1 Vrms [samsung-cl-ds] [kemet-x7r-c1075]; frequency tolerance 120 Hz ± 20 % [samsung-cl-ds] vs ± 10 Hz [kemet-x7r-c1075].
- Class 2 C ≤ 100 pF frequency: 1 MHz [hioki-lcr-2016] vs the IEC 60384-22:2011 change note "1 MHz reduced to 1 kHz for 100 pF" (S) [iec-60384-22-2011-abs]. Unresolved which edition Hioki reproduces.
- Class 1 measuring voltage: IEC ≤ 5 Vrms [jis-c5101-21-2014] vs Samsung 0.5-5 Vrms [samsung-cl-ds] vs KEMET 1.0 ± 0.2 Vrms [kemet-c1100-cas] (vendor choices within the IEC limit).
- IR test time: IEC 60 ± 5 s [jis-c5101-22-2014] vs Würth 120 s max [wurth-885012206095], Samsung 60-120 s [samsung-cl-ds], KEMET 120 ± 5 s (S) [kemet-x7r-c1075].
- DWV duration: IEC 1 min (qualification) / 1 s (lot) [jis-c5101-22-2014] vs vendors 1-5 s or 5 s [samsung-cl-ds] [wurth-885012206095].
- Bending ΔC: IEC 2011 Class 2 ≤ 10 % under bend [jis-c5101-22-2014] vs Samsung/KEMET ±12.5 % for X7R [samsung-cl-ds] [kemet-c1100-cas] (different board/fixture and measurement point; not directly comparable).
- Class 2 temperature codes: IEC 2F +30/−80 % [iec-cdv-60384-22-2023] vs EIA Y5V +22/−82 % (wiki `eia-rs-198-dielectric-classes`).

## Gaps / unverified
- IEC 60384-22:2024 numeric tables (Table 4 measuring conditions, Table 5 tan δ, Table 6 test voltages, Table 13 damp heat, Tables 15-17 endurance, 5.9.1 deflection values incl. "very robust") not seen; only titles [iec-60384-22-2024-pv]. Values above are from the 2011 edition (JIS 2014) or the 2023 CDV.
- Initial IR limits in IEC 60384-21/-22 (4.5.3.3) not legible; the "10 GΩ or 500 s / 100 s for low UR" form is only vendor-stated [samsung-cl-ds] [wurth-885012206095].
- DWV multiple in IEC 60384-21/-22 tables (vendors use 2.5 × UR for Class 2, 3 × UR for Class 1) not confirmed in an IEC text.
- Endurance voltage multiple and duration in IEC 60384-22 (1.5 × or 2 × UR; 1 000 h) not confirmed; a Japanese vendor summary seen only in a search snippet stated 200 % UR for UR ≤ 250 V and 100 % for UR ≥ 630 V (publisher uncertain, not cited).
- Hioki table edition (2011 vs 2016/2019 of -22) unknown; check against IEC 60384-22:2024 Table 4.
- JIS C 5101-22 revision aligned to IEC 60384-22:2024: JSA draft PDF found but text not extractable; publication date unknown.
- EIA-198-1-F / EIA-198-2-E clause numbers and test values not read (paywalled; only listing text). EIA-521-A contents not read.
- Taiyo Yuden measurement-condition page not found in this session; TDK pages returned 403 (TDK values are second-hand via search snippet).
- IEC 60384-14 subclass rated-voltage bands (e.g. Y1 ≤ 500 VAC) and humidity grades not read from the standard; impulse values are T6.
- Murata MLCC series certified to IEC 60384-14 (e.g. GA3 series) not checked; only KEMET CAS confirmed [kemet-c1100-cas].
- A Murata FAQ (seen only as a search snippet, ID not confirmed) says SimSurfing frequency curves use a few tens of mV, so Class 2 curves read below nominal; not verified.
- IEC 60384-1 Ed. 6 referee-condition humidity and Table 2 IR measuring voltages not legible.
