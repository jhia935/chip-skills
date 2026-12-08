---
title: Production Test, Sort, Screening & Packaging of MLCCs
type: concept
created: 2026-11-10
updated: 2026-12-09
sources:
  - resources/manufacturing/80-test-sort-and-packaging.md
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - paper
status: complete
importance: high
---

# Production Test, Sort, Screening & Packaging

The end of the line: every plated chip is measured, sorted into tolerance bins or rejected, optionally screened further for high-reliability grades, and taped onto reels. Steps 15–16 of the [[mlcc-manufacturing-process|process map]]. Qualification specs (what a *part family* must pass) are covered on [[aec-q200-rev-e-2023]], [[mil-prf-123-spec]], [[mil-prf-32535-spec]], and [[gsfc-mlcc-space-specs]]. This page covers the *per-part production flow*.

## Flow by grade

Murata's published flow: casting → cutting → printing → stacking/pressing → firing → termination → termination firing → plating → **sorting → outgoing inspection** (automotive grade ends here). Space grade adds hot-solder dip, C-SAM, burn-in, a second sort, Group A inspection, and periodic QCI [murata-space-2019].

## 100% electrical sort

Murata states that capacitance, impedance, and ESR are measured on **100% of parts even in mass production**, at **>10,000 units/min**. Defect modes and trends in characteristic variation are fed back to upstream processes [murata-meas-web].

A representative commercial handler, the ESI Allegro XP (rotary turret, pulse-actuated contacts) [esi-allegro-xp-2020]:

| Item | Spec |
|---|---|
| Throughput | up to **16,666 parts/min (1.0 M/h)**, 0603–1210 |
| Stations | up to 25: C/DF, IR pre-charge, IR pre-soak, IR/current, flash |
| C/DF frequencies | 120 Hz / 1 kHz / 1 MHz |
| Flash / IR source | 2–600 V (1000 V option); charge current 2–250 mA; measures 1 pA – 2 mA |
| Bins | up to 7 tolerance + 7 reject + 1 retest |

Search summaries also mention ~20,000 parts/min for small chips down to 0201, and an older 5+3+1 bin layout. Both are unverified.

### Measurement conditions (Class II)

- ≤10 µF: 1 kHz ±10%, 1.0 ±0.2 Vrms. >10 µF: 120 Hz ±20%, 0.5 ±0.2 Vrms (EIA-198-1F / JIS C 5101, via TDK FAQ, *search summary only*) [tdk-faq-0008].
- High-C parts load the meter source. Without automatic level control the applied voltage sags and C reads low (one example: 10.08 µF with ALC vs 7.24 µF without) [tdk-faq-0008] (unverified).
- **De-aging** for reference measurements: 150 °C (+0/−10) for 1 h, then a 24 ±2 h rest. Class II only [digikey-mlcc-meas]. See [[aging-class-2]].

> [!note] Inline-sort vs de-aged value
> A handler measures each chip at some point on its [[aging-class-2|aging curve]], counted from the last excursion above T_C (firing, termination firing, plating bake). Vendors offset the sort limits by the aging rate so that parts reach tolerance at the reference age (see below).

> [!warning] Correction (2026-12-09)
> An earlier revision said: "No source explains how factories reconcile that reading with the spec's de-aged value." TDK ([tdk-maloy-2016]) and KEMET ([kemet-appnotes-2001]) both state that sort limits are offset by the aging rate. Source: [[gap-06-measurement-methods-research-notes]].

### Sorting Class 2 parts against the aging reference

- TDK sorts 100 % of Class 2 parts electrically with limits shifted for the material's aging rate and the time of last heat (TOLH), so that capacitance is within tolerance at 1000 h after TOLH; for example a ±10 % part may be sorted at +13/−7 % if the aging rate is 3 % per decade ([tdk-maloy-2016]).
- Because of that offset, TDK notes that a part can read above its upper tolerance limit at ages below 1000 h, and users should expect it in tolerance about 6 weeks (1000 h) after TOLH; TDK adds that aging rate is formulation dependent and varies between manufacturers ([tdk-maloy-2016]).
- KEMET (2001 catalog) states that manufacturers use the aging rate to set factory test limits so that capacitance is within tolerance after either 1000 h or 100 days (2400 h) ([kemet-appnotes-2001] p. 38).
- In the TDK example the 3-point upward shift equals one decade of aging at 3 %/decade, which corresponds to sorting about 100 h after TOLH; TDK does not state the actual sort time, so this is arithmetic only (DERIVED in the gap-06 note).

