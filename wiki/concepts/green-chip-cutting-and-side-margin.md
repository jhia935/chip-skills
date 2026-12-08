---
title: Green-Chip Cutting & Attached Side Margins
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

# Green-Chip Cutting & Attached Side Margins

The laminated block is cut into individual green chips. Step 7 of the [[mlcc-manufacturing-process|process map]]. Cuts run along two orthogonal line sets (C1, C2) through the centers of the electrode overlap. On the end faces, the electrodes then alternate polarity and are exposed for the [[termination-and-plating|termination]] [us11348730], [us11600441].

## Cutting methods

- **Dicing** with a rotary blade is used in a recent example [us10573466].
- **Push (press) cutting** is confirmed in full patent text: Murata prefers press cutting so the cut faces can be re-bonded [us10650973], Taiyo Yuden describes a push-cutting blade [us11715593], and Murata contrasts press-blade punching with dicing [us6526958]. **Laser** cutting is named in patent lists but is still unverified (corrected 2026-12-09: earlier revision said push and laser cutting were "seen only in search excerpts and … unverified").
- **Draw cutting**: a thin blade (≤100 µm, tip angle 30–75°, inclination 15–80°) drawn through the bar, with a heater in the support to soften the binder (KYOCERA application, no data, [us20240198558]).

> [!warning] Correction (2026-12-09)
> The earlier text said push (press) cutting was "seen only in search excerpts and is unverified". It is now confirmed in full text of [us10650973], [us11715593] and [us6526958]. The [us9039859] comparative is a blade moving in the stacking (z) direction, a press-type cut, but the patent does not call it "push cutting". Laser cutting remains unverified. Source: [[gap-02-tape-lamination-cutting-research-notes]].
- **Cut-position inspection.** A partial blank in the electrode pattern at the cut line makes positional shift visible. Shift matters because it moves the electrodes off the design and hurts insulation [us6091598]. This came from a search excerpt only.

No source gave a numeric cutting accuracy or blade kerf. Cut-position tolerance is part of the margin budget on [[electrode-overlap-and-registration]].

## Cause → effect: cutting method, direction and temperature

Source: [[gap-02-tape-lamination-cutting-research-notes]]. Patent embodiments, not production data.

- Cutting with the blade moving in the stacking (z) direction gave a much higher short rate than cutting with the blade moving perpendicular to stacking, 95–100 % versus 3–18 % (Murata patent, ~500 sheets, 0.4 µm electrodes, ~1.2 × 0.6 × 0.6 mm chips, green sheets 1.5–0.7 µm, [us9039859] Table 1).
- With the better (perpendicular) cut direction, thinner green sheets gave more cut-induced shorts: 3, 6, 13 and 18 % at 1.5, 1.2, 1.0 and 0.7 µm (derived from [us9039859] Table 1).
- Cutting in the z direction displaces the cut ends of the green sheets and the electrode films in z, which brings opposite electrodes into contact (Murata patent mechanism text, [us9039859]).
- Push cutting applies a downward force that bends electrodes near the cut faces downward, most likely in the upper surface layers, so that electrodes near the side surfaces can touch and short (Taiyo Yuden patent, qualitative, mitigated by oxidized electrode ends after sintering, [us11715593]).
- In press cutting a thin blade can bend outward, giving curved and oblique cut faces and cracks toward the lower surface at the end of the cut, and draw cutting reduces this deformation and electrode shorting (KYOCERA application, qualitative, [us20240198558]).
- Press-blade cutting of soft green blocks is fast and cheap but less accurate than dicing, because the block or chips move (Murata patent background, qualitative, [us6526958]).
- Cutting between inner electrode layers makes electrode displacement and deformation more likely than cutting through continuous electrodes (Murata patent, related-art section, qualitative, [us10650973]).
- Curing the green block before dicing (150 °C, 5 h) gave a smoother cut face at 50 mm/s, Ra 0.05–0.08 µm versus 0.20–0.30 µm uncured without metal and 0.25–0.35 µm with Ni paste (Murata patent embodiment, binder 4–20 wt %, [us6526958]; cure above 200 °C converts the binder; cracks and chipping were not reported).
- Heating the knife to 60–150 °C (preferably 80–120 °C), enough to soften but not decompose the binder, gives cleaner and more accurate cuts (alumina/PVB laminate, not MLCC, qualitative, [us4280977]).

Not found: cutting temperature → chipping, cut-face delamination or dimensional accuracy with MLCC data, and blade thickness → chipping with data.

