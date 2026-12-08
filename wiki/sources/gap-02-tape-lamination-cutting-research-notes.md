---
title: "Gap Research 02: Tape Casting, Lamination, Sheet Transfer & Green-Chip Cutting (cause→effect notes, 2026-12)"
type: source
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-02-tape-lamination-cutting.md
tags:
  - patent
  - survey
status: complete
importance: high
---

# Gap Research 02: Tape Casting, Lamination, Sheet Transfer & Cutting

**Type:** compiled research notes (collected and verified 2026-12-09). The notes look for stated cause→effect directions where the wiki held only process values. Six questions: lamination conditions, laminated density → shrinkage and camber, sheet-transfer conditions, carrier release surface and drying, sheet-thickness non-uniformity, and cutting / side-margin attachment.

**Source mix:** 30 sources read in full text or full tables (2 LTCC journal papers [girardi-2008-ltcc-rsa], [girardi-2016-ltcc-process]; 1 MLCC journal paper [naruse-tada-2012]; 1 press-maker review [kojima-okada-2009-wip]; 26 patents, 10 of them read only in part). Three abstract-only sources ([fournier-2006-ltcc-lam], [nagata-2005-gs-adhesion], [kwon-2013-binder-tg]) and one snippet-only source ([yun-lombardo-2009]). Patent results are inventor embodiments, not production data. LTCC and substrate-sheet results are not MLCC evidence by themselves.

## Verification outcome (2026-12-09)

- Direction lines: 46 checked; 41 verified, 5 corrected, 0 rejected, 0 unverifiable.
- Contradictions: 11 checked; 8 verified, 2 corrected (one sub-claim about [us11842855] sample grouping rejected), 1 unverifiable (snippet-only).
- Parameter rows: 26 spot-checked; 20 verified, 4 corrected, 1 partly verified (sheet smoothing), 1 unverifiable (Yun & Lombardo lamination window).
- Only verified or corrected items were written into concept pages, using the corrected values.

## Key claims (verified or corrected)

Lamination (see [[stacking-and-lamination-mlcc]], [[green-density-vs-shrinkage]], [[mlcc-delamination]]):
- Higher lamination pressure raises laminated green density (qualitative; ceramic substrate [us5882455] and WIP maker review [kojima-okada-2009-wip]; no MLCC density-vs-pressure number found).
- Rigid or flat-plate pressing leaves electrode-free regions (margins, side gaps) less dense than the electrode-overlap region, and elastomer or isostatic pressing reduces that difference (MLCC patents [us4749421], [tw463189b]; maker review [kojima-okada-2009-wip]; no numbers).
- Non-uniform or rigid-die pressing causes more delamination, and isostatic or elastomer pressing causes less (qualitative; [us4749421], [tw463189b], [kojima-okada-2009-wip]).
- Compressing a 350-layer MLCC block beyond about 8 % strain sharply increases transverse displacement of electrodes and side gaps, while below that strain the side-gap shrinkage absorbs electrode widening and electrodes do not move (80 °C, up to 100 MPa, [naruse-tada-2012]).
- Higher lamination pressure lowers fired x-y shrinkage by about 0.043–0.066 % per MPa over 18.4–22.9 MPa (DuPont 951 LTCC tape, isostatic 70 °C, derived from [girardi-2008-ltcc-rsa]).
- A lamination density gradient causes camber and feature distortion, and removing it with a conformable pad cut camber from 100–150 µm to 40–50 µm (ceramic MLC substrate, 75 °C, 29 MPa, [us5882455]).

Sheet transfer (see [[stacking-and-lamination-mlcc]]):
- Transfer good rate has a pressure optimum (65 % at 0.2 MPa, 100 % at 1–2 MPa, 80 % at 15 MPa) and a temperature optimum near 70 °C; an adhesive layer below ~0.05 µm fails to transfer and one of 0.5 µm cracks the fired body (TDK patent, 1 µm sheet, n = 20, [us7517418]).

Tape casting (see [[tape-casting-mlcc]]):
- A release layer thinner than 0.3 µm gives a rougher release surface and more ≥150 nm recesses in a 1 µm sheet, with less smooth (grade B) but not failed release and no pinholes ([us20150037536], corrected).
- The release-film patents assert that release-surface Ra/Rp above 8 nm / 50 nm causes pinholes, but their own same-chemistry data do not show it ([us20150037536], [lintec-us20150086749], corrected).
- Sheet smoothing before stacking cut the short rate from 70–100 % to 0–10 % and lengthened life (Ni/BaTiO₃ MLCC, 1–3 µm layers, [us6692598]).

