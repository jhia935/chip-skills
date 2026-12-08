# MLCC Application Design Rules for Electrical Stress
_Collected: 2026-12-08 · raw research notes (immutable source material)_

Scope: application-side rules that keep an MLCC inside its electrical stress envelope: ripple current and self-heating, AC voltage limits, voltage derating (commercial, automotive, NASA, ESA), surge/pulse/dV/dt/hot-plug, ESD, high-voltage arc-over and safety (X/Y) parts, and a short pointer on piezo/acoustic effects. ESR/ESL physics, decoupling, bulk breakdown physics, AC-voltage coefficient of capacitance, ArcShield, GSFC construction rules and AEC-Q200 test tables are already in the wiki and are cited, not repeated (`wiki/concepts/esr-esl-srf.md`, `decoupling-design-rules.md`, `dielectric-breakdown.md`, `ac-voltage-coefficient-mlcc.md`, `wiki/entities/kemet-arcshield.md`, `resources/design-rules/gsfc-mlcc-space-spec-requirements.md`, `aec-q200-rev-e-2023.md`). PDFs were read page by page where they could be fetched. Pages that blocked fetching (TDK FAQ and app note, several Mouser/Farnell PDFs) are used only through search-result snippets and are marked "(snippet)". Lines marked "derived" are arithmetic done for this note, not source claims.

