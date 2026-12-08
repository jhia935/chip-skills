---
title: MLCC Measurement Conditions (capacitance, tan δ, IR, de-aging)
type: concept
created: 2026-12-08
updated: 2026-12-09
sources:
  - resources/design-rules/dr-01-standards-and-measurement.md
  - resources/design-rules/gap-06-measurement-methods.md
tags: []
status: complete
importance: high
---

# MLCC Measurement Conditions

A datasheet capacitance, tan δ or IR value is only meaningful together with the conditions it was measured under: frequency, AC level, DC bias (none), temperature, and time since the last heat. These come from [[iec-60384]] (sectional specs -21 and -22) and the vendor detail spec. Most "my 10 µF reads 7 µF" complaints are measurement-condition mismatches, not defects. Source: [[mlcc-standards-measurement-research-notes]].

## Capacitance and tan δ conditions

### Class 1 (IEC 60384-21)
| C_N | Frequency | AC level |
|---|---|---|
| ≤ 1 000 pF | 1 MHz (100 kHz allowed; 1 MHz referee) | ≤ 5 Vrms |
| > 1 000 pF | 1 kHz (100 kHz allowed; 1 kHz referee) | ≤ 5 Vrms |

Vendors choose within the IEC limit: Samsung 0.5-5 Vrms, KEMET 1.0 ± 0.2 Vrms [dr-01]. Q ≥ 1 000 for C ≥ 30 pF; Q ≥ 400 + 20C below 30 pF (Samsung, KEMET).

### Class 2 (IEC 60384-22, as reproduced by Hioki)
| C_N | U_R | Frequency | AC level |
|---|---|---|---|
| ≤ 100 pF | all | 1 MHz | 1.0 ± 0.2 Vrms |
| 100 pF-10 µF | ≥ 6.3 V | 1 kHz | 1.0 ± 0.2 Vrms |
| 100 pF-10 µF | ≤ 6.3 V | 1 kHz | 0.5 ± 0.2 Vrms |
| > 10 µF | all | 100 or 120 Hz | 0.5 ± 0.2 Vrms |

The AC level is the voltage across the part, with no DC bias. Class 2 tan δ limit 0.035 unless the detail spec says otherwise (2011 edition) [dr-01].

### Vendor statements
| Vendor | ≤ 10 µF | > 10 µF |
|---|---|---|
| Samsung CL | 1 kHz, 1.0 ± 0.2 Vrms | 120 Hz, 0.5 ± 0.1 Vrms |
| TDK (snippet) | 1 kHz, 1.0 ± 0.2 Vrms | 120 Hz, 0.5 ± 0.2 Vrms |
| Murata | 1 kHz; 1 Vrms if U_R ≥ 10 V, 0.5 Vrms if U_R ≤ 6.3 V | 120 Hz, 0.5 Vrms |
| KEMET X7R | 1 kHz, 1.0 ± 0.2 Vrms | 120 Hz, 0.5 ± 0.1 Vrms |

> [!warning] Contradiction: measuring level for ≤ 10 µF parts rated ≤ 6.3 V
> IEC 60384-22 (via Hioki) and Murata specify 0.5 Vrms; Samsung and TDK specify 1.0 Vrms regardless of rated voltage [dr-01]. Because Class 2 capacitance rises with AC level ([[ac-voltage-coefficient-mlcc]]), the same part reads higher at 1.0 Vrms. Compare vendors only at the same level.

> [!warning] Contradiction: frequency for Class 2 ≤ 100 pF
> Hioki's table gives 1 MHz; an IEC 60384-22:2011 change note (search snippet only) says 1 MHz was reduced to 1 kHz for 100 pF. Unresolved which edition Hioki reproduces [dr-01].

## De-aging and the reference time (Class 2)

Class 2 capacitance decays logarithmically after the last heat above the Curie point ([[aging-class-2]]). A measurement must therefore say when it was taken relative to a de-aging heat.

| Source | De-aging heat | Measure after | Tolerance referred to |
|---|---|---|---|
| IEC 60384-22 | 1 h at upper category temperature, or higher per detail spec | 24 ± 1 h | 1 000 h of ageing (Annex B) |
| Samsung CL | 150 °C, 1 h | 48 ± 4 h | — |
| Würth, DigiKey checklist | 150 °C, 1 h | 24 ± 2 h | — |
| Murata | ≥ 125 °C | 24 h | — |
| KEMET (current datasheets) | — | — | 48 h or 1 000 h, by part |
| KEMET (2001 catalog) | 150 °C ½ h or 125 °C 2 h | ≥ 10 h | 1 000 h or 100 days |

> [!warning] Contradiction: de-aging temperature
> The IEC default is the upper category temperature. For an X5R part that is 85 °C, below the BaTiO₃ Curie point (≈ 125 °C), so it may not fully de-age unless the detail spec raises it (inference in [dr-01]). Vendors use 125-150 °C. 150 °C for 1 h also removes DC-bias drift ([[dc-bias-aging]]).

> [!warning] Correction (2026-12-09)
> The KEMET row earlier listed no de-aging recipe ("—"). KEMET's 2001 application notes state that de-aging at "150°C for one-half hour or 125°C for two hours is usually sufficient" and that measurements "are usually delayed for at least 10 hours after the de-aging process" ([kemet-appnotes-2001] p. 37). This is an older catalog; current KEMET datasheets were not checked for a recipe. Source: [[gap-06-measurement-methods-research-notes]].

