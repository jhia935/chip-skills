---
title: Barrel Chamfering (Corner Rounding) of MLCC Chips
type: concept
created: 2026-11-10
updated: 2026-12-09
sources:
  - resources/manufacturing/eq-08-chamfering.md
  - resources/manufacturing/60-termination-and-plating.md
  - resources/manufacturing/gap-03-reoxidation-burnout-chamfering.md
tags:
  - paper
status: draft
importance: medium
---

# Barrel Chamfering (Corner Rounding)

The chip bodies, a polishing medium, and a liquid are loaded into a barrel that is **rotated or vibrated** until the corners and ridges are rounded [us10020117]. This is step 11 of the [[mlcc-manufacturing-process|process map]] and comes before [[termination-and-plating|termination]].

## Why

- **Chipping and cracking during handling.** Sharp corners chip or crack when bodies collide in later handling [us10020117].
- **Thermal-shock life.** Corner radius has a measurable effect. On a 2.0 × 1.25 × 0.6 mm fired chip (2026-12-09 re-read: Ag70Pd30 electrodes; "fired" is implied, not stated; the patent gives the reason as resistance to soldering heat and thermal-cycling impact), R ≥ 0.10 mm (preferred 0.13–0.15 mm) cut thermal-shock rejects. R = 0.13 mm together with a dual-layer termination gave **0 rejects after 1000 cycles** (−55/125 °C), while unchamfered or R = 0.08 mm parts failed within several hundred cycles [us5712758].
- **Electrode exposure.** The process overview (and the older [[termination-and-plating]] page) also states that rounding exposes the internal-electrode ends. No fetched source states this explicitly, so it is unverified. **← corrected 2026-12-09:** Dry centrifugal barrel polishing for 60 min reliably exposes the internal electrodes at the end surfaces (Murata MLCC, 2.0 × 1.2 × 1.2 mm, patent example, [us6367134]).
- **Termination coverage.** Rounding the corners improves termination-ink coverage and reduces breakage in handling (MLCC thesis background, no data, [yan-2013-thesis]).