## Sources
| key | title | publisher | year/rev | tier | URL |
|---|---|---|---|---|---|
| [murata-faq-ac-use] | FAQ: Can I use Murata capacitors in a AC circuit? | Murata | n.d. (accessed 2026-12-08) | T1 | https://www.murata.com/support/faqs/products/capacitor/mlcc/char/0002 |
| [murata-faq-ripple] | FAQ: allowable ripple current / self-heating of MLCC | Murata | n.d. (accessed 2026-12-08) | T1 | https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/char/0001 |
| [murata-faq-overvoltage] | FAQ: Is it safe to use MLCCs in excess of the rated voltage? | Murata | n.d. (accessed 2026-12-08) | T1 | https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/char/0008 |
| [murata-caution] | Ceramic capacitor Caution / Notice (derating, estimated life) | Murata | n.d. (accessed 2026-12-08) | T1 | https://www.murata.com/en-global/products/capacitor/ceramiccapacitor/help/caution |
| [murata-faq-accel] | FAQ: voltage and temperature acceleration of capacitors | Murata | n.d. (accessed 2026-12-08) | T1 | https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/qlty/0012 |
| [murata-esd-article] | ESD Resistance of Capacitors | Murata (Capacitor Guide article) | 2017-07-27 | T6 | https://article.murata.com/article/esd-resistance-of-capacitors |
| [tdk-faq-ripple] | FAQ capacitors-0032 / -0033: MLCC allowable ripple current (snippet) | TDK | n.d. (HTTP 403 to fetch) | T1 | https://product.tdk.com/en/contact/faq/capacitors-0032.html |
| [tdk-faq-casesize] | FAQ capacitors-0035: ripple current vs case size (snippet) | TDK | n.d. (HTTP 403 to fetch) | T1 | https://product.tdk.com/en/contact/faq/capacitors-0035.html |
| [tdk-faq-esd] | FAQ capacitors-0095 / -0150: MLCC and ESD (snippet) | TDK | n.d. (HTTP 403 to fetch) | T1 | https://product.tdk.com/en/contact/faq/capacitors-0095.html |
| [tdk-snubber-an] | Challenges in Next Generation Power Semiconductors and Application of MLCCs (snippet) | TDK application note | n.d. (HTTP 403 to fetch) | T6 | https://product.tdk.com/en/techlibrary/applicationnote/snubber_mlcc.html |
| [kemet-ripple-techtopic] | Ripple Current and MLCC: Basic principles (TechTopic, rev3) | KEMET / YAGEO | rev3, n.d. | T6 | https://www.yageogroup.com/content/Resource%20Library/Technical%20Article/Ripple-current-Tech-Topics-rev3.pdf |
| [kemet-basics-pt3] | Ceramic Capacitor Basics Part 3, slides 7, 11, 12 | KEMET (Digi-Key PTM) | 2022-07-06 | T6 | https://www.digikey.com/en/ptm/k/kemet/ceramic-capacitor-basics-part-3/tutorial?slide=7 |
| [kemet-farnell-guide] | KEMET MLCC application guide, C0G vs X7R dV/dt and AC current (snippet) | KEMET (via Farnell) | n.d. | T6 | https://www.farnell.com/datasheets/4009799.pdf |
| [kemet-thermal-modeling] | Thermal modeling of MLCC stacks (presentation, snippet) | KEMET (J. Bultitude, SlideShare) | n.d. | T6 | https://de.slideshare.net/KEMETElectronics/thermal-modeling |
| [kemet-pulse-discharge] | KEMET Pulse Discharge C0G MLCCs (distributor product pages, snippet) | KEMET via TTI / Mouser | n.d. | T6 | https://www.tti.com/content/ttiinc/en/manufacturers/kemet/products/pulse-discharge-high-temperature-capacitor.html |
| [kemet-mlcc-design-2019] | MLCC Design and Characteristics (surface arcing, serial electrode) | KEMET | 2019 | T6 | existing raw note `resources/design-rules/kemet-mlcc-design-and-characteristics.md` |
| [kemet-hv-webinar] | KEMET webinar: High Voltage Ceramic Capacitors (SlideShare, snippet) | KEMET | n.d. | T6 | https://de.slideshare.net/IvanaGjorgjieva/kemet-webinar-high-voltage-ceramics-capacitors-shocking |
| [kyocera-design-06] | MLCC handling: Applied voltage | KYOCERA | n.d. (accessed 2026-12-08) | T1 | https://ele.kyocera.com/en/product/capacitor/ceramic/mlcc-handling/design-06/ |
| [kyocera-design-07] | MLCC handling: Applied voltage and self-heating temperature | KYOCERA | n.d. (accessed 2026-12-08) | T1 | https://ele.kyocera.com/en/product/capacitor/ceramic/mlcc-handling/design-07/ |
| [kyocera-avx-hv-web] | High Voltage Surface Mount Ceramic Capacitors (KGM page) + HV C0G datasheet (snippet) | KYOCERA AVX | n.d. | T1 | https://kyocera-avx.com/?p=3073 |
| [vishay-vj-commercial] | VJ Commercial Series datasheet, doc 45199 (snippet) | Vishay Vitramon | 2014 and 2026-05 revs | T1 | https://static6.arrow.com/aropdfconversion/da3a9100eaddebd134823cc5af3147fc23981ff2/vjcommercialseries.pdf |
| [vishay-esd-wp] | Vishay Automotive MLCCs for ESD Protection (white paper 45257) | Vishay Vitramon | rev 2020-07-09 | T6 | https://www.vishay.com/docs/45257/vishayautomlccsesdprotect.pdf |
| [vishay-hvarc-an] | HVArc Guard SMD Capacitors for Low-Power Voltage Multiplier Applications (AN 45058) | Vishay Vitramon | rev 2021-01-05 | T6 | https://www.vishay.com/docs/45058/hvarcgsmcapsforlpvoltmultappl.pdf |
| [vishay-x1y2-wp] | Advantages of Vishay vs. Competing X1/Y2 Multilayer Ceramic Safety Capacitors (45271) | Vishay Vitramon | rev 2025-10-17 | T6 | https://www.vishay.com/docs/45271/advvishayvscompmlcsafc.pdf |
| [vishay-safety-classes] | Vishay safety capacitor class table, IEC 60384-14 impulse levels (snippet) | Vishay (via Farnell) | n.d. | T1 | https://www.farnell.com/datasheets/2621571.pdf |
| [knowles-an0043] | AN0043 Issue 3: Design and coating of circuit board assemblies to limit flashover of MLCCs | Knowles (UK) / Syfer | Issue 3, n.d. | T6 | https://www.knowlescapacitors.com/getmedia/7c645dda-4b7b-4437-af26-599c83888c5c/an0043 |
| [knowles-an0030] | AN0030 Issue 2: High Voltage MLCC for use in Power Supplies | Syfer / Knowles | 2014-06 (PDF metadata) | T6 | https://www.knowlescapacitors.com/getmedia/063dcf19-e0ca-422b-937e-b06261d1ae88/AN0030 |
| [knowles-safety-blog] | Meet Safety Requirements at Higher Voltages with New Safety-Certified MLCCs | Knowles (S. Hopwood) | 2021-03-17 | T6 | https://blog.knowlescapacitors.com/blog/meet-safety-requirements-at-higher-voltages |
| [panasonic-esd] | Basics of ESD Suppression and Testing Processes | Panasonic Industry | n.d. | T6 | https://industrial.panasonic.com/kr/ds/ss/technical/p13 |
| [ecss-q-st-30-11c-r2] | ECSS-Q-ST-30-11C Rev.2, Derating – EEE components (cl. 5.4, 6.2, Table 6-1) | ESA / ECSS | 2021-06-23 | T2 | https://ecss.nl/wp-content/uploads/2022/07/ECSS-Q-ST-30-11C-Rev.2(23June2021).pdf |
| [nasa-eee-inst-002] | EEE-INST-002 Instructions for EEE Parts Selection, Screening, Qualification and Derating, Section C1 (Table 3A notes, Table 4) | NASA GSFC Code 562 | 5/03 (with Addendum 1) | T2 | https://s3vi.ndc.nasa.gov/ssri-kb/static/resources/EEE-INST-002_add1.pdf |
| [gsfc-s-311-p-838] | GSFC S-311-P-838 BME X7R space spec | NASA GSFC | rev B | T2 | existing raw note `resources/design-rules/gsfc-mlcc-space-spec-requirements.md` |
| [aec-q200-rev-e] | AEC-Q200 Rev E, Table 2 (ceramic) and Table 3 (aluminum) | Automotive Electronics Council | 2023-03-20 | T2 | existing raw note `resources/design-rules/aec-q200-rev-e-2023.md` |
| [ti-ssztda5] | TI technical article SSZTDA5 (hot-plug input ringing and damping) | Texas Instruments | 2025-09 | T6 | https://www.ti.com/document-viewer/lit/html/SSZTDA5/GUID-A708FC6E-38D2-4FCF-BEB3-0E9E75E1FCEC |
| [cadence-derating-blog] | An introduction to ceramic capacitor derating voltage (snippet) | Cadence PCB Resources | 2022 | T6 | https://resources.pcb.cadence.com/blog/2022-an-introduction-to-ceramic-capacitor-derating-voltage |

