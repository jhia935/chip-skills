---
title: "Gap 01 Research Notes: Electrode Printing Variables → Wet / Green / Fired Thickness, Coverage, Step Height and ESR (2026-12)"
type: source
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-01-printing-electrode-thickness.md
tags:
  - patent
  - survey
status: complete
importance: high
---

# Gap 01: Electrode Printing → Thickness, Coverage, Step Height, ESR

**Source**: `resources/manufacturing/gap-01-printing-electrode-thickness.md` (collected 2026-12-09, verified 2026-12-09)
**Type:** compiled research notes. 16 granted patents (Murata, TDK, Samsung Electro-Mechanics, Taiyo Yuden, Namics, Mitsui), 6 open-access papers, 2 theses and 2 blocked or snippet-only sources. The notes target six gaps around internal-electrode printing: (1) screen variables → wet/dried thickness; (2) gravure variables → transferred thickness; (3) dried → fired Ni thickness; (4) thickness, Ni size, co-material → coverage → capacitance; (5) margin step → delamination; (6) thickness and continuity → ESR. They complement [[mlcc-printing-lamination-research-notes]].

All patent values are inventor embodiments, not production data. [jewell-2015] (Ag thick film) and [schmidt-2023] (Fe thick film, 70–100 µm layers) are comparable screen-printing results, not MLCC data. [fakhari-2022] is a single-cell CFD model.

## Verification outcome (2026-12-09)

