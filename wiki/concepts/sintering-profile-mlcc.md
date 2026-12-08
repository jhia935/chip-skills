---
title: MLCC Sintering Profile (Heating Rate, Peak, Multi-Stage)
type: concept
created: 2026-05-20
updated: 2026-12-09
status: complete
importance: medium
sources:
  - escies-bme-mlcc-high-reliability.md
  - yan-thesis-2013-mlcc-sintering-nanotomography.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
---

# MLCC Sintering Profile (Heating Rate, Peak T, Multi-Stage)

The time-temperature recipe used to fire green MLCC chips into dense, electrically-functional ceramic monoliths. Modern BME profiles are **not** simple "ramp up, hold, ramp down" — they're engineered multi-segment programs that **trade off densification, grain-growth control, and Ni-electrode continuity**. The single biggest knob is **heating rate**.

## Typical commercial BME profile (0805, 300-layer)

A representative profile assembled from Polotai et al. *JACerS* 2007 and similar published recipes (corrected 2026-12-09: the Polotai 2007 abstract contains none of these stage values — no hold schedule, burnout atmosphere, re-oxidation or cooling rates — so the profile is not sourced to that paper; its stage values are unsourced unless cited below):

```
Stage 1: Binder burnout         200 → 600 °C        @ 1–3 °C/min,  Ar + ~1 vol% O2
Stage 2: Pre-sintering          600 → 1100 °C       @ 10–30 °C/min, transition to N2/H2 reducing
Stage 3: Approach peak          1100 → 1250 °C      @ 30–60 °C/min, fast through liquid-alloy window
Stage 4: Peak hold              1250 °C            for 1–2 h,    PO2 ≈ 10⁻¹⁰ to 10⁻¹² atm
Stage 5: Slow cooldown          1250 → 1000 °C      @ 5–10 °C/min, controlled atmosphere
Stage 6: Re-oxidation anneal    900–1100 °C        for 1–2 h,    PO2 ≈ 10⁻⁸ to 10⁻⁹ atm
Stage 7: Final cooldown         1000 → 25 °C        @ 5 °C/min
```

> [!warning] Correction (2026-12-09): Stage 1 and Stage 6
> **Stage 1** "Ar + ~1 vol% O2" is a non-MLCC carry-over: the only matching source is a 17-4 PH stainless-steel binder-jetting study (Zissel et al., *Powder Metall.* 68(1):3–15, 2025). MLCC sources read use air for the first burnout, with long low-temperature holds (260 °C × 40 h [yoon-2012-teem]; 230 °C × 34 h plus 800 °C × 1 h second burnout [yan-2013-thesis]). See [[binder-burnout-debinding]].
> **Stage 6** "PO2 ≈ 10⁻⁸ to 10⁻⁹ atm" matches Yang et al. (~10⁻⁸ atm, ~800 °C, 8 h) [yang-2004-jap-1] but sits at the lower limits of TDK patents and 1–4 decades below their preferred windows (derived ≈ 10⁻⁷–10⁻⁴ atm) [us7176156][us7276130], and 2–3 decades below the lower limit of [us6185087] (≥10⁻⁶ atm). See [[re-oxidation-anneal]].
> Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

Total cycle time: **6–18 hours**. Pusher furnace throughput: ~10⁶ chips/day per chamber.

## Heating-rate effect on Ni electrode continuity

Polotai *et al.* (JACerS 2007, "Utilization of Multiple-Stage Sintering to Control Ni Electrode Continuity in Ultrathin Ni–BaTiO₃ Multilayer Capacitors") tested heating rates from **200 to 3000 °C/h** on 0805 / 300-layer parts. Key findings:

| Heating rate | Ni electrode continuity | Cause |
|---|---|---|
| Low (200 °C/h ≈ 3.3 °C/min) | **Poor** (extensive break-up) | Long dwell in the 1000–1100 °C window where the [[ni-batio3-cosintering-interface\|(Ni,Ba,Ti) liquid alloy]] forms — Rayleigh-Plateau instability has time to play out |
| Medium (10–30 °C/min) | Moderate *(no source found for this band, 2026-12-09)* | |
| **Fast (≈ 50–60 °C/min)** | **Best** at 1250 °C peak *(corrected 2026-12-09: these are the fastest rates tested — 50 °C/min by Polotai, 60 °C/min by Yoon at a 1250 °C peak — not an optimum; no source found an optimum inside its range)* | Kinetically suppresses interfacial liquid formation |
| Very fast (>100 °C/min) | Risk of cracking from thermal-shock stress *(no source found for a >100 °C/min threshold, 2026-12-09)* | Thermal expansion not uniform across chip |

