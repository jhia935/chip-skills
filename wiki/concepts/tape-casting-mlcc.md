---
title: Tape Casting of MLCC Dielectric Green Sheets
type: concept
created: 2026-11-10
updated: 2026-12-09
sources:
  - resources/manufacturing/20-tape-casting.md
  - resources/manufacturing/gap-02-tape-lamination-cutting.md
tags:
  - paper
status: complete
importance: high
---

# Tape Casting (Green-Sheet Formation)

[[slurry-preparation-mlcc|Slurry]] is coated onto a moving PET carrier film and dried into a **green sheet**. The green sheet becomes one dielectric layer of the stack. Its thickness, uniformity, and defect density pass almost unchanged into the fired dielectric (after [[green-tape-shrinkage-anisotropy|shrinkage]]). Step 3 of the [[mlcc-manufacturing-process|process map]].

## Carrier film and release layer: the hidden enabler

For sheets of a few µm and below, the **release-coated PET carrier** matters as much as the slurry:

| Property | Value | Source |
|---|---|---|
| PET base thickness | 10–300 µm (examples 30–38 µm) | [lintec-us20150086749], [nanya-us9932452] |
| Release layer | UV-cured acrylate/siloxane 0.3–2 µm [lintec-us20150086749]; silicone 0.04–0.8 µm [nanya-us9932452]; 0.05–1.0 µm [murata-us5520994] | — |
| Release-surface smoothness | **Ra ≤ 8 nm, Rp ≤ 50 nm** | [lintec-us20150086749] |
| Back-coat roughness | Ra 5–40 nm. Too rough imprints the sheet when wound (thin spots, shorts); too smooth causes blocking | [lintec-us20150086749] |
| Peel electrostatic charge | 0.8–1.6 kV (inventive) vs 2–12 kV (comparative) | [nanya-us9932452] |

### Release film → sheet defects (cause → effect)

Release-film patent tests on a 1 µm dry green sheet. Grades: "coating" = pinholes in the sheet (A none, B 1–5, C ≥6); recesses or depressions ≥150 nm on the transferred surface; DP2 = depressions ≥500 nm imprinted from the carrier back surface. Source: [[gap-02-tape-lamination-cutting-research-notes]].

- A UV-cured release layer thinner than 0.3 µm (0.10–0.25 µm) gives a rougher release surface (Ra 9–13 nm, Rp 62–147 nm), more ≥150 nm recesses (grade C, ≥6) and less smooth release (grade B, released without breaking), but no pinholes (grade A) in a 1 µm sheet (Lintec patent, [us20150037536] Comp. 2–4).
- A release layer of 0.37–3.00 µm with the same silicone-containing UV chemistry reached Ra 3–5 nm and Rp 9–49 nm and gave recesses grade A in all examples (Lintec patent, 1 µm sheet, [us20150037536]).
- The release-film patents assert that release-surface Ra/Rp above 8 nm / 50 nm causes pinholes in a 1 µm sheet, but their own data do not show it within one chemistry: the films that gave pinholes were heat-curable addition silicone or thermosetting layers, same-chemistry rough films gave none, and a smooth film (Ra 3 nm, 7.5 % silicone) gave pinholes grade B ([us20150037536] Comp. 5–7 and Ex. 6; [lintec-us20150086749] Comp. 4).
- Higher carrier back-surface roughness (Rp 273 → 450 → 619 nm) imprints more ≥500 nm depressions into the wound 1 µm sheet (DP2 grade A → B → C), while a too-smooth back surface (Ra ~7–15 nm) causes blocking (Lintec patent, [lintec-us20150086749]).
- A release layer that is too thick (about 3 µm) curls the carrier film (Lintec patents, [us20150037536] Ex. 4; [lintec-us20150086749] Ex. 6, Comp. 2).

No source links release-surface roughness to the short rate of fired MLCCs; the release-film patents measure sheet defects only.