- **Direction lines (45):** 32 verified, 6 corrected, 0 rejected, 7 unverifiable (2 blocked sources, 5 pure absence claims).
- **Contradictions (9):** 7 verified, 1 corrected (#1, the dried → fired ratio comparison), 1 unverifiable (#7, gravure speed).
- **Parameter ranges:** 23 of 23 rows checked against the source; 1 corrected (the [us7338854] "~1.0" printed → fired ratio must not be used as a fired ratio, because the print was wet and the patent does not say the section is fired).
- Only verified or corrected items were written into the wiki. Unverifiable, INFERRED and NOT FOUND items appear only under "Still open" below.

## Key claims (verified or corrected)

**Screen and gravure printing** (detail on [[internal-electrode-printing]])
- Printed paste film thickness rises roughly in proportion to screen-mesh thickness (MLCC Ni electrode screen printing, stated as general knowledge in the background of Murata patent [jp2006335045]; its 25 µm vs 30 µm mesh examples gave 1.2 vs 1.5 µm dried center thickness).
- Thinning the mesh + emulsion stack at the non-opening area, together with a thinner mesh at the opening periphery, lowered the dried edge ("saddle") thickness from 2.3 to 1.8 µm with the center unchanged at 1.5 µm (Murata patent example, [jp2006335045]; the two changes are confounded in the example).
- Smaller gravure cell volume (patterns ≤ 100 µm wide) transfers less paste and gives a thinner film (Murata gravure patent, [us10414190]).
- Gravure application thickness correlates with cell average depth (R² = 0.93) but not with plate engraving depth (R² = 0.06); the sign of the slope is not written in the text (Murata patent, [us9757970]).

**Dried → fired electrode thickness** (detail on [[metal-electrode-shrinkage-effect]])
- Fired/pre-fire Ni electrode thickness ratio is near-constant within each patent but differs between patents: 0.67–0.70 for Ni-only paste on 3 µm layers ([us6295196], possibly nominal paired values) and 0.89–0.91 for Ni paste with 10 wt % BT on 0.5 µm layers ([us10559423]).

**Coverage and capacitance** (detail on [[electrode-coverage-and-continuity]])
- Thinning fired Ni electrodes from 0.45 to 0.40 µm costs 4–6 points of coverage at every heating rate, while 0.6–1.0 µm electrodes sit on a 95 % plateau at 100 °C/s (TDK patent, Ni 0.1 µm with 10 wt % BT, 0.5 µm dielectric, [us10559423]).
- Raising BT co-material from 10 to 25 wt % of Ni lowers coverage from 95 to 69 % and raises dielectric-layer thickness scatter (σ 73 → 146 nm) (TDK patent, 1.0 µm electrodes, [us10559423] Table 4).
- Ni particle size has a coverage optimum: too small (5 nm) and too large (≥ 200–250 nm) both lower coverage; preferred ~10–200 nm (Murata patent, [us6295196]).
- Higher line coverage (78.3 → 93.0 %) raised capacitance less than proportionally (0.93 → 1.04 µF) and plateaued above 88 % (0402, 200 layers, [yoon-2012]).

**Step height** (detail on [[step-height-compensation]])
- A blank-pattern layer overlapping the electrode slope by 5–55 µm gave no voids and no delamination, a gap gave voids, and ≥ 60 µm overlap gave delamination (TDK patent, 1 µm electrode and blank layer, [us7295420]).
- Cover-margin step-absorbing layers of 0.3 µm failed at every stacking ratio, while ≥ 0.5 µm layers gave low delamination at high stacking ratios (SEMCO patent, [us8879237]).

**ESR** (detail on [[layer-thickness-and-metal-ceramic-ratio]])
- Thinner Ni application (0.65 vs 0.85 µm) raised ESR by 8–39 % in all seven designs of one multi-terminal patent (derived from Murata [us7319582] Table 1).

## Wiki corrections triggered (2026-12-09)

- [[ni-electrode-paste-formulation]] and [[layer-thickness-and-metal-ceramic-ratio]]: the Yan paste recipe is 55 vol % **Ni + BT combined**, not 55 vol % Ni plus BT on top (contradiction #3).
- [[ni-electrode-paste-formulation]]: 1.2 µm is Yan's screen-printed electrode thickness; the green-chip electrode before BBO is ~1 µm. No source says 1.2 µm after BBO (contradiction #4).
- [[ni-electrode-paste-formulation]] and [[layer-thickness-and-metal-ceramic-ratio]]: the "conductivity drops / percolation" rows for high BT loading have no source; the data support a coverage drop only (contradiction #5).
- [[electrode-overlap-and-registration]]: the `(1 − disc)` factor assumes exact proportionality between coverage and capacitance; no source supports that (contradiction #2).
- [[dielectric-shrinkage-in-mlcc-stack]]: "thicker green margin" compensation has no source (contradiction #6).
- [[step-height-compensation]]: the BDV downside of filled-in margin dielectric is now sourced to [us12573556] (resolution #9).

## Within-source inconsistencies (verified)
- [schmidt-2023]: squeegee speed is significant in DoE 1 and negligible in DoE 2.
- [jewell-2015]: §3.2.1 says sheet resistance falls with mesh ruling; §3.2.2 says it rises. The thickness data favour "rises".
- [us10559423]: gives electrode thickness as "0.05 to 0.30 μm, more preferably 0.3 to 0.6 μm", an inconsistent range.

## Still open (not confirmed; do not cite as fact)
- Wet → dried thickness for an MLCC Ni paste: no measured pair found. A derived upper-bound estimate of dried/wet ≈ 0.59 from the [yan-2013] recipe assumes all solvent loss becomes thickness loss and no added porosity (assumption-dependent, not a source value).
- Paste viscosity → Ni wet thickness: SEMCO [us7338854] names viscosity and mesh count as controls without a direction. Squeegee pressure → thickness: no measured data.
- Gravure: INFERRED only that higher paste viscosity limits inter-cell flow and raises thickness variation ([us7950326] does not state this chain). Print speed → transferred fraction is contradictory between a CFD model [fakhari-2022] and anilox experiments [foulston-2020], and both sources could not be re-opened. Doctor-blade conditions: not found.
- Paste Ni loading (wt %) → fired/dried ratio or → coverage, with numbers: not found.
- Electrode thickness → ESR via sheet resistance (R_s = ρ/t): INFERRED, not stated in any MLCC source. Thicker center electrodes → lower ESR in [us11239031] is design intent only; its examples vary grain length.
- Measured Ni inner-electrode sheet resistance (Ω/sq) vs thickness or coverage in an MLCC: not found.
- Blank-pattern thickness as a % of electrode thickness → defect rate ([us12300442] Table 1 not captured).
- Margin bowing in fired parts and "thicker green margin" compensation: no source.

## Concepts updated
- [[internal-electrode-printing]] · [[metal-electrode-shrinkage-effect]] · [[electrode-coverage-and-continuity]] (new)
- [[ni-electrode-paste-formulation]] · [[layer-thickness-and-metal-ceramic-ratio]] · [[step-height-compensation]]
- [[electrode-overlap-and-registration]] · [[mlcc-capacitance-equation]] · [[dielectric-shrinkage-in-mlcc-stack]] · [[edge-vs-internal-layer-effects]]

## References
_Original source: `resources/manufacturing/gap-01-printing-electrode-thickness.md`_
