---
title: Stacking & Lamination (Sheet Transfer, Warm Isostatic Pressing)
type: concept
created: 2026-11-10
updated: 2026-12-09
sources:
  - resources/manufacturing/40-lamination-and-dicing.md
  - resources/manufacturing/gap-02-tape-lamination-cutting.md
tags:
  - paper
status: complete
importance: high
---

# Stacking & Lamination

The electrode-printed [[tape-casting-mlcc|green sheets]] are stacked into a block of hundreds of layers, with [[mlcc-margin-cover-design-rules|cover]] sheets top and bottom, and pressed into one monolithic green body. Steps 5–6 of the [[mlcc-manufacturing-process|process map]]. According to Murata, stacking has to be done with almost no misalignment and without damaging the thin sheets; the vendor page gives no numbers [murata-gs-web].

## Stacking methods

- **Sheet transfer (one layer at a time).** The sheet sits on its PET carrier. It is pressed with a heated plate or heated roll onto the stage-fixed stack, and then the film is peeled off. This repeats up to the target layer count. Pins through the film or a die provide alignment [us6485591].
  - Example: 80 °C at a 15 kg/cm line load, against a conventional 80 °C and 500 kg/cm² [us6485591].
  - Example: TDK-type roll transfer at 40–100 °C and 0.2–15 MPa (for instance 80 °C, 1 MPa), using a 0.02–0.3 µm adhesive layer [us7641727].
- **Sub-block lamination.** 75- or 150-layer sub-laminates are built first. They are trimmed, peeled from the film, and stacked on cover layers of up to ~160 µm [us5935365].
- **Vision alignment.** Target marks printed with each layer are read by cameras, giving 8–13 µm maximum misalignment [us5935365]. See [[internal-electrode-printing]].

## Final press

| Parameter | Value | Source |
|---|---|---|
| Temperature | 40–100 °C; warm isostatic press (WIP) example ~85 °C | [us7641727], [us8953300] |
| Pressure | 10–200 MPa; WIP example 1000 kgf/cm² (≈98 MPa) | [us7641727], [us8953300] |
| Time | Conventional uniaxial ~60 s hold (MLCC, 1993 patent); isostatic 10 min in LTCC work and in a binder patent's 70 °C evaluation press (corrected 2026-12-09: earlier revision said "**not stated in any source**") | [us5614053], [girardi-2008-ltcc-rsa], [us9447218] |
| Pressure, other examples | Elastomer press 4–20 MPa (pref. 5–9 MPa), preheat 110–170 °C, vacuum ≤80 hPa; MLCC block compression test to 100 MPa at 80 °C; pulsed press at ≤1/2 the conventional ~350 t peak (area not stated) | [tw463189b], [naruse-tada-2012], [us5614053] |
| Press type | Rigid (uniaxial) or isostatic. A constant-thickness resin sheet on top spreads pressure into electrode-free regions | [us10573466] |

> [!warning] Correction (2026-12-09)
> The earlier revision said press time is "not stated in any source". [us5614053] (Murata, priority 1993) describes a conventional uniaxial press at ~350 t with a ~60 s hold, and LTCC isostatic lamination uses 10 min ([girardi-2008-ltcc-rsa]; Hagymási 10 min on [[green-density-vs-shrinkage]]). An MLCC-specific isostatic hold time is still not found, and no source links hold time to density or delamination. Source: [[gap-02-tape-lamination-cutting-research-notes]].

Uniaxial press units cycle above 100 kgf/cm² every few seconds. Bolt fatigue and plate deflection in those units deform the green bar [us7861759].

## Cause → effect: lamination conditions

Each line below is one relation with its conditions. Source: [[gap-02-tape-lamination-cutting-research-notes]].