Sheets of 0.5–1.0 µm stick to conventional release films and tear on peel [nanya-us9932452]. Peel static also wrinkles the sheet, so antistatic agents go into the slurry or the release layer [tdk-us7632369].

## Coating head

- **Doctor blade**: the blade gap sets the wet thickness. This is the classic method for thicker tapes [ieee-technav].
- **Slot-die, lip, or microgravure**: used for tapes thinner than ~50 µm, coating from the side or from below rather than from above [wiki-tc]. Lintec's 1 µm test sheet was die-coated [lintec-us20150086749]. TDK's 2 µm example used a **wire-bar coater at 50 m/min** [tdk-us7632369].

Whether Tier-1 lines run slot-die or gravure for 0.5–1 µm sheets is **not confirmed** by any vendor source.

## Drying

- The sheet dries from the exposed face only. Uncontrolled solvent loss causes cracking and curl [wiki-tc].
- Examples: 60–70 °C for 2 min (range 50–100 °C, 1–20 min) [tdk-us7632369]; 100 °C for 4 min [murata-us5520994].
- **Dry thickness = 5–25% of wet thickness** in a low-solids wire-bar coat [tdk-us7632369].
- Zoned drying tunnel design: the first zone removes ~80–90% of the solvent, at which point the slurry gels; the second zone finishes [steinmueller-us6682598]. Prior-art tunnels run up to 35 m.
- Top-side heating or fast surface evaporation forms a skin on the tape, which causes cracks, wrinkles and wedging (thick tapes >~127 µm, not MLCC, qualitative, [steinmueller-us6682598]).
- High drying temperature roughens the sheet surface through rapid volatilization of internal solvent (0.47 mm substrate sheets, not MLCC, qualitative, [us6753601]).
- Slow or stepwise drying reduces cracking (ceramic-substrate sheets dried near 100 °C, not MLCC, qualitative, [us6395117]).
- No source gives drying temperature, zone profile or line speed → cracking, curl or density with numbers for ≤2 µm BaTiO₃ sheets [[gap-02-tape-lamination-cutting-research-notes]].

## Thickness range

| Scope | Thickness | Source |
|---|---|---|
| MLCC green sheet (patent claim) | 0.5–30 µm; ≤3 µm preferred | [tdk-us7632369] |
| Ultrathin focus | 0.5–2 µm (test target 1 µm) | [lintec-us20150086749] |
| General ceramics tape casting | 20 µm – 1 mm | [ikts-tc], [ieee-technav] |
| Textbook "as thin as" | 5 µm; first sub-5 µm in 1996 | [wiki-tc] citing [[mistler-twiname-tape-casting-textbook]] |

> [!note] Not a contradiction, but stale
> The textbook "5 µm" floor reflects the 2000-era state of the art. MLCC patents from 2003 onward describe 0.5–2 µm green sheets, and fired layers reach ~0.4 µm today (see [[dielectric-layer-thickness-floor]]).

### Casting speed and blade

- Casting (molding) speed and slurry viscosity change green-sheet thickness, which also drifts by several µm over time (MLCC patent background for 5–50 µm fired layers, no sign of the effect given, [us5942063]).
- A conventional 13-inch doctor blade gave centre samples about 5 % lighter than edge samples, and in test profiled blades cut the average deviation from 1.21 % to 0.57–0.62 % (carbon/PVDF battery tape at 20 in/min, not ceramic, [us6375451]; the two figures are different metrics).
- Thickness equations for blade gap and speed (Newtonian or Bingham models) were not readable; NOT FOUND [[gap-02-tape-lamination-cutting-research-notes]].

### Sheet smoothing before stacking

- Smoothing the green sheet (calender, plate or hydrostatic press) before stacking lowers sheet Ra from 120–228 nm unsmoothed, and the patent text states that smoothing raises green-sheet density (Murata, BaTiO₃ sheets, [us6692598]; the lowest smoothed Ra, ~24 nm, was not re-checked in verification).
- Plate pressing at 20 °C from 1000 to 6000 kgf/cm² (98 → 588 MPa) lowered sheet Ra from 110 to 72 nm, but 10,000 kgf/cm² raised Ra again to 165 nm and 12,000 kgf/cm² broke the sheet (Murata patent, 210 nm powder, [us6692598] Table 2).
- Effect on fired shorts and life is on [[dielectric-layer-thickness-floor]].

