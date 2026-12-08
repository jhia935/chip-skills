---
title: MLCC Failure Analysis Techniques
type: concept
created: 2026-06-24
updated: 2026-12-09
status: complete
importance: high
sources:
  - resources/literature/acoustic-microscopy-tight-delaminations-mlcc.md
  - resources/literature/x-ray-crack-detection-mlcc.md
  - resources/literature/acoustic-ml-crack-detection-mlcc.md
  - resources/literature/nasa-cracking-low-voltage-mlcc.md
  - resources/design-rules/gap-06-measurement-methods.md
tags:
  - paper
---

# MLCC Failure Analysis Techniques

How you find the defects in [[failure-modes-mlcc]] — cracks, [[mlcc-delamination|delamination]], voids, electrode discontinuity, and IR shorts. No single method is sufficient: the right modality depends on **what kind of defect** and **how open it is**. The governing principle is a workflow, not a tool: **non-destructive imaging → electrical confirmation → targeted destructive analysis**, sequenced so that each non-destructive step guides where to cut.

## The defect-openness principle

The single most useful framing (from [[acoustic-microscopy-tight-delaminations-mlcc]] and [[x-ray-crack-detection-mlcc]]): a defect's **openness**, not just its size, decides which method can see it.

| Defect state | What works | Why |
|---|---|---|
| **Open** crack/void with density contrast | X-ray / CT | attenuation contrast against dielectric |
| **Tightly closed** delamination / crack | C-SAM, Rayleigh-wave acoustic | acoustic waves respond to the *interface*, not density |
| Need **root cause / composition** | DPA cross-section + SEM-EDX | direct microstructure + chemistry |
| **Mechanical consequence** on assembled part | functional acoustic (electromechanical) | part's own vibration shifts when cracked |

A tightly closed crack can be **radiographically invisible** (no density contrast) *and* **inconclusive after sectioning** (the gap collapses) — which is exactly why acoustic methods exist.

## Non-destructive methods

### Scanning acoustic microscopy (C-SAM)
The **preferred method for delamination detection** ([[acoustic-microscopy-tight-delaminations-mlcc]]). An immersion ultrasonic scan images internal interfaces; reflections at a delamination/crack/void invert in phase. Resolves gaps **down to ~0.1 µm**. Limitation: it flags an anomaly but **cannot give root cause** — it still drives a subsequent cut.

### X-ray (2D radiography and 3D CT)
Reveals **open cracks, voids, termination disconnects, and electrode registration/overlap** geometry. 3D CT gives orientation-independent virtual sectioning. Quantified in [[x-ray-crack-detection-mlcc]] (300 bent MLCCs): **tightly closed [[board-flex-cracking-mlcc|flex cracks]] are difficult** to see in 2D; CT helps. Same modality used non-destructively for construction metrology (see [[okuma-2021-mlcc-electrode-nanoct]] nano-CT of electrodes, [[electrode-overlap-and-registration]]).

### Optical microscopy + vicinal illumination
External and (after potting/sectioning) internal inspection. **Vicinal (grazing) illumination** brings out tightly spaced surface cracks that flat lighting washes out; delamination can show as **discoloration** (per [[nasa-cracking-low-voltage-mlcc]]).

### Thermography (thermal imaging under bias)
Bias the part and image hot spots to **localize a leakage/short site** before sectioning. Must limit voltage/current to avoid enlarging the very defect under study.

## Electrical methods

- **Insulation resistance (IR) / leakage** — confirms a low-IR or short condition; the BME reliability proxy ([[insulation-resistance]]). Does not localize.
- **Surface-clean + re-measure** — clean and re-test IR to separate **external** (surface contamination, electromigration, flux) from **internal** bridging.
- **Breakdown / curve-trace** — V–I signature of the failure path ([[dielectric-breakdown]]).
- **Functional acoustic screen** — [[acoustic-ml-crack-detection-mlcc]]: drive a soldered part with an **AC frequency sweep**, record its emitted vibration (the [[mlcc-acoustic-noise]] effect used as a diagnostic), and classify cracked-vs-intact with an **SVM**. A population *screen*, not a localizer.

## Destructive physical analysis (DPA)

- **Cross-section + SEM-EDX** — pot in epoxy, grind/polish perpendicular to the terminations, image electrode layers; EDX gives composition (electromigration deposits, contamination, second phases). The root-cause workhorse. **Caution: the brittle ceramic cracks during sectioning** — preparation artifacts can masquerade as failures, so non-destructive evidence must come first.
- **Rayleigh-wave imaging on the sectioned face** — recovers **tightly closed delaminations** that optical/SEM miss post-section ([[acoustic-microscopy-tight-delaminations-mlcc]]); used to *verify* C-SAM calls.
- DPA correlates well with non-destructive evaluation **in most cases** — the documented exception is tightly closed delaminations.