> [!warning] Correction (2026-12-09): electrode exposure
> The sentence "No fetched source states this explicitly, so it is unverified" is superseded: [us6367134] (Murata, MLCC 2.0 × 1.2 × 1.2 mm, re-read 2026-12-09) states that dry centrifugal barrel polishing for 60 min exposes the internal electrodes at the end surfaces. [us6171884] (Murata), which describes electrode-end exposure by media + abrasive, was **rejected** as evidence here: its device is a piezoelectric PZT ceramic oscillator with sealing substrates and thin-film terminations, not an MLCC. Whether the [us6367134] bodies are polished green or fired at that step is not settled here (this page's survey says unsintered; the gap-03 note says fired-chip). Source: [[gap-03-reoxidation-burnout-chamfering-research-notes]].

## Parameters (single example)

| Parameter | Value | Source |
|---|---|---|
| Media | 50/50 electrofused alumina + tungsten carbide, 40 mesh | [us5712758] |
| Time / speed | 12 h at 78 rpm → R 0.13 mm; 6 h → R 0.08 mm | [us5712758] |
| State | Green (unsintered) or fired bodies | [us10020117] |

## Corner geometry: cause → effect (verified 2026-12-09)
- Longer rotary-barrel time increases the corner radius, from R 0.08 mm at 6 h to R 0.13 mm at 12 h at 78 rpm (2.0 × 1.25 × 0.6 mm chip, Ag70Pd30 electrodes, firing state at the barrel step implied not stated, patent example, [us5712758]).
- Raising the corner-radius ratio a/T from 0 to 0.01 removes chipping, and raising it above 0.07 makes the chip topple on the board (Samsung 0603, ≥500 layers of ~1 µm, polished green, patent Table 1, window, [us9613752]).
- Raising the ridge-radius ratio Rb/Ra to 3.0 or more cut chipping to 0 %, against 10–80 % at Rb/Ra 1.91–2.72 (Taiyo Yuden MLCC, L 1.0 × W 0.5 mm, patent examples, [us11037731]).
- Barrel chamfering a green body with an attached side margin thins the side margin near the ridge (Taiyo Yuden MLCC, patent statement, [us10622152]).

[us9613752] Table 1 (green polish before sintering, 0603, T/W > 1.0): a/T = 0 → 10/100 chipped; 0.005 → 7/100; 0.01–0.07 → 0/100 chipped, 0/50 toppled; 0.08 → 0/100 chipped, 3/50 toppled. The patent polishes green because the sintered ceramic is brittle and can break during transfer.

## Position in the line: green or fired (2026-11-11 survey)

Most apparatus patents found polish **green (unsintered) chips**, between cutting and binder burnout:
- TDK: green chips → horizontal centrifugal barrel → water wash → dry → binder removal → firing [us11978592]. Also a withdrawn application with a urethane-lined hex container, 2 mm alumina/silica media at a media/chip mass ratio of 0.1–6, and 3–25 G [jp2010283164a].
- Taiyo Yuden: laminate → barrel → sinter. Media is 0.1–0.3 × chip thickness, 1–60 min. Corner radii Ra/Rb are measured on a mid-L cross-section of 50 samples; Rb/Ra > 3 gave 0% chipping [us11037731]. A sealed container is used, and side margins wear at the corners [us11049660].
- Murata: dry centrifugal polishing of unsintered bodies, target R ≈ 70 µm after sintering [us6367134].

Polishing fired chips is also documented [us5712758], and [us10020117] allows either.

**Equipment.** Centrifugal barrels are the type named for MLCC: a turret with 4 tanks rotating opposite to it. One device runs two stages, low G (0.3–1.0 G) and then high G (1.5–6.0 G) [us9687954]. Machine safety uses lid clamps, a lid check, an interlock, and a slow check turn before full speed [us12103132]. Media is separated on a meshed sieve [us10957489].

> [!warning] Contradiction: wet vs dry polishing
> [us6367134] (Murata) reports delamination and IR drop with wet (water) polishing and prefers dry. [jp2010283164a] (TDK) polishes green chips with water: it notes Ba leaching when wet and chipping when dry. [us11978592] washes with water after polishing. The sources do not settle which is standard.

## Pitfall: green-chip polishing with attached side margins

Before sintering, an [[green-chip-cutting-and-side-margin|attached side margin]] is less dense than the body. Barrel-polishing at that stage can crack or peel the chip-to-margin interface [us10020117].

Barrel chamfering also thins the attached side margin near the ridge [us10622152]. That patent's remedy is to choose the side-margin sheet thickness so the cover (Z) is at least the side margin (Y); it says the polished side-margin dimensions D3 and D5 are "desirably 10 μm or more" (in a passage on keeping D3 ≈ D5 for moisture resistance), and its explicit moisture-resistance minimum is D1 ≥ 5 µm. Nothing is said about a 10 µm cover.

## Open questions
- No production media, time, or corner-radius data for 0402 and smaller cases. A 30–70 µm ridge radius appeared only in a search snippet.
- Not found (searches not re-run): barrel speed (rpm), centrifugal acceleration (G) or media/chip ratio → corner radius, chipping or cracks for MLCC. Only ranges exist (3–25 G; 0.3–6 G two-stage; media/chip mass 0.1–6) with no outcome.
- Not MLCC evidence: [us6171884] (Murata, PZT ceramic oscillator) gives a media-size rule — media diameter below 2× the longest body edge prevents electrode splitting or chipping — and figures in which adding media enlarges the corner radius and media + abrasive exposes electrode ends (wet barrel, 4.0 × 3.0 × 1.5 mm body, 5–10 min). Whether this transfers to MLCC is untested.

## Cross-references
- [[termination-and-plating]] · [[failure-modes-mlcc]] · [[green-chip-cutting-and-side-margin]]

## References
- [[mlcc-termination-plating-research-notes]]
- [[mlcc-process-equipment-research-notes]]
- [[gap-03-reoxidation-burnout-chamfering-research-notes]] — keys [us5712758], [us9613752], [us11037731], [us10622152], [us6367134], [yan-2013-thesis]; [us6171884] rejected as non-MLCC