> [!warning] Contradiction: delay between de-aging and measurement
> KEMET 2001 ≥ 10 h; IEC 24 ± 1 h; Würth/DigiKey 24 ± 2 h; Murata 24 h; Samsung 48 ± 4 h ([kemet-appnotes-2001], dr-01). Measured capacitance depends on the delay, so readings taken under different recipes are not directly comparable. Not resolved.

KYOCERA states that aging is approximately linear in log time and is reset by heating above the Curie point, "e.g. 125°C for BaTiO3", without giving rates or times ([kyocera-aging-web]).

Practical consequence: incoming inspection 24 h after a 150 °C bake can read above nominal, and shelf stock months after reflow can read below it, both within spec, because the tolerance is referred to 1 000 h (IEC) or 48/1 000 h (KEMET).

## How test conditions move the measured value (Class 2)

- AC level, low range: Murata's SimSurfing frequency data for high-dielectric-constant parts are taken at "several tens mV or less", and GRM155B30J225 (2.2 µF nominal) reads 1.66 µF at 10 mVrms, about 24.5 % below nominal, because capacitance falls with AC voltage ([murata-faq-0041]).
- AC level, wide range: for generic KEMET X7R and Z5U at 1 kHz (2001 catalog), AC voltages up to 10-20 Vac (rms or peak not stated) increase both C and DF, and higher AC voltages make both begin to decrease ([kemet-appnotes-2001] p. 37).
- DC bias: on the same KEMET 2001 curves, DC above 5 V reduces both C and DF ([kemet-appnotes-2001] p. 37).
- Frequency: raising the measurement frequency decreases measured capacitance and can raise dielectric loss, more so in ferroelectric formulations (qualitative, one vendor blog) ([knowles-blog-p9]); see [[dissipation-factor]].
- The Murata FAQ attributes its low C-f readings to the low AC level, not to frequency, so it does not support the frequency direction ([murata-faq-0041]).

## Insulation resistance

- Test at U_R (for U_R ≤ 1 kV), 60 ± 5 s, charging current ≤ 50 mA [dr-01]. Vendors use 60-120 s.
- Limit form: **fixed resistance or R·C (in seconds = MΩ·µF = ΩF), whichever is smaller**, so large-C parts are governed by the R·C product.
- Vendor initial limits: Samsung 10 GΩ or 500 s (100 s for U_R < 16 V); Würth 100 nF 50 V X7R ≥ 5 GΩ; Murata 10 µF 6.3 V X5R ≥ 50 ΩF (≈ 5 MΩ); KEMET CAS 10 GΩ or 500 MΩ·µF [dr-01].
- IR at maximum rated temperature is typically 10 % of the 25 °C value (KEMET 2001), and industry standards require IR at 125 °C above 100 Ω·F (Knowles) ([kemet-appnotes-2001] p. 37, [knowles-blog-p9]); see [[insulation-resistance]] for the spread between sources.
- IEC post-test limits (2011 ed.), Class 2: ≥ 1 000 MΩ or 25 s after damp heat, ≥ 2 000 MΩ or 50 s after endurance. Class 1: 2 500 MΩ / 25 s and 4 000 MΩ / 40 s [dr-01]. See [[insulation-resistance]].

## Voltage proof (DWV)

A screen, not an application rating. IEC: 1 min for qualification, 1 s lot-by-lot, ≤ 50 mA; the IEC multiple was not read. Vendors: 250 % U_R for Class 2 and 300 % for Class 1 (Samsung), 1-5 s, < 50 mA [dr-01]. High-voltage parts use lower multiples (see [[surge-esd-robustness-mlcc]]).

## Why measured values disagree with the datasheet

1. **AC level sag.** With automatic level control off, a high-C part pulls the meter voltage down. A 10 µF part is 16 Ω at 1 kHz; behind a 20 Ω source it sees ≈ 0.62 V instead of 1 V (arithmetic in [dr-01]). TDK example (snippet): 10.08 µF with level control, 7.24 µF without.
2. **Wrong level for the part:** 0.5 vs 1.0 Vrms (table above).
3. **Ageing clock:** time since the last reflow or bake.
4. **Frequency:** ≤ 100 pF at 1 MHz vs 1 kHz, > 10 µF at 120 Hz vs 1 kHz.
5. **Fixture residuals:** open and short compensation must leave the open residual above 100 × |Z_DUT| and the short residual below |Z_DUT|/100, so resolving a 2 mΩ ESR needs a short residual under 20 µΩ ([keysight-5968-1947] Hint 6; arithmetic in the gap-06 note). See [[s-parameter-de-embedding-mlcc]].
6. **DC bias in circuit:** the datasheet value has none; see [[dc-bias-derating]].
7. **Mounted vs unmounted:** IEC tolerance applies to the unmounted part.

## Cross-references

- [[iec-60384]] · [[aging-class-2]] · [[ac-voltage-coefficient-mlcc]] · [[dc-bias-derating]] · [[insulation-resistance]] · [[production-test-and-screening-mlcc]] · [[mlcc-design-rule-checklist]]

## References

- [[mlcc-standards-measurement-research-notes]]
- [[gap-06-measurement-methods-research-notes]]
- [[samsung-cl-series-mlcc-ds]]
- [[vishay-x7r-cap-drift-dc-bias]]
