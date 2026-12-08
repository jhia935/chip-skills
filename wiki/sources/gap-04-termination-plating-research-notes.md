---
title: "Gap 04 Research Notes: Termination Paste, Termination Firing, Soft Termination, Barrel Plating, Band Geometry, Defect Detection (2026-12)"
type: source
created: 2026-12-09
updated: 2026-12-09
sources:
  - resources/manufacturing/gap-04-termination-plating.md
tags:
  - patent
  - survey
status: complete
importance: high
---

# Gap 04: Termination Paste, Firing, Soft Termination, Barrel Plating, Band Geometry, Defect Detection

**Source**: `resources/manufacturing/gap-04-termination-plating.md` (collected 2026-12-09, verified 2026-12-09)
**Type:** compiled research notes. 24 granted patents or publications (DuPont, Ferro, Murata, Samsung Electro-Mechanics, Taiyo Yuden, TDK), 3 papers ([prymak-carts-2009], [mukhtar-jt-2026], [panashchenko-ectc-2009]), one vendor tech note ([vishay-tn0029]), four TDK vendor pages, local AEC-Q200 notes, plus blocked and snippet-only leads. Three earlier patents ([us4517155], [us8941971], [us7083744]) were re-read. The notes target six gaps in the external-electrode area: (1) Cu paste composition → fired film; (2) termination firing → density, oxidation, Cu–Ni diffusion, cracking; (3) soft (conductive-resin) termination → flex, ESR, humidity, adhesion, ESL; (4) barrel plating → thickness, hydrogen/IR, solderability, whiskers, spread; (5) band geometry → ESL, joint strength, tombstoning, flex-crack location; (6) defect detection. They extend [[mlcc-termination-plating-research-notes]].

All patent values are inventor embodiments, not production data. [panashchenko-ectc-2009] used Cu-alloy coupons and [us7813104] a ZnO varistor body; neither is an MLCC. TDK, Digi-Key and Mouser pages are vendor marketing.

## Verification outcome (2026-12-09)