What fixes TOLH at sort (termination firing, plating or a drying bake) and whether factories add a controlled de-age bake before sort were not found.

### IR and flash in the handler

- Murata's 1998 patent notes that the JIS C 5102 IR method needs about 60 s to wait for full charge, and replaces it at sort with a pre-charge station followed by unpowered "open" stations and a measurement station, e.g. 60 ms charge + 60 ms equipment time = 120 ms per part, or 2 × 30 ms charges = 90 ms ([us6384609]).
- In that patent, for a 1 µF ceramic capacitor the capacitance C0 "takes a few milliseconds as charging time" while the dielectric polarization component takes "a few hundreds milliseconds", and over-charging produces a reverse current that makes IR read "higher than in actual", i.e. a bad part can be judged good ([us6384609]).
- A related handler patent predicts IR from the charge current at 1-10 ms with 5-80 ms evaluation, extrapolated to about 60 s ([us6448525]).
- A flash (DWV) example in a handler patent is about 2-2.5 × U_R applied for 40-50 ms ([us5842579]).
- Teverovsky proposes shortening high-voltage exposure in flash testing while raising the test voltage to at most 0.5 × VBR75 measured in air ([teverovsky-carts-2014] slide 17).
- In Teverovsky's tests, 100 cycles of 1-5 s pulses at about 0.7 × VBR had no effect on leakage or VBR in three BME part types ([teverovsky-carts-2014] slide 18).

Production IR soak and flash dwell on current machines were not found beyond these 1998-2002 patent examples. Class I (1 MHz) sort conditions were **not confirmed** in any read source.

## High-reliability screens

| Screen | Conditions | Source |
|---|---|---|
| Voltage conditioning / burn-in (NEPP COTS) | 2×V_R, 125 °C, **168 / 96 / 48 h** (Level 1/2/3) | [nepp-guidelines-2012] |
| BI pass criterion | end current < 10 nA or < 150% of the 1 h value; lot PDA 10 / 15 / 20% | [nepp-guidelines-2012] |
| MIL burn-in | M123 and M32535: 168–264 h at 125 °C, 2×V_R; M55681: 100 h at T_max, 2×V_R | [nepp-crack-teverovsky] |
| IR screen | at V_R after 2.0 ±0.1 min; a 3σ out-of-family rule works because lot leakage is tight | [nepp-guidelines-2012] |
| DWV (flash) | 2.5×V_R | [nepp-guidelines-2012] |
| C-SAM | 100% for MIL-PRF-123; screen for M32535 T-case ≥0805 | [nepp-crack-teverovsky] |
| Optical inspection | dimensions, shape, color unevenness; down to 0.4 × 0.2 mm parts | [murata-meas-web] |

- Murata's sort patent applies a short burn-in at ≥ 2 × U_R at the maximum working temperature (example 105 °C, 30 V on a 10 V part, 5 min; "such as one to ten minutes"), then measures IR at ≥ U_R and ≥ 70 °C (example 85 °C, 10 V, 1 min) with the same polarity, and rejects outliers from the normal distribution ([us6476617]).
- In that patent's example (4.7 µF 10 V 3.2 × 1.6 × 1.6 mm parts from a lot with dielectric cavities, 50 per group), a 125 °C / 20 V / 2000 h life test gave 3/47, 4/49, 0/45 and 1/47 failures for processes 1-4, and only process 3 (burn-in plus 85 °C IR, same polarity) had zero failures ([us6476617]).
- During space-and-qualification environmental tests "No measurements are required… and PDA has no limits", so Teverovsky proposes PDA limits and DC-leakage monitoring ([teverovsky-carts-2014] slide 5).