- **EIA-469 internal criteria** (as summarised by Knowles): delamination in the active area is a defect if longer than the greater of 20 % of the electrode length or 0.254 mm, a void is a defect if it reduces dielectric thickness by more than 50 %, and any crack linking two electrodes or an electrode to the surface is a defect ([knowles-blog-p12]).

## Microstructure metrology on fired chips (development / DPA)

These methods characterise construction rather than locate a failure, but they use the same sections.

- **Grain size (Murata):** a mid-length cross-section is heat-treated (example 1000 °C, chosen so grains do not grow) to reveal boundaries, imaged by SEM at ×10,000 at ½W, ½T, and 200 grains are measured as the maximum length parallel to the inner electrode ([us9373445]).
- **Grains per layer (Murata):** the number of grains crossed by 20 lines across the layer is counted on 5 layers in each of 5 samples ([us9373445]).
- **Grain size and layer thickness (Taiyo Yuden):** on an ion-milled section, 5 SEM fields × 20 grains are measured as the mean of the parallel and perpendicular dimensions, and dielectric thickness is measured at 20 points about 3 µm apart in each of 5 fields (100 points) ([us10056192]).
- Grain-size values from different patents use different definitions (maximum length parallel to the electrode in [us9373445], mean of two axes in [us10056192]), so they are not directly comparable without conversion (inference in the gap-06 note from the stated definitions).
- **Electrode connectivity (Samsung):** connectivity S = B/A, the summed length of real electrode segments divided by the total length including pores, is taken from an optical image of an L-T section at the centre of the width; ≥ 85 % is preferred because the capacitance target may be missed below it, while lower connectivity also reduces thermal-shock cracking ([us9245689]).
- **1D vs 2D discontinuity:** electrode discontinuity can be measured as Σ gap length / L on a section (1D) or as uncovered area / A₀ from FIB nanotomography (2D), and a single L-T section samples only one line through a 2D sheet ([yan-thesis-2013] eqs. 3.11 and 4.4).
- **Dopant (Ni) distribution (Taiyo Yuden):** TEM-EDS (JEOL JEM-2100F + JED-2300T, 1.5 nm probe) on a ~0.05 µm lamella prepared by polishing and ion milling measures Ni/(Ba+Ti) at five sub-regions within 50 nm of each electrode and at 10 grain-boundary points versus grain interiors, with "uniform" defined as within ±20 % of the mean; the EDS detection limit is not given ([us10056192]).
- **Oxygen-vacancy relaxation by TSDC:** in a lab study on BME X7R 1206 1 µF 50 V parts poled at 200 °C under 150 V (170 kV/cm) for 40 min, a heating-rate series gave activation energies of 1.49 ± 0.08 eV (transgranular vacancy migration) and 0.63 ± 0.05 eV (intragranular), while peak deconvolution "introduced significant error" ([yousefian-apl-2023]).
- TSDC and the related electrical methods appear only in research and failure-analysis studies in the sources read; no production use was found ([yousefian-apl-2023], [yousefian-jms-2022]).
- Tetragonality (c/a) of the dielectric inside a chip is measured by XRD; see [[tetragonality-c-a-ratio]].

## The standard FA sequence

1. **Electrical** capture of the failure signature (IR/short, V–I); surface-clean to bin internal vs external.
2. **Non-destructive imaging** (C-SAM for delamination; X-ray/CT for open cracks/voids/registration; thermography to localize a hot spot).
3. **Targeted destructive** cross-section to the plane the imaging fingered; SEM-EDX for root cause; Rayleigh-wave on the face if a tight delamination is suspected.

The recurring caution across the literature: **identical end states (low IR / short) have many different root causes**, so construction knowledge and failure history are essential to interpret the images.

## See also
- [[failure-modes-mlcc]] — the defects these methods find
- [[mlcc-delamination]] — the defect that drives the acoustic-vs-X-ray distinction
- [[nasa-cracking-low-voltage-mlcc]] — Teverovsky's crack-revealing chapter (optical/electrical)
- [[us-8713770-kemet-flex-crack-voids]] — flex cracks & voids in a patent FA context
- [[nasa-gsfc-liu-construction-database-2011]] — DPA construction metrology
- [[mlcc-process-monitoring-methods]] — in-process measurements (firing atmosphere, shrinkage, solderability)
- [[production-test-and-screening-mlcc]] — which production screens miss cracks

## References
- [[acoustic-microscopy-tight-delaminations-mlcc]]
- [[x-ray-crack-detection-mlcc]]
- [[acoustic-ml-crack-detection-mlcc]]
- [[nasa-cracking-low-voltage-mlcc]]
- [[gap-06-measurement-methods-research-notes]]
