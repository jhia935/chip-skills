---
title: Soft-Termination MLCC
type: concept
created: 2026-05-27
updated: 2026-12-09
sources:
  - covaci-gontean-2022-singing-mlcc.md
  - resources/manufacturing/gap-04-termination-plating.md
tags:
  - paper
status: draft
importance: medium
---

# Soft-Termination MLCC

An MLCC with a **mechanically compliant layer between the chip body and the external solder termination**, designed to **decouple board-level mechanical stress from the chip body**. The compliant layer is typically a conductive epoxy or polymer filled with metal particles.

## Why it exists

1. **Flex-crack mitigation**: a rigid termination transmits PCB bending stress straight into the brittle ceramic, causing diagonal flex cracks ([[failure-modes-mlcc|failure mode]]). A soft termination absorbs the strain.
2. **Acoustic-noise reduction**: the same compliance decouples MLCC strain from the PCB, dropping the [[mlcc-acoustic-noise|"singing"]] SPL by 10–20 dB.
3. **Effective-capacitance stability**: by removing the strain feedback, soft-term parts have **flatter [[ac-voltage-coefficient-mlcc|`f_AC(V_AC)` curves]]** — useful for circuits where the AC swing varies.

## Vendor families

- **KEMET FT-CAP / Flex-Term** — soft-termination commercial line.
- **[[us-8713770-kemet-flex-crack-voids|KEMET FO-CAP]]** — sacrificial-void route, different mechanism for the same goal.
- **KYOCERA-AVX OpenMode** — internal-design route to prevent flex cracks from short-circuiting.
- **Murata ZRB / ZRC** — soft-termination automotive line.
- **TDK MEGACAP**.
- **JCC X7R / X5R soft-term lines**.

## Trade-offs vs standard termination

| | Standard termination | Soft termination |
|---|---|---|
| Cost | Lower | Higher (~ +20–50 %) |
| Flex tolerance (board bend) | Lower | Higher (5+ mm bend without crack; see flex figures below) |
| Acoustic SPL | Higher | 10–20 dB lower |
| AC voltage coefficient | More pronounced | Suppressed |
| Termination resistance | Lower (~ mΩ) | Slightly higher (epoxy adds R_term) |
| Thermal cycling | Standard | Better |
| Solderability | Standard | Equivalent |

Flex figures depend on the test and on whether the number is a guaranteed rating or a measured onset: AVX rates > 5 mm vs > 2 mm ([[board-flex-cracking-mlcc]]); TDK reports standard parts cracking at about 4 mm and soft-termination parts surviving more than 10 mm [mouser-tdk-soft-2025]; KEMET measured first cracks at 2.25 mm (standard) vs 8.20 mm (flexible) on 2225 2.2 µF [prymak-carts-2009].

## Construction parameters → ESR, flex, adhesion, humidity (verified 2026-12-09)

Patent embodiments and vendor statements; each was checked against its source on 2026-12-09 ([[gap-04-termination-plating-research-notes]]). Fillers named in patents are Cu, Ag, Ni or alloys [us11107633]; base-layer and plating steps are on [[termination-and-plating]].

**Resin thickness and filler → ESR**
- A thicker conductive-resin layer raises ESR with a threshold: resin thickness of 80 µm or more failed the 28.5 mΩ ESR limit for every base-electrode thickness tested (20, 50, 80 µm) on a 3.3 × 2.5 mm chip, while 20–50 µm resin on a ≥20 µm base passed (SEMCO patent Table 1, [us11107633]).
- Coating the electrodes completely with resin leads to higher ESR and losses (TDK vendor article introducing its low-ESR soft-termination series, [tdk-cn-2018]), and soft termination has slightly higher terminal-electrode resistance than standard termination (TDK vendor article, [tdk-cn-2021]).
- Lower contact probability between conductive filler particles raises the resin layer's ESR (Murata conductive-resin patent, filler 35–75 vol%, 0.5–20 µm, [us11763988]).
- Filler covered by resin at the layer surface lowers plating deposition on that area (Murata conductive-resin patent, [us11763988]).

> [!note] Do not cite KEMET as "soft termination adds no ESR"
> KEMET's "no increase in ESR attributable to the insertion of the conductive epoxy" compares flexible parts before vs after 1000 h at 125 °C (1206 X7R 1 µF), not soft vs standard termination [prymak-carts-2009]. It does not conflict with TDK's statement above.

