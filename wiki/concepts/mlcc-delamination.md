---
title: MLCC Delamination
type: concept
created: 2026-06-24
updated: 2026-12-09
status: complete
importance: high
sources:
  - resources/manufacturing/gap-01-printing-electrode-thickness.md
  - resources/literature/hygrothermal-reflow-delamination-mlcc.md
  - resources/literature/acoustic-microscopy-tight-delaminations-mlcc.md
  - resources/manufacturing/gap-02-tape-lamination-cutting.md
tags:
  - paper
---

# MLCC Delamination

**Delamination** is interfacial separation inside the monolith — most often between a **nickel electrode and the surrounding [[batio3|BaTiO₃]] dielectric**, or within the **cover/margin** region, or at the **termination interface**. Unlike a [[failure-modes-mlcc|crack]], it runs *along* an interface rather than across the ceramic. It is one of the three defects (with cracks and voids) that drive the [[mlcc-failure-analysis-techniques|FA-technique]] choice, and it is notoriously hard to detect when **tightly closed**.

## Where delamination comes from

Two distinct origins — important to separate, because the fix differs:

### 1. Intrinsic (process) delamination
Born during **binder burnout and co-firing**. Drivers:
- **[[binder-burnout-debinding|Debinding]] mismatch** — trapped pyrolysis gas, too-fast burnout.
- **Electrode/dielectric shrinkage mismatch** during sintering — the Ni layer and ceramic densify on different schedules, opening the interface (see [[ni-batio3-cosintering-interface]], [[constrained-sintering-mlcc]], [[metal-electrode-shrinkage-effect]]).
- **Poor green lamination / low green density** ([[green-density-vs-shrinkage]]).

Thicker electrodes and thinner dielectric layers raise the constraint mismatch, so aggressive thin-layer designs are more delamination-prone.

#### Lamination, transfer and side-margin causes (cause → effect)

Source: [[gap-02-tape-lamination-cutting-research-notes]]. Mostly qualitative patent statements; details on [[stacking-and-lamination-mlcc]] and [[green-chip-cutting-and-side-margin]].

- Non-uniform or rigid-die pressing causes more delamination, and hydrostatic, isostatic or elastomer pressing causes less (qualitative, MLCC patents and maker review, [us4749421], [tw463189b], [kojima-okada-2009-wip]).
- A pulsed lamination press at no more than half the conventional peak force gave "hardly any" delamination (MLCC patent embodiment, force in tons with area not stated, [us5614053]).
- A green sheet only becomes adhesive when the lamination temperature exceeds the sheet Tg by about 30–40 K (alumina/PVB/DOP sheets, abstract-level, [nagata-2005-gs-adhesion]); a binder patent instead requires binder Tg at least 10 °C below the press temperature [us9447218] (different Tg reference; see the contradiction on [[stacking-and-lamination-mlcc]]).
- Sheets that are too dense (void 2–5 %) or too porous (void 26–32 %) laminate poorly, while 6–25 % void laminated well (ceramic-substrate sheets, not MLCC, organic ratio co-varies, [us6395117]).
- An adhesive layer containing the same polymer as the sheet binder improves sheet-transfer and reduces delamination (TDK patent, qualitative, [us7491283]).
- A transferred adhesive layer 0.5 µm thick cracked the fired body after 30 layers were stacked, and a thick adhesive leaves spaces in the sintered body (TDK patent embodiment, 1 µm sheets, [us7517418]).
- Attaching a side-margin sheet at 110 °C and 1.0 ton without an adhesive still gave separation defects, while an adhesive interlayer at ≤90 °C and ≤0.5 ton gave none (Samsung patent, no rates, [us10937595]).

Not found in that note: lamination hold time → delamination, and transfer conditions → void or delamination rates after firing.

### 2. Hygrothermal / reflow delamination
A **field-assembly** defect, not a build defect. Quantified in [[hygrothermal-reflow-delamination-mlcc]]:

- Absorbed **moisture** (preconditioning/storage) flashes to steam during **reflow**, generating **6.23 MPa vapor pressure** — which **exceeds the ~6 MPa adhesion strength** of the adhesive/substrate interface → "popcorn"-type delamination.
- Combined with **CTE / thermal mismatch** stress at reflow temperature.
- Measured defect geometry: **voids 0.15–0.55 µm** (Cu / Cu-epoxy interface), **delamination 0.05–0.21 mm** long, **cracks up to ~3.56 µm** thick post-reflow.
- Mitigation: moisture-sensitivity-level (MSL) handling and **bake-out**, adhesion-strength margin.

## Why it's hard to detect

Delamination is the canonical **defect-openness** problem ([[mlcc-failure-analysis-techniques]]):

- **Open enough** → visible by X-ray/CT (density contrast) and obvious in cross-section.
- **Tightly closed** → **X-ray sees nothing** (no density contrast) and **post-section optical/SEM is inconclusive** (the thin gap collapses when cut).
- The reliable routes for closed delamination are **C-SAM** (preferred non-destructive screen, resolves ~0.1 µm gaps) and **Rayleigh-wave imaging on the sectioned face** for verification ([[acoustic-microscopy-tight-delaminations-mlcc]]). Optically, it can show as **discoloration** of the affected layer.

## Consequence

A delamination is a built-in stress concentrator and moisture trap: it can **stay latent**, then propagate into a crack under thermal cycling or bias, ending as an **IR drop or short**. It also reduces the active interface area (a capacitance / [[electrode-overlap-and-registration|overlap]] loss) and can disconnect electrodes from the [[termination-and-plating|termination]].

## See also
- [[step-height-compensation]] — a blank-pattern layer overlapping the electrode slope by 5–55 µm gave no voids or delamination, while ≥ 60 µm overlap delaminated (TDK patent [us7295420], via [[gap-01-printing-electrode-thickness-research-notes]])
- [[failure-modes-mlcc]] — delamination among the broader failure set
- [[mlcc-failure-analysis-techniques]] — how it's detected
- [[ni-batio3-cosintering-interface]] — the co-firing interface where intrinsic delamination nucleates
- [[mlcc-acoustic-noise]] — same interfaces, vibration-driven fatigue path
- [[stacking-and-lamination-mlcc]] — lamination conditions behind process delamination

## References
- [[hygrothermal-reflow-delamination-mlcc]]
- [[acoustic-microscopy-tight-delaminations-mlcc]]
- [[gap-02-tape-lamination-cutting-research-notes]]