> [!warning] Contradiction: does burn-in screen BME X7R?
> The table above presents voltage conditioning / burn-in as a screen. Yousefian and Randall (2022) found that burn-in at MIL-PRF-32535A conditions (125 °C, 2 × U_R for 168 h or 4 × U_R for 21 h) was "not only… ineffective at detecting infant mortality failures, but… also had a negative impact on reliability… by creating a weak population" ([yousefian-jms-2022]). Limits: one part type (BME X7R 1206 1 µF 50 V), HALT at 135 °C and 300/350/375 V on "17 pristine and screened MLCCs". The NEPP 2022 observation below (HV burn-in raises infant mortality) points the same way. Not resolved.

The model in [nepp-guidelines-2012] equates 96 h at 125 °C and 2×V_R to more than 1000 years at 50 °C and 0.5×V_R ([[prokopowicz-vaskas-equation|P-V model]], n = 4–9, Ea 1–1.8 eV). See [[bme-reliability-model]].

## What screens miss (escape modes)

- **Cracks.** Capacitance is the least sensitive parameter to cracks; a crack raises DF only by ~15%. Short-time IR detects cracks poorly, and raising temperature or voltage does not help. Long electrification (≥1000 s) and current monitoring during BI work far better [nepp-crack-teverovsky].
- **DWV is weak.** Low-voltage MLCCs break down at **10–100×V_R**, so a 2.5×V_R flash does not stress defects [nepp-guidelines-2012]. Teverovsky's 2014 deck gives VBR > 15 × V_R and 17-45 × V_R for V_R = 50 V parts ([teverovsky-carts-2014] slide 13); this lies within the range above but does not support its 10× lower bound (note added 2026-12-09). Only ~20% of grossly defective parts failed DWV. In 19 of 30 damaged lots, the DWV failure probability was below 1% [nepp-crack-teverovsky].
- **Cracked parts can pass BI** without shorting, unless current is monitored [nepp-crack-teverovsky].
- **Post-solder cracking** is now the majority failure source, and no factory screen addresses it [nepp-crack-teverovsky]. See [[failure-modes-mlcc]] and [[mlcc-failure-analysis-techniques]].
- High-voltage BI raises infant-mortality failures. 3 of 8 COTS+ lots had BI failures [nepp-etw-2022].
- Teverovsky summarises: "The existing screening techniques (C, DF, IR, and DWV) are capable to determine only gross defects." ([teverovsky-carts-2014] slide 7).
- After fracturing 15 part types, DF rose by about 15 % on average while parts stayed within limits, and Vickers indentation raised C by 2-7 % and DF by 20-30 % reversibly with a log-time decay, so C and DF at sort cannot flag cracked parts ([teverovsky-imaps-2013] p. 2).
- Short-time IR at room temperature detects cracks poorly because crack-related leakage is "below the absorption currents" and virgin and cracked parts differed "only after ~ 100 seconds of polarization" ([teverovsky-imaps-2013] pp. 3-4).
- IR measured at 85, 125 and 165 °C on virgin and fractured parts was also closely correlated, so raising the IR test temperature does not reveal cracks ([teverovsky-imaps-2013] p. 4).
- Cracks lowered VBR by about 23 % (thermal shock), 69 % (mechanical fracture) and 42 % (cross-section), but "in all cases VBR in fractured MLCCs remained substantially greater than 2VR", so most cracked parts pass DWV ([teverovsky-imaps-2013] p. 5).
- Teverovsky proposes a crack-revealing breakdown test at VBRtest = 0.5 × (VBRavg − 2σ), and a 1 h electrification at U_R (which cuts absorption current about 60× versus 1 min) or exposure to 50 % RH at room temperature, where cracked parts showed more than two decades of leakage growth after about 1 h ([teverovsky-imaps-2013] pp. 4-5).
- Burn-in plus hot IR in [us6476617] removed parts with dielectric cavities, while [teverovsky-imaps-2013] found hot IR does not reveal cracks; the two address different defect types, so they are not in direct conflict (inference in the gap-06 note).

## Automotive screening and PAT

- The AEC qualification system has "No requirements for screening", and NASA describes automotive screening as something that "could consist of" 100 % basic electricals plus part-specific sample tests and customer-specific flows ([nepp-etw-2015-auto] slides 12, 14).
- No source applying part average testing (PAT) to MLCCs was found; the 3σ out-of-family IR rule above remains the only statistical screen with a source ([nepp-guidelines-2012]). AEC-Q001 itself was seen only as a snippet.

