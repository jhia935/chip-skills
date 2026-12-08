# Board-Level and Mechanical Reliability of Mounted MLCCs
_Collected: 2026-12-08 · raw research notes (immutable source material)_

Scope: what happens to an MLCC after it is soldered: board flex and depaneling cracks, solder-joint fatigue under temperature cycling, soldering and rework thermal shock, mechanical shock and vibration, pick-and-place damage, and stress from coatings, underfill and adhesives. Complements `wiki/concepts/failure-modes-mlcc.md`, `wiki/concepts/mlcc-pcb-layout-rules.md` and `wiki/concepts/soft-termination-mlcc.md`, and does not repeat them. It reuses the local notes `resources/design-rules/aec-q200-rev-e-2023.md` and `resources/literature/nasa-cracking-low-voltage-mlcc.md`. Vendor PDFs were read as text or page images through WebFetch. Several TDK pages returned HTTP 403, so the only TDK numbers appear under Gaps.

## Sources
| key | title | publisher | year/rev | tier | URL |
|---|---|---|---|---|---|
| [aec-q200-rev-e-2023] | AEC-Q200 Stress Test Qualification for Passive Components (local notes) | Automotive Electronics Council | Rev E, 2023-03-20 | T2 | local: `resources/design-rules/aec-q200-rev-e-2023.md` |
| [teverovsky-cracking-2018] | Cracking Problems in Low-Voltage Chip Ceramic Capacitors (local notes) | NASA NEPP / GSFC, A. Teverovsky | 2018 | T3 | local: `resources/literature/nasa-cracking-low-voltage-mlcc.md` |
| [teverovsky-manual-solder-2011] | Why Ceramic Capacitors Fracture during Manual Soldering and How to Avoid Failures (NEPP ETW slides) | NASA NEPP / GSFC, A. Teverovsky | 2011-06 | T3 | https://ntrs.nasa.gov/api/citations/20110023455/downloads/20110023455.pdf |
| [knowles-an0002] | Bend Testing: Methods and International Specifications, AN0002 | Knowles (Syfer) | Issue 6, n.d. (data 2007) | T6 | https://www.knowlescapacitors.com/getmedia/036d0e38-d42b-465b-9840-7d3558854055/an0002 |
| [knowles-5mm-flex] | Flexibility of Multilayer Ceramic Capacitors (automotive MLCCs and mechanical crack resistance) | Knowles Precision Devices | n.d. (cites AEC-Q200 Rev D 2010) | T6 | https://www.knowlescapacitors.com/getattachment/Products/Capacitors/SMDCap/Technical-Article-5mm-Board-Flex-(002).pdf?lang=en-US |
| [prymak-carts-2009] | Flexible Termination – Reliability in Stringent Environments | KEMET (J. Prymak et al.), CARTS USA | 2009-03 | T3 | https://smtnet.com/library/files/upload/Flexible_Termination_ Reliability_in_Stringent_Environments.pdf |
| [avx-flexiterm-ds] | MLCC with FLEXITERM: General Specifications / Specifications and Test Methods (catalog pp. 58–62) | AVX (now KYOCERA AVX) | n.d. | T1 | https://assets.rs-online.com/v1699466173/Datasheets/74464c245b570d14b64f1fd72f169b0f.pdf |
| [maxwell-avx-assembly] | Assembly Induced Defects (J. Maxwell) | AVX Technical Information | n.d. (refs to 1989) | T6 | https://www.kyocera-avx.com/docs/techinfo/SurfaceMountCapacitors/assembly.pdf |
| [murata-gcm32-spec] | GCM32ER71H475KA55-01A specification (AEC-Q200 tests + Caution/Notice) | Murata | rev 01A, n.d. | T1 | https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7171/GCM32ER71H475KA55L.pdf |
| [murata-grm32-testsheet] | Test Sheet GRM32 series, QMC-GR2-0691 (GRM32EC80J227ME01) | Murata | 2023-04-11 | T1 | https://pim.murata.com/asset/pim4/ceramicCapacitorSMD/GRM32EC80J227ME01_QMC-GR2-0691_PDF_CERAMICCAPACITORSMD |
| [murata-strain-article] | Strain crack mechanism and preventive measures for MLCC | Murata Capacitor Guide | n.d. | T6 | https://article.murata.com/article/strain-crack-mechanism-and-preventive-measures-for-mlcc |
| [murata-layout-article] | Layout helps prevent chip MLCC from cracking | Murata Capacitor Guide | n.d. | T6 | https://article.murata.com/article/layout-helps-prevent-chip-mlcc-from-cracking |
| [murata-faq-mnt0004] | FAQ: soldering preheat ΔT and solder height (mnt/0004) | Murata | accessed 2026-12-08 | T6 | https://www.murata.com/en-global/support/faqs/capacitor/ceramiccapacitor/mnt/0004 |
| [kyocera-handling] | Safety Application Guide for MLCC: mounting-02, -05, -10, -14, -15 | KYOCERA | accessed 2026-12-08 | T6 | https://ele.kyocera.com/en/product/capacitor/ceramic/mlcc-handling/ |
| [vishay-solder-crack-wp] | Reducing Solder Cracks in MLCCs Due to Thermal Expansion (Doc. 45267) | Vishay Vitramon (P. Coppens, C. Makarov, E. Bershadsky) | 2023-09-04 | T5 | https://www.vishay.com/docs/45267/redsoldercracksinmlccs.pdf |
| [duffner-ipc-2002] | Component Damage From Printed Circuit Board Loading | Exponent (Duffner, Klopp, Wagner-Jauregg, Sire, Webster), IPC Printed Circuits Expo | 2002 | T3 | https://www.electronics.org/system/files/technical_resource/E24%2600006.pdf |
| [iconnect-9704a-2012] | IPC Sets Standards on Strain Gauge Tests (IPC/JEDEC-9704A) | I-Connect007 | 2012-05-14 | T6 | https://iconnect007.com/article/66378/ipc-sets-standards-on-strain-gauge-tests/66381/smt |
| [iconnect-9704-sgt] | Strain Gage Testing Standardization (Ahmad, Duggan, Hu, Ong, Ralph, Sethuraman, Shangguan) | I-Connect007 / SMT | c. 2006 | T6 | https://iconnect007.com/article/46674/strain-gage-testing-standardization/46677/smt |
| [vianco-sandia-2015] | Thermal Mechanical Fatigue of a 56 I/O QFN Package (FEA incl. LCC, conformal coat, underfill), SAND2015-9398C | Sandia (P. Vianco, M. Neilsen), SMTA Intl. | 2015 | T3 | https://www.osti.gov/servlets/purl/1331959 |

