---
title: Step-Height Compensation (Electrode Level-Difference Absorption)
type: concept
created: 2026-11-10
updated: 2026-12-09
sources:
  - resources/manufacturing/30-electrode-printing.md
  - resources/manufacturing/40-lamination-and-dicing.md
  - resources/manufacturing/gap-01-printing-electrode-thickness.md
tags:
  - paper
status: complete
importance: medium
---

# Step-Height Compensation

**Problem.** A printed inner electrode adds its thickness (~0.5–1 µm) only over the electrode area. The margins do not get it. After hundreds of layers, the electrode region of the green stack stands taller than the margins. When the stack is pressed, the margin region is under-compressed and can delaminate, crack, or pull electrodes apart [us9001493], [us7641727].

**How big it gets.** With 4 µm electrodes, the stack's center-to-edge thickness difference exceeded 20 µm after ~10 layers in prior art. A transfer process measured 5–10 µm at 51 layers and 7–15 µm at 101 layers. About 3 µm of surface irregularity was treated as acceptable [us6485591]. Modern electrodes are ~0.5 µm but stacks reach 400–1000 layers [us10573466], so the same physics applies.

## Three approaches found

1. **Blank (inverse) pattern printing.** A ceramic "level-difference absorbing" paste is printed into the electrode-free areas at about the electrode thickness (1 µm example), which flattens each layer [us7641727].
   - Viscosity 4–30 Pa·s (pref. 7–15) at 25 °C and 8 s⁻¹. Below 4 Pa·s the paste flows through the mesh; at 30 Pa·s and above it levels poorly.
   - Ceramic content 30–55 wt%. Binder polymerization degree ≥1400 and at least that of the green-sheet binder.
2. **High-viscosity cover over a recessed margin.** The stack is built without in-plane fill. A cover slurry of 10,000–300,000 cps (cover sheet 300,000–1,000,000 cps) is then pressed onto the top and bottom so it flows into the recess. Target recession ratio 0–0.15 [us9001493].
3. **Margin dielectric printing** at or below electrode thickness. This is cited as prior art that needs separately tuned pastes [us9001493]. The Korean prior-art patent itself was not read.

## Measured windows and thresholds (gap-01, verified 2026-12-09)

Source detail: [[gap-01-printing-electrode-thickness-research-notes]]. All are patent examples (inventor embodiments).

**Why the step fails.**
- An uncompensated electrode step induces cracks or delamination at firing (TDK patent [us7295420] background).
- The step difference may bend the dielectric layer and the internal electrode (SEMCO patent [us12573556] background, electrode and dielectric ≤ 0.35 µm; the bending wording is in this source only).
- A raised printed-electrode edge ("saddle") can deform electrodes during lamination and crack them in firing (Murata screen-plate patent [jp2006335045], qualitative; its improved example showed no electrode deformation or cracks, and the comparatives were not evaluated for defects).

**Blank-pattern overlap (approach 1).**
- A blank (step-absorption) layer that overlaps the sloped electrode edge by 5–55 µm gave no voids, no delamination and 1500–2600 h moisture-test life (TDK patent, electrode and absorption layer both 1 µm thick, [us7295420] Table 1).
- A gap between the blank layer and the electrode (overlap −30 or −5 µm) left voids and cut moisture-test life to 200–700 h (TDK patent, 1 µm layers, [us7295420] Table 1).
- An overlap of 60 µm or more caused delamination and cut moisture-test life to 200–300 h (TDK patent, 1 µm layers, [us7295420] Table 1).
- If misprinting puts the absorption layer on top of the electrode, delamination follows ([us7295420] background).

**Step-absorbing layers in the cover (protective) layers.**
- Thicker cover-margin step-absorbing layers and higher stacking ratios lower the delamination rate: 0.3 µm layers failed (> 3 %) at every stacking ratio from 40 to 100 %, 0.5 µm layers passed (< 0.5 %) at ≥ 80 %, 1 µm at ≥ 70 %, 2 µm at ≥ 60 % and 3 µm at ≥ 50 % (SEMCO patent [us8879237] Table 1).

**Blank-pattern thickness relative to the electrode.** One Murata patent claims a ceramic (blank) paste layer 40–90 % of the electrode thickness, with ~60 % of a ~0.6 µm electrode in its example ([us12300442]); the reasons for the limits and its Table 1 were not captured, so no thickness → defect-rate data exist yet.

A fourth route removes the side-margin step entirely: cut the stack so the electrodes run to the side faces, then add the side margin afterwards. See [[green-chip-cutting-and-side-margin]].

> [!note] Possible downside — now sourced (2026-12-09)
> A search excerpt of [us9001493] suggests that margin dielectric filled in afterwards may differ in grain size or density from the active region, which could lower BDV. This was not confirmed in the fetched text of [us9001493].
>
> Resolution (gap-01, verified 2026-12-09): a margin compensation sheet may deteriorate the breakdown-voltage (BDV) characteristic through a difference in grain density, as stated directly in the background of SEMCO patent [us12573556] (electrode and dielectric ≤ 0.35 µm; hedged "may").

## Cross-references
- [[internal-electrode-printing]] · [[stacking-and-lamination-mlcc]] · [[green-chip-cutting-and-side-margin]]
- [[mlcc-delamination]] · [[mlcc-margin-cover-design-rules]] · [[edge-vs-internal-layer-effects]]
- [[dielectric-shrinkage-in-mlcc-stack]] — note on the unsourced "thicker green margin" claim

## References
- [[mlcc-printing-lamination-research-notes]]
- [[gap-01-printing-electrode-thickness-research-notes]]
