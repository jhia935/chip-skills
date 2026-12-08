---
title: Barrel Ni/Sn Plating of MLCC Terminations (bath, hydrogen, whiskers, spread)
type: concept
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-04-termination-plating.md
tags:
  - patent
status: draft
importance: medium
---

# Barrel Ni/Sn Plating of MLCC Terminations

After the Cu termination is fired ([[cu-termination-paste-and-firing]]), chips are electroplated in a rotating barrel: a Ni barrier layer, then a matte Sn finish ([[termination-and-plating]]). This page collects what the sources say about bath conditions, plating thickness, plating hydrogen and insulation resistance, tin whiskers, and plating spread onto the body.

All numbers are patent embodiments or vendor minimums unless marked otherwise; each was checked against its source on 2026-12-09 ([[gap-04-termination-plating-research-notes]]).

## Bath conditions and thickness

| Parameter | Value | Source |
|---|---|---|
| Barrel current density, Ni / Sn | 0.2 / 0.05 A/dm² (Cu-terminated MLCC example) | [us7765661] |
| Sn bath pH | 6.1–10.5 (pref. 6.1–7.5) | [us7765661] |
| Sn thickness from that bath | 2.5–3.0 µm average | [us7765661] |
| Ni plate minimum | 50 µin = 1.27 µm (derived) | [vishay-tn0029] |
| Sn plate minimum | 100 µin = 2.54 µm (derived) | [vishay-tn0029] |
| First Ni film | 1.0–10.0 µm (pref. 1.0–4.5) | [us12424387] |
| Ni / Sn in patent examples | 3 / 3 µm; 3.5 / 3.5 µm; Ni 2–7 µm | [us9633793]; [us10510496]; [us11515093] |

Thickness norms conflict across sources; see the Sn and Ni contradiction boxes on [[termination-and-plating]].

> [!note] Inferred, not a source claim
> By Faraday's law, plating charge (current × time) should set thickness: about 12.3 µm Ni or 30 µm Sn per A·h/dm² at 100 % efficiency (derived). Published barrel conditions give much thinner deposits than this (e.g. Sn 0.10 A·h/dm² → 2.4–2.6 µm reported vs ~3.0 µm theoretical; Ni ~1.9 A·h/dm² → ~3 µm reported vs ~23 µm theoretical; derived from [us6558524] and [us6358390]). The reference area and current efficiency are not stated, so a nominal barrel current density is not a chip-surface deposition rate. No MLCC source gives a thickness-vs-current-density or thickness-vs-time series.

## Bath chemistry → solderability and ceramic attack

- Lowering Sn plating-bath pH below 6.1 increases solderability defects of the tin-plated termination, from mostly 0/1000 at pH 6.1–10.5 (two pH 6.5 samples read 5 and 4/1000) to 26–31/1000 at pH 6.0 and 102–220/1000 at pH 5.0 (Cu-terminated MLCC, barrel Sn at 0.05 A/dm², 230 °C 2 s dip in Sn-3Ag-0.5Cu, patent examples, [us7765661]).
- Raising Sn-bath pH above 10.5 precipitates tin ions in the bath (patent description, [us7765661]).
- Too little sulfate in the Sn bath (0.003 mol/L) increased Ba elution from the ceramic to 100 ppm and gave 5/100 high-temperature failures, and sulfamic or alkanesulfonate baths may likewise elute Ba and erode the ceramic (patent examples, [us7765661]).
- A sulfate-to-Sn molar ratio (B/A) of one or more makes chips stick together during barrel Sn plating, with 15–77/1000 stuck chips (patent examples, [us7765661]).

## Plating hydrogen → insulation resistance

Hydrogen formed at the cathode during Ni/Sn plating can be held in the electrodes and later move into the dielectric, lowering IR in humid, biased tests ([[humidity-reliability-mlcc]], [[insulation-resistance]]).