Cross-reference only (keys defined in sibling note `dr-03-life-and-humidity-reliability.md`): [teverovsky-runaway-2017].

## 1. Ripple current and self-heating

### 1.1 How vendors rate it
- There is no industry-standard method for measuring MLCC allowable ripple current [tdk-faq-ripple] (snippet).
- Murata: "no allowable current (ripple) specification" exists for ceramic capacitors; the load must be confirmed in the actual circuit [murata-faq-ripple].
- The common criterion is self-heating, not a current rating:
  - Murata, rated < 100 VDC: self-heating < 20 °C measured at 25 °C ambient, and the surface temperature in the real circuit must stay within the maximum operating temperature [murata-faq-ripple][murata-faq-ac-use].
  - Murata, X7R (R7) / X7T (D7) rated > 200 VDC: self-heating < 20 °C at 25 °C ambient [murata-faq-ripple].
  - Murata, U2J (7U) / C0G (5C) rated > 200 VDC: self-heating is low, so the allowable power is much higher than X7R; a load giving 20 °C rise at rated voltage "may be exceeded" [murata-faq-ripple].
  - TDK: maximum rise of 20 °C above ambient due to ripple current, for all MLCCs [tdk-faq-ripple] (snippet).
  - KYOCERA: Class 2 surface temperature rise ≤ 20 °C, checked at 25 °C room temperature; Class 1 limit is dielectric-dependent ("consult us") [kyocera-design-07].
  - KEMET thermal-risk zones: ≤ 25 °C above ambient low risk, > 25 to ≤ 50 °C medium, > 50 °C risk of thermal runaway [kemet-ripple-techtopic]. A KEMET training slide gives < 20 °C "safe for all applications", 20–50 °C medium, > 50 °C not recommended [kemet-basics-pt3] (see Conflicts).
- Measurement (Murata, X7R/X7T HV parts): K-type thermocouple of ø0.1 mm (low heat capacity), no radiant heat from neighbours, no convection airflow, no running cooling fan [murata-faq-ripple].
- Above 1 kHz Murata points to per-part voltage-vs-frequency limits in the detailed spec sheet [murata-faq-ripple]; sine-ripple self-heating reference data are downloadable from SimSurfing [murata-faq-ripple].

### 1.2 Power dissipation and thermal resistance
- P = I_rms² · ESR; steady state P_dis = ΔT / R_th, so ΔT = I_rms² · ESR · R_th (R_th in °C/W) [kemet-ripple-techtopic]. ESR must be taken at the ripple frequency; where it is unknown, extrapolate ESR and resonance from vendor or test data [ecss-q-st-30-11c-r2] (6.2.1e). ESR(f) physics: `wiki/concepts/esr-esl-srf.md`.
- R_th depends on MLCC design, ambient, PCB, pads and trace thickness [kemet-ripple-techtopic]; path through dielectric, electrodes, terminations, solder and PCB [kemet-thermal-modeling] (snippet).
- Worked example: ESR 40 mΩ, R_th 32 °C/W, 5 A_rms → P ≈ 1.01 W → ΔT ≈ 32 °C (KEMET zone 2, medium risk) [kemet-basics-pt3]. R_th values come from K-SIM [kemet-basics-pt3].
- Stack example: four-MLCC stack, 3640 0.22 µF, about 20 A_rms, 2·R_θMLCC ≈ 28 °C/W [kemet-thermal-modeling] (snippet).
- Measured comparison (1812, KEMET C1812C474KSJAC U2J, C1812C224KSGAC C0G, C1812C394KSRAC X7R): X7R reaches about 40 °C rise near 5 A_rms; C0G and U2J stay about 13 °C at 10 A_rms (read from Figure 1) [kemet-ripple-techtopic].
- K-SIM adjusts ESR at each temperature step in its temperature-rise plots, and ripple capability depends on the R_th set by the circuit traces [kemet-basics-pt3].
- Other factors besides I²R: ambient, PCB thermal properties, active/passive cooling, proximity to other heat sources [kemet-ripple-techtopic].