- **Direction lines (78):** 56 verified (2 of them NOT FOUND lines confirmed for the sources they name), 6 corrected, 0 rejected, 16 unverifiable (all NOT FOUND absence claims; the literature search was not repeated).
- **Contradictions (9):** all 9 confirmed against the wiki and the source; 2 needed a wording fix in the note (#4, #7).
- **Parameter ranges:** all rows compared; 2 corrected, 1 qualified.
- Corrections that matter for citation: tin-whisker **density** vs Ni underlayer is not supported (only >200 µm whiskers on Ni samples, confounded with thinner Sn); [us11264176] credits lower inductance to the short distance between external electrodes in an LICC, not to band width; TDK's lower-ESL claim for bottom-only resin names no baseline; the [us4517155] low-O₂ IR ratio mixes atmosphere with lot; [us9842698]'s 900 °C sample failed on cracks only (moisture passed).
- Only verified or corrected items were written into the wiki. Unverifiable, INFERRED and NOT FOUND items appear only under "Still open" below and in labelled open-question sections.

## Key claims (verified or corrected)

**Cu paste and firing** (detail on [[cu-termination-paste-and-firing]])
- Frit content, frit softening point and Cu powder size each have a window: too little or too soft gives porous or poorly contacting films, too much gives glass rise, blistering and plating defects ([us7147804][us7083744][us5363271][us8941971]).
- Fired glass/Cu ratio window 0.4–2.0; at 2.1 the defects are 8/100 connectivity, 6/200 plating and 726/10,000 **chip bonding** ([us8941971] Table 1).
- Higher termination firing temperature drives Cu deeper into the Ni inner electrodes, from under 1 µm at 650 °C to 7 µm at 900 °C, with contact failure at the low end and body cracks at the high end; windows 700–850 °C [us9842698] and 700–900 °C [us9892854][us10510496].
- Too much O₂ oxidizes Cu (resistivity up, solderability down); too little (<10 ppm) coincided with lower X7R IR, but lots differ between the compared tables ([us4517155]).
- Water added late in the firing hold lowers Ni diffusion into the Cu base layer and improves moisture-load IR ([us10510496]).

**Soft termination** (detail on [[soft-termination-mlcc]])
- Resin ≥80 µm failed a 28.5 mΩ ESR limit on a 3.3 × 2.5 mm chip; a thicker base-plus-resin stack relative to chip length improves flex ([us11107633]).
- 85/85 for 168 h plus reflow delaminated the Cu-epoxy/Cu interface in all 50 tested 0402 parts; structural evidence only ([mukhtar-jt-2026]).
- Soft termination slows shear-strength decay in −55/+165 °C cycling ([prymak-carts-2009]).

**Barrel plating and hydrogen** (detail on [[barrel-plating-mlcc]])
- Sn-bath pH below 6.1 raises solderability defects; low sulfate elutes Ba and erodes the ceramic; B/A ≥ 1 makes chips stick ([us7765661]).
- Plating hydrogen lowers moisture-load IR; Sn/Bi in the paste, a ≥1 µm first Ni film, a thicker Cu base layer and less Ni diffusion into the base layer are the stated counter-measures ([us9633793][us12424387][us10510496]).

**Band geometry** (detail on [[termination-and-plating]], [[board-flex-cracking-mlcc]], [[esr-esl-srf]], [[mlcc-pcb-layout-rules]])
- Longer bands reduce flex cracks (none at Lb/La ≤ 0.6 on a 3.2 mm chip) and raise board adhesion; too small an electrode gap causes shorts ([us10529491][us11264176][us9583267]).
- Three-terminal lead spacing 500.7 → 599.3 µm raised ESL 46.3 → 57.0 pH ([us9583267]).

**Detection** (detail on [[termination-and-plating]])
- Glass-exudation non-plating: solder-pot immersion or XRF [us8941971]; termination–electrode contact failure: capacitance loss and zero-Ω defects [us9892854][us9842698]; plating-solution and hydrogen ingress: moisture-load IR [us9633793][us10510496].

## Wiki corrections triggered (2026-12-09)

- [[termination-and-plating]] and [[mlcc-termination-plating-research-notes]]: "726 IR failures per 10,000 … 2 per 10,000 at 0.3" → chip-bonding defects per 10,000 (IR column 0/40 and 2/40) [us8941971][us20130135788] (contradiction #1). The mislabel originates in `resources/manufacturing/60-termination-and-plating.md`, which now carries an inline correction note.
- [[termination-and-plating]]: soft-termination epoxy "is silver-filled" → metal-filled (Ag, Cu, Ni or alloys) [us11107633][mukhtar-jt-2026] (#8).
- [[termination-and-plating]]: Sn "5–10 µm" now carries a contradiction box against 2.4–3.5 µm patent examples and the 2.54 µm Vishay minimum (#2); the Ni contradiction box gains 1.27 µm, 1.0–4.5 µm, 3.5 µm and 2–7 µm values (#3).
- [[termination-and-plating]] and [[mlcc-termination-plating-research-notes]]: ≤750 °C firing scoped to [us8941971]'s fine-particle paste (#4).
- [[termination-and-plating]] and [[soft-termination-mlcc]]: KEMET's "no ESR increase" is a before/after-life comparison, not soft vs standard (#5); resin cure-temperature contradiction added (#6); additional soft-termination flex pairs added (#7).

## Within-source inconsistencies (verified)

- [us8941971] / [us20130135788]: text says the glass/Cu 2.1 sample also failed high-temperature IR, but the cell reads 0/40.
- [us11322302]: calls its 15 and 20 wt% examples ">10.0 wt%".
- [us9892854]: text main-body thicknesses differ from its Table 1 (10/5 µm vs 40/30 µm).
- [us11264176]: text says SW/W must exceed 0.46 to pass 5 N at BW/L 0.10, but its table shows 5.17 N at 0.46.
- [panashchenko-ectc-2009]: abstract says Ni-underlayer samples had higher whisker density; its Tables 3–4 show the reverse.
- [us9583267]: description says the smaller of b1/b2 must be ≥126.9 µm; the example says the larger.
- [us12424387]: "4.5 μm or greater" where "or less" appears meant.

## Still open (not confirmed; do not cite as fact)

- Firing dwell time → any property; firing ramp/cooling → chip thermal-stress cracking; firing atmosphere → blistering.
- Barrel current density, time or bath temperature → hydrogen uptake, thickness uniformity or plating creep on BaTiO₃ bodies. Charge → thickness by Faraday's law is INFERRED only; published barrel deposits are far below the theoretical value.
- Ni thickness → leaching resistance (data); Sn thickness or anneal → whiskers on MLCCs after 2002.
- Ag or Cu filler loading → flex, ESR or humidity; cure temperature/time → properties; measured soft vs standard termination ESL; a ~60 % ESR reduction for TDK CNA (snippet only).
- Band length (µm) → ESL for two-terminal MLCCs; termination thickness → ESL or joint strength; band width (µm) → tombstone rate.
- Transfer of varistor plating-spread data [us7813104] and three-terminal ESL data [us9583267] to standard MLCCs is INFERRED.
- AOI/visual detection or escape rates for termination voids and thin corners; whether a 100 % capacitance check catches termination voids.
- [kumar-apec-2002] full text, TDK tech notes and the Clemson EPEP07 inductance study could not be fetched.

## Concepts updated

- [[cu-termination-paste-and-firing]] (new) · [[barrel-plating-mlcc]] (new)
- [[termination-and-plating]] · [[soft-termination-mlcc]] · [[cu-electrode-mlcc]] · [[esr-esl-srf]]
- [[board-flex-cracking-mlcc]] · [[solder-joint-thermal-cycling-mlcc]] · [[soldering-thermal-shock-mlcc]] · [[humidity-reliability-mlcc]] · [[mlcc-pcb-layout-rules]]

## References

_Original source: `resources/manufacturing/gap-04-termination-plating.md`_
- [[mlcc-termination-plating-research-notes]] (2026-11 predecessor survey)
