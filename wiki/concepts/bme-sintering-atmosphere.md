---
title: BME MLCC Sintering Atmosphere (PO₂ Control)
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: high
sources:
  - resources/design-rules/gap-06-measurement-methods.md
  - escies-bme-mlcc-high-reliability.md
  - nasa-ir-degradation-ni-batio3-2015.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
---

# BME MLCC Sintering Atmosphere (PO₂ Control)

The reducing-atmosphere co-firing of Ni inner electrodes with BaTiO₃ dielectric is the **single most distinctive feature of BME manufacturing** — and the source of the BME-specific reliability liability ([[oxygen-vacancy-migration|oxygen vacancies]]). The atmosphere PO₂ profile through debinding → sintering → re-oxidation is a tightly controlled multi-stage recipe.

## Why atmosphere matters
- Ni metal at 1300 °C in air would oxidize to NiO → electrode resistance up, capacitance drop, eventual delamination.
- BaTiO₃ in too-low PO₂ → over-reduction → Ti⁴⁺ → Ti³⁺ defect creation → free carriers → IR collapse.
- The PO₂ window where **Ni stays metallic AND BaTiO₃ doesn't over-reduce** is narrow and temperature-dependent.

## Equilibrium PO₂ window (qualitative)
At 1300 °C sintering temperature:
- Lower bound: PO₂ > 10⁻¹² atm (avoid catastrophic BaTiO₃ reduction)
- Upper bound: PO₂ < 10⁻⁹ atm (keep Ni metallic per Ni/NiO equilibrium)
- Working set point: typically 10⁻¹⁰ to 10⁻¹¹ atm

Achieved by a controlled N₂/H₂ atmosphere (sometimes with H₂O vapor for finer PO₂ buffering via the H₂/H₂O equilibrium).

## Stages of the atmosphere profile

| Stage | T (°C) | PO₂ (atm) | What's happening |
|---|---|---|---|
| Debinding | 200–600 | ~ 10⁻² (Ar + 1 vol % O₂) — **non-MLCC carry-over, see correction** | Organic binder + plasticizer oxidative removal; Ni mostly survives. MLCC sources read use **air** for the first burnout [us6185087][us7176156][yoon-2012-teem][yan-2013-thesis] |
| Pre-sintering | 600–1100 | ~ 10⁻⁸ to 10⁻¹⁰ | Transition to reducing; powder densification begins |
| Peak sintering | 1100–1300 | 10⁻¹⁰ to 10⁻¹² | Ceramic densification; Ni grains coalesce; shrinkage |
| Cooldown | 1300 → 1000 | gradient | Some sources slightly raise PO₂ here ("post-firing oxidation") |
| Re-oxidation anneal | 900–1100 (examples; published range ~500–1100) | slight bump (10⁻⁸–10⁻⁹) — **low end of published range, see correction** | Re-fill some O vacancies near grain boundaries |
| Cool to room T | < 600 | non-critical | Phase transitions complete |

> [!warning] Correction (2026-12-08; extended 2026-12-09)
> The debinding row said ~10⁻⁴ atm for Ar + 1 vol % O₂. At 1 atm total pressure, 1 vol % O₂ is a PO₂ of 10⁻² atm; 10⁻⁴ atm would be about 100 ppm O₂. Which of the two the original recipe meant is not recorded here.
>
> 2026-12-09: the "Ar + 1 vol % O₂" debinding atmosphere is a **non-MLCC carry-over**. No MLCC, BaTiO₃ or Ni-electrode source uses it. The only matching source is a 17-4 PH stainless-steel binder-jetting powder study (Zissel, Bernardo, Forêt, Hryha, *Powder Metall.* 68(1):3–15, 2025, doi:10.1177/00325899241307824), which debinds in Ar + 1 vol.% O₂ at 300 °C for 2 h. The page's frontmatter sources contain none of these figures. MLCC patents and papers read use air for the first binder burnout (e.g. 260 °C × 40 h in air [yoon-2012-teem]; 32.5 °C/h to 260 °C × 8 h in air [us7176156]). The row is kept visible for traceability. Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

> [!warning] Correction (2026-12-09): re-oxidation row
> The re-oxidation row gives 10⁻⁸–10⁻⁹ atm and 900–1100 °C. That PO₂ matches Yang et al. (~10⁻⁸ atm at ~800 °C, 8 h) [yang-2004-jap-1], but sits at the lower limits of the TDK patents (≥10⁻³ Pa ≈ 10⁻⁸ atm [us7176156]; ≥10⁻⁴ Pa ≈ 10⁻⁹ atm [us7276130]), 1–4 decades below their preferred windows (derived ≈ 10⁻⁷–10⁻⁴ atm), and 2–3 decades below the lower limit of [us6185087] (≥10⁻⁶ atm). The 900–1100 °C band fits the examples ([yan-2013-thesis], [yoon-2012-teem], [us7176156], [us6185087]); Yang's ~800 °C and the patents' 500–1100 °C allowance fall outside it. See [[re-oxidation-anneal]].

## Closed-loop control (2020s SOTA)
An yttria-stabilised zirconia sensor in the furnace reads PO₂ from its EMF through the Nernst relation PO₂ = 0.2·exp(4FE/RT) (Cu-electrode MLCC furnace, Matsushita patent, [us4752858]). Dew point of an H₂-bearing atmosphere is calculated from the zirconia PO₂ and an operator-entered H₂ %, and the calculation is only valid above about 500 °C because H₂ and O₂ do not re-associate below it ([csensotec-fga-wp]). Measurement methods: [[mlcc-process-monitoring-methods]].
Modern pusher furnaces (BTU International and other furnace OEMs) use a zircon-oxide ZrO₂ oxygen-sensor coupled to inlet gas mass-flow controllers and water-vapor injection to hold PO₂ to ± 0.1 decade across the hot zone. This is essential for high-N (≥ 500-layer) parts where any PO₂ excursion causes either local Ni oxidation or local dielectric over-reduction → IR scatter.

## Cross-references
- [[mlcc-manufacturing-process]]
- [[re-oxidation-anneal]]
- [[oxygen-vacancy-migration]]
- [[bme-vs-pme]]
- [[core-shell-batio3]]

## References
- [[escies-bme-mlcc-high-reliability]]
- [[nasa-ir-degradation-ni-batio3-2015]]
- [[gap-03-reoxidation-burnout-chamfering-research-notes]] — keys [yang-2004-jap-1], [us7176156], [us7276130], [us6185087], [yoon-2012-teem], [yan-2013-thesis]; debinding-atmosphere origin (Zissel et al. 2025, stainless steel)
- Web reference: BTU "Enhanced Atmosphere Separation and Closed Loop Oxygen Control for BME MLCC Sintering"