### 1.3 Case-size dependence
- Same power dissipation → larger case has more radiating area → lower ΔT → higher allowable ripple. But reaching the same C in a larger case raises ESR structurally, so it must be checked per part number [tdk-faq-casesize] (snippet).
- Same case size and same material → same thermal resistance [tdk-faq-casesize] (snippet).
- Tools: Murata SimSurfing (self-heating reference data) [murata-faq-ripple]; TDK SEAT lists allowable ripple current by part number [tdk-faq-casesize] (snippet); KEMET K-SIM gives R_th, AC current vs frequency and temperature rise [kemet-basics-pt3]. Wiki: `wiki/concepts/kemet-k-sim-tool.md`, `murata-spice-library-and-curves.md`.

### 1.4 Combining self-heating with the upper category temperature
- The capacitor surface temperature including self-heating must stay within the maximum operating temperature [murata-faq-ripple][murata-faq-ac-use]; the MLCC maximum temperature must never exceed the datasheet rated temperature [kemet-basics-pt3].
- ESA: internal heating due to ESR "can increase ageing" and should be covered by a temperature margin [ecss-q-st-30-11c-r2] (6.2.1d).
- Derived: T_amb,max = T_upper − ΔT_self. With ΔT_self = 20 °C: X7R (125 °C) → ambient ≤ 105 °C; X5R (85 °C) → ambient ≤ 65 °C. For space use the ECSS case-temperature curve (§3.3) applies on top.
- Excess heat degrades characteristics and reliability [murata-faq-ripple]; continued use above the upper temperature lowers capacitance, accelerates life deterioration and can end in short-circuit failure [tdk-faq-ripple] (snippet).

## 2. AC voltage limits

| Rule | Statement | Source |
|---|---|---|
| DC + AC | zero-to-peak (DC + AC peak) ≤ rated DC voltage | [murata-faq-overvoltage][kyocera-design-06][murata-faq-ac-use] |
| Pure AC / pulse | peak-to-peak ≤ rated DC voltage | [murata-faq-overvoltage][kyocera-design-06] |
| KEMET rule 1 | V_P + V_DC < V_rated,DC | [kemet-ripple-techtopic] |
| KEMET rule 2 | V_P < V_rated,DC / 2, i.e. V_rms < V_R / (2√2) | [kemet-ripple-techtopic][kemet-basics-pt3] |

- The KEMET rule 2 and the Murata/KYOCERA peak-to-peak rule are the same limit for symmetric AC (derived: V_pp = 2·V_P ≤ V_R).
- Examples: C0G 1210 33 nF 500 VDC → max 176 V_rms [kemet-basics-pt3]; KC-LINK 100 nF 650 V → max about 230 V_rms below about 65 kHz (voltage-limited), above about 65 kHz the limit becomes current/heating (20 °C) limited [kemet-basics-pt3].
- Two regimes: low frequency = voltage-limited (peak rules); high frequency = current-limited by I²R self-heating [kemet-ripple-techtopic][kyocera-design-07]. At constant V, higher f and higher C give higher current; at constant I, lower f and lower C give higher voltage [kemet-ripple-techtopic].
- Fast-rise pulses or high-frequency AC can affect reliability even within rated voltage [kyocera-design-07][kyocera-design-06]; dielectric loss under high-frequency or pulse voltage causes self-heating [murata-faq-ac-use].
- Class 1 vs Class 2: Class I dielectrics have higher ripple-current capability than Class II [kemet-ripple-techtopic]; C0G has much higher AC-current handling than X7R because its ESR is lower across frequency [kemet-farnell-guide] (snippet); U2J/C0G HV parts may exceed the 20 °C rule [murata-faq-ripple].
- AC (EMI-suppression) parts: allow for supply voltage rising up to 10 % above nominal [kyocera-design-06].
- Capacitance vs AC amplitude (Class 2): see `wiki/concepts/ac-voltage-coefficient-mlcc.md` (not repeated).

## 3. Voltage derating