## Termination strength

- AEC-Q200 Rev E test 22 "Terminal Strength (SMD)" points to AEC-Q200-006 and is a qualification test, with Table C listing 30 / 10 / 4 parts per lot, 1 lot for an individual part or 3 lots for a family, accept on 0 ([aec-q200-rev-e]).
- AEC-Q200 Rev E Table 2B-2 leaves the terminal-strength force size-dependent and user-defined ("0603 and greater: x N / 0402 and less: y N") ([aec-q200-rev-e]).
- Murata's AEC-Q200-compliant GCM reference sheets specify an applied force of 18 N held 60 s for an 0805 part and 2 N held 60 s for an 0402 part; these are vendor spec values ([murata-gcm21a5-spec], [murata-gcm1555-spec]).

> [!warning] Contradiction: terminal-strength force
> A 17.7 N (1.8 kg) / 60 s side force appears in Vishay's inductor qualification plan ([vishay-34085] p. 3) and in an unread AEC-Q200-006 snippet, but in no MLCC source read; it should not be presented as the MLCC requirement. MLCC values differ by size and by standard: Murata GCM 18 N (0805) and 2 N (0402) for 60 s; IEC/JIS push force 1/2/5/10 N; Samsung 500 gf (≈ 4.9 N) for 10 s; Würth 2/5/10 N for 10 s ([murata-gcm21a5-spec], [murata-gcm1555-spec], dr-01 via [[mlcc-standards-measurement-research-notes]]). Not resolved; AEC-Q200-006 has not been read.

Production sampling of termination adhesion was not found.

## Visual and internal inspection

- Knowles performs external visual inspection at 20× with sampling "in accordance with MIL STD 105, Level II, 0.65" against MIL-C-123B Appendix C, and notes that the evaluation "is very subjective" with acceptance "usually specified or determined by the chip user" ([knowles-blog-p12]).
- Under EIA-469 internal (cross-section) criteria, delamination in the active area is a defect if longer than the greater of 20 % of the electrode length or 0.010" (0.254 mm), a void is a defect if it reduces dielectric thickness by more than 50 %, and any crack connecting two electrodes or an electrode to the surface is a defect; sectioning itself can create artefact voids and cracks ([knowles-blog-p12]).
- Production AOI sorts chips into appearance-good / thickness-out / appearance-defect ([us9404732]) or inspects six faces for cracks, chips and dirt ([tokyo-weld-dempa]); escape rates were not found.

## Tape & reel

8 mm tape per EIA-481: **paper** for EIA 0603 and smaller or thin chips, **embossed plastic** for thicker or larger chips. Reels are 5", 7", or 13" [johanson-tape-reel].

| Case | Qty/reel |
|---|---|
| 01005 | 20,000 / 30,000 |
| 0201 | 15,000 |
| 0402 | 10,000 |
| 0603 | 4,000 or 10,000 |
| 0805 | 4,000 / 10,000 |

(Values from [johanson-tape-reel]. Pocket pitch was not labelled on the page read.)

## Open questions
- Production IR soak and flash dwell on current machines (only 1998-2002 patent examples); AOI escape rates; PAT on MLCC lines (AEC-Q001 text not read); production termination-adhesion sampling; AEC-Q200-006 force values; what fixes TOLH at sort. No vendor source was found for any of these.

## Cross-references
- [[insulation-resistance]] · [[dielectric-breakdown]] · [[aging-class-2]] · [[weibull-distribution]]
- [[termination-and-plating]] (upstream) · [[failure-modes-mlcc]] · [[mlcc-failure-analysis-techniques]]
- [[mlcc-measurement-conditions]] — IEC/vendor measuring conditions, DWV, IR
- [[accelerated-life-testing-mlcc]] — burn-in voltage and PDA

## References
- [[mlcc-test-sort-packaging-research-notes]]
- [[gap-06-measurement-methods-research-notes]]
- [[nasa-cracking-low-voltage-mlcc]]
