---
title: "Research notes: MLCC rating standards and measurement conditions (IEC 60384 / JIS C 5101 / EIA-198)"
type: source
created: 2026-12-08
updated: 2026-12-09
sources:
  - resources/design-rules/dr-01-standards-and-measurement.md
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - survey
status: complete
importance: high
---

# Research notes: MLCC rating standards and measurement conditions

**Source:** `resources/design-rules/dr-01-standards-and-measurement.md` (collected 2026-12-08; 27 sources).

## What it is

A survey of the standards that define MLCC ratings and of the measurement conditions behind each datasheet number. IEC texts are paywalled, so values come from:
- official IEC previews (scope, TOC, IEC 60384-21:2024 clause 4 with Tables 1-3);
- the IEC CDV of 60384-22 Ed. 4 (2023 draft, clauses 3-5.5);
- the Japanese identical translations JIS C 5101-1:2019 (= IEC 60384-1:2016) and JIS C 5101-21/-22:2014 (= IEC 60384-21/-22:2011), read as HTML with some table cells lost;
- a Hioki LCR guide (2016) that reproduces the IEC 60384-21/-22 measuring-condition tables;
- vendor datasheets (Samsung CL, KEMET, Würth, Murata); TDK pages returned 403 and are snippet-level.

## Key claims

- **Standards stack:** IEC 60384-1 (generic test methods) → IEC 60384-21 (Class 1 SMD) / -22 (Class 2 SMD), both Ed. 4 in 2024 → detail specs. JIS C 5101 parts are identical translations; EIA-198-1-F / -2-E is the US counterpart; IEC 60384-14 covers X/Y safety parts. See [[iec-60384]].
- **Class 2 measuring conditions** (IEC 60384-22 as reproduced by Hioki): ≤ 100 pF at 1 MHz, 1.0 ± 0.2 Vrms; 100 pF-10 µF at 1 kHz, 1.0 ± 0.2 Vrms for U_R ≥ 6.3 V but 0.5 ± 0.2 Vrms for U_R ≤ 6.3 V; > 10 µF at 100/120 Hz, 0.5 ± 0.2 Vrms [hioki-lcr-2016]. Samsung and TDK use 1.0 Vrms up to 10 µF regardless of U_R; Murata uses 0.5 Vrms for its 10 µF 6.3 V part. See [[mlcc-measurement-conditions]].
- **Class 1:** ≤ 1 000 pF at 1 MHz, otherwise 1 kHz, ≤ 5 Vrms [jis-c5101-21-2014].
- **De-aging / reference:** IEC preconditioning is 1 h at the upper category temperature (or higher per detail spec) then 24 ± 1 h; tolerance is referred to 1 000 h of ageing (Annex B). Vendors use 150 °C / 1 h and 24-48 h; Murata says ≥ 125 °C.
- **IR limits** have the form "fixed MΩ or R·C in seconds, whichever is smaller". IEC 60384-22:2011 post-test: ≥ 1 000 MΩ or 25 s after damp heat, ≥ 2 000 MΩ or 50 s after endurance. Test at U_R, 60 ± 5 s, ≤ 50 mA. Vendor initial limits: Samsung 10 GΩ or 500 s (100 s below 16 V); Murata 10 µF 6.3 V = 50 ΩF.
- **Climatic:** damp heat steady state 40 °C / 93 % RH, 4/10/21/56 days. Accelerated damp heat (MLCC only): [[humidity-reliability-mlcc|85 °C / 85 % RH]], 168/500/1 000 h, 50 V or U_R (lower) through 100 kΩ / 6.8 kΩ; pass = IR ≥ 0.1 × initial.
- **Substrate bending:** 1, 2 or 3 mm, 5 mm jig radius, 5 s hold; ΔC ≤ 5 % (Class 1) / ≤ 10 % (Class 2). Ed. 4 adds a "very robust" deflection (value not seen).
- **Category voltage:** high-CV Class 2 parts with U_R ≤ 16 V and T_R = 85 °C get U_C = 0.63 × U_R at 125 °C (IEC CDV Table 1).
- **Safety (IEC 60384-14):** impulse X1 4 kV, X2 2.5 kV, Y1 8 kV, Y2 5 kV (T6 source); KEMET CAS is the confirmed certified MLCC example. See [[high-voltage-and-safety-mlcc]].
- **Why readings disagree:** AC-level sag with ALC off (example 10.08 µF with ALC vs 7.24 µF without, snippet), the 0.5 vs 1.0 Vrms split, the ageing clock since last heat, and frequency choice.

## Conflicts recorded in the note

- De-aging temperature and reference time differ across IEC, Samsung, Würth, Murata and KEMET. For X5R (UCT 85 °C) the IEC default sits below the Curie point, so it may not fully de-age (inference).
- Class 2 ≤ 100 pF frequency: Hioki says 1 MHz; an IEC 60384-22:2011 change note (snippet) says 1 MHz was reduced to 1 kHz.
- DWV duration: IEC 1 min (qualification) / 1 s (lot) vs vendor 1-5 s.

## Follow-up (2026-12-09)

[[gap-06-measurement-methods-research-notes]] adds KEMET's 2001 de-aging recipe (150 °C ½ h or 125 °C 2 h, measure after ≥ 10 h) [kemet-appnotes-2001], which widens the de-aging conflict above, and records the post-de-age delay spread (≥ 10 h to 48 ± 4 h) as a contradiction. It also confirms that the terminal-strength force is size-dependent in AEC-Q200 Rev E and that 17.7 N is not an MLCC value in any source read.

## Gaps

IEC 60384-22:2024 numeric tables, the IEC initial IR limit, the IEC voltage-proof multiple (vendors use 2.5 × U_R Class 2, 3 × U_R Class 1) and the IEC endurance voltage were not read. EIA-198 and EIA-521 contents were not read.

## Pages created or updated from this source

[[iec-60384]], [[mlcc-measurement-conditions]], [[high-voltage-and-safety-mlcc]], [[mlcc-design-rule-checklist]], [[aging-class-2]], [[insulation-resistance]], [[dielectric-breakdown]].

## References

- [[aec-q200-rev-e-2023]], [[mil-prf-123-spec]], [[gsfc-mlcc-space-specs]], [[samsung-cl-series-mlcc-ds]]