### 3.1 Commercial and automotive vendor position
- Applied voltage including surge, static electricity and pulses must not exceed the rated voltage [murata-faq-overvoltage][kyocera-design-06]; Vishay: "DC voltage rating should not be exceeded in application" [vishay-hvarc-an].
- Murata gives no general fixed derating; it gives voltage-temperature derating curves above 105 °C, 125 °C and 150 °C product temperature for specific series (values only in figures) [murata-caution].
- Murata endurance test voltage is < 150 % of rated voltage for general parts and 100 % of rated voltage for one product family (Derating 7) [murata-caution].
- Murata consumer parts: estimated life > 5 years; can be extended beyond 5 years at ≤ 80 % of rated voltage and ≤ (max operating temperature − 20 °C). Estimated life = time to 1 % cumulative failure; reference only, not a guarantee [murata-caution].
- Why derating extends life (Murata empirical model, voltage exponent n = 3, temperature constant θ = 8 °C): 1,000 h at 85 °C / 20 V ≈ 362,039 h (≈ 41 years) at 65 °C / 5 V [murata-faq-accel]. Derived check: (20/5)³ × 2^(20/8) = 64 × 5.66 ≈ 362.
- Generic industry rule of thumb: choose V_R ≥ 2 × applied voltage (≈ 50 % derating) [cadence-derating-blog] (snippet). No vendor or AEC document found that sets 50 % as a requirement.
- AEC-Q200 is a qualification standard, not a derating rule: Table 2 (ceramic) DWV = 250 % rated voltage [aec-q200-rev-e]. No automotive OEM derating rule was found (see Gaps).

### 3.2 NASA GSFC EEE-INST-002
- Table 4: ceramic (CCR, CKS, CKR, CDR) voltage derating factor 0.60, maximum ambient 110 °C [nasa-eee-inst-002].
- Note 1/: the factor applies to the sum of peak AC ripple and DC polarizing voltage [nasa-eee-inst-002].
- Note 2/: for < 10 Vdc applications, CCR/CKR/CDR parts shall be rated ≥ 100 Vdc [nasa-eee-inst-002].
- Table 3A note 6/: low-voltage failure mechanism in MLCCs with thin dielectrics or large voids/defects; Level 1 < 10 V use needs V_R ≥ 100 Vdc and flight-lot MIL-PRF-123 Group B HSSLV; Level 2 may use < 100 Vdc parts if lots pass that test [nasa-eee-inst-002].
- Comparison in same table: glass 0.50 / 110 °C; plastic film 0.60 / 85 °C; solid tantalum 0.50 at 70 °C and 0.30 at 110 °C [nasa-eee-inst-002].
- Space BME X7R construction (S-311-P-838): screening V_BR ≥ 6 × V_R, DWV 2.5 × V_R, life test at 2 × V_R / 125 °C [gsfc-s-311-p-838].

### 3.3 ESA ECSS-Q-ST-30-11C Rev.2 (family-group 01-01 and 01-02, ceramic)
- Stress = sum of steady-state voltage and AC voltage; must not exceed the load ratio [ecss-q-st-30-11c-r2] (6.2.1a).
- Table 6-1: voltage load ratio 60 % of rated up to 85 °C case temperature, falling linearly to 40 % at 110 °C; curve ends at 110 °C case [ecss-q-st-30-11c-r2].
- "The dV/dt rating capability of the capacitors shall be respected" [ecss-q-st-30-11c-r2] (6.2.3a).
- Transients (5.4.2): if surge ratings exist, apply the same derating as steady state; if not, transients must stay below the steady-state maximum ratings; repeated/periodic transients take steady-state derating; exception for ceramic capacitor voltage: ≤ steady-state derated value + 10 % or 80 % of rated, whichever is lower [ecss-q-st-30-11c-r2].

### 3.4 BME thin-layer caveat (rated voltage vs field)
- Rated voltage is not a field. Field, not voltage, drives degradation; same-rated parts can differ about 3× in dielectric thickness, so V_test/V_R derating rules do not transfer between such parts [teverovsky-runaway-2017] (via dr-03).
- Derived from S-311-P-838 minimum fired thickness [gsfc-s-311-p-838]: 25 V / 7.1 µm ≈ 3.5 V/µm; 50 V / 8.4 µm ≈ 6.0 V/µm; 100 V / 15.2 µm ≈ 6.6 V/µm at rated voltage for space-grade parts. With the 0.60 factor: ≈ 2.1, 3.6, 3.9 V/µm.
- The NASA < 10 V rule (§3.2) is a thickness rule in disguise: it forces thicker layers for low-voltage rails [nasa-eee-inst-002].
- DC-bias capacitance loss is also field-driven: see `wiki/concepts/dc-bias-derating.md`.

## 4. Surge, pulse, dV/dt, inrush and hot-plug