> [!warning] Correction (2026-12-08; updated 2026-12-09)
> This table gave the best rate as 60 °C/min (3600 °C/h), which is above the 200–3000 °C/h range stated for the study (3000 °C/h = 50 °C/min). The 3600 °C/h figure, with 93 % electrode connectivity, is attributed to Yoon et al. in the Yan 2013 thesis ([[yan-thesis-2013-mlcc-sintering-nanotomography]]), not to Polotai. Polotai's own best rate is not confirmed here; the paper was not available.
>
> 2026-12-09, confirmed attribution: three separate studies, none by Yan.
> - Polotai, Yang, Dickey, Randall, *J. Am. Ceram. Soc.* 90(12):3811–3817 (2007), doi:10.1111/j.1551-2916.2007.02058.x — 0805-type, 300 active layers, 200–3000 °C/h, nonisothermal to 900–1300 °C. The abstract names no best rate and no stage schedule [polotai-2007-jacers].
> - Polotai, Fujii, Shay, Yang, Dickey, Randall, *J. Am. Ceram. Soc.* 91(8):2540–2544 (2008), doi:10.1111/j.1551-2916.2008.02517.x — 200–3000 °C/h; no best rate named [polotai-2008-jacers].
> - Yoon, Shin, Jeong, Lee, *Trans. Electr. Electron. Mater.* 13(4):181–184 (2012), doi:10.4313/TEEM.2012.13.4.181 — 120, 900, 1800, 3600 °C/h to a 1250 °C peak; 93.0 % line coverage at 3600 °C/h, the fastest rate tested [yoon-2012-teem]. The Yan thesis credits this result to Yoon correctly.
> "Polotai's own best rate is not confirmed" still holds: neither Polotai abstract names one. Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

### Heating rate: cause → effect (verified 2026-12-09)
- A faster sintering heating rate over 200–3000 °C/h increases Ni electrode continuity (0805-type, 300 active layers, ultrathin Ni–BaTiO₃ MLCC, abstracts, no best rate named, [polotai-2007-jacers][polotai-2008-isaf]).
- A faster sintering heating rate over 200–3000 °C/h reduces the temperature dependence of capacitance and the BaTiO₃ grain size (ultra-thin Ni–BaTiO₃ MLCC, abstract, [polotai-2008-jacers]).
- A faster sintering heating rate thins the interfacial (Ni,Ba,Ti) alloy layer and raises the effective electrode-interface Schottky barrier toward the 1.25 eV theoretical Ni–BaTiO₃ value (ultra-thin Ni–BaTiO₃ MLCC, abstract, electrode-interface barrier not grain-boundary barrier, [polotai-2008-jacers]).
- Ni electrode continuity depends strongly and non-linearly on sintering temperature: the (Ni,Ba,Ti) liquid alloy initiates at 1000–1100 °C while the electrodes are under tension, and above 1100 °C under compression it allows some recovery (ultrathin Ni–BaTiO₃ MLCC, nonisothermal to 900–1300 °C, abstract, [polotai-2007-jacers]).
- Raising the sintering heating rate from 120 to 3600 °C/h (1250 °C peak) raised electrode line coverage from 78.3 to 93.0 %, capacitance from 0.93 to 1.04 µF (+11.8 %, derived; flat between 1800 and 3600 °C/h), lowered DF from 6.82 to 6.33 %, raised breakdown voltage and lowered the HALT failure rate (X5R, 1.6 × 0.8 × 0.8 mm, 200 layers, monotonic over four points with no optimum found, [yoon-2012-teem]).
- A faster simulated heating rate lowers the simulated Ni electrode discontinuity and the density reached at a given temperature (Ni/BaTiO₃ multilayer, DEM simulation over 1–50 °C/min from 700 to 1050 °C, not experiment, [yan-2013-thesis]).
- A firing heating rate that is too fast may cause delamination and other defects, with 50–500 °C/h preferred (BME MLCC, TDK patent statement, [us7276130]).

Yoon et al. 2012, Table 1 [yoon-2012-teem] (X5R, 1.6 × 0.8 × 0.8 mm — the paper says "0402 series", but 1.6 × 0.8 mm is EIA 0603 — 200 layers, 1.8 µm green sheet, 1250 °C peak):

| Heating rate | Line coverage | C | DF |
|---|---|---|---|
| 120 °C/h (2 °C/min) | 78.3 % | 0.93 µF | 6.82 % |
| 900 °C/h (15 °C/min) | 81.7 % | 1.00 µF | 6.69 % |
| 1800 °C/h (30 °C/min) | 88.1 % | 1.04 µF | 6.49 % |
| 3600 °C/h (60 °C/min) | 93.0 % | 1.04 µF | 6.33 % |

The Yan thesis DEM result is internally inconsistent: text gives discontinuity 15.44 → 1.73 % (1 → 50 °C/min), the Fig. 7.6 caption 14.55 → 1.13 % [yan-2013-thesis].

> [!warning] Contradiction: fast vs moderate firing heating rate
> [yoon-2012-teem] (up to 3600 °C/h) and [polotai-2007-jacers] (up to 3000 °C/h) find faster heating better for electrode continuity and electrical properties, with no optimum inside their ranges. [us7276130] (TDK) prefers 50–500 °C/h (derived max 8.3 °C/min) and says too fast a heating rate may cause delamination. Different chip designs; no source tests both regimes. [yan-2013-thesis] §8.2 adds, without data, that fast heating "may lead to potential thermal cracks".

