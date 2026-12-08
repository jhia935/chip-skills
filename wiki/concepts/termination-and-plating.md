---
title: Termination & Plating (External Electrode Stack)
type: concept
created: 2026-05-19
updated: 2026-12-09
status: complete
importance: medium
sources:
  - psma-ceramic-capacitor-basics.md
  - kemet-mlcc-design-and-characteristics.md
  - resources/manufacturing/60-termination-and-plating.md
  - resources/manufacturing/gap-04-termination-plating.md
tags:
  - paper
---

# Termination & Plating

The three-metal-layer external electrode stack on each end of an MLCC chip. Provides electrical contact to all the internal-electrode tabs of one polarity, mechanical anchor to the PCB pad, and a solderable finish that survives oven reflow.

## Standard BME stack (modern Tier-1)

```
Sn finish (5–10 µm matte, electrolytic)
    └──── solderability + corrosion protection
Ni barrier (2–3 µm electrolytic)
    └──── prevents Sn-Cu intermetallic & solder-leaching
Cu paste sintered termination (10–30 µm)
    └──── ohmic contact to internal Ni electrodes; structural backbone
└── Internal Ni electrode tabs exposed at chip end after dicing/rounding
```

For **PME parts** ([[bme-vs-pme|legacy noble-metal electrode]]): the termination layer is **Ag-Pd or Ag** instead of Cu, again with a Ni barrier and Sn finish.

## Process sequence
1. **Corner rounding**: barrel-tumble the chips with media to break sharp corners; see [[barrel-chamfering-mlcc]] for the radius-vs-thermal-shock data.
2. **Termination dipping**: dip each end into a Cu (or Ag-based) thick-film paste of metal powder, glass frit, and organic vehicle.
3. **Termination sintering**: bake at ~700–900 °C, well below the BaTiO₃ peak sintering temperature. The glass frit melts, wets the dielectric and electrode tabs, and bonds the Cu layer.
4. **Ni barrier plating**: electrolytic Watts-bath nickel; typically 2–3 µm over the termination Cu.
5. **Sn finish plating**: matte tin (or SnPb for legacy applications); 5–10 µm.

Paste formulation and firing windows are detailed on [[cu-termination-paste-and-firing]]; Ni/Sn barrel plating, plating hydrogen and whiskers on [[barrel-plating-mlcc]].

> [!warning] Contradiction: Sn finish thickness
> The "5–10 µm" Sn on this page (stack diagram and step 5) traces to manufacturer claims of "thick" matte tin (5–10 µm) quoted by NASA [brusse-whisker-2002]. Patent examples use thinner Sn: 2.5–3.0 µm [us7765661], ~3.5 µm [us10510496], 3 µm [us9633793], and 2.37–2.56 µm [us6558524]; Vishay's minimum is 100 µin = 2.54 µm (derived) [vishay-tn0029]. The observed range is at least 2.4–10 µm; no source gives a production norm. Source: `resources/manufacturing/gap-04-termination-plating.md` (2026-12-09).

### Process parameters (2026-11 patent/NASA survey)

