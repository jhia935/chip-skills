---
title: Internal-Electrode Printing (Screen / Gravure / Inkjet)
type: concept
created: 2026-11-10
updated: 2026-12-09
sources:
  - resources/manufacturing/eq-04-printing.md
  - resources/manufacturing/30-electrode-printing.md
  - resources/manufacturing/gap-01-printing-electrode-thickness.md
tags:
  - paper
status: complete
importance: high
---

# Internal-Electrode Printing

The [[ni-electrode-paste-formulation|Ni paste]] is printed as a pattern of electrodes onto each [[tape-casting-mlcc|green sheet]], or onto a carrier film for later transfer. Step 4 of the [[mlcc-manufacturing-process|process map]]. This page covers the **printing process and equipment**. Paste chemistry is on [[ni-electrode-paste-formulation]]; the geometry of the printed unit cell is on [[electrode-overlap-and-registration]].

## Printing methods

| Method | How it works | Published parameters |
|---|---|---|
| **Screen** | Stainless mesh + emulsion; squeegee pushes paste through | 400-mesh SUS, 10 µm emulsion, IR-belt dry ~125 °C (single example) [us6485591] |
| **Gravure** | Engraved roll dips in paste; a doctor blade wipes excess; a back roll presses the sheet onto the roll | Roll Ø 30–300 mm, **5–150 m/min**, cell depth 1–100 µm, wall width 1–25 µm [us10449795]. Said to be "widely used" for productivity [us10449795] |
| **Inkjet** | Separate heads print Ni electrode ink and BaTiO₃ dielectric ink | ≤2 poise, 0.001–10 µm particles, 720 dpi [us6979416]; electrode + dielectric co-printing [us7505247]. Patent proposals only; **no evidence of volume use** |

Gravure plate geometry (bent vs straight cell walls, notches) controls paste transfer and thickness uniformity. Bent-wall plates make transfer depend on paste viscosity [us10449795]. A conventional impression cylinder can damage electrodes printed in earlier passes [us6485591].

## Direct print vs transfer

Solvent-based electrode inks (for example ~30 wt% diethylene glycol monobutyl ether) swell or attack the green sheet. One patent reports shorts on sheets ≤15 µm [us6979416]. Two workarounds appear:
- **Print on a carrier film, then transfer** the electrode to the sheet [us6485591].
- **Water-based** electrode ink [us6979416].

## Electrode thickness

| Era / source | Thickness |
|---|---|
| Early generation (16–20 µm sheets) | 4 µm [us6485591] |
| General patent range | 0.1–2 µm (pref. 0.1–1.0) [us7641727]; 0.2–1.0 µm [us9001493] |
| Modern high-layer-count | **0.4–0.7 µm**, example 0.55 µm × 560 layers [us10573466] |

Production wet and dry print thickness for sub-µm electrodes was **not found** in any vendor or peer-reviewed source. The gap-01 search (2026-12-09) also found no measured wet → dried pair for an MLCC Ni paste.

## Print variables → printed thickness (gap-01, verified 2026-12-09)

Each line below is one cause → effect relation with its conditions. Source detail: [[gap-01-printing-electrode-thickness-research-notes]]. What happens to this thickness in firing is on [[metal-electrode-shrinkage-effect]]; how thickness sets coverage is on [[electrode-coverage-and-continuity]].

**Screen printing, MLCC Ni electrode.**
- Thicker screen mesh gives a thicker printed paste film, roughly in proportion (MLCC Ni electrode screen printing, stated as general knowledge in Murata patent [jp2006335045] background).
- In the same patent, a 25 µm mesh gave a 1.2 µm dried center film and a 30 µm mesh gave 1.5 µm (18 µm stainless wire, 300-layer MLCC example, [jp2006335045]; two points only, consistent with proportionality).
- A thinner mesh + emulsion stack at the non-opening area (27 vs 32 µm), combined with a thinner 25 µm mesh at the opening periphery, lowered the dried edge thickness from 2.3 to 1.8 µm while the center stayed at 1.5 µm (Murata patent example, [jp2006335045]; the two changes are confounded, and the patent claims both).
- The patent explains the edge rise ("saddle") as paste on the opening side walls being pulled up when the screen peels off, and says printed-edge rise can deform electrodes in lamination and crack them in firing (qualitative, [jp2006335045]).
- Dried Ni films of 1.2, 1.0, 0.6, 0.3 and 0.15 µm were made by adjusting the screen pattern thickness (Murata patent example, [us6295196]; mesh and emulsion values not given).
- Pressing an absorptive member onto the wet print thinned a 1.2 µm printed electrode to 0.6–0.8 µm (SEMCO patent example, paste 5,000–20,000 cps, pressure up to 500 g/cm², separation 40–60 cm/s, [us7338854]).

**Screen printing, comparable thick-film results (not MLCC).**
- Higher mesh ruling (threads/cm) lowers theoretical ink volume and the printed line cross-section: 48 → 120 threads/cm polyester gave 45 → 16 cm³/m² (1 cm³/m² = 1 µm wet equivalent) (Ag thick film, 12 µm stencil, [jewell-2015] Table 2).
- Cured line cross-section falls by about 30–40 % for pastes and 50–60 % for polymer inks as mesh ruling rises (Ag thick film, [jewell-2015] Figs. 3 and 6).
- More theoretical ink volume gives a thicker dried layer roughly in proportion: ~45 % more TIV gave ~47–50 % thicker dried green layers (Fe paste, ~70–100 µm layers, [schmidt-2023] §3.3).
- The real ink volume is 10–20 % less than the theoretical ink volume (Fe paste screen printing, [schmidt-2023] §2.1.2).
- Raising snap-off from 2 to 3 mm raised deposited weight by about 25 % (Fe paste, ~70–100 µm layers, [schmidt-2023] §3.1).
- Flood-print mode raised mean layer thickness from 70 to 80 µm (Fe paste, [schmidt-2023] §3.2).
- High-solids pastes (85–89 wt %) gave 0.66 µm dry per 1 µm wet, against 0.175 µm for 51–55 wt % polymer inks (Ag thick film, [jewell-2015] Table 1; a derived comparison of two material types with different binders, not a stated solids rule).

