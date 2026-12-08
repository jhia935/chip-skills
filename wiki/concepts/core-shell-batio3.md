---
title: Core-Shell BaTiO₃ Microstructure
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: high
sources:
  - nasa-batio3-mlcc-failure-mechanisms.md
  - arxiv-batio3-silica-interdiffusion.md
  - resources/literature/gap-05-dielectric-reliability.md
tags:
  - paper
---

# Core-Shell BaTiO₃ Microstructure

For ultra-thin dielectric layers (≤ 1 µm), each BaTiO₃ grain has to be small enough that 3–5 grains fit across the layer thickness, but **not so small that ferroelectricity collapses**. The industrial answer is the **core-shell** grain architecture: a ferroelectric core surrounded by a paraelectric shell, stabilized by rare-earth dopants. Without core-shell, no modern X7R / X5R thin-layer MLCC could meet both the temperature-stability spec **and** the IR / reliability spec simultaneously.

## Why pure fine-grain BaTiO₃ fails for thin layers
Bulk BaTiO₃ has high `εr` (1500–6000 depending on grain size) because of ferroelectric domain motion. **Grain size scaling**:
- Grain ≈ 1 µm: peak `εr` ~6000
- Grain ≈ 200–260 nm: `εr` still ~3000–5000 — peak under DC fields > 4 V/µm
- Grain < 200 nm: `εr` collapses as the tetragonal-phase ferroelectricity loses to surface paraelectricity

A layer thinner than ~1 µm without compensation runs into this collapse.

## The core-shell architecture
1. **Core** (interior of each grain): ferroelectric BaTiO₃ tetragonal — high `εr` (~3000–5000), the capacitance carrier. Has well-defined Curie peak.
2. **Shell** (outer rim of each grain): paraelectric, **dopant-enriched** — low `εr` (~100–500), but **temperature-flat** and **field-flat**.
3. **Grain boundary**: rare-earth-rich glassy / amorphous layer, often with secondary phases (rare-earth titanates, silicate fresnoite-type phases when SiO₂ aid is used). Slows oxygen-vacancy electromigration — the [[oxygen-vacancy-migration|reliability handle]].