## Green-sheet acceptance targets

- Tensile strength ≥ 15 MPa, elongation 15–25% [yang-2026-pvb]
- Pinhole criterion: depressions ≥500 nm deep; ≥4 counted is "poor" [lintec-us20150086749] (corrected 2026-12-09: this is the DP2 back-surface imprint grade, not the pinhole grade; the patents grade pinholes separately as "coating": A none, B 1–5, C ≥6 in a 1 µm sheet, see the release-film section above)
- Sheet-to-release peel strength: 5–6 g/25 mm (organic) to 12 g/25 mm (aqueous) [murata-us5520994]

## Defect modes

| Defect | Cause |
|---|---|
| Cracks, curl | Uneven or too-fast drying [wiki-tc] |
| Streaks | Slip flow at the blade [wiki-tc] |
| Pinholes, thin spots → shorts | Slurry aggregates or bubbles [ieee-technav]; rough carrier back-coat imprint [lintec-us20150086749] |
| Recesses ≥150 nm in 1 µm sheets | Release layer <0.3 µm, rough release surface [us20150037536] |
| Carrier-film curl | Release layer ~3 µm thick [us20150037536], [lintec-us20150086749] |
| Tearing or wrinkling on peel | Electrostatic charge, release force too high [nanya-us9932452], [tdk-us7632369] |
| Roughness | Poor dispersion, excess binder, water, or aromatic solvent [tdk-us7632369] |
| Later delamination or warp | Layer-to-layer shrinkage mismatch [ieee-technav]; see [[mlcc-delamination]] |

## Gating role

Tape casting sets the **minimum dielectric thickness** (with the powder and slurry) and the **thickness uniformity** that the voltage rating has to cover. No source quantifies *production* MLCC thickness uniformity, but T4 patent backgrounds give method-level figures: coater or blade ±3–5 %, screen printing ±10–20 %, and the invention's photosensitive method ±2–3 % [us7326310] (corrected 2026-12-09: earlier revision said "No T1–T4 source in the corpus quantifies production thickness uniformity (±%)"). That gap matters for the [[capacitance-simulation-from-recipe-and-geometry|chip-sim]] d-tolerance.

> [!warning] Correction (2026-12-09)
> The earlier text said no T1–T4 source quantifies thickness uniformity. [us7326310] (TDK, T4, background) gives coater/blade ±3–5 % and screen ±10–20 %, not tied to a specific layer type; [us6375451] gives a ~5 % centre-to-edge figure for a non-ceramic tape. Neither is a production MLCC value. Source: [[gap-02-tape-lamination-cutting-research-notes]].

- A green-sheet thickness increase of 10 % (10.0 → 11.0 µm) reduced capacitance by about 10 %, which the patent corrects by stacking 10 % more sheets chosen from an X-ray or β-ray thickness reading (Murata patent embodiment, C ∝ 1/d, [us5942063]).
- No source gives a production capacitance-scatter (CV %) versus green-sheet thickness-uniformity relation.

## Cross-references
- [[slurry-preparation-mlcc]] (upstream) · [[internal-electrode-printing]] (downstream)
- [[dielectric-layer-thickness-floor]] · [[green-tape-shrinkage-anisotropy]] · [[green-density-vs-shrinkage]]
- [[aqueous-tape-casting-ultrathin-batio3-2025]] · [[heunisch-2010-tape-cast-anisotropic-shrinkage]]

## References
- [[mlcc-slurry-tape-casting-research-notes]]
- [[gap-02-tape-lamination-cutting-research-notes]]
- [[mistler-twiname-tape-casting-textbook]]