**The standard "fast heating rate" prescription** in modern BME MLCC literature is ~30–60 °C/min through the danger zone (1000–1250 °C), achieved by short, dense, high-velocity pusher-furnace zones. *(2026-12-09: no source found for this as a "standard" prescription; 50 and 60 °C/min are the fastest rates tested by Polotai and Yoon.)*

## Peak temperature trade-off

Higher peak T → faster densification, fuller pore elimination, but:
- More [[grain-growth-dopant-pinning|grain growth]] → larger `r̄` → worse [[bme-reliability-model|reliability `(r̄/d)^α`]] factor
- More [[oxygen-vacancy-migration|oxygen vacancy formation]] → more reoxidation needed
- More [[ni-batio3-cosintering-interface|interfacial liquid alloy formation]] → worse electrode continuity
- Higher Ni-electrode grain coarsening → break-up risk

Lower peak T → less densification, residual porosity → mechanical weakness, lower BDV, higher leakage.

Modern commercial BME formulations tune **dopants and sintering aids** to hit full density at **1100–1250 °C** (the lower end of the historical 1200–1350 °C window). Some Cu-electrode systems hit density at **900–960 °C** (below Cu's 1085 °C melting point) using [[sintering-aids-glass|glass aids]].

## Shrinkage budget through the profile

From dilatometry on Samsung X5R-grade 1206 chips ([[yan-thesis-2013-mlcc-sintering-nanotomography|Yan 2013]] Ch. 3, Fig. 3.6):

| Profile segment | Linear shrinkage | Notes |
|---|---|---|
| Stages 1–2 (25 → 950 °C) | **~0%** at the chip scale | Ni densifies between 450–950 °C but is geometrically constrained; macroscopic shrinkage is undetectable |
| Stage 3 (950 → 1150 °C) | **6–7%** linear | BT initial-stage sintering; rate peaks at 1150 °C |
| Stage 4 (1150 °C, 0 → 30 min hold) | additional ~5–6% → **~12% total** | Bulk of intermediate-stage densification |
| Stage 4 (> 30 min) | flat | No further shrinkage; only grain growth |

**End-to-end chip-scale linear shrinkage is ~12%.** This is what sets the green-sheet → fired-chip dimensional conversion for case-size and layer-count budgeting (see [[case-size-geometry]] and [[green-tape-shrinkage-anisotropy]]).

## Atmosphere transitions
See [[bme-sintering-atmosphere]] for the PO₂ profile. Critical transitions:
- **Stage 1 → 2**: oxidizing (binder burnout) → reducing (sinter). Inhabits a narrow Ar + low-O₂ window.
- **Stage 5 → 6**: reducing (sinter) → slightly less reducing (reoxidation). PO₂ raised 1–2 decades.

## Why multi-stage matters
A flat single-stage profile (ramp + hold + cool) can't satisfy all the competing constraints:
- Stage 1 must be slow enough for clean binder removal without cracking
- Stages 2–3 must be **fast** through the electrode-instability window
- Stage 4 must be long enough at peak T for densification
- Stage 5 must be slow enough to allow [[cubic-tetragonal-transition|tetragonal phase transition]] domain formation without thermal shock *(2026-12-09: no source found for a cooling-rate → domain/tetragonality effect in MLCC)*
- Stage 6 must be at the right PO₂ to refill O-vacancies without oxidizing Ni

## Cross-references
- [[sintering-kinetics-batio3]]
- [[bme-sintering-atmosphere]]
- [[re-oxidation-anneal]]
- [[ni-batio3-cosintering-interface]]
- [[grain-growth-dopant-pinning]]
- [[two-step-sintering]]
- [[mlcc-manufacturing-process]]
- [[green-tape-shrinkage-anisotropy]]

## References
- Polotai, Yang, Dickey, Randall, "Utilization of Multiple-Stage Sintering to Control Ni Electrode Continuity in Ultrathin Ni–BaTiO₃ Multilayer Capacitors", *J. Am. Ceram. Soc.* 90:12 (2007) 3811–3817.
- Polotai, Fujii, Shay, Yang, Dickey, Randall, "Effect of Heating Rates during Sintering on the Electrical Properties of Ultra-Thin Ni–BaTiO₃ MLCCs", *J. Am. Ceram. Soc.* 91:8 (2008) 2540–2544 [polotai-2008-jacers].
- Polotai, Shay, Yang, Dickey, Randall, "Stability of Ni electrodes and Ni-BaTiO₃ interface evolution in ultrathin BME MLCCs", IEEE ISAF 2008 [polotai-2008-isaf].
- Yoon, Shin, Jeong, Lee, "Control of Connectivity of Ni Electrode with Heating Rates During Sintering and Electrical Properties in BaTiO₃ Based MLCCs", *Trans. Electr. Electron. Mater.* 13:4 (2012) 181–184 [yoon-2012-teem].
- [[gap-03-reoxidation-burnout-chamfering-research-notes]]
- [[escies-bme-mlcc-high-reliability]]
- ScienceDirect "Oxidation of Ni electrode in BaTiO₃ based MLCC"
