---
title: "Research notes: how MLCC process, structure, electrical and screening parameters are measured (gap 06)"
type: source
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - survey
  - standard
status: complete
importance: high
---

# Research notes: MLCC measurement and test methods (gap 06)

**Source:** `resources/design-rules/gap-06-measurement-methods.md` (collected 2026-12-09; 40 new sources plus reused repo keys; fact-checked the same day).

## What it is

A survey of how the numbers already quoted in this wiki are measured, and which way a test condition moves the measured value. Six questions: firing-process monitoring, fired-ceramic structure, electrical characterisation, production screening, paste and termination checks, and Class 2 aging at sort. Main sources: NASA NEPP decks and papers by Teverovsky (CARTS 2014, IMAPS 2013), Keysight application notes (5989-5935, 5968-1947, impedance handbook), Knowles AN0036 and two Knowles blog posts, the KEMET 2001 application notes, a TDK article (Maloy 2016), the Murata and KYOCERA aging/FAQ pages, Yousefian/Randall papers, IEC 60068-2-69 (preview), and Murata, Kyocera, Taiyo Yuden, Samsung and Matsushita patents.

## Verification outcome (2026-12-09)

Every method-table row, finding line and contradiction was re-checked against the original source. 106 tags: **67 verified, 29 corrected, 1 rejected, 9 unverifiable**.
- Method table (37 rows): 27 verified, 3 corrected, 7 unverifiable.
- Findings (56 lines): 31 verified, 24 corrected, 1 unverifiable.
- Contradictions (13): 9 verified, 2 corrected, 1 unverifiable, 1 rejected.

Most corrections were page or slide locations. The substantive ones: the Keysight "160 MHz" is the constant in its SRF formula, not an SRF (contradiction rejected; the source gives ≈ 10.4 MHz estimated and ≈ 10.5 MHz measured); no MLCC source states a 17.7 N terminal-strength force; the Kyocera c/a patent claims Vbulk/Vpowder ≥ 1.005 (1.0056 is the example minimum); the EIA-469 delamination limit is the greater of 20 % of electrode length and 0.254 mm. This wiki uses only verified or corrected items.

## Method table (verified and corrected rows only)

| Quantity | Method and conditions | Stage | Stated limit | Key |
|---|---|---|---|---|
| Kiln PO₂ | Y₂O₃-stabilised zirconia cell, Nernst EMF, PO₂ = 0.2·exp(4FE/RT) | firing and cooling | limits in the note are snippet-only | [us4752858], [us8040658] |
| Kiln dew point | calculated from zirconia PO₂ plus operator-entered H₂ %, sensor at 664 °C | firing | valid only above 500 °C; H₂ % is an input | [csensotec-fga-wp] |
| Kiln O₂ (sub-ppm) | gas analyser in forming gas | firing | sensor type and placement not stated | [csensotec-cc-web] |
| Kiln T uniformity | 21 thermocouples, ±2.2 °C at 1300 °C | equipment qualification | research RHK only | [lee-2013-rhk-kais] |
| Chip shrinkage | (1 − L1/L0) × 100, 5 samples | development | one axis; no camber | [us11264174] |
| Sintering curve | push-rod (green chips) and optical dilatometry | development | TOM-AC runs on bulk material | [yan-thesis-2013] |
| c/a in chip | XRD lattice constants, intact layer vs ground grains | development / FA | intact ≠ ground | [us7365958] |
| Grain size | SEM, heat-treated or ion-milled section | development / DPA | definition differs by source | [us9373445], [us10056192] |
| O-vacancy relaxation | TSDC | FA / R&D | peak deconvolution error | [yousefian-apl-2023], [yousefian-jms-2022] |
| Electrode connectivity | L-T section, S = B/A | development / DPA | one line through a 2D sheet | [us9245689], [yan-thesis-2013] |
| Ni distribution | TEM-EDS, 1.5 nm probe | development / FA | detection limit not given | [us10056192] |
| Low ESR, mounted ESL | VNA 2-port shunt-thru | characterisation | 1-port limited to Z > ~0.1 Ω | [keysight-5989-5935] |
| RF ESR / Q | Boonton 34A resonant line; E4991 + 16197A | characterisation | PRFs; ±0.335 Ω at 500 MHz | [knowles-an0036] |
| Fixture residuals | open/short/load compensation | every set-up | short residual sets the mΩ floor | [keysight-5968-1947] |
| Production Q | 100 % sort at ≤ 1 MHz | final sort | not practical above 1 MHz | [knowles-an0036] |
| VBR | constant-voltage ramp, 25 or 100 V/s, 10 mA, oil, n = 50 | lot acceptance (NASA proposal) | oil raises VBR 10-50 % | [teverovsky-carts-2014] |
| IR at 125 °C | IR at U_R, elevated T | qualification | intrinsic leakage masks crack leakage | [knowles-blog-p9], [kemet-appnotes-2001], [teverovsky-imaps-2013] |
| IR in handler | pre-charge + open stations + measure, 90-120 ms per part | final sort | over-charging reads IR high | [us6384609] |
| Latent defects | short burn-in + hot IR | final sort (patent) | cavity defects, small example | [us6476617] |
| Burn-in effect | TSDC + HALT after burn-in | study | one part type, 17 parts | [yousefian-jms-2022] |
| Cracks | C, DF, 1-2 min IR, DWV | final sort | miss most cracks | [teverovsky-imaps-2013], [teverovsky-carts-2014] |
| Termination strength | side shear; force size-dependent | qualification | AEC-Q200-006 not read | [aec-q200-rev-e], [murata-gcm21a5-spec], [murata-gcm1555-spec] |
| Visual / internal | 20× optical, AQL; cross-section vs EIA-469 | outgoing / DPA | subjective; sectioning artefacts | [knowles-blog-p12] |
| Solderability | wetting balance | qualification / incoming | not for pass-fail | [iec-60068-2-69-pv] |
| C at sort | sort limits shifted by aging rate and TOLH | final sort | TOLH at sort not stated | [tdk-maloy-2016], [kemet-appnotes-2001] |