- Vendor position for MLCCs: abnormal voltages (surge, static, pulse) and transient resonance on switch-on/off must not exceed rated voltage [murata-faq-overvoltage][murata-faq-ac-use][kyocera-design-06]. No general MLCC "surge voltage rating" (multiple of U_R) was found from Murata, TDK, KYOCERA or KEMET (see Gaps).
- DWV is a production/qualification screen, not an application rating: 250 % U_R (AEC-Q200 ceramic, Table 2 item 19a) [aec-q200-rev-e] (duration/current limit not in the raw note; the wiki's "1–5 s, < 50 mA" is uncited); Vishay VJ commercial: 250 % for ≤ 250 VDC, ≥ 150 % for 500 VDC, ≥ 120 % for 630 and 1000 VDC (2014 rev) [vishay-vj-commercial] (snippet); KYOCERA AVX HV C0G: ≥ 120 % rated for 5 s at 50 mA max [kyocera-avx-hv-web] (snippet). TDK describes withstand voltage as tolerance to a single abnormal event such as a lightning surge; repeated events must stay within rated voltage [tdk-faq-esd] (snippet).
- AEC-Q200 Rev E Table 2 (ceramic capacitors) has no surge-voltage test; test 27 "Surge Voltage" (JIS C 5101-1) is in Table 3 (aluminum electrolytic) [aec-q200-rev-e].
- dV/dt: ECSS requires the dV/dt rating be respected [ecss-q-st-30-11c-r2]. TDK evaluated snubber MLCCs at 400 V/µs and 4,000 V/µs; higher dV/dt gave greater temperature rise; keep ΔT ≤ 20 °C [tdk-snubber-an] (snippet). C0G is rated strong for high dV/dt, X7R weak [kemet-farnell-guide] (snippet).
- Pulse-discharge parts: KEMET C0G pulse-discharge series rated 1,000–3,500 V pulse discharge, discharge pulse width typically 100 ns, EIA 2824 to 3640 (fact sheet also 4540) [kemet-pulse-discharge] (snippet). C0G shows no capacitance change with time and voltage [kemet-pulse-discharge] (snippet).
- Energy: stored energy E = ½·C·V²; for Class 2, C falls with voltage (VCC), so energy absorbed is less than nameplate suggests [vishay-esd-wp] (qualitative). Discharge current i = C·dV/dt (physics).
- Hot-plug: cable inductance plus a low-ESR ceramic input capacitor rings to "almost twice" the DC value; a 12 V system (18 V max) can see about 36 V; a 48 V system (54 V steady) can exceed 100 V and damage 80 V-rated parts [ti-ssztda5]. Mitigation: damping capacitor C_d ≥ 3 × C1 with series R near Z_o (example 150 µF, Z_o 0.5 Ω) [ti-ssztda5].
- Derived design rule for hot-plugged inputs: either V_R ≥ 2 × V_in,max (undamped), or damp/clamp the input so peak ≤ V_R (ESA: ≤ derated value + 10 % / 80 % V_R for space).

## 5. ESD

### 5.1 Test models
| Standard | C_d | R_d | Notes | Source |
|---|---|---|---|---|
| AEC-Q200-002 (HBM) | 150 pF | 2,000 Ω | contact (DC) to 8 kV, air (AD) 12–25 kV | [murata-esd-article][vishay-esd-wp] |
| IEC 61000-4-2 | 150 pF | 330 Ω | contact L1–L4 = 2/4/6/8 kV; air L1–L4 = 2/4/8/15 kV | [vishay-esd-wp][panasonic-esd] |

- AEC-Q200-002 Rev B flow: start 6 kV DC; pass → 12 kV AD → 16 kV AD → 25 kV AD; fail → 2 kV DC → 1 kV / 4 kV ... down to 500 V DC; the part is rated at the last level passed [vishay-esd-wp].
- AEC-Q200-002 classes [murata-esd-article]:

| Class | Withstand | Class | Withstand |
|---|---|---|---|
| 1A | < 500 V DC | 4 | 6 to < 8 kV DC |
| 1B | 0.5 to < 1 kV DC | 5A | 8 to < 12 kV AD |
| 1C | 1 to < 2 kV DC | 5B | 12 to < 16 kV AD |
| 2 | 2 to < 4 kV DC | 5C | 16 to < 25 kV AD |
| 3 | 4 to < 6 kV DC | 6 | ≥ 25 kV AD |

- AEC-Q200 Rev E: ESD (test 17) post-test limit for ceramics = initial limits [aec-q200-rev-e]. Failure criteria used by Vishay: capacitance below spec or IR drop of one order of magnitude [vishay-esd-wp]; Murata used IR 1 MΩ [murata-esd-article].

### 5.2 Dependence on capacitance, voltage rating and size
- ESD resistance rises with capacitance of the part under test: for fixed charge voltage and C_d, larger C_DUT sees a lower voltage [murata-esd-article]; energy absorbed is proportional to capacitance [vishay-esd-wp]; absorption capacity grows with capacitance [tdk-faq-esd] (snippet). The trend is not universal because dielectric type and thickness also set withstand [murata-esd-article].
- Derived (ideal lossless charge sharing, V_DUT ≈ V_ch · C_d / (C_d + C_DUT), C_d = 150 pF): 8 kV onto 100 pF → 4.8 kV; onto 1 nF → 1.04 kV; onto 10 nF → 118 V. Small-C parts see most of the gun voltage.
- Small-capacitance and small-size capacitors have lower immunity; with IEC 61000-4-2 contact discharge, characteristics changed significantly at ≥ 8 kV; repeated ESD caused internal shorts and higher leakage [panasonic-esd].
- Rated voltage is not an ESD rating: a DC breakdown test gives the maximum sustained voltage, not the ESD level [tdk-faq-esd] (snippet).
- Data point: Vishay automotive ESD X7R PME series, all AEC-Q200-002 level 6; IEC 61000-4-2 contact/air level 3 for 0603 1–8.2 nF (100 V) and 0805 1–10 nF (200 V), level 4 for 0603 10–100 nF, 0805 15–150 nF, 1206 10–1000 nF [vishay-esd-wp].
- Murata tested GCM 0402 X7R 50 V at 150 pF / 2 kΩ, 5 discharges per polarity, 10 pcs, 22 ± 5 °C, 30–60 % RH; 25 kV was the equipment limit (results only in a figure) [murata-esd-article].
- KYOCERA and Murata treat static electricity as an "abnormal voltage" that must not exceed rated voltage [kyocera-design-06][murata-faq-overvoltage], which for small-C low-V parts conflicts with using them as ESD shunts (see Conflicts).

## 6. High-voltage MLCC design rules

### 6.1 Surface arc-over (flashover)
- Mechanism: field across the chip surface ionizes air between opposing terminations, or between a termination and the first opposite-polarity electrode; arc inception rises with humidity and contamination (solder balls, flux residue) [knowles-an0043][kemet-mlcc-design-2019]. Higher-K dielectrics and higher capacitance are more susceptible; C0G/NP0 usually not affected [knowles-an0043].
- Thresholds stated by vendors: risk increases at > 1,000 V applied [vishay-hvarc-an]; yet Vishay shows a typical arc-over failure on an 1812 X7R 100 nF 500 VDC part [vishay-hvarc-an]. KYOCERA AVX HV range 600–5,000 V "may require protective surface coating to prevent external arcing" [kyocera-avx-hv-web]. Knowles gives no voltage threshold [knowles-an0043].
- Spacing rule of thumb: about 1 mm per 1,000 V [kemet-hv-webinar] (snippet, third-party slide deck).
- Board design (Knowles): pads well spaced with radiused corners, maximize creepage; PCB pads (heel fillet per IPC-7351 / IPC-610) are often the shortest flashover path; avoid vias and buried layers under the chip; prefer (1) slot routed fully under the chip, (2) routed recess, (3) solder-mask removal under the chip; water-soluble flux residues promote migration under HV fields [knowles-an0043].
- Coating: most vendors' HV MLCCs need conformal coating of the PCB after assembly; pre-coated parts or OSPs may not survive reflow and cleaning [knowles-an0043]. Coating issues: cannot rework, air gaps or damage under the coating defeat it [kemet-mlcc-design-2019].

### 6.2 Internal designs that avoid coating
- Serial (floating) electrode: N internal series sections reduce field per section; capacitance in the package is lowered (C_total = C/N), voltage capability raised, flex-crack failure probability reduced [kemet-mlcc-design-2019].
- Shield designs: KEMET ArcShield (500–1,000 V, 0603–2225; see `wiki/entities/kemet-arcshield.md`); Vishay HVArc Guard (C0G and X7R, 250–2,500 V codes, 0805–2225) removes the need to coat part or board [vishay-hvarc-an].
- Series MLCCs on the board need voltage-balancing resistors [kyocera-design-06].

### 6.3 Partial discharge
- NASA: partial-discharge testing is required only for HV capacitors like MIL-PRF-49467 rated ≥ 1,000 V; it may affect capacitor design and should be done by the manufacturer [nasa-eee-inst-002] (Table 3A note 7/).

### 6.4 Safety-rated (X/Y) MLCCs
- IEC 60384-14 impulse levels: X1 4.0 kV, X2 2.5 kV, Y1 8.0 kV, Y2 5.0 kV [vishay-safety-classes] (snippet).
- Knowles families: SYX/UYX Y2/X1 250/305 VAC, 5 kV impulse, 1 kVdc, 1808–2220, guaranteed 4 mm creepage, 100 % DWV at 4 kV; S3X X2 305 VAC and S2X X2 250 VAC, 2.5 kV impulse; humidity robustness grade III; certified to UL/EN 60384-14 [knowles-safety-blog].
- Use: X (Y3/X2) across the line, Y (Y2/X1) line-to-ground [knowles-an0030]; Class-Y gives line-to-ground protection [knowles-safety-blog].
- Margin data: 2220 X7R 250 VAC X1/Y2 parts, impulse per IEC 60384-14 (IEC 60060-1 waveform), start 5 kV, 3 pulses at 10 s intervals, steps of 250 V: average impulse breakdown 6,125 to > 8,500 V across four vendors, decreasing with capacitance from 1 nF to 4.7 nF [vishay-x1y2-wp].
- Ordinary HV MLCCs are not substitutes for certified X/Y parts in mains positions (certification is per part) [knowles-safety-blog] (implied by certification scope).

## 7. Piezoelectric, acoustic and microphonic effects (brief)
- Class 2 (BaTiO₃) parts are piezo/electrostrictive: AC or pulse voltage makes the chip vibrate (audible "singing"), and mechanical shock/vibration generates voltage (microphonics). Covered in `wiki/concepts/mlcc-acoustic-noise.md` and `piezoelectricity-batio3.md`; no new numbers collected here.
- Electrical-stress link: high dV/dt raises heating in snubber MLCCs [tdk-snubber-an] (snippet); C0G (non-ferroelectric) is the usual choice where acoustic noise, high dV/dt or high AC current matter [kemet-ripple-techtopic][kemet-farnell-guide].

## Conflicts
- Self-heating limit: Murata/TDK/KYOCERA ΔT < 20 °C (25 °C ambient) [murata-faq-ripple][tdk-faq-ripple][kyocera-design-07] vs KEMET TechTopic "low risk" up to 25 °C [kemet-ripple-techtopic] vs KEMET training "safe" < 20 °C [kemet-basics-pt3]. Murata also allows > 20 °C for HV C0G/U2J [murata-faq-ripple].
- Rating vs no rating: Murata says no allowable ripple-current specification exists [murata-faq-ripple]; TDK publishes allowable ripple per part number in SEAT [tdk-faq-casesize] (snippet).
- Space derating: EEE-INST-002 factor 0.60 at ≤ 110 °C ambient [nasa-eee-inst-002]; ECSS 60 % to 85 °C case then linear to 40 % at 110 °C [ecss-q-st-30-11c-r2]; generic 50 % rule of thumb [cadence-derating-blog]. "50 % for ceramic" was not found in EEE-INST-002.
- Arc-over onset: > 1,000 V [vishay-hvarc-an] vs a documented failure at 500 VDC (same source) and coating advice from 600 V [kyocera-avx-hv-web]. The often-quoted 250–500 V threshold was not found in any fetched vendor text.
- HV DWV level: Vishay VJ commercial ≥ 120 % at 630/1000 VDC (2014) [vishay-vj-commercial] (snippet); Vishay Hi-Rel and older X7R HV sheets 150 % at 1,000 V and 200 % at 500 V (same snippet set); KYOCERA AVX 120 % [kyocera-avx-hv-web] (snippet).
- ESD vs rated-voltage rule: Murata/KYOCERA say static electricity must not exceed rated voltage [murata-faq-overvoltage][kyocera-design-06], while Vishay sells 100–200 V MLCCs as ESD absorbers rated AEC-Q200-002 class 6 [vishay-esd-wp].

## Gaps / unverified
- Generic MLCC surge rating of 1.2–1.5 × U_R: not found in any fetched source. Treat as unverified.
- AEC-Q200-002 primary document (aecouncil.com) could not be fetched (TLS error); class table and network values come from Murata and Vishay secondary text.
- TDK FAQ and TDK snubber app note pages returned HTTP 403; all TDK claims are snippet-level.
- MIL-STD-975 / MIL-STD-1547 ceramic derating factors: not found. NAVSEA SD-18 capacitor derating PDF returned 403.
- Automotive OEM derating rules (for example GMW, VW or Toyota internal specs): none found publicly.
- Murata "Derating 7" (100 % test voltage) family: page summary was ambiguous on whether it is a consumer-only or automotive family; check the caution page figures directly.
- Commercial thin-layer BME rated field (V/µm): not sourced here; `wiki/concepts/dielectric-breakdown.md` gives ≈ 25 V/µm without a primary citation, while space parts derived above are 3.5–6.6 V/µm. Needs cross-section data of commercial high-CV parts.
- Per-case-size R_th (°C/W) for 0402–1210 on a standard board: no vendor table found; only the K-SIM 32 °C/W example and the 3640 stack figure.
- KEMET pulse-discharge energy-density and peak-current curves: in fact-sheet figures, not extracted.
- 1 mm per 1,000 V spacing rule is from a third-party slide snippet; no IPC-2221 or IEC 60664 creepage table was fetched for this note.
- IEC 60384-14 impulse table is snippet-level from a Vishay datasheet; the standard itself was not read.