## 1. Board flex / bend testing

### 1.1 Test methods and acceptance criteria
| Spec / vendor | Board, span | Deflection, hold | Rate | Fail criterion | Key |
|---|---|---|---|---|---|
| AEC-Q200 Rev E test #21 → AEC-Q200-005 | per -005 | Table 2A asks the supplier to record deflection at electrical failure; the limit "≥x mm" is supplier-filled | — | cap, Q/DF, IR within initial limits | [aec-q200-rev-e-2023] |
| AEC-Q200 sample size, board flex | — | 30 / 10 / 4 parts for families of <10 / 10–330 / >330 parts | — | 0 fails | [aec-q200-rev-e-2023] |
| AEC-Q200-005 as quoted by Knowles (Rev D era) | FR-4 | 2 mm min for all classes, 3 mm for Class I | — | — | [knowles-an0002], [knowles-5mm-flex] |
| AEC-Q200-005 as quoted by AVX | FR-4, 90 mm | 2 mm min; 20 components | 1 mm/s up to 10 mm | crack onset by current detection | [avx-flexiterm-ds] |
| Murata GCM32 (automotive 1210) | glass-epoxy 1.6 mm, supports 45 mm + 45 mm, R4 jig 20 mm wide | 2 mm, 60 s | 1.0 mm/s | ΔC within ±10 %, no defects | [murata-gcm32-spec] |
| Murata GRM32 (commercial 1210) | glass-epoxy 100 × 40 × 1.6 mm, R5 jig | 1 mm, 5 ± 1 s | — | ΔC within ±10 % | [murata-grm32-testsheet] |
| IEC 60384-1 §4.35 → IEC 60068-2-21 test Ue1 (substrate bend) | — | set by the relevant specification | — | — | [knowles-an0002] |
| QC 32100-A001:2007 (IECQ-CECC) Table 2 | — | 3 mm Class I; 2 mm Class II; 1 mm X7R without FlexiCap | — | — | [knowles-an0002] |
| MIL-PRF-32535 | FR-4 | ≥ 2 mm | — | ΔC > 10 % counts as a failure | [teverovsky-cracking-2018] |
| Knowles in-house | FR-4 100 × 40 × 1.6 mm, Cu 35 ± 10 µm, 90 mm span, press head 20 mm wide with 340 mm radius | to break, 10 mm machine max | 1 mm/s | ΔC > 10 % (1 % also logged) | [knowles-an0002], [knowles-5mm-flex] |

- Failure detection by capacitance is weak. During loading, a cracked part's capacitance can change reversibly, because separated electrodes touch again when the load is removed. A cracked part can therefore still pass ΔC limits. KEMET found that a 2 % ΔC threshold resolves crack initiation better than 10 % [teverovsky-cracking-2018].
- Under JIS C 5101 / IEC 60384, Murata calls the GRM bend test "Substrate Bending test" (formerly "Deflection" under JIS C 5102-1994). This comes from a search summary of Murata FAQ char/0045 and was not fetched; see Gaps.