Thickness non-uniformity (see [[dielectric-layer-thickness-floor]]):
- Green-sheet thickness +10 % gave capacitance −10 % ([us5942063]); larger dielectric-thickness σ shortened accelerated life ([us11842855]); internal-electrode thickness spread / td above ~0.30 lowered BDV, only at td ≤ 0.60 µm ([us9490069], corrected).

Cutting and side margins (see [[green-chip-cutting-and-side-margin]]):
- A blade moving in the stacking direction gave 95–100 % shorts versus 3–18 % for a blade moving perpendicular to stacking ([us9039859]); push cutting deforms electrodes near the cut face ([us11715593], [us20240198558]).
- Side-margin attachment: raising temperature and force alone (110 °C, 1.0 t) did not stop separation, but an adhesive interlayer at ≤90 °C, ≤0.5 t did ([us10937595]); sheet temperature is preferably above binder Tg ([us12431287], corrected from "must").

Also read (supporting finding under the Q2 directions, LTCC): tightening the allowed lamination-pressure window cut fired panel-size variation by 50 % in a lot of 20 panels [girardi-2016-ltcc-process].

## Wiki corrections made from this note

- [[green-density-vs-shrinkage]]: uncited "10–50 MPa typical for MLCC" flagged (contradiction 1); "double the green density … halve the shrinkage" corrected (contradiction 9); "higher green density is always better" qualified (contradiction 5).
- [[stacking-and-lamination-mlcc]] and [[mlcc-printing-lamination-research-notes]]: "press time not stated in any source" corrected (contradiction 2).
- [[tape-casting-mlcc]] and [[mlcc-slurry-tape-casting-research-notes]]: "no T1–T4 source quantifies thickness uniformity" corrected (contradiction 6).
- [[green-chip-cutting-and-side-margin]]: push cutting "unverified" corrected (contradiction 7); laser cutting stays unverified.

## Open questions (not confirmed; do not cite as facts)

- Lamination hold time → density, adhesion or delamination for BaTiO₃ MLCC stacks: NOT FOUND.
- Laminated density versus pressure, and laminated density → z vs x-y shrinkage anisotropy or camber, for BaTiO₃/Ni MLCC: NOT FOUND (LTCC and substrate data only).
- Lamination window 120–600 s, 1.8–7 MPa, 50–85 °C, with adhesion rising with time, pressure and temperature for BaTiO₃/PVB tapes [yun-lombardo-2009]: snippet only, unverifiable.
- Fournier slides: <8 MPa "bad laminations", >30 MPa crushes channels, z shrinkage 15 ± 0.5 % vs x-y 12.7 ± 0.3 %, and lamination time mattering little: snippet only, unverifiable.
- Abstract-level finding with no Direction line of its own: a higher plasticizer-to-binder ratio lowers sheet Tg and raises elongation, which drops sharply near Tg (LTCC sheets, acrylic binders, [kwon-2013-binder-tg]); full text not read.
- INFERRED only: higher lamination temperature softens the binder and so raises electrode and sheet flow at fixed pressure; no source in the set states it with data.
- Tape-thickness equations (Newtonian, Bingham) versus blade gap and speed: full texts blocked; NOT FOUND.
- Drying profile → cracking, curl or density for ≤2 µm BaTiO₃ sheets with numbers: NOT FOUND.
- Release-surface roughness → fired-MLCC short rate: NOT FOUND (release-film patents test sheet defects only).
- Capacitance CV % versus green-sheet thickness uniformity in production: NOT FOUND.
- Cutting temperature or blade thickness → chipping or cut-face delamination with MLCC data: NOT FOUND.
- Side-margin attachment conditions → void or separation rate with numbers: NOT FOUND.
- Sheet-smoothing parameter row [us6692598]: plate 1000–6000 kgf/cm² and unsmoothed Ra 120–228 nm confirmed; the 20–70 °C, 300–400 kgf/cm calender and 24 nm smoothed-Ra values were not re-checked.

## Within-source inconsistencies (recorded, not resolved)

- [us6692598]: Table 8 short rate 70 % vs text 80 %; Table 10 life 0.1 h vs text 1 h.
- [us9490069]: sample 1 td 0.06 µm and sample 14 ratio 0.72 do not match their other columns; computed ratios for samples 5, 10, 12 differ from printed ones by 0.01–0.02.

## Concepts updated

- [[stacking-and-lamination-mlcc]] · [[green-density-vs-shrinkage]] · [[mlcc-delamination]] · [[tape-casting-mlcc]] · [[slurry-preparation-mlcc]]
- [[green-chip-cutting-and-side-margin]] · [[dielectric-layer-thickness-floor]] · [[mlcc-margin-cover-design-rules]] · [[mlcc-dimensional-tolerance]] · [[green-tape-shrinkage-anisotropy]]

## References
_Original source: `resources/manufacturing/gap-02-tape-lamination-cutting.md` (source keys and URLs are listed in its Sources table)._
