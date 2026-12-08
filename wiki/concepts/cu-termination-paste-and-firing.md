---
title: Cu Termination Paste Formulation and Termination Firing
type: concept
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-04-termination-plating.md
  - resources/manufacturing/60-termination-and-plating.md
tags:
  - patent
status: complete
importance: high
---

# Cu Termination Paste Formulation and Termination Firing

How the thick-film Cu paste that forms the base layer of the external electrode ([[termination-and-plating]]) is formulated, and how the termination firing step (temperature, atmosphere) changes the fired film and its joint to the Ni inner electrodes. The paste is Cu powder, a glass frit and an organic vehicle; it is dipped onto the chip ends, dried, burned out and fired in N₂ well below the body sintering temperature.

All numbers below are patent embodiments or vendor statements, not production data. Each statement was checked against its source on 2026-12-09 ([[gap-04-termination-plating-research-notes]]). Older paste and firing parameters ([us4517155], [us7083744], [us8941971]) are tabulated on [[termination-and-plating]].

## Glass frit content

- Raising glass-frit content from below about 5 wt% increases fired-film density and its ability to block plating solution (Cu/borosilicate termination paste, N₂-fired below 800 °C, patent description, [us7147804][us7083744]).
- Frit content below 5 wt% lowers termination adhesion to the chip (Cu/borosilicate paste, patent description, [us7147804]).
- Frit content above the window (over 20 wt% in [us7147804]) makes glass rise to the fired-film surface, which lowers plating adhesion and increases non-plating (Cu termination paste, patent descriptions, [us7147804][us7083744][us8941971]).
- A fired glass/Cu ratio above the 0.4–2.0 window increases connectivity, plating and chip-bonding defects, reaching 8/100, 6/200 and 726/10,000 at a ratio of 2.1 against zero across 0.4–2.0 (Cu termination on 2012 chips, patent Table 1, [us8941971]).
- A fired glass/Cu ratio of 0.3, below the window, gave 2/10,000 chip-bonding defects and 2/40 high-temperature IR defects (Cu termination on 2012 chips, patent Table 1, [us8941971]).
- Glass area at the termination mid-thickness below 35 % increases high-temperature IR (air-tightness) failures, 8/40 at 20 % and 2/40 at 25–30 %, while above 80 % it increases plating and capacitance-contact defects, 184/2000 and 136/200 at 90 %, with none across 35–80 % (Cu termination, patent Table 3, [us8941971]).
- In an air-fired Ag termination paste (peak 810 °C, frit 1–10 wt%), frit content above the optimum increases the frit–dielectric interface reaction and its stress, which can crack the termination–body interface, lower adhesion and admit plating solution (patent description, [us5363271]).
- Glass provides the adhesion of the Cu termination to the capacitor body, and one acceptance criterion is a peel strength above 1.5 lb (6.7 N, derived) on 1206 (Ferro Cu termination inks, [us6982864]); no quantitative frit → peel-strength relation was found.

> [!note] Table-column caution
> The 726/10,000 and 2/10,000 figures in [us8941971] Table 1 are **chip-bonding** defects. An earlier wiki revision called them IR failures; see the correction on [[termination-and-plating]].

## Frit softening point and glass chemistry