- Higher lamination pressure raises laminated green density (qualitative; ceramic-substrate patent [us5882455] and WIP-maker review [kojima-okada-2009-wip]; no MLCC density-vs-pressure number found).
- At the same surface pressure, isostatic pressing gives a denser green body than a die press, because die and punch friction lowers the acting pressure (qualitative maker claim, [kojima-okada-2009-wip]).
- Rigid or flat-plate pressing leaves the electrode-free regions (margins, side gaps) less dense than the electrode-overlap region, and the difference grows with more laminated sheets (MLCC patents, no numbers, [us4749421], [tw463189b]).
- Elastomer or isostatic pressing reduces the density difference between electrode-free and electrode-overlap regions (MLCC patents and maker review, no numbers, [us4749421], [tw463189b], [kojima-okada-2009-wip]).
- Non-uniform or rigid-die pressing causes more delamination, and hydrostatic, isostatic or elastomer pressing causes less (qualitative, MLCC patents and maker review, [us4749421], [tw463189b], [kojima-okada-2009-wip]).
- A pulsed press reaching at most half the conventional peak force gave "hardly any" delamination and less distortion and electrode displacement than a conventional ~350 t, ~60 s press (MLCC patent embodiment, force in tons with area not stated, [us5614053]).
- Compressing a 350-layer MLCC block beyond about 8 % strain sharply increases transverse displacement of electrodes and side gaps, while below that strain the side-gap shrinkage absorbs electrode widening and electrode positions do not change (80 °C, up to 100 MPa, rigid and rubber press, [naruse-tada-2012]).
- Rigid versus rubber pressing made no difference to side-gap deformation behaviour in the same 350-layer MLCC block test (null result; the paper notes rubber or PET matters only in the third stage above ~8 % strain, [naruse-tada-2012]).
- Pressing the mother laminate can deform the inner electrode layers, shorten the side gaps and lower insulation reliability (MLCC patent, qualitative, remedy is cutting before pressing, [us10650973]).
- Under hydrostatic pressing, regions with fewer internal-electrode layers become thinner (MLCC patent, qualitative, used deliberately to sink external electrodes, [us4749421]).
- In one pulsed-press embodiment, a mold thickness of 1/3 of the laminate's long side gave a laminate thickness spread of ~30 µm (1.415–1.445 mm), while 1/2 or 3/4 gave ~10 µm (1.420–1.430 mm) (MLCC patent, [us5614053]).
- Lamination temperature must exceed the green-sheet Tg by about 30–40 K before the sheet becomes adhesive (alumina sheets with PVB 10 wt % and DOP 0–6 wt %, abstract-level, [nagata-2005-gs-adhesion]).
- A binder whose average Tg is at least 10 °C below the heat-press temperature gives good adhesiveness on heat pressing, and a binder with Tg 81 °C pressed at 70 °C was graded poor (binder patent, press 50–100 °C, 14.7 MPa, 10 min evaluation, [us9447218]).
- A binder with average Tg below 20 °C gives poor size stability of the green sheet (binder patent, qualitative, [us9447218]).
- Sheet porosity has an optimum for lamination: sheets with 6–25 % void content laminated well, while 2–5 % and 26–32 % void content laminated poorly (ceramic-substrate sheets, not MLCC; organic ratio co-varies with void content; one poor rating at 15 %, [us6395117]).

> [!warning] Contradiction: Tg margin for lamination
> [nagata-2005-gs-adhesion] (abstract) finds adhesion only at 30–40 K above the *sheet* Tg, and the sheet Tg is itself 4.7–14.4 K above the free-binder-film Tg. [us9447218] treats a *binder* Tg at least 10 °C below the press temperature as sufficient. The two use different Tg references (sheet vs binder) and different systems (alumina/PVB/DOP vs a Sekisui binder), so they are not reconciled.

> [!warning] Contradiction: isostatic vs rigid pressing
> [us4749421], [tw463189b] and [kojima-okada-2009-wip] say elastomer or isostatic pressing reduces density non-uniformity and delamination. [naruse-tada-2012] found "no difference" between rigid and rubber pressing in side-gap deformation stages. The metrics differ (density and delamination vs side-gap area fractions), so the wiki should not claim, without qualification, that isostatic pressing reduces electrode deformation.

No source in the set gives hold time → density or delamination, or laminated density vs pressure numbers for BaTiO₃/Ni MLCC stacks. That higher lamination temperature raises electrode and sheet flow at fixed pressure is INFERRED only (no data).

## Cause → effect: sheet and electrode-layer transfer