### 1.2 Measured flex capability (deflection at crack)
| Part / construction | Result | Key |
|---|---|---|
| 1206 on 1.6 mm FR-4, 90 mm span (KEMET data) | failure ≈0.01 % at 1.84 mm; 0.1 % at 2.2 mm; 1 % at 2.25 mm; 10 % at 2.56 mm. Probability rises almost exponentially with deflection | [teverovsky-cracking-2018] |
| 2225 2.2 µF, 78 pcs each, standard vs flexible termination | minimum crack detection 2.25 mm (std) vs 8.20 mm (flex). Weibull extrapolation std: 100 ppm @ 1.73 mm, 10 ppm @ 1.54 mm, 1 ppm @ 1.37 mm. Flex: 100 ppm @ 6.83 mm, 10 ppm @ 6.17 mm, 1 ppm @ 5.57 mm | [prymak-carts-2009] |
| Knowles X7R, sintered termination, 0603–2220 | mean ≈4 mm (chart ≈3.8–4.5 mm), flat across case size | [knowles-an0002], [knowles-5mm-flex] |
| Knowles C0G, sintered termination, 0603–2220 | mean ≈7 mm (chart ≈6.5–8.3 mm). C0G has close to 2× the mechanical strength of X7R | [knowles-5mm-flex] |
| Knowles X7R FlexiCap (Ag-epoxy layer), 160 samples, 0603–2220 | ≈95 % reached the 10 mm machine limit; lowest single value 6.67 mm. FlexiCap is said to cut stress on the ceramic by ≈50 %. Guaranteed 5 mm | [knowles-5mm-flex] |
| AVX FLEXITERM, 0603/0805/1206 | conventional > 2 mm, FLEXITERM > 5 mm. 5 mm guaranteed without internal cracks. Beyond 5 mm the part "will generally fail open". Bend improvement 2–4× | [avx-flexiterm-ds] |
| 0805 0.1 µF, repeated flex to 3 mm, 10 pcs per cell | standard: 8, 9, 8, 9 of 10 failed after 1, 5, 10, 20 bends (no dependence on bend count). Flexible: 0, 0, 1, 0 of 10 | [prymak-carts-2009] |

### 1.3 Crack mechanics and signatures
- A flex crack starts at the ceramic/termination interface, usually at the bottom edge of the termination, where the solder fillet and termination restrain the ceramic. It runs at about 45° into the body toward the chip end [maxwell-avx-assembly], [knowles-an0002], [teverovsky-cracking-2018].
- With excess solder, K-shaped cracks can also form from tensile stress at the top of the chip [teverovsky-cracking-2018]. Large, bulbous joints pass most of the bending stress into the chip instead of yielding [maxwell-avx-assembly].
- Solder mask between the pads acts as a fulcrum under the chip body and raises stress [maxwell-avx-assembly].
- Material strength: MLC tensile strength ≈10,000 psi (≈69 MPa) and compressive rupture strength ≈15,000 psi (≈103 MPa) [maxwell-avx-assembly]. Indentation fracture toughness: X7R 0.9–1.55 MPa·m^0.5, C0G ≈2.8 MPa·m^0.5. Vickers hardness 6.5–12.7 GPa, independent of material type [teverovsky-manual-solder-2011].
- Reported failure strain is 1300–2500 µin/in (µε) in tension, quoted from the capacitor maker. The paper warns that strain gauged on a bent board is not directly comparable to that value, and that fatigue at much lower amplitudes can also cause failure [duffner-ipc-2002].
- Board strain at the board centre under a centre load: ε = 3PL / (2Ewh²). Strain falls with shorter support span, higher modulus, wider board and, most strongly, thicker board (h²) [murata-gcm32-spec].

### 1.4 Dependence on case size, dielectric, solder, orientation
- Larger chips see more stress and crack more easily. Some application engineers simply ban MLCCs of 1210 and larger [teverovsky-cracking-2018]. Knowles takes the opposite view from field data: "no case can be made" that any one chip size is more vulnerable. Its sintered-termination bend data are flat from 0603 to 2220 [knowles-5mm-flex], [knowles-an0002]. See Conflicts.
- X7R is weaker than C0G [teverovsky-cracking-2018], [knowles-5mm-flex].
- Solder alloy: one study found less cracking with Pb-free alloys, because the higher process temperature leaves more residual compression. Another (Adam) found more cracking with Pb-free, because the solder is stiffer [teverovsky-cracking-2018]. See Conflicts.
- Orientation: put the chip's long axis parallel to the break line or edge (Murata position D, least affected; ranking B, D < C < A, from FEM on 1.6 mm FR-4) [murata-layout-article], [murata-gcm32-spec]. Knowles shows the same rule for PCB edges and corners [knowles-5mm-flex].

### 1.5 Keep-out distances and depaneling
| Rule | Value | Key |
|---|---|---|
| Distance from board edge, screw holes, connectors | "10 mm or more" (given as an example) | [murata-strain-article] |
| Stress zone near PCB edge or fixing point | typically within 5 mm | [knowles-5mm-flex] |
| Isolation from board edges and corners | ≥ 200 mil (≈5.1 mm) | [maxwell-avx-assembly] |
| Slot or slit along the depanel edge | cuts stress on the capacitor by ≈50 % | [knowles-5mm-flex] |
| Smaller pad/land relative to the chip | cuts stress by ≈50 % | [knowles-5mm-flex] |
| Separation-method stress (Murata) | hand or nipper = High (not recommended); separation jig = Medium; disc separator = Medium; router = Low (recommended) | [murata-gcm32-spec] |
| Separation-method stress (KYOCERA) | push-back < slit < V-groove < perforation | [kyocera-handling] |
| Near-separation measures, all three advised | (1) chip parallel to the separation line, A > D. With a cutting disc the stress is diagonal and A > D no longer holds. (2) Slits, A > B. (3) Distance from the line, A > C | [murata-gcm32-spec] |
| Allowed bend (minimum-radius approach) | a 1-inch segment may deflect ≤ 8.4 mil at a 60-inch bend radius; a 4-inch segment may deflect 124 mil | [maxwell-avx-assembly] |