**Thickness and band geometry → flex**
- A thicker base-electrode-plus-resin stack relative to chip length improves flex capability, and the patent says that below (ta+tb)/L×50 = 1 (L in mm, thicknesses in µm) the stack may be too thin to absorb stress; on a 1.5 × 0.78 mm chip a 10 µm base with 5 µm resin failed flex while every tested sum of ≥35 µm passed, and on a 3.3 × 2.5 mm chip 20/20 µm failed (flex test with 6 mm to the pressure point, SEMCO patent Table 1, [us11107633]).
- The resin band length to corner radius ratio has an optimum window of 4–22: ratios of 30–60 failed flex and 2.0–3.3 failed reliability, and a resin layer discontinuous over a large rounded corner may become a permeation path for humidity and plating liquid (3.2 mm chip, Samsung patent Table 1, [us10529491]; the patent explains the discontinuity in general terms and does not tie it to these samples).
- Longer external-electrode bands reduce flex cracks, with none when the band gap is ≤ 0.6 of chip length (3.2 mm chip with conductive-resin layer, Samsung patent Table 2, [us10529491]); see [[termination-and-plating]].

**Adhesion**
- Conductive resin with a high metal content adheres poorly to the ceramic body, so a separate resin layer of about 9 µm or less is added for adhesion, and in a 6 mm bending test (60 chips each) the comparative build showed 3 strong and 11 weak peel-offs, 3 body cracks and 14 plating separations against 1 strong peel-off and 1 body crack at ≥5 mm for the example (Samsung patent, [us12444538]).

**Thermal cycling**
- Soft termination slows shear-strength decay under −55/+165 °C temperature cycling compared with standard termination (KEMET, [prymak-carts-2009]).

**Humidity**
- 85 °C/85 % RH exposure for 168 h followed by reflow (~245 °C peak) delaminated the Cu-epoxy/Cu interface in all 50 conditioned 0402 Cu-epoxy soft-termination MLCCs, while reflow-only controls stayed intact (single study, structural evidence only by 3D X-ray and FESEM/EDX/FIB, no electrical data reported, [mukhtar-jt-2026]).
- In the same study the Cu-epoxy/Ni interface stayed intact, and the authors attribute the weaker Cu-epoxy/Cu interface to Cu surface oxidation, which is their interpretation ([mukhtar-jt-2026]). Ag-migration and the Ag→Cu-epoxy shift are on [[humidity-reliability-mlcc]].

**ESL**
- TDK describes its bottom-only resin design (CNC series) as giving lower parasitic resistance and inductance, but names no baseline and gives no values (vendor marketing, [digikey-tdk-cnc]).

**Thickness ranges**

| Parameter | Value | Source |
|---|---|---|
| Resin layer tb | < 80 µm (pref. ≤ 70; claims 40–55) | [us11107633] |
| Resin layer | 50–150 µm centre; 15–60 µm other directions | [us11763988] |
| Resin adhesion layer | ≤ 9 µm | [us12444538] |
| Polymer termination (fired Ag + polymer) | ≥ 0.003 in = 76.2 µm (derived) | [vishay-tn0029] |
| Filler | 35–75 vol% (pref. 40–60), 0.5–20 µm | [us11763988] |

> [!warning] Contradiction: resin cure / heat-treatment temperature
> SEMCO cures the conductive resin below 300 °C, typically 150–200 °C [us9336952]; Murata heat-treats its conductive-resin layer at about 250–550 °C [us11763988]. KEMET's TGA shows epoxy microstructure degradation above 250 °C for more than 20 min, and none at ≤150 °C [prymak-carts-2009]. The resin chemistries probably differ; unresolved.

**Open questions (not confirmed; do not cite as fact)**
- Soft vs standard termination ESL, measured: no source compares them; [us11107633] (full text) and the part of [us11763988] read do not mention ESL.
- A ~60 % lower impedance/ESR for TDK CNA vs conventional soft termination (3216 10 µF) is from a search snippet of a TDK slide that could not be fetched.
- Ag or Cu filler loading → flex or humidity, as data; cure temperature/time → flex, ESR or adhesion; resin thickness or filler loading → moisture uptake: not found.

## Implications for the simulator

Soft termination is a **recipe-level toggle** that affects the strain-coupled contribution to the [[ac-voltage-coefficient-mlcc|AC voltage coefficient]] and indirectly the [[tcc-ac-coupling|TCC × AC]] curve. The chip-sim simulator should expose a `termination = soft | standard` parameter; setting `soft` suppresses the piezo-electrostriction contribution to `f_AC`.

## Cross-references

- [[mlcc-acoustic-noise]] — primary motivation
- [[failure-modes-mlcc]] — flex-crack mitigation
- [[us-8713770-kemet-flex-crack-voids]] — sibling technology (different KEMET patent path)
- [[ac-voltage-coefficient-mlcc]] — second-order effect
- [[piezoelectricity-batio3]], [[electrostriction]] — root mechanisms
- [[board-flex-cracking-mlcc]] — measured flex capability, standard vs soft
- [[humidity-reliability-mlcc]] — Ag-epoxy migration caveat; Cu-epoxy shift
- [[solder-joint-thermal-cycling-mlcc]]

## References

- [[covaci-gontean-2022-singing-mlcc]]
- [[gap-04-termination-plating-research-notes]] — conductive-resin thickness, filler, adhesion, humidity and flex data (2026-12-09)