| Parameter | Value | Source |
|---|---|---|
| Cu paste composition | Cu 45–85 wt%, glass frit **5–15 wt%** (pref. 8–12, borosilicate, softening 500–650 °C), oxide additive 0.1–10 wt% to stop glass rising to the surface | [us7083744] |
| Older Cu paste | Cu/frit 75–97 / 3–25 wt% of solids, frit softening 425–550 °C | [us4517155] |
| Firing | N₂ with **30–180 ppm O₂**: dry 85–120 °C, burnout 300–500 °C, sinter **600–900 °C (pref. 650–750)** for 15–70 min | [us4517155] |
| Newer firing windows | 700–770 °C N₂ [us7083744]; ≤750 °C to avoid connection defects with inner electrodes [us8941971] (scope note 2026-12-09: this limit is tied to that patent's fine-particle ≤0.3 µm Cu fraction, not a general ceiling); ~800 °C [murata-guide]; 700–850 °C [us9842698]; 700–900 °C [us9892854][us10510496]; 790–825 °C windows for Ferro inks [us6982864] | — |
| Fired glass/Cu ratio | 0.4–2.0; glass area 35–80% at mid-thickness | [us8941971] |
| Fired Cu thickness | 3–30 µm (pref. ≥5); dip-coating struggles below ~12 µm | [us8941971], [us8953300] |
| Band-width uniformity | Paste creeps in a half-moon shape. A Si/F surface coating held the band ratio at 1.0–1.12 (1608) | [us9336952] |
| Conductive-resin (soft) layer | thermoset, cured at 150–200 °C (<300 °C), then plated with Ni/Sn | [us9336952] |

**Glass window.** Too little frit gives a porous film that lets plating solution in and degrades IR. Too much frit makes glass rise to the surface and causes plating defects. In one test, a fired glass/Cu ratio of 2.1 produced 726 chip-bonding defects per 10,000, 8/100 connectivity defects and 6/200 plating defects, against 2 chip-bonding defects per 10,000 at 0.3 and none across 0.4–2.0; the high-temperature IR column read 2/40 at 0.3 and 0/40 at 2.1 [us8941971]. Glass area of 90% gave 184 plating defects per 2000 parts [us8941971].

> [!warning] Correction (2026-12-09)
> Earlier revision: "In one test, glass/Cu = 2.1 produced 726 IR failures per 10,000, against 2 per 10,000 at 0.3 [us8941971]." Both numbers are **chip-bonding** defects per 10,000, not IR failures. Table 1 of US8941971B2 and of its pre-grant publication US20130135788A1 reads connectivity /100, defective plating /200, defective chip bonding /10000, high-temperature IR /40; 726 cannot be an IR count because the IR denominator is 40. The patent text for ratio 2.1 also claims IR defects although the cell reads 0/40, an inconsistency inside the source. The mislabel came from `resources/manufacturing/60-termination-and-plating.md`. Source: `resources/manufacturing/gap-04-termination-plating.md` [us8941971][us20130135788].

> [!warning] Contradiction: Ni barrier thickness
> This page's "2–3 µm" (KEMET/PSMA training material) conflicts with other sources:
> - Rohm's patent example uses Ni ~3 µm (range 3–5) [us5712758].
> - Whiskered NASA parts carried 6–6.5 µm Ni [brusse-whisker-2002].
> - The field-failed CDR35 lot had **6–10 µm Ni**, against 4–6 µm in a good lot. NASA links thick Ni to termination delamination via the CTE mismatch (Ni 13.4 vs ceramic ~9.6 ppm/K) and plating hydrogen [teverovsky-cdr35-2017].
> - (added 2026-12-09) Vishay's minimum is 50 µin = 1.27 µm (derived) [vishay-tn0029]; Taiyo Yuden prefers a first Ni film of 1.0–10.0 µm, more preferably 1.0–4.5 µm [us12424387]; a Murata example uses ~3.5 µm [us10510496]; another Murata patent gives Ni 2–7 µm [us11515093].
>
> No source gives a production optimum. Treat about 1.3–10 µm as the observed range, with the thick end implicated in cracking. (2026-12-09: the earlier lower bound of 2 µm is widened by the Vishay minimum.)

## Why three layers
- **Cu termination alone**: would dissolve into the molten solder during reflow ("leaching"), exposing the BaTiO₃ and breaking the contact.
- **Cu + Sn (no Ni barrier)**: Sn-Cu intermetallics (Cu₆Sn₅, Cu₃Sn) grow at the interface and embrittle the joint over time.
- **Cu + Ni + Sn (full stack)**: Ni is a slow-diffusion barrier that limits Cu-Sn IMC growth; Sn provides clean solderability; Cu provides bulk conductivity and mechanical anchor.

## Flexible (soft) termination variants
For [[board-flex-cracking-mlcc|flex-crack]] mitigation ([[failure-modes-mlcc]]), some manufacturers insert a **conductive epoxy layer** between Cu and Ni barrier:
- KEMET FT-CAP
- TDK soft-termination CC-Cap
- Murata GRT series

The epoxy is metal-filled (so still conductive) and elastomeric — it absorbs PCB-flex stress that would otherwise crack the rigid ceramic-Cu interface. Fillers include Ag, Cu, Ni or alloys [us11107633]; Cu-epoxy is in use as an alternative to Ag-based terminations [mukhtar-jt-2026] (see [[humidity-reliability-mlcc]] for the Ag-migration reason). Bends rated to **5 mm PCB flex** vs **2 mm** for standard termination.

> [!warning] Correction (2026-12-09)
> Earlier revision: "The epoxy is silver-filled (so still conductive) and elastomeric". Ag is one option, not the rule: [us11107633] lists Cu, Ag, Ni or alloys, and Cu-filled epoxy is documented [mukhtar-jt-2026]. Source: `resources/manufacturing/gap-04-termination-plating.md`.

Flex figures depend on the test and on whether the number is a guaranteed rating or a measured onset: 5 mm vs 2 mm is a rating pair; TDK reports standard parts cracking at about 4 mm and soft-termination parts surviving more than 10 mm [mouser-tdk-soft-2025]; KEMET measured first cracks at 2.25 mm (standard) vs 8.20 mm (flexible) on 2225 2.2 µF [prymak-carts-2009]. Detail on [[soft-termination-mlcc]] and [[board-flex-cracking-mlcc]].

## Defect modes
| Mode | Cause |
|---|---|
| **Termination void** | Cu paste not fully wetting the dielectric/electrode tab — open circuit |
| **Solder leaching** | Excessive reflow heating → Cu termination dissolves into solder; Ni barrier insufficient or porous |
| **Sn whisker** | Pure Sn under compressive stress grows whiskers that short adjacent terminations — mitigated by SnPb (legacy) or Sn-matte + post-anneal |
| **Plating crack** | Improper plating chemistry → cracked Ni/Sn layers admit moisture |
| **Dewetting** | Solder doesn't wet the Sn surface, usually because of oxide contamination from poor storage |
| **Plating-solution ingress** | Thin or porous termination, especially at corners where the dipped film is thinnest → IR degradation [us8941971], [us8953300] |
| **Plating hydrogen** | H from Ni/Sn electroplating diffuses into the ceramic. Flux is highest at corners. In PME parts H reduces PdO → delamination; one CDR35 lot had up to ~50% termination-area cracks or delaminations [teverovsky-cdr35-2017] |
| **Band-width defects** | Oversized bands → pick-up and tombstone defects; undersized bands → weak adhesion [us9336952] |

> [!warning] Contradiction: whisker mitigation
> Manufacturers claimed that a Ni underlayer of more than 2 µm plus matte Sn prevents whiskers. NASA nevertheless observed whiskers up to 240 µm on Ni-barrier MLCCs [brusse-whisker-2002]. No post-2004 MLCC data is in the corpus.
> (added 2026-12-09) On Cu-alloy coupons (not MLCCs), a ~1.3 µm Ni underlayer did not prevent long whiskers: after 1000 cycles of −55/+85 °C and 2 months at 60 °C/85 % RH, whiskers longer than 200 µm grew only on the Ni-underlayer samples, but both thin (4.5 µm) Sn samples were in the Ni group, so Ni is confounded with Sn thickness [panashchenko-ectc-2009]. Do not cite this paper for "Ni underlayer raises whisker density": its abstract says so, but its own Tables 3–4 show the reverse. See [[barrel-plating-mlcc]].

## Band geometry (verified 2026-12-09)

Patent embodiments, not production data. Source: [[gap-04-termination-plating-research-notes]].

- Longer external-electrode bands (smaller band gap Lb relative to chip length La) reduce flex cracks, from 10/20 at a 0.20 mm band to 0/20 at 0.65–0.80 mm, with no cracks when Lb/La ≤ 0.6 (3.2 mm chip with a conductive-resin layer, 6 mm flex criterion, n = 20, patent Table 2, [us10529491]).
- A longer band portion disperses more of the stress acting on the external electrode, which Samsung names as a major factor in MLCC bending strength, though the band end may peel off (patent background, [us12444538]).
- Flex cracks start near the edge of the base-electrode band in the length direction (patent description, [us10529491]), consistent with [[board-flex-cracking-mlcc]].
- Larger band length or band area increases board adhesion strength by enlarging the solder contact (Samsung LICC 1005 patent, [us11264176]), and on a three-terminal 1608 part bands under 73.4 µm high gave adhesion defects, 2/10 at 49.4 µm and 10/10 with no bands (patent data, [us9583267]).
- A smaller gap between adjacent external electrodes (bands too wide) increases mounting shorts, with 47/100 shorts at a 95.7 µm gap against a ≥126.9 µm requirement on a three-terminal 1608 part (patent data, [us9583267]; the patent is inconsistent on whether the smaller or the larger of its two gaps must meet 126.9 µm).
- Oversized bands increase tombstone and pick-up defects (SEMCO patent, qualitative, [us9336952]), and reversed-geometry parts with W > L tombstone more often than L > W parts (Taiyo Yuden patent background, no rate given, [us10199170]).
- ESL: see [[esr-esl-srf]]. No source quantifies band length → ESL for a standard two-terminal MLCC (searched, not found; unconfirmed either way).

## Detecting termination and plating defects (verified 2026-12-09)

- Non-plating caused by glass exuded onto the termination surface can be detected by immersing parts in a solder pot, then stripping the Sn and inspecting the Ni, or by XRF (SEMCO patent, [us8941971]).
- Contact failure between the termination and the inner electrodes shows up as capacitance loss and as zero-Ω discharge defects (Murata patents, [us9892854][us9842698]).
- Plating-solution and hydrogen ingress shows up in moisture-load IR tests, e.g. PCBT 125 °C/95 % RH, 3.2 V, 72 h with a ΔlogIR ≥ 0.5 failure criterion [us9633793], or 125 °C/95 % RH, 3.2 V with log IR < 7.5 as failure [us10510496] (Murata patents).
- Solderability of Sn-plated terminations was screened by a 230 °C, 2 s dip in Sn-3Ag-0.5Cu (Murata plating-bath patent, [us7765661]).
- Not found (unconfirmed): detection or escape rates of AOI/visual inspection for termination voids or thin corners, and whether a 100 % capacitance check catches termination voids.

## Implications for the simulator
- Termination contributes a fixed (small) series resistance to the part's ESR — typically < 5 mΩ for modern parts.
- Termination geometry sets the **BW (bandwidth)** dimension in datasheets ([[samsung-cl-series-mlcc-ds]] field 8): the lateral extent of the termination wrap-around. Affects ESL and solderability margin.
- Flex termination raises ESR slightly (the resin layer is a poorer conductor; see [[soft-termination-mlcc]]) but moves the flex-crack failure point outside the ceramic active area. (Corrected 2026-12-08: an earlier revision said it reduces ESL, which the stated reason does not support.) TDK states that full-coverage resin designs lead to higher ESR and losses [tdk-cn-2018]. KEMET's "no increase in ESR" statement compares flexible parts before vs after 1000 h at 125 °C, not soft vs standard termination, so it does not show that soft termination adds no ESR [prymak-carts-2009].

## Cross-references
- [[mlcc-manufacturing-process]]
- [[barrel-chamfering-mlcc]] · [[production-test-and-screening-mlcc]] (downstream)
- [[failure-modes-mlcc]]
- [[bme-vs-pme]]
- [[esr-esl-srf]]
- [[case-size-geometry]]
- [[cu-termination-paste-and-firing]] · [[barrel-plating-mlcc]] · [[soft-termination-mlcc]]

## References
- [[mlcc-termination-plating-research-notes]]: 2026-11 patent + NASA survey (paste, firing, plating, chamfer)
- [[gap-04-termination-plating-research-notes]]: 2026-12 verified survey (paste, firing, soft termination, barrel plating, band geometry, defect detection)
- [[psma-ceramic-capacitor-basics]]
- [[kemet-mlcc-design-and-characteristics]]
- [[octopart-tdk-cga8l3c0g-product-guide]]
- [[nasa-cracking-low-voltage-mlcc]] (Section 2.3 termination materials)