- Hydrogen generated during Ni/Sn plating is occluded in the external or internal electrodes and diffuses into the dielectric when temperature or voltage rises, and adding Sn or Bi to the Cu termination paste cut moisture-load IR failures to 0/20 against 6/20 with no additive, 3/20 with Ag and 14/20 with Pd (PCBT 125 °C/95 % RH, 3.2 V, 72 h, 1.0 × 0.5 × 0.5 mm 10 µF 6.3 V, ΔlogIR ≥ 0.5 = fail, patent Table 1, [us9633793]).
- Sn or Bi films formed on the fired electrode also gave 0/20 moisture-load IR failures, while Sn or Bi films placed between the plating layers gave 1/20 and 2/20 (same PCBT test, patent Tables 2, 4 and 5, [us9633793]).
- A thicker first Ni film increases the hydrogen generated during electrolytic Ni plating, while a film of at least 1.0 µm blocks hydrogen diffusion, giving a stated window of 1.0–10.0 µm (pref. 1.0–4.5 µm); this is patent rationale with no supporting data seen (Taiyo Yuden patent, [us12424387]).
- A locally thinner Cu base layer lets plating hydrogen reach the outermost ceramic layers more easily and lowers moisture-load IR (Cu/Ni/Sn termination, Ni and Sn ~3.5 µm each, Murata patent description, [us10510496]).
- More Ni diffused from the inner electrodes into the Cu base layer gives plating hydrogen a path into the body and lowers moisture-load IR (125 °C/95 % RH, 3.2 V, Murata patent Table 1, [us10510496]); adding water late in the termination firing hold reduces that Ni diffusion ([[cu-termination-paste-and-firing]]).
- Holding Ni/Sn-plated parts at or below about 120 °C for 10–120 h forms a NiSn₄-containing intermetallic, and the preferred compound runs needle-like from the Ni surface to the Sn surface and releases hydrogen occluded in the Ni plating; NiSn₄ itself is described as plate-shaped, and at about 130 °C or above Ni₃Sn₄ forms instead (Murata patent description, Ni and Sn each pref. 1–15 µm, [us11810726]).

## Tin whiskers

Only non-MLCC whisker data was added here; the MLCC case ([brusse-whisker-2002]) is on [[termination-and-plating]] and [[humidity-reliability-mlcc]].

- A thin Ni underlayer (~1.3 µm) under matte Sn did not prevent long whiskers: after 1000 cycles of −55/+85 °C plus 2 months at 60 °C/85 % RH, whiskers longer than 200 µm grew only on the Ni-underlayer samples, but both 4.5 µm Sn samples were in the Ni group, so Ni is confounded with thinner Sn (Olin 194 Cu-alloy coupons, not MLCCs, [panashchenko-ectc-2009]).
- Thinner Sn (4.5 vs 6.7–9.5 µm) gave lower whisker density (<200 vs 2000–4000 per mm²) but longer whiskers (Cu-alloy coupons, not MLCCs, only two thin samples and both on Ni, [panashchenko-ectc-2009]).

> [!warning] Within-source contradiction: whisker density vs Ni underlayer
> The abstract of [panashchenko-ectc-2009] says Ni-underlayer samples had a higher average whisker density (~2900 vs ~1800 per mm²). The paper's own Tables 3–4 show the reverse: Sn on Cu ~2970–2990, Sn on Ni ~1860–1870 per mm². The abstract labels appear swapped. Do not cite this paper for "a Ni underlayer raises whisker density".

## Plating spread onto the body

- Lower body-surface insulation resistance increases plating spread beyond the base electrode (spread defined as plating more than 20 µm past it), which can short the external electrodes, and a sputtered SiO₂ layer of at least 9 µg/cm² Si suppressed it (ZnO varistor body, not MLCC, 1608, TDK patent, [us7813104]; the comparative layer was also made by a different method, and transfer to BaTiO₃ MLCCs is inferred, not shown).
- Where a conductive-resin layer is discontinuous over a large rounded corner, the corner may become a permeation path for humidity and plating liquid (Samsung patent, [us10529491]); see [[soft-termination-mlcc]].

## Leaching

Vishay labels the Ni layer under the Sn finish a "barrier" [vishay-tn0029], and [[termination-and-plating]] explains why the Ni barrier is needed. No source gives Ni thickness → leaching resistance as data.

## Open questions (not confirmed; do not cite as fact)

- Barrel current density, time or bath temperature → hydrogen uptake, IR, thickness uniformity, grain structure, or plating creep on BaTiO₃ bodies: not found. [us11515093] gives 0.1–0.3 A/dm² for a growth-inhibited Ni, but in a Pd / conductive-adhesive context with no out-of-range data.
- Ni thickness → solder-leaching resistance, as data: not found.
- Sn thickness or post-plate anneal → whiskers on MLCC terminations, with data newer than 2002: not found.
- [us12424387] has one sentence saying "4.5 μm or greater" where "or less" appears to be meant.

## Related

- [[termination-and-plating]] · [[cu-termination-paste-and-firing]] · [[soft-termination-mlcc]]
- [[humidity-reliability-mlcc]] · [[insulation-resistance]] · [[barrel-chamfering-mlcc]] (a different barrel step: corner rounding before dipping)

## References

- [[gap-04-termination-plating-research-notes]] · [[mlcc-termination-plating-research-notes]]