- Jig depaneling: hold the board close to the jig and bend toward the component side. Bending away from the jig or toward the opposite side puts large tensile stress on the chips [murata-gcm32-spec], [kyocera-handling]. For disc cutters, misaligned blades (top-bottom, left-right, front-rear) or a V-groove that is too shallow or at too low an angle cause cracks [murata-gcm32-spec].
- On double-sided boards, prefer a router. Otherwise mount parallel to the line, add slits, and keep parts away from the line [murata-gcm32-spec].
- Other post-solder flex sources: ICT bed-of-nails and vacuum fixtures, warped boards straightened after soldering, radial or connector insertion, heat-sink and screw attachment (use a torque screwdriver), and snap-fit into enclosures [knowles-5mm-flex], [murata-gcm32-spec]. Fit support pins as close to test probes as possible [murata-gcm32-spec].

### 1.6 Strain-gauge process control
- Murata's process strain limits: 500 µST is often used for products that may affect human life, and 1000 µST for general consumer products. Customers set their own limits [murata-strain-article].
- IPC/JEDEC-9704A (2012) dropped the pass/fail strain points of the first edition. It now gives measurement methods only and, unlike the first edition, adds recommendations for ceramic capacitors and sockets [iconnect-9704a-2012]. Limits normally come from the customer or component supplier, and some capacitor vendors publish allowable strain. IPC/JEDEC-9702 (monotonic bend) is the companion document for deriving limits [iconnect-9704-sgt].
- Gauge practice: remove the capacitor and gauge its site, because the mounted part stiffens the board and gives a wrong reading. Use a three-axis rosette, since strain can act in any direction [kyocera-handling]. In one case study, an ICT fixture reached at most ≈300 µε compressive and 90 µε tensile beside the SMT capacitors under study, well below the 1300–2500 µε failure range [duffner-ipc-2002].

### 1.7 Mitigation hierarchy (complements the PSMA levels in `failure-modes-mlcc`)
- Flexible (polymer) termination: an Ag-filled conductive epoxy layer between the fired Cu base and the Ni barrier. The termination tears instead of the ceramic [prymak-carts-2009], [avx-flexiterm-ds]. Since its introduction, field returns from flex cracking have practically stopped [teverovsky-cracking-2018].
- Epoxy limits: the conductive epoxy degrades with exposure above 250 °C for more than 20 min and is stable at ≤150 °C [prymak-carts-2009]. In humid service, BME flex-term parts can grow Ag dendrites along the ceramic surface [teverovsky-cracking-2018].
- Open-mode and floating-electrode designs, and KEMET FO-CAP sacrificial voids: see `wiki/sources/us-8713770-kemet-flex-crack-voids.md`. Past 5 mm, AVX FLEXITERM fails open [avx-flexiterm-ds].
- Metal-frame / leaded MLCC (KEMET KPS, TDK MEGACAP, Murata KRM): the lead frame lifts the body off the board. No primary numbers could be fetched; see Gaps.

## 2. Solder-joint thermal-cycling fatigue

### 2.1 CTE mismatch
| Material | CTE (ppm/K) | Key |
|---|---|---|
| Chip capacitor (BaTiO3 MLCC) | 9.5–11.5 | [maxwell-avx-assembly] |
| X7R 1 µF 50 V, measured | mean 9.6 (σ 1.2) and 12.4 (σ 0.3), reported as CTE_X1 / CTE_X2. Across the plates ≈10 % higher than along them | [teverovsky-manual-solder-2011] |
| FR-4, in-plane (X, Y) | ≈18 | [maxwell-avx-assembly] |
| Orthotropic board used in FEA | 17.0 in-plane, 55.0 out-of-plane | [vianco-sandia-2015] |
| Copper | 17.6 (17.5 in FEA) | [maxwell-avx-assembly], [vianco-sandia-2015] |
| Sn-Pb alloys | ≈27 (Sn63Pb37: 25) | [maxwell-avx-assembly], [vianco-sandia-2015] |
| Filled epoxy below Tg | 18–25 | [maxwell-avx-assembly] |
| Alumina / LCC ceramic | 6.67 | [vianco-sandia-2015] |
| Chip resistor; Kovar | ≈7; 5.3 | [maxwell-avx-assembly] |