## Wiki corrections made from this source

- [[production-test-and-screening-mlcc]]: the "no source explains how factories reconcile" note is out of date (TDK, KEMET); burn-in contradiction (Yousefian 2022); breakdown multiple wording (Teverovsky 2014).
- [[insulation-resistance]]: "~3 orders from 25 to 150 °C" has no supporting source; replaced with the source figures and their temperatures.
- [[dissipation-factor]]: "DF rises with AC drive" holds only below about 10-20 Vac on KEMET's 2001 curves.
- [[mlcc-measurement-conditions]] and [[aging-class-2]]: KEMET 2001 de-aging recipe added; post-de-age delay and X7R aging-rate spreads recorded as contradictions.
- [[accelerated-life-testing-mlcc]]: burn-in effectiveness contradiction.

## Still open (not confirmed; not written as fact elsewhere)

- Kiln sensor placement, in-situ vs extractive sampling, and failure modes of zirconia cells in strongly reducing gas (patent snippets only).
- Travelling-logger profiling of MLCC kilns (snippet only); fired-chip camber measurement (not found).
- Raman as a c/a probe in MLCC sections (snippet only); XRD radiation and scan details.
- Impedance-spectroscopy conditions on MLCCs (review paper blocked on re-check).
- TEM-EDS detection limits; paste metal content by TGA; optical print-thickness metrology (not found).
- Production IR soak and flash dwell on current machines (only 1998-2002 patent examples); PAT on MLCC lines; AEC-Q001 text; AOI escape rates; production termination-adhesion sampling.
- AEC-Q200-006 text (fetch failed); XRF conditions for MLCC terminations (Hitachi page blocked); wetting-balance acceptance values for MLCCs.
- What fixes the time of last heat (TOLH) at sort; whether a controlled de-age bake precedes sort (TDK FAQs blocked).
- BDV ramp and trip values in vendor patents (snippet only).
- Quantitative DF-vs-frequency curves for Class 2.

## Pages created or updated from this source

[[mlcc-process-monitoring-methods]] (new), [[mlcc-measurement-conditions]], [[production-test-and-screening-mlcc]], [[mlcc-failure-analysis-techniques]], [[accelerated-life-testing-mlcc]], [[tetragonality-c-a-ratio]], [[dissipation-factor]], [[insulation-resistance]], [[dielectric-breakdown]], [[aging-class-2]], [[s-parameter-de-embedding-mlcc]], [[three-capacitance-definitions]].

## References

- [[mlcc-standards-measurement-research-notes]] · [[mlcc-test-sort-packaging-research-notes]] · [[aec-q200-rev-e-2023]]
- _Original source: `resources/design-rules/gap-06-measurement-methods.md`_