The shell sits **between** the core and the grain boundary and serves three simultaneous purposes:
- Smooths the Curie peak (TCC stability → X7R) — up to an optimum shell fraction; too much shell makes TCC worse (see *Shell fraction and shell RE* below)
- Pins oxygen vacancies (IR / reliability)
- Reduces DC-bias derating (the shell's paraelectric response is field-linear)

## Dopant chemistry (see [[dopant-site-occupancy-batio3]])
The shell is engineered by **rare-earth + Mg + Mn co-doping**:
- **Rare earths** (Y, Ho, Dy, Er, Yb, Tb): intermediate ionic radii — **amphoteric**, sit at both A (Ba) and B (Ti) sites depending on Ba/Ti stoichiometry, processing T, and PO₂. Donor when on A-site, acceptor when on B-site.
- **Mg²⁺ on Ti-site** (acceptor): creates `V_O^{••}` for charge compensation; pins those vacancies via Mg-V_O complexes.
- **Mn²⁺/³⁺/⁴⁺**: multi-valent — buffers electron carrier density; suppresses Ti⁴⁺ → Ti³⁺ reduction under BME atmosphere.

The molar ratio of rare-earth to Mg sets the **donor/acceptor balance**, which controls whether the bulk material is n-type semi-conducting, fully insulating (ideal), or shows space-charge accumulation. Modern BME formulations are often described as sitting at a **slightly acceptor-rich** sweet spot, but no source read for [[gap-05-dielectric-reliability-research-notes|gap 05]] supports an acceptor-rich optimum; a SEMCO patent claims the opposite end, RE/Mg ≥ 15 (see the contradiction below).

## Formation mechanism (see [[core-shell-formation-mechanism]])
There are two schools of thought:
1. **Solid-state diffusion**: dopants diffuse into BaTiO₃ grain by Fickian diffusion during firing, creating a concentration gradient.
2. **Dissolution-reprecipitation** (Jeon JACerS 2012): smaller dopant-rich BaTiO₃ particles dissolve into a transient liquid during sintering, then **reprecipitate as the shell** on larger surviving (undoped) cores.

The modern consensus is **dissolution-reprecipitation dominates for high-rare-earth-loading systems**, while pure diffusion contributes more at moderate doping levels.

## Quantitative anchors
- **Shell thickness**: typically **10–50 nm** in commercial parts (controllable by sintering time and dopant loading).
- **Core size**: 100–250 nm (matches the starting BaTiO₃ powder size minus shell thickness).
- **Total grain (core + shell)**: 200–300 nm — the X7R sweet spot.
- **Rare-earth concentration in shell**: ~ 3–10 mol% (much higher than the nominal bulk doping of 0.5–2 mol%) — confirms shell concentrates the dopant. Measured comparisons: Y ≈ 2.5 at% in the shell and ≈ 0 in the core by TEM-EDS in (Mg,Y)-BaTiO₃ [jeon-2014-jac]; Ho in the shell saturates below about 1 atom% of batch in an X5R-type Ni-MLCC [chazono-2004]. The bases (at% or mol% of what) are not directly comparable with the 3–10 mol% figure; flagged 2026-12-09, not resolved.
- **Mg / RE molar ratio**: typically 0.5–2.0 (acceptor-rich side of stoichiometric balance) — but see the contradiction below.

> [!warning] Contradiction
> SEMCO patent US11869721 claims RE/Mg ≥ 15 as an atom ratio (claim 6: at% RE / at% Mg; table example Dy₂O₃ 1.00 with MgCO₃ 0.10 = 20.00), i.e. **Mg/RE ≤ 0.067**, and its embodiments show MTTF rising with RE/Mg (56 → 139 h for RE/Mg 10 → 20 at 150 °C, 42 V/µm) [us11869721]. This conflicts with the "typically 0.5–2.0" range above. Caveat: these are inventor embodiments for one ≈ 2 µm X7S design, and Mg-free samples are also in range, so the patent shows the 0.5–2.0 range is not universal rather than setting an industry norm. A snippet-only abstract reports MTTF × 280 for Dy/Mg 1 → 10 in automotive prototypes ([chun-2024-ceramint], not verified). Recorded 2026-12-09, see [[gap-05-dielectric-reliability-research-notes]].
- For [[arxiv-batio3-silica-interdiffusion|BaTiO₃ @ SiO₂ systems]]: 5 nm SiO₂ shell creates ~80 % density at SPS 1000 °C / 100 MPa; secondary fresnoite phase Ba₂TiSi₂O₈ forms during conventional sintering.

## Shell fraction and shell RE (evidence checked 2026-12-09)
- In (Mg,Y)-doped BaTiO₃ with grain size held constant, raising the shell volume fraction lowers εr near T_C, raises εr below room temperature and rotates the TCC curve clockwise (discs, 1 kHz, [jeon-2014-jac]).
- Shell fraction has a non-monotonic optimum for TCC flatness in (Mg,Y)-BaTiO₃ + SiO₂ ceramics: best at a shell thickness of about one third of the core radius (core ≈ 38 % of grain volume) and worse once the shell exceeds about two thirds of the grain volume ([jeon-2014-jac]).
- Thickening the high-Y shell lowers Tm, the temperature of maximum permittivity, in (Mg,Y)-BaTiO₃ ceramics with Y ≈ 2.5 at% in the shell ([jeon-2014-jac]).
- In an Mg-co-doped X5R-type Ni-MLCC (100BT + 0.5MgO + 0.1MnO + 1.5BaSiO₃), raising Ho from 0 to 0.5 atom% raises the low-temperature (shell) εr peak from about −40 °C to a 50–60 °C plateau, while the core peak stays at 125 °C for every Ho level ([chazono-2004]).
- In the same X5R-type Ni-MLCC, batch Ho sets HALT life (150 °C, 18 V/µm) in a threshold pattern: zero characterized life up to 0.1 atom%, improved at 0.5 atom% and longest above 0.8 atom%, with the gain above about 0.7 atom% tied to Ho at the grain boundary because shell Ho saturates ([chazono-2004]).
- Doubling Dy₂O₃ from 1.00 to 2.00 per 100 mol BaTiO₃ (Dy 2 → 4 mol) at RE/Mg 15–20 lowers εr by about 18 % and makes TCC about 1–2 percentage points more negative at −55 °C and 125 °C (patent embodiments, ≈ 2 µm layers, [us11869721]).
- Ho- and Er-doped core/shell grains have coherent interfaces with few misfit dislocations and a broad, frequency-dispersive εr(T), whereas Dy-doped grains are semi-coherent with many misfit dislocations and show a peak with poor temperature stability ([jeon-kang-2013-apl], abstract).
- Raising Dy content in Dy–Mn co-doped BaTiO₃ MLCCs lowers the aging rate, attributed to fewer Mn defect dipoles ([yoon-2013-jmr], abstract, no numbers).

> [!warning] Contradiction
> Shell-peak direction with RE: a thicker high-Y shell lowers Tm [jeon-2014-jac], while Ho up to 0.5 atom% raises the shell peak in a 0.5 % Mg co-doped system [chazono-2004] (Ho as A-site donor cancelling the oxygen vacancies created by Mg). The systems differ; both kept.

> [!warning] Correction (2026-12-09)
> Earlier revisions said only that the shell "smooths the Curie peak" with no limit. [jeon-2014-jac] shows the relation is non-monotonic (optimum near shell thickness ≈ r_core/3; worse beyond 2/3 shell volume). Not found in any source read: shell RE content or shell fraction → DC-bias derating with numbers; core–shell CTE mismatch → residual stress with numbers.

## Linkage to electrical characteristics
| Characteristic | Mechanism |
|---|---|
| **Flat εr(T) for X7R** | Shell's paraelectric response broadens the Curie peak; core peak is buffered |
| **DC-bias stability** | Shell's linear εr-vs-E behavior cushions the core's ferroelectric VCC drop |
| **High IR / long MTTF** | Shell + GB rare-earth segregation trap V_O before electromigration; raises [[heywang-jonker-model\|Schottky barrier]] |
| **Low aging rate** | Core domain re-orientation is constrained by paraelectric shell mechanically/electrically |
| **Reduced dissipation factor** | Less domain-wall hysteresis in the shell region |

## Design rules for the simulator
- `d ≥ (3–5) · r̄` — at least 3 grains across the layer to retain shell-buffered behavior.
- `r̄ ≈ 200–260 nm` is the sweet spot for X5R/X7R under typical operating fields.
- Effective εr for the simulator: `εr_eff = f_core·εr_core + f_shell·εr_shell + f_GB·εr_GB`, where f's are volume fractions and εr_shell ≈ 100–500 typically.
- Reliability `(r̄/d)^α` factor: r̄ here is **total grain size including shell** — but the V_O electromigration that drives failure happens mostly through the **shell + GB network**, so shell engineering is expected to affect `E_k` and α. (Note 2026-12-09: no source read gives E_k or n as a function of Mg/RE, Mn or shell fraction; see [[gap-05-dielectric-reliability-research-notes]].)

## Active patent landscape (2024–2025)
- **WO2024247128A1** ([[murata]], May 2023 / Dec 2024 pub) — BaTiO₃ + rare earths `Re` + first-additive `Me` as minor components.
- **[[samsung-electro-mechanics]]** patents (US 11,211,181 / 11,295,894 / 11,763,990 / 11,776,748 / 12,488,941) — Tb-Dy co-doped BaTiO₃ with specific molar ranges (Tb 1.2–3.0 mol%, Dy 2.5–3.4 mol% per 100 mol BaTiO₃).

The fact that the entire field is still **patenting dopant ratios** in 2024–2025 indicates this microstructure is the live competitive frontier.

## Recent literature (2024–2026)
- "Defect-assisted core-shell control in rare-earth-doped BaTiO₃ ceramics for high reliability BME MLCCs" (*JECS* / *J. Alloys Compd.* 2026) — explicit demonstration that defect engineering controls shell ratio and ratio determines reliability.
- "Strategic optimization of DC bias stability in BaTiO₃ ceramics through defect-engineered core-shell architectures" (ScienceDirect 2026) — quantitative DC-bias improvement.
- "High DC-Bias Stability and Reliability in BaTiO₃-Based MLCCs: The Role of the Core–Shell Structure and the Electrode" (*ACS Appl. Mater. Interfaces* 2024) — links shell to both DC-bias and electrode-side reliability.
- Liu et al., "Enhanced Reliability and Microstructure Control in Dy/Y Co-Doped BaTiO₃ Ceramics" (*JACerS* 2026) — Dy + Y synergy.

## Cross-references
- [[batio3]] — base material
- [[dopant-site-occupancy-batio3]] — A vs B site, ionic-radius dependence
- [[core-shell-formation-mechanism]] — solid-state vs dissolution-reprecipitation
- [[dopant-powder-coating]] — material-stage preparation
- [[bme-reliability-model]] — uses `(r̄/d)^α` directly
- [[eia-rs-198-dielectric-classes]] — X7R/X5R is the spec the core-shell is engineered to meet
- [[bme-vs-pme]] — rare-earth doping is part of why BME works
- [[defect-chemistry-batio3]]
- [[grain-growth-dopant-pinning]]
- [[epsilon-r-from-dopant-composition]] — predicts ε_r and T_C from the core-shell dopant package; Liu Sm-Mn slopes are a quantitative anchor.

## References
- [[nasa-batio3-mlcc-failure-mechanisms]]
- [[gap-05-dielectric-reliability-research-notes]] — shell fraction optimum, Ho/Dy/Y shell evidence, RE/Mg patent data (2026-12-09)
- [[arxiv-batio3-silica-interdiffusion]] — interdiffusion creates dielectric dispersion
- [[an-2026-grain-boundary-segregation-dc-bias]] — Adv. Mater. 2026: 200–260 nm grain optimum for E > 4 V/µm
- [[hwang-2024-coreshell-electrode-dc-bias]] — ACS AMI 2024: bulk −17 % vs MLCC −28 % at 4 kV/mm, X7S
- [[he-2022-dy-ho-batio3-dc-bias]] — Cer. Int. 2022: Dy-Mg, 180 nm, ε_r 2000, −23.6 % at 4 kV/mm
- [[wang-2023-x5r-ni-mlcc-combined-out-field]] — Cer. Int. 2023: 1210 X5R 390 nF, Dy-Ho coated
- Jeon et al., *J. Am. Ceram. Soc.* 95:8 (2012) 2435 — "Mechanism of Core/Shell Structure Formation"
- Chen et al., *J. Am. Ceram. Soc.* 103 (2020) — "Role of diffusion behavior on formation and evolution of core-shell structure"
- ScienceDirect 2026 papers on Y/Ho/Dy/Tb co-doping (multiple)