TDK patent [us7517418] Table 1: a dried electrode or blank layer transferred onto a 1.0 µm green sheet through a transferred adhesive layer, roll pair, n = 20 per condition; "good" = no cracks or pinholes, no sheet breakage, no PET deformation. Patent embodiment data.

- Transfer pressure has an optimum: the good rate rose from 65 % at 0.2 MPa to 95 % at 0.5 MPa and 100 % at 1–2 MPa, then fell to 90 % at 5–10 MPa and 80 % at 15 MPa (80 °C, 0.1 µm adhesive, 1 µm sheet, [us7517418]).
- Transfer temperature has an optimum near 70 °C: the good rate was 65 % at 40 °C, 95 % at 60 °C, 100 % at 70 °C and 85 % at 100 °C (0.5 MPa, 1 µm sheet), and 50 % at 120 °C (1 MPa) ([us7517418]).
- An adhesive layer thinner than about 0.05 µm causes transfer failure, with 10 % good at 0.01 µm and 60 % at 0.05 µm, because it is thinner than the sheet-surface asperities (1 MPa, 80 °C, 1 µm sheet, [us7517418]).
- An adhesive layer of 0.5 µm transferred well (100 %) but cracked the fired body after 30 layers were stacked, and thick adhesive leaves spaces in the sintered body that lower capacitance (1 MPa, 80 °C, [us7517418]).
- Changing the adhesive or blank-layer binder from the PVB-type baseline to acrylic or ethyl cellulose lowered the good rate to 65–75 % (TDK patent, baseline PVB by inference, [us7517418] Ex. 4–6).
- An adhesive containing the same polymer as the sheet binder improves transferability and reduces delamination (TDK patent, qualitative, [us7491283]).
- High transfer pressure and heat can break the green sheet and cause short-circuit defects (TDK patent background, qualitative, [us7517418]).

Preferred windows in these patents: 40–100 °C (≤90 °C better), 0.2–15 MPa (1–3 MPa particularly), adhesive 0.02–0.3 µm; adhesive preferably thinner than the mean dielectric particle size and ≤1/5 of the sheet thickness when the sheet is ≤3 µm; temperature not above the Tg of an organic support film [us7517418], [us7491283]. No source gives transfer conditions → void or delamination rates after firing.

## Layer counts in the literature

- 100–1000 layers; example 560 layers in a 1.13 × 0.85 × 0.75 mm body [us10573466]
- ≥400 layers in 0603 (0.6 × 0.3 × 0.3 mm) side-margin embodiments [us11348730], [us11600441]

## Cover thickness

15–70 µm per side [us10573466], ≤20 µm [us11348730], and ≥30 µm lower cover [us11600441] all appear. They reflect different design intents (standard vs ultra-thin high-CV), so they are not true conflicts. Spec minimums are on [[mlcc-margin-cover-design-rules]].

## Defect modes

| Defect | Cause / mitigation |
|---|---|
| Delamination | Margin step under-compression → [[step-height-compensation]]; trapped air; reduced by smoother sheets and stable transfer [us6485591]; non-uniform rigid-die pressing [us4749421]. See [[mlcc-delamination]] |
| Electrode distortion, stack deformation | Press-unit deflection [us7861759]; level-difference fill [us7641727] |
| Misalignment | Static-charge wrinkling [us7641727]; accumulated registration error [us5935365] |
| Thickness non-uniformity across the block | 5–10 µm at 51 layers, 7–15 µm at 101 layers (thick-electrode case) [us6485591] |

## Gating role

Step height and accumulated misalignment limit how many layers can be stacked unless they are compensated. Lamination quality also sets the green density that drives [[green-density-vs-shrinkage|sintering shrinkage]] and [[constrained-sintering-mlcc|constrained sintering]] behavior.

## Cross-references
- [[internal-electrode-printing]] (upstream) · [[green-chip-cutting-and-side-margin]] (downstream)
- [[step-height-compensation]] · [[electrode-overlap-and-registration]] · [[mlcc-delamination]]
- [[binder-burnout-debinding]]: next thermal step after cutting

## References
- [[mlcc-printing-lamination-research-notes]]
- [[gap-02-tape-lamination-cutting-research-notes]]