> [!warning] Contradiction
> Squeegee speed: [schmidt-2023] found dried thickness and green weight rising roughly linearly with squeegee speed (60 → 240 mm/s) in DoE 1, then judged the speed effect negligible in DoE 2 (Fe paste, ~70–100 µm layers). No MLCC data exist on this variable.

**Gravure printing.**
- Narrow gravure patterns (≤ 100 µm wide) have small cell volume, so they transfer less paste and print thinner (Murata gravure patent, [us10414190] Third Embodiment).
- Gravure application thickness correlates with cell average depth (R² = 0.93) but not with plate engraving depth (R² = 0.06); the sign of the slope is not written in the text read (Murata gravure patent, thickness as % of target, [us9757970]).
- Smaller cell open area, or shallower cells, at the pattern periphery reduce edge thickening of the gravure-printed film and make it more uniform (Murata patent [us7950326] and prior art JP 9-76459 cited there).
- Gravure cell depths have fallen to ≤ 30 µm as electrodes thinned ([us9757970] background); one patent prefers 5–50 µm cell depth, 50–200 µm cell width and 3–30 µm bank width ([us10414190] First Embodiment).
- Conductive paste for gravure is about 1–40 Pa·s conventionally and 0.01–80 Pa·s more recently ([us10414190] background); another patent uses 0.1–40 Pa·s with 5–20 µm walls ([us7950326]).

**Not established (see the source page "Still open").** Squeegee pressure → thickness (no measured data); paste viscosity → wet thickness for Ni paste (SEMCO [us7338854] names viscosity and mesh count as controls without a direction); doctor-blade conditions and gravure print speed for MLCC paste.

## Registration

Electrode patterns are aligned with camera-read target marks and an X-Y-θ stage. Second marks printed with each layer guide [[stacking-and-lamination-mlcc|stacking]] [us5935365]. In that patent, vision registration cut maximum misalignment from **~250 µm to 8–13 µm**, the **shorting rate from 33.2% to 0.4–1.0%**, and raised yield from 33% to 90–92%. The examples are thick-layer (2.5–8 µm) parts, and the gain combines vision alignment with an extrusion-coating head, so it cannot be credited to registration alone (verified 2026-11-10). Misregistration accumulates through the stack, so it sets the minimum margin budget; see [[electrode-overlap-and-registration]] and [[mlcc-margin-cover-design-rules]].

## Drying

Electrode and blank paste dry at 70–120 °C for 1–10 min [us7641727]; hot air at 45–80 °C [us5935365].

**Order on the line (2026-11-11).** Three patents print the electrode first, dry it (TDK example: 75 °C, 1.5 min), then print the step-compensation ceramic paste and dry again (90 °C) [us7661361], [us20050016661], [us7739950]. [us7661361] predicts that the reverse order works too. The line runs: unwind → dancer → printer → intermediate dry → second printer → buffer loop → main dryer → inspection → EPC → destaticizer → take-up [us7661361]. Details: [[mlcc-process-equipment-research-notes]].

## Step height

Each electrode layer adds thickness only where the electrode is. Stacking hundreds of layers therefore builds a **step** between the electrode region and the margins. This is the main print-related cause of delamination and is handled by [[step-height-compensation]].

## Defect modes

- Paste flow-out through the mesh (low viscosity); poor leveling and film breakage (high viscosity) [us7641727]
- Gravure thickness non-uniformity and shape error from cell-wall geometry [us10449795]
- Sheet attack and shorts from solvent inks on thin sheets [us6979416], [us6485591]
- Static charge wrinkles the sheet and degrades stacking accuracy [us7641727]
- Misregistration → shorts, lower BDV (150 V prior art vs 230 V for 8 µm sheets in [us5935365]; its 2.5 µm-sheet examples gave 80–90 V)

## Open questions
- Whether Tier-1 makers print sub-µm electrodes by screen or by gravure is not established by fetched sources.
- No production mesh, emulsion, or print-speed data. All values are single patent embodiments. The only MLCC mesh example found by gap-01 is [jp2006335045] (18 µm wire, 25–30 µm mesh, 2 µm emulsion below the mesh).
- No measured wet → dried thickness pair for an MLCC Ni paste (gap-01, 2026-12-09).

## Cross-references
- [[ni-electrode-paste-formulation]] · [[electrode-overlap-and-registration]] · [[step-height-compensation]]
- [[tape-casting-mlcc]] (upstream) · [[stacking-and-lamination-mlcc]] (downstream)
- [[metal-electrode-shrinkage-effect]] · [[electrode-coverage-and-continuity]] · [[mlcc-delamination]]

## References
- [[mlcc-process-equipment-research-notes]]
- [[mlcc-printing-lamination-research-notes]]
- [[gap-01-printing-electrode-thickness-research-notes]]
- [[okuma-2021-mlcc-electrode-nanoct]]