- A frit softening point above the window (above 650 °C by DTA in [us7147804]; window 500–650 °C in [us7083744]) lowers termination density (Cu termination paste, N₂ firing, patent descriptions, [us7147804][us7083744]).
- A frit softening point below the window increases glass bleed-out onto the fired termination surface, making it non-conductive and unplateable (air-fired Ag paste, dilatometric softening point below about 400 °C, patent description, [us5363271]).
- A frit softening point below the window lets the glass flow before the Cu bonds with the inner-electrode conductor, which lowers inner-electrode contact (Cu paste on Ni-electrode MLCC, patent description, [us7147804]; the sentence says "internal electrode conductor", Ni is implied by the patent's Ni-bondability test).
- Adding about 0.7–2 wt% of a metal oxide (SnO₂, V₂O₅ or MoO₃) to Cu termination paste suppresses glass rise at 775 °C firing, while more than 10 wt% raises fired-film resistivity (patent Table 1 ratings, [us7083744]).
- Lower glass acid resistance increases erosion of the termination glass during plating, and BaO+SrO below 30 % in the glass gives very poor acid resistance (Cu/borosilicate paste, patent description, [us7147804]).
- Na₂O above 7 % in the frit increases glass flow and blistering of the Cu termination (patent description, [us7147804]).
- Raising the glass B₂O₃/SiO₂ molar ratio above about 0.7–1.0 is stated to improve Cu densification, but the patent says only that it is believed to play a role (Ferro Pb/Cd-free Cu termination inks, [us6982864]).

## Cu powder size and solids content

- Finer Cu powder increases Cu diffusion into the Ni inner electrodes, and 0.6 µm powder produced 8 µm diffusion and body cracks (Cu paste fired at 800 °C on 2.0 × 1.2 × 1.2 mm chips, patent Table 3, [us9842698]; the patent frames the mechanism as believed).
- Coarser Cu powder lowers termination-to-inner-electrode contact and capacitance, and 4.6 µm powder gave only 2 µm diffusion and inadequate contact (800 °C firing, patent Table 3, [us9842698]; same direction in [us8941971] Table 2 and [us10510496] Table 1).
- Cu powder size therefore has an optimum window of 1.0–3.8 µm in this Murata embodiment (800 °C firing, 2.0 × 1.2 × 1.2 mm chips, [us9842698]).
- In a Cu particle-mix test, all-coarse (≥1.0 µm) powder gave 12/100 connectivity defects and all-fine (≤0.3 µm) powder gave 3/200 plating and 368/10,000 chip-bonding defects, while mixes from 90/10 to 10/90 gave none (SEMCO patent Table 2, [us8941971]).
- Cu metal particles that are too large lower termination density (Cu termination paste, patent descriptions, [us7147804][us7083744]).
- Total inorganic solids (Cu + glass) below 55 wt% prevent a dense termination from forming, and above 85 wt% the paste viscosity is out of range (Cu termination paste, preferred 65–76 wt%, patent description, [us7147804]).

## Firing temperature and Cu–Ni interdiffusion

- Higher termination firing temperature drives Cu deeper into the Ni inner electrodes, from under 1 µm at 650 °C to 1, 2, 3, 5 and 7 µm at 700, 750, 800, 850 and 900 °C (3.8 µm Cu powder paste fired in N₂ on 2.0 × 1.2 × 1.2 mm chips, patent Table 3, [us9842698]).
- Cu–Ni interdiffusion beyond a threshold expands the inner electrodes and cracks the body: 7 µm diffusion after 900 °C firing cracked the parts in [us9842698], and a 7 µm internal-side Cu–Ni diffusion layer gave cracks in 7/20 areas against none at 0.5–5 µm in [us9892854] (Cu termination on Ni-electrode MLCC, patent embodiments).
- Too little Cu–Ni interdiffusion gives contact failure: firing at 650 °C (<1 µm diffusion) failed capacitance in [us9842698], and a 0.2 µm internal-side diffusion layer gave 4/20 zero-Ω discharge defects in [us9892854] (Cu termination on Ni-electrode MLCC, patent embodiments).
- Termination firing therefore has an optimum window of 700–850 °C in [us9842698] and 700–900 °C in [us9892854][us10510496], with an internal-side Cu–Ni diffusion-layer window of 0.5–5 µm in [us9892854] (Cu termination, patent embodiments).
- An external-side Cu–Ni diffusion ratio above about 33 % increases high-temperature-load failures, 14/20 at 44.6 % and 10/20 at 50 % against 0/20 at 2.5–33.3 %, and the patent states no mechanism (Cu termination on Ni-electrode MLCC, patent Table 1, [us9892854]).
- Cu diffusing toward the inner electrodes during termination firing raises the short rate in thin-layer parts, because Cu's diffusion coefficient at 750 °C is about 100 times that of Ni (SEMCO patent on ≤0.41 µm dielectric and ≤0402 (0.4 × 0.2 mm) parts, [us11322302]).
- Raising firing temperature increases Cu termination densification, and the lower edge of the firing window is set where densification reaches about 90 % (Ferro Cu inks, typical firing 750–900 °C, example windows 790–825 °C, patent description, [us6982864]).
- Firing above the window increases glassing and blistering of the Cu termination, which sets the upper edge of a 10–30 °C-wide firing window (Ferro Cu inks, patent description, [us6982864]); without an oxide additive, glass also rises to the surface at 775 °C ([us7083744]).
- Firing too low leaves the glass insufficiently softened (650 °C in [us9842698]), and prior-art firing at 600–670 °C gave insufficient degreasing of the paste vehicle (Cu termination in N₂, patent description, [us9842698]).

In [us9842698] Table 3 the 900 °C sample passed the moisture test and failed on cracks only.

| Firing T (°C) | Cu→Ni diffusion (µm) | Outcome [us9842698] T3 |
|---|---|---|
| 650 | <1 | capacitance fail; text says moisture resistance unsatisfactory |
| 700 / 750 / 800 / 850 | 1 / 2 / 3 / 5 | pass |
| 900 | 7 | cracks (moisture passed) |

## Firing atmosphere and drying

- Too much O₂ during burnout and firing oxidizes the Cu, raising termination resistivity and lowering solderability, and the stated O₂ window is 30–180 ppm (pref. 40–80) in N₂ (Cu termination, patent description, [us4517155]).
- Firing Cu termination in N₂ with under 10 ppm O₂ reduced the dielectric or glass and lowered X7R IR to 9–28 GΩ against 110–130 GΩ for controlled-O₂ firing (50–70 ppm O₂ in firing, 80–150 ppm in burnout), roughly 4–14× lower (derived), but the two tables are different lots and the Ag control also differs (93 vs 130 GΩ), so the ratio is not a clean atmosphere effect (patent Tables C–D, [us4517155]).
- Drying Cu termination paste above about 120 °C oxidizes the Cu film and darkens the parts (patent description, [us4517155]).
- Adding water to the atmosphere late in the peak-temperature hold lowers Ni diffusion from the inner electrodes into the Cu base layer and improves moisture-load IR, from 64/66 % Ni diffusion ratio (centre/outermost) and "poor" moisture resistance with no water to 38/28 % and "excellent" with high water (small Cu powder, water 1–6 cc/min, patent Table 1, [us10510496]).

The hydrogen path that links Ni diffusion to moisture IR is on [[barrel-plating-mlcc]] and [[humidity-reliability-mlcc]].

## Open questions (not confirmed; do not cite as fact)

- Firing dwell time → any property: no stated direction found; only ranges (15–70 min [us4517155]).
- Firing ramp or cooling → chip thermal-stress cracking: not found; cracks above are attributed to Cu diffusion.
- Firing atmosphere → blistering: not found; blistering is tied only to glass chemistry and over-temperature.
- Softening point → plating-solution ingress as a measured relation: not found.
- Composition differs between the comparative and inventive glasses in [us7147804] Table 2 and [us5363271] Table 1, so their ratings do not isolate softening point.
- Mooning/peaking of dipped paste vs rheology ([kumar-apec-2002]): full text not accessible.

## Related

- [[termination-and-plating]] · [[barrel-plating-mlcc]] · [[soft-termination-mlcc]]
- [[cu-electrode-mlcc]] (Cu as an inner-electrode metal, a different topic) · [[barrel-chamfering-mlcc]] (the step before dipping)
- [[humidity-reliability-mlcc]] · [[mlcc-delamination]]

## References

- [[gap-04-termination-plating-research-notes]] · [[mlcc-termination-plating-research-notes]]
