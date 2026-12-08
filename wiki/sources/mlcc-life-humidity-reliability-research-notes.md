---
title: "Research notes: MLCC accelerated life testing and humidity reliability"
type: source
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-03-life-and-humidity-reliability.md
tags:
  - survey
status: complete
importance: high
---

# Research notes: MLCC accelerated life testing and humidity reliability

**Source:** `resources/design-rules/dr-03-life-and-humidity-reliability.md` (collected 2026-12-08; 27 sources).

## What it is

How MLCC life tests are designed and extrapolated (HALT/HALST, Prokopowicz-Vaskas, Weibull, FIT), how humidity tests work and what they reveal (damp heat, THB 85/85, low-voltage HSSLV, HAST/PCBT), plus whiskers, Ag migration, leaching and high-rel screening. Main sources: NASA GSFC/NEPP (Liu 2013 HALST, Teverovsky 2014 THB and 2017 thermal-runaway model, Sampson/Brusse/Teverovsky 2011 HSSLV), Hernández-López 2018 and Yousefian/Randall 2023 HALT papers, AEC-Q200 Rev E, Vishay/Knowles reliability documents. TDK, JEDEC and KEMET pages are snippet-level.

## Key claims

- **Voltage acceleration can create failures that never happen in use; temperature acceleration mostly does not.** For a 50 V BME model part, 100 → 500 V test voltage doubles the critical thermal-runaway barrier (0.26 → 0.52 eV); 100 → 200 °C barely moves it (0.29 → 0.33 eV) [teverovsky-runaway-2017]. See [[accelerated-life-testing-mlcc]].
- **n and Ea are not constants for BME.** n = 3-9 overall; 7.1 → 5.9 as T rises 135 → 165 °C; Ea 1.45 → 2.20 eV as V rises [yousefian-apl-2023][teverovsky-runaway-2017]. Classic n = 3 and Murata's θ = 8 °C rule (≈ 0.87 eV, derived) describe PME-era practice.
- **MTTF misleads with two failure modes.** Single-mode fit predicted 2 111 h vs 318 h measured; catastrophic-only fit 318.67 h [liu-halst-2013]. Liu proposes BX life: B0.8 ≥ 4 000 h at 125 °C / 2 × V_R (from MIL-PRF-123's 125-unit test).
- **FIT figures rest on χ² with a constant failure rate.** Zero failures: 91.6 × 10⁶ unit-hours prove 0.001 %/1 000 h at 60 % CL (TDK coefficient 0.917). Vishay: 0.01-0.13 FIT at 25 °C, 50 % V_R. These figures exclude crack and humidity failures.
- **Low-voltage humidity (1.3-1.5 V) catches cracked PME but mostly misses cracked BME:** all cracked PME failed, 16 % of 93 cracked BME failed, BME failures rise with voltage [teverovsky-thb-2014]. 12 samples per lot cannot see lots with < ≈ 6 % flawed parts [nesc-hsslv-2011]. See [[humidity-reliability-mlcc]].
- **Ag-epoxy flexible terminations grow Ag dendrites at 1.5 V** even in BME parts; SEMCO moved new automotive Class II parts to Cu-epoxy soft termination (2023).
- **Tin whiskers:** pure-Sn MLCCs grew ≈ 100 µm whiskers after 300+ cycles at −40/+90 °C; Ni ≥ 2 µm barrier, Sn grains > 5 µm and annealing are the vendor countermeasures [brusse-whisker-2002].

## Conflicts recorded in the note

- **AEC-Q200 operating-life voltage:** [[prokopowicz-vaskas-equation]] said 2 × V_R; Rev E Table 2 #8 says rated voltage at maximum rated temperature, 1 000 h. Verified against the local AEC-Q200 text on 2026-12-08 and corrected there.
- Burn-in voltage: MIL/ESCC 2 × V_R / 125 °C / 168 h vs Liu's BME plan 4 × V_R / 48-160 h.
- Whether low-voltage humidity testing matters for BME: AEC-Q200 lets silver-free electrodes skip it, but silver-bearing terminations still fail.
- TDK two-failure coefficient 1.55 (snippet) vs χ² value ≈ 3.1.

## Gaps

[[iec-60384|IEC 60384-22]] damp-heat clause, JESD201 class limits, MLCC vendor HAST data (only one Murata patent: 125 °C / 95 % RH / 3.2 V / 72 h), any TDDB study of sub-µm BME layers, and solder-leaching rates were not found.

## Pages created or updated from this source

[[accelerated-life-testing-mlcc]], [[humidity-reliability-mlcc]], [[prokopowicz-vaskas-equation]], [[mlcc-design-rule-checklist]].

## References

- [[bme-reliability-model]], [[weibull-distribution]], [[insulation-resistance]], [[oxygen-vacancy-migration]], [[nasa-nepp-bme-mlcc-reliability]], [[nasa-cracking-low-voltage-mlcc]], [[hernandez-lopez-2018-kemet-x7r-halt]], [[aec-q200-rev-e-2023]], [[mil-prf-123-spec]], [[mil-prf-32535-spec]]