## Attached side margin: the high-CV route

The conventional route prints the side margin as an electrode-free strip on every layer. The high-CV route works differently:

1. Cut the bar so that the **electrodes run all the way to both side faces**. This also removes the side-margin [[step-height-compensation|step]].
2. Press a ceramic **side-margin sheet** onto each side face against a rubber, PDMS, or silicone punching pad, so the sheet wraps to the corner. Trim the excess and rotate the body 90° or 180° for the other side [us11348730], [us11600441].
3. Variant: press the chip into an elastic body covered with the sheet, so shear force cuts off a piece that stays on the side face. Gaps ("entry portions") are kept to ≤30% of the end-margin dimension [us10460876].
4. Fire as usual.

**Why do this.** Margins coated or printed from slurry vary in width, thicker at the center. The thickness-uniformity ratio A1/A then falls below 0.9 and active area is wasted. Attached sheets hold A1/A at 0.9–1.0 [us11600441].

| Parameter | Value | Source |
|---|---|---|
| Attached side margin (average) | **2–10 µm** | [us11348730] |
| Attached side margin | width A = **11 µm** in most test chips (20 µm comparison). The 5–15 µm range (10–15 preferred) applies to a margin dimension along the thickness direction, not to A | [us11600441] (verified 2026-11-10) |
| Printed-margin comparison | ≥20 µm | [us11348730] |
| Limits | <2 µm: weak, moisture-prone, shorts. >10–15 µm: capacitance loss | [us11348730], [us11600441] |

> [!warning] Contradiction: different patents, same 0603 case
> [us11348730] gives an average attached margin of 2–10 µm. [us11600441] uses ~11 µm width in its examples; its 5–15 µm range refers to a different dimension. The patents are not directly comparable, and neither is a production specification.

Compare this with the ≥15–25 µm spec minimums and the 65–340 µm as-built values on [[mlcc-margin-cover-design-rules]]. The attached-margin route is how sub-0603 high-CV parts reclaim footprint for [[electrode-overlap-and-registration|active overlap]].

### Side-margin attachment conditions → bonding (cause → effect)

Source: [[gap-02-tape-lamination-cutting-research-notes]].

- Raising the side-margin attachment conditions alone to 110 °C and 1.0 ton did not prevent separation defects, whereas a BaTiO₃-binder adhesive layer between side margin and body at ≤90 °C and ≤0.5 ton gave no separation and better insulation resistance and moisture resistance (Samsung patent, force in tons with area not given, no rates, [us10937595]).
- The side-margin sheet temperature is preferably above the binder Tg so that the binder flows and the sheet adheres, with examples of 50–150 °C for 1–30 s on a heated plate (Taiyo Yuden patent, pressure not given, [us12431287]).

> [!warning] Contradiction: side-margin attachment temperature windows
> Patents give different windows: ≤90 °C with an adhesive layer [us10937595]; 50–150 °C, 1–30 s [us12431287]; 50–100 °C at 1–15 MPa, with the sheet preheated to 50 to <100 °C and cooled to ≤30 °C before punching [us10453615]; thermocompression at ≤200 °C, with any heating during affixing kept below the sheet's softening point [us8795454]. Different patents and processes; there is no single window.

No source gives attachment pressure or temperature → void or separation rate with numbers.

## Defect modes

- Voids at the body/side-margin interface → field concentration, lower BDV. A lower-density sintered margin → poorer moisture resistance [us11348730].
- Thin margins fail [[humidity-reliability-mlcc|humidity bias]] tests (IR <10 MΩ at 45 °C / 95% RH / 10 V). Keeping entry portions below the end-margin size held failures to ≤10% [us10460876].
- Barrel-polishing *green* chips can crack or peel the chip-to-side-margin interface, because the margin is less dense before sintering [us10020117]. See [[barrel-chamfering-mlcc]].

## Implications for the simulator

The chip-sim's size-scaled `sm` default (≈0.10·W) represents printed margins. An attached-margin design would use `sm` ≈ 2–11 µm *fired*. This is a separate design grade, not an extrapolation of the printed rule. See [[case-size-geometry]].

## Cross-references
- [[stacking-and-lamination-mlcc]] (upstream) · [[binder-burnout-debinding]] (downstream)
- [[mlcc-margin-cover-design-rules]] · [[electrode-overlap-and-registration]] · [[case-size-geometry]]

## References
- [[mlcc-printing-lamination-research-notes]]
- [[gap-02-tape-lamination-cutting-research-notes]]