- Linear displacement the joint must absorb: ΔL = L · ΔCTE · ΔT. Longer parts see larger joint stress [maxwell-avx-assembly]. Derived example (arithmetic only, not from a source): a 4.5 mm 1812 on FR-4 with ΔCTE ≈7 ppm/K over the −55/+125 °C swing (180 K) gives ΔL ≈5.7 µm.
- On FR-4 the board expands more than the MLCC. On ceramic (alumina) substrates the MLCC expands more, so the joint is loaded in the opposite direction [maxwell-avx-assembly]. Soldering MLCCs to alumina boards can leave the chips in tension [teverovsky-cracking-2018].
- Murata warns of chip cracking from PCB expansion and contraction when board CTE differs greatly from the chip. It names fluorine-resin boards and single-layer glass-epoxy boards [murata-gcm32-spec].
- Temperature-cycling damage depends on ΔT = Tmax − Tmin and the CTE mismatch. Thermal-shock damage depends on the temperature gradient across the part [teverovsky-manual-solder-2011].

### 2.2 Test conditions
| Test | Condition | Key |
|---|---|---|
| AEC-Q200 Rev E #4 (ceramic caps), JESD22-A104 | unpowered; 1000 cycles; −55 °C to max operating temp, not above 125 °C; dwell ≥15 min (≥30 min if > 28 g); transition ≤1 min; measure ≥24 h after the test; 77 / 26 / 10 parts per family-size bin | [aec-q200-rev-e-2023] |
| AEC-Q200 history | separate Thermal Shock test (#16) dropped in Rev D; temperature cycling was judged sufficient because of the 1 min transition and higher cycle count | [aec-q200-rev-e-2023] |
| Murata GCM32 | soldered on the test board; 1000 cycles; min temp 30 ± 3 min, room 1 min, max temp 30 ± 3 min, room 1 min; ΔC within ±10 % | [murata-gcm32-spec] |
| Murata GRM32 (commercial) "temperature sudden change" | only 5 cycles, 30 min at each extreme, 2–3 min at room temp; ΔC within ±7.5 % | [murata-grm32-testsheet] |
| MIL-PRF-55681 vs MIL-PRF-123 | qualification 5 cycles (−55/+125 °C, air-to-air) vs 100 cycles | [teverovsky-manual-solder-2011] |
| NASA recommendation | cycle mounted parts, raise the count to at least 300 cycles, and check DWV and IR afterward | [teverovsky-cracking-2018] |

### 2.3 Results: size, termination, solder
- AVX, −55/+125 °C, standard termination: no failures to 1000 cycles. At 3000 cycles: 0603 ≈10 %, 1206 ≈2 %, 0805 ≈1 %, 1210 ≈0.7 % (read from charts). FLEXITERM had 0 failures and no ESR change to 3000 cycles [avx-flexiterm-ds].
- Vishay, −55/+125 °C per AEC-Q200 / JESD22-A104, SAC solder, 3000 cycles; shear force as % of initial (read from charts): 0603 metallic ≈74 % / polymer ≈85 %; 1206 ≈58 % / ≈75 %; 1812 ≈23 % / ≈50 %. Vishay's summary: metallic lost ≈80 % of bond strength, polymer less than 50 %. Degradation was linear to 3000 cycles and worse in larger bodies. The dominant failure was cracking of the Pb-free solder fillet [vishay-solder-crack-wp].
- KEMET, 0805/1206, −55/+165 °C, 15 min transition and 15 min dwell: shear strength fell with cycles, faster for standard than for flexible termination at 1000 and 2000 cycles. One daisy-chain "short" in each group reached 10× nominal DC resistance [prymak-carts-2009].
- Regular-termination MLCCs on PWBs began failing after 1000 cycles, while flex-term parts had no failures at 3000. Some 2220 parts pass 1000 cycles and fail by 3000; smaller parts are more stable [teverovsky-cracking-2018].
- Pb-free (SAC) joints: fillet cracking is the dominant mode in automotive-level cycling [vishay-solder-crack-wp]. Lead-free solder with liquidus above 200 °C raises the crack risk compared with eutectic Sn-Pb [kyocera-handling].

### 2.4 Solder volume and fillet rules
- Too much solder paste makes the fillet too high, and the chip then cracks more easily under mechanical and thermal stress. Too little solder weakens adhesion [murata-gcm32-spec].
- Flow soldering: keep the top of the fillet below the chip thickness [murata-gcm32-spec]. Reflow: solder at least 0.2 mm up the chip end [murata-faq-mnt0004].
- Hand or rework soldering: concave fillet at least 25 % of chip height. Thermal-shock studies consistently favour a moderate amount of solder [teverovsky-cracking-2018]. Use solder wire of φ0.5 mm or less [murata-gcm32-spec].
- Fatigue-law example (Sn-Pb, not MLCC-specific): Solomon 60/40 law N_f = (1.14 / Δγ_p)^(1/0.51), used in Sandia FEA [vianco-sandia-2015].

## 3. Thermal shock during soldering and rework

### 3.1 Mechanism and how to tell the cracks apart
- During heating the surface expands against a cooler core, so the surface goes into compression and the bulk into tension. Cold shock (hot part into a cold liquid) is much more damaging than hot shock. One cause is washing a board that has not cooled after reflow [teverovsky-cracking-2018].
- Ice-water test (IWT): most parts survive quenching from 150 °C, and the mean critical ΔT was 170–222 °C. A liquid-N₂ drop from room temperature does much less damage, because a gaseous N₂ film blocks heat transfer [teverovsky-cracking-2018].
- Because hot shock puts the surface in compression, normal-quality 2220 lots survive terminal solder-dip at 350 °C [teverovsky-cracking-2018]. In a 1825 X7R TSD-350 test, one lot fractured at 55 % and another at 0 %, with no link to hardness or K1C. Susceptibility is lot-specific [teverovsky-manual-solder-2011].
- Wave soldering is the most severe thermal shock. Vapour-phase reflow is milder, and IR or convection reflow normally causes no thermal-shock failures [teverovsky-cracking-2018].
- Crack signatures: thermal-shock cracks sit at the top surface and are usually single. Pick-and-place damage sits under the termination with multiple fractures. Warp (flex) cracks start at the top or bottom ceramic/termination interface and angle in toward the chip end [maxwell-avx-assembly].

### 3.2 Preheat ΔT and ramp limits
| Source | Process | Limit | Key |
|---|---|---|---|
| Murata GCM | reflow; also solvent immersion after mounting | ΔT ≤ 190 °C for 0603–1206 (codes 03/15/18/21/31); ΔT ≤ 130 °C for 1210 (code 32) | [murata-gcm32-spec] |
| Murata GCM | flow, 0603/0805/1206 only | ΔT ≤ 150 °C; preheat peak 90–110 °C (Sn-Pb) or 100–120 °C (SAC); solder peak 240–250 °C or 250–260 °C | [murata-gcm32-spec] |
| Murata GCM | reflow peak | 230–250 °C (Sn-37Pb) or 240–260 °C (Sn-3.0Ag-0.5Cu) | [murata-gcm32-spec] |
| Panasonic (via NASA) | hand solder | ΔT = 150 °C (≤ 1206); 130 °C (1210–1812) | [teverovsky-cracking-2018] |
| Novocap (via NASA) | hand solder | ΔT = 100 °C (≤ 1812); 50 °C (> 1812) | [teverovsky-cracking-2018] |
| Johanson (via NASA) | hand solder | ΔT ≈ 100 °C | [teverovsky-cracking-2018] |
| Some OEM internal rules (via NASA) | hand solder | ΔT as low as 40 °C | [teverovsky-cracking-2018] |
| IPC-7711C/7721C, J-STD-001G (via NASA) | rework | heating rate below 2–4 °C/s; do not touch the part with the iron | [teverovsky-cracking-2018] |
| Wave-solder test without preheat (vendor QC) | — | max 280 °C (automotive), 235 °C (military) | [teverovsky-cracking-2018] |

### 3.3 Hand soldering and rework
| Parameter | Value | Key |
|---|---|---|
| Iron tip temperature | Murata ≤ 350 °C (≤ 1206), ≤ 280 °C (1210). ESA ≤ 340 °C; ATC ≤ 285 °C; Panasonic 270 °C (≤ 0805), < 250 °C (1206–1812). KYOCERA ≤ 350 °C | [murata-gcm32-spec], [teverovsky-cracking-2018], [kyocera-handling] |
| Preheat | ≥ 150 °C (Murata, KYOCERA, most guidelines) | [murata-gcm32-spec], [kyocera-handling], [teverovsky-cracking-2018] |
| Tip size, power, time | tip ≤ 3.0 mm (0.120"); ≤ 30 W (some allow 60 W); ≤ 5 s | [teverovsky-cracking-2018], [murata-gcm32-spec] |
| Hot-air spot heater | ≥ 5 mm from the part, 45°, outlet ≤ 400 °C, < 10 s (≤ 3.2 × 1.6 mm) or < 30 s (≥ 3.2 × 2.5 mm) | [murata-gcm32-spec] |
| Cooling | natural cooling only; no forced or refrigerated air | [teverovsky-cracking-2018], [kyocera-handling] |
| Large cases | "Never use soldering irons for parts with a case size of more than 1210" (J. Maxwell, quoted) | [teverovsky-manual-solder-2011] |

- Experiment on 0603 BME 0.01 µF 25 V parts: hand-soldered onto cold FR-4 (22 °C), they cracked at ≈20 % with a 0.03" tip and ≈70 % with a 0.08" tip. Onto FR-4 preheated to 150 °C, and after reflow, no defects were found [teverovsky-cracking-2018].
- No MIL capacitor specification uses the MIL-STD-202 TM210 soldering-iron test (350 °C on the pad, 5 s) [teverovsky-manual-solder-2011]. During rework, keep adjacent joints below 125–135 °C to avoid latent joint failures [maxwell-avx-assembly].

## 4. Mechanical shock, vibration, drop, placement

### 4.1 Qualification conditions
| Test | Condition | Key |
|---|---|---|
| AEC-Q200 Rev E #13 mechanical shock | MIL-STD-202 Method 213, Figure 1; SMD Condition C; supplier's recommended mounting | [aec-q200-rev-e-2023] |
| Murata GCM32 mechanical shock | half-sine, 1500 g, 0.5 ms, velocity change 4.7 m/s; 3 shocks each direction on 3 axes (18 shocks) | [murata-gcm32-spec] |
| AEC-Q200 Rev E #14 vibration | MIL-STD-202 Method 204; 5 g for 20 min; 12 cycles each of 3 orientations; 10–2000 Hz; transferred load verified, e.g. by laser vibrometer | [aec-q200-rev-e-2023] |
| Murata GCM32 vibration | 10–2000–10 Hz, 20 min sweep, 1.5 mm total amplitude, 12 times on each of 3 axes (36) | [murata-gcm32-spec] |
| Murata GRM32 (commercial) vibration | 10–55–10 Hz in 1 min, 1.5 mm total amplitude, 2 h on each of 3 axes (6 h) | [murata-grm32-testsheet] |
| AEC-Q200 #22 terminal strength (SMD) | AEC-Q200-006. GCM32: 18 N, 60 s. GRM32 adhesive strength: 10 N, 10 ± 1 s, 0.5 mm/s | [aec-q200-rev-e-2023], [murata-gcm32-spec], [murata-grm32-testsheet] |
| Murata GCM32 beam load | > 54.5 N to break at 0.5 mm/s | [murata-gcm32-spec] |

- Vibration bends the board, and bending rises sharply at resonance [teverovsky-cracking-2018]. Murata says to mount so that no resonance occurs [murata-gcm32-spec]. Ultrasonic cleaning can make the PCB resonate and crack chips or joints [murata-gcm32-spec].
- Drop test (TDK data quoted by NASA), 1 m drops at 16 per minute: soft-termination parts had no cracks after 10,000 drops, while regular parts showed 30 % failures after 2000 drops. The soft-termination parts then passed 1000 h at 85 °C / 85 % RH at rated voltage [teverovsky-cracking-2018].
- Do not use dropped parts or boards. Hold boards at both edges [murata-gcm32-spec].

### 4.2 Pick-and-place damage
- Nozzle static load 1–3 N. Set the lowest nozzle position at the board surface after flattening the board. Support the underside of double-sided boards [kyocera-handling]. Murata gives the same guidance (support pins, lowest nozzle position) and warns that dirt in the nozzle or a worn locating claw raises the force on the chip [murata-gcm32-spec].
- Damage signatures: vacuum-nozzle (Z-force) damage looks like a circular crushed zone in the cover layer at the cover/electrode interface. When paste supports only the ends, tensile cracks form across the middle of the bottom face. Top-centering-jaw impact cracks sit 10–15 mil below the top surface and 5–15 mil from the termination [maxwell-avx-assembly].
- About 90–95 % of induced damage is hidden inside the part or under the termination. Monitor placement force by shift and by machine [maxwell-avx-assembly].
- Tombstoning is an asymmetric-wetting problem, not a crack mode; see `wiki/concepts/mlcc-pcb-layout-rules.md`. Murata lists tombstoning and shifting among the risks of an under-temperature reflow profile [murata-gcm32-spec].

## 5. Underfill, conformal coating, potting, adhesives
- Murata coating guidance: resin curing shrinkage can crack the chip, so choose a low-shrinkage resin. Choose a coating or moulding resin with a CTE close to the capacitor's. A silicone under-coat can buffer stress. Choose low-hygroscopic resins such as epoxy, because hygroscopic ones lower IR. Avoid strong-acid or halogen-containing coatings [murata-gcm32-spec].
- Flow-solder glue (Murata): too much adhesive, or the wrong one, can lower IR. Shrinkage mismatch between adhesive and chip can crack the chip [murata-gcm32-spec].
- Analogue FEA for leadless ceramic packages, not MLCCs [vianco-sandia-2015]. Cycle profile ≈−50/+85 °C from the plotted history. Coat: E = 28 MPa, CTE 222 ppm/K. Underfill: E = 7695 MPa, CTE 38 ppm/K.

  | LCC24 configuration | Cycles to crack start | Cycles to electrical open |
  |---|---|---|
  | no coat | 190 | 1020 |
  | 0.127 mm coat over the top | 114 | 570 |
  | coat flowing under the package | 12 | 270 |
  | underfilled | 637 | 4000 |

  Conclusion: coat that fills the stand-off gap "dramatically reduces" fatigue life. Underfill keeps coat out of the gap and raises life.
- Failure-analysis samples from Knowles and Syfer show flex cracks in chips inside yellow potting compound [knowles-an0002], [knowles-5mm-flex]. These are images only; no stress values are given.

## Conflicts
> [!warning] Contradiction: component orientation vs the bend line
> `wiki/concepts/mlcc-pcb-layout-rules.md` says "No MLCCs parallel to board flex axis for cases ≥ 1206 — orient perpendicular". Murata (position D, "parallel to the board separation surface") and Knowles (long axis parallel to the PCB edge) both say to put the long axis parallel to the bend or break line [murata-layout-article], [murata-gcm32-spec], [knowles-5mm-flex]. The wiki wording is ambiguous at best and inverted at worst. Clarify it against these figures.

> [!warning] Contradiction: depaneling by routing
> [maxwell-avx-assembly] (old AVX note) lists "Routing" as a high-stress method. [murata-gcm32-spec] rates a router-type separator "Low" stress and recommended. The likely cause is that Maxwell means routing tabs or breakouts on older equipment. Treat Murata as current.

> [!warning] Contradiction: case-size sensitivity
> NASA states that larger chips crack more easily, and engineers ban ≥1210 [teverovsky-cracking-2018]. Knowles measures flat mean bend from 0603 to 2220 and finds no size effect in field data [knowles-an0002], [knowles-5mm-flex]. AVX standard-termination cycling shows 0603 failing most (≈10 % at 3000 cycles) and 1210 least [avx-flexiterm-ds]. Vishay shows the opposite trend, with 1812 degrading most [vishay-solder-crack-wp]. Size dependence varies by vendor and test.

> [!warning] Contradiction: keep-out distance and hand-solder ΔT
> The wiki uses 5 mm from cut-outs and preheat "within 80 °C of iron temp". Sources give 5 mm [knowles-5mm-flex], ≈5.1 mm [maxwell-avx-assembly] and 10 mm [murata-strain-article] for keep-out. For ΔT they give 40–190 °C depending on vendor and size (§3.2). The wiki's 80 °C matches no source found here.

> [!warning] Contradiction: Pb-free solder and flex cracking
> One study reports less flex cracking with Pb-free solder (residual compression); Adam reports more (stiffer solder). Both are cited in [teverovsky-cracking-2018].

> [!warning] Contradiction: AEC-Q200 mechanical-shock condition and flex sample size
> Rev E specifies Method 213 SMD **Condition C** [aec-q200-rev-e-2023]. Murata's AEC-Q200 spec applies 1500 g / 0.5 ms [murata-gcm32-spec], which other vendors label Condition F (search result only). Board-flex sample size: AVX says "20 components" [avx-flexiterm-ds], Knowles says 30 [knowles-5mm-flex], and the Rev E sample table gives 30 / 10 / 4 by family size [aec-q200-rev-e-2023].

> [!warning] Contradiction: FR-4 CTE
> The brief assumed FR-4 at 14–17 ppm/K. The sources found give ≈18 [maxwell-avx-assembly] and 17.0 in-plane [vianco-sandia-2015]. Laminate-specific values were not found.

## Gaps / unverified
- **AEC-Q200-005 itself was not read.** The 2 mm (3 mm Class I) minimum, the 60 s hold and the "soft termination 3 mm" class come from vendor paraphrases of Rev D, and the Rev E local notes give only "≥x mm". Get the -005 text before writing a design rule.
- MIL-STD-202 Method 213 condition letters (e.g. C = 100 g / 6 ms?) were not verified from the standard. JESD22-A104 condition table (Condition B −55/+125 °C per a secondary site, ≤1 min transfer, ≥10 min dwell) is not verified. IPC-9701A/B TC profiles were not obtained.
- **TDK, search-index summaries only (HTTP 403 on fetch), not confirmed:**
  - Reflow preheat ΔT ≤ 150 °C for C3216 and smaller, ≤ 130 °C for C3225 and larger. Older FAQ: wave solder 260 ± 5 °C with ΔT ≤ 150 °C.
  - Conventional parts crack at about 4 mm flex; soft termination withstands about 2×.
  - Standard terminals: 100 % body cracks at 10 mm bend; MEGACAP and resin-electrode parts: 0 %.
  - After 3000 cycles at −55/+125 °C, conventional anchoring strength fell about 90 %, resin electrode about 50 %.
- KEMET KPS "up to 10 mm" board flex and Murata KRM / TDK MEGACAP thermal-cycling numbers come from search summaries only; the KEMET datasheet fetch failed on an expired certificate. No published Coffin-Manson or Engelmaier constants for MLCC joints on FR-4 were obtained. One search summary gives SAC305 C1005 constants (ε'f = 0.0956, c = −0.39156), but the paper is unidentified, so they are not used.
- How to read the Teverovsky 2011 CTE_X1 = 9.6 / CTE_X2 = 12.4 ppm/K: the plot suggests a below/above-Curie split (~8–10 vs ~12–14 ppm/K), but the slide text calls it a direction (across vs along) effect. Unresolved.
- Metal-core (IMS) and ceramic-substrate MLCC cycling data, and underfill or coating stress data measured on MLCCs themselves, were not found. §5 uses LCC and QFN FEA as an analogue.
- Murata's FAQ on the JIS C 5101 "Substrate Bending" naming and its ΔT Table 1 (mnt/0004) could not be fetched in full.
- IPC/JEDEC-9704A capacitor-specific recommendations (gauge placement, strain rate) were not obtained. The ANSI preview returned 403.
