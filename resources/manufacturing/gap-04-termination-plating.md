# Gap 04: Termination Paste, Termination Firing, Soft Termination, Barrel Plating, Band Geometry, Termination Defect Detection
_Collected: 2026-12-09 · raw research notes (immutable source material)_

Scope: evidence for cause→effect directions that the KG lacks in the external-electrode area. Six gap questions: (1) Cu paste composition → fired film properties; (2) termination firing conditions → density, oxidation, Cu–Ni diffusion, cracking; (3) soft (conductive-resin) termination parameters → flex, ESR, humidity, adhesion, and ESL; (4) barrel plating → thickness, hydrogen/IR, solderability, whiskers, leaching, plating creep; (5) band width / termination thickness → ESL, joint strength, tombstoning, flex-crack location; (6) tests that detect termination and plating defects. Complements `60-termination-and-plating.md` and `eq-09-termination-plating.md` (their keys are reused, not repeated). For this note, [us4517155], [us8941971] and [us7083744] were re-read for verbatim quotes and table columns.

Reading notes:
- Patents were read on Google Patents via WebFetch, which truncates at about 100k characters. Truncation is marked "partial".
- Google Patents pages carry no paragraph numbers, so locations are section names, examples and tables.
- **Patent examples are inventor embodiments, not production data.** Vendor marketing claims are marked as such.
- Quotes are verbatim and ≤ 40 words. Unit conversions and arithmetic are marked "derived".

## Sources
| key | title | publisher/authors | year | tier | URL | access |
|---|---|---|---|---|---|---|
| [us7147804] | Terminal electrode compositions for multilayer ceramic capacitors | DuPont (Hayakawa, Konno, Matsuno) | 2006 (prio. 2003) | T4 | https://patents.google.com/patent/US7147804 | full text |
| [us5363271] | Thermal shock cracking resistant MLCC termination compositions | DuPont (J. G. Pepin) | 1994 | T4 | https://patents.google.com/patent/US5363271 | full text |
| [us6982864] | Copper termination inks containing lead free and cadmium free glasses for capacitors | Ferro (Sridharan, Kumar, Khadilkar) | 2006 | T4 | https://patents.google.com/patent/US6982864 | partial (100k of 137k chars) |
| [us9842698] | Multilayer ceramic capacitor and manufacturing method therefor | Murata (T. Kisumi) | 2017 (prio. 2013) | T4 | https://patents.google.com/patent/US9842698 | full text |
| [us9892854] | Multilayer ceramic capacitor and method for manufacturing the same (Cu–Ni mutual diffusion layer) | Murata (Nishisaka, Saito) | 2018 (prio. 2015) | T4 | https://patents.google.com/patent/US9892854 | partial (100k of 106k) |
| [us11322302] | Multilayer electronic component (Cu diffusion → radiating cracks) | Samsung Electro-Mechanics | 2022 (prio. 2019) | T4 | https://patents.google.com/patent/US11322302B2/en | partial (100k of 111k) |
| [us10510496] | Multilayer ceramic capacitor and method for making (Ni diffusion in base layer, H path) | Murata (Kimura, Nishisaka) | 2019 (prio. 2015) | T4 | https://patents.google.com/patent/US10510496B2/en | full text (two reads) |
| [us11107633] | Ceramic electronic component with electrode layer and conductive resin layer | Samsung Electro-Mechanics | 2021 (prio. 2018) | T4 | https://patents.google.com/patent/US11107633B2/en | full text |
| [us11763988] | Multilayer ceramic capacitor (conductive resin layer, filler contact) | Murata (Y. Nomura) | 2023 (prio. 2020) | T4 | https://patents.google.com/patent/US11763988B2/en | partial (100k of 186k; examples not reached) |
| [us12444538] | Multilayer electronic component with resin layer and conductive resin layer | Samsung Electro-Mechanics | 2025 (prio. 2022) | T4 | https://patents.google.com/patent/US12444538B2/en | partial (100k of 147k) |
| [us10529491] | Multilayer ceramic electronic component (band length, corner radius, flex) | Samsung Electro-Mechanics (M. H. Kim) | 2020 (prio. 2018) | T4 | https://patents.google.com/patent/US10529491 | full text |
| [us9633793] | Multilayer ceramic capacitor (hydrogen-holding metals) | Murata (Nishisaka, Saito, Ogawa) | 2017 (prio. 2014) | T4 | https://patents.google.com/patent/US9633793 | partial (100k of 110k) |
| [us12424387] | Multilayer ceramic capacitor (first Ni film thickness vs hydrogen) | Taiyo Yuden (T. Sakai) | 2025 (prio. 2022) | T4 | https://patents.google.com/patent/US12424387B2/en | partial (100k of 102k) |
| [us10290424] | Multilayer ceramic capacitor (Mo-containing co-fired ground layer) | Taiyo Yuden | 2019 (prio. 2016) | T4 | https://patents.google.com/patent/US10290424B2/en | full text |
| [us11810726] | Multilayer ceramic capacitor (NiSn4 needles releasing plating H) | Murata (M. Itogawa) | 2023 (prio. 2020) | T4 | https://patents.google.com/patent/US11810726B2/en | partial (100k of 209k) |
| [us7765661] | Method for manufacturing ceramic electronic component and plating bath | Murata (Motoki et al.) | 2010 (prio. 2006) | T4 | https://patents.google.com/patent/US7765661B2/en | full text |
| [us7813104] | Ceramic element (SiO₂ layer vs plating spread; varistor, not MLCC) | TDK | 2010 (prio. 2008) | T4 | https://patents.google.com/patent/US7813104B2/en | full text |
| [us11264176] | Multilayer ceramic capacitor (LICC band BW/L, SW/W) | Samsung Electro-Mechanics (Kim, Sim) | 2022 (prio. 2020) | T4 | https://patents.google.com/patent/US11264176B2/en | full text |
| [us9583267] | Multilayer ceramic capacitor and board (3-terminal, lead spacing vs ESL) | Samsung Electro-Mechanics | 2017 (prio. 2013) | T4 | https://patents.google.com/patent/US9583267B2/en | partial (100k of 119k) |
| [us10026550] | Multilayer ceramic capacitor and board (vertical lead-out, ESL table) | Samsung Electro-Mechanics | 2018 (prio. 2015) | T4 | https://patents.google.com/patent/US10026550B2/en | full text |
| [us10199170] | Multilayer ceramic capacitor (LW-reversed, tombstone) | Taiyo Yuden | 2019 (prio. 2016) | T4 | https://patents.google.com/patent/US10199170B2/en | partial (100k of 117k) |
| [us12125643] | Multilayer electronic component (dummy electrodes; checked for band statements) | Samsung Electro-Mechanics | 2024 (prio. 2021) | T4 | https://patents.google.com/patent/US12125643B2/en | partial; null result for band length |
| [us11515093] | MLCC and mounting structure (Ni plating 0.1–0.3 A/dm², Pd for conductive adhesive) | Murata (T. Kojima) | 2022 (prio. 2020) | T4 | https://patents.google.com/patent/US11515093B2/en | partial (100k of 180k) |
| [us20130135788] | Pre-grant publication of US8941971 (read to resolve Table 1 columns) | Samsung Electro-Mechanics | 2013 | T4 | https://patents.google.com/patent/US20130135788A1/en | partial (100k of 114k) |
| [us4517155] [us8941971] [us7083744] | re-read (see `60-termination-and-plating.md`) | — | — | T4 | see 60-notes | full text |
| [prymak-carts-2009] | Flexible Termination – Reliability in Stringent Environments | KEMET (J. Prymak et al.), CARTS USA 2009 | 2009 | T3 | https://smtnet.com/library/files/upload/Flexible_Termination_ Reliability_in_Stringent_Environments.pdf | full text (PDF → text) |
| [mukhtar-jt-2026] | Evaluating the role of conductive epoxy composite layer in MLCCs under environmental and thermal stresses | Mukhtar, Zain, Ahmad, Abu Bakar, Ramli; Jurnal Teknologi 88:5, 1019–1027, doi 10.11113/jurnalteknologi.v88.25216 | 2026 | T3 | https://journals.utm.my/jurnalteknologi/article/download/25216/9206/112583 | full text (PDF → text) |
| [panashchenko-ectc-2009] | Examination of Nickel Underlayer as a Tin Whisker Mitigator | L. Panashchenko, M. Osterman (CALCE), ECTC 2009 | 2009 | T3 | https://nepp.nasa.gov/whisker./reference/tech_papers/2009-panashchenko-nickel-underlayer-vs-tin-whiskers-paper.pdf | full text (PDF → text); **Cu-alloy coupons, not MLCC** |
| [vishay-tn0029] | Vishay Vitramon MLCC End Termination, Tech Note TN-0029, doc 45063 | Vishay (Kan, Makarov, Wächter) | rev. 2025-08-11 | T1 | https://www.vishay.com/docs/45063/tn0029.pdf | full text (PDF → text) |
| [tdk-cn-2018] | Soft-termination MLCCs with low ESR (CN series) | TDK Electronics tech library | 2018-04-17 | T6 | https://www.tdk-electronics.tdk.com/en/374108/tech-library/articles/products-technologies/products-technologies/soft-termination-mlccs-with-low-esr/2237758 | full text |
| [tdk-cn-2021] | TDK expands MLCC lineup with new low-resistance soft termination | TDK Electronics tech library | 2021-09-14 | T6 | https://www.tdk-electronics.tdk.com/en/374108/tech-library/articles/products-technologies/products-technologies/tdk-expands-mlcc-lineup-with-new-low-resistance-soft-termination/3021044 | full text |
| [digikey-tdk-cnc] | CNC Series: Low Resistance Soft Termination MLCC (product highlight) | Digi-Key / TDK | 2019-10-28 | T6 | https://www.digikey.com/en/product-highlight/t/tdk/cnc-series-low-resistance-soft-termination-mlcc | full text |
| [mouser-tdk-soft-2025] | Soft termination products for reliable vehicle electronics | TDK via Mouser Resources | 2025-07-09 | T6 | https://resources.mouser.com/automotive/soft-termination-products-for-reliable-vehicle-electronics | full text |
| [aec-q200-rev-e-2023] | AEC-Q200 Rev E (local notes) | AEC | 2023 | T2 | local: `resources/design-rules/aec-q200-rev-e-2023.md` | local |
| [kumar-apec-2002] | A Development Methodology for Copper End Termination Paste — Part 1: Origin of Green Defects; Active and Passive Electronic Components 25(2) 169–179, doi 10.1080/08827510212348 | U. Kumar | 2002 | T3 | (DOAJ record) | snippet only (DOAJ 403) |
| blocked | TDK tech note 16651; TDK flex-crack solution guide; TDK press 2018-04-17 (tdk.com); TDK 2019 auto-show slides (aee19-auto-05-03) | TDK | — | T6 | product.tdk.com / tdk.com | blocked (403) |
| blocked | Clemson CVEL EPEP07-095 (MLCC inductance vs geometry) | Clemson | 2007 | T3 | https://cecas.clemson.edu/cvel/pdf/EPEP07-095.pdf | blocked (TLS certificate error) |
| blocked | Multicomp nickel-barrier technology data (manualmachine mirror); USPTO ppubs PDFs | — | — | T1/T4 | manualmachine.com; image-ppubs.uspto.gov | blocked (403) |

Search-snippet-only leads (marked "(snippet)" where used; never the only basis for a direction): US9978521 (plating extension → short), US6294747 (visual inspection machine), US9019690 (silicone-rubber/epoxy resin paste), US10930438 (side-electrode E/B ratio for ESL), TDK FAQ capacitors-0066 (Ni barrier against solder-heat leaching).

## Findings by gap

### Q1. Cu termination paste composition → fired film

**Frit content**
- [us7147804] Detailed Description: paste frit is "5 to 20 wt % and preferably 7–15 wt %".
  - Below 5 wt% the film is not dense enough to block plating solution, and adhesion to the chip is poor.
  - Quote: "at a glass frit content of more than 20 wt %, glass components rise to the surface of the fired film". The text ties this to plating adhesion.
  - Conditions: Cu/borosilicate (SrO-BaO) paste, N₂ firing at <800 °C (example 750 °C).
- [us7083744] Detailed Description (re-read).
  - Too little: "a fired film having sufficient density to serve as a barrier to the plating solution cannot be obtained".
  - Too much: "the addition of too much glass frit causes glass components to rise to the surface of the fired film".
- [us5363271] Detailed Description items 7–8. This is an **Ag** paste, air-fired, peak 810 °C, frit 1–10 wt% (pref. 1–3).
  - Too little frit: "not enough of the phase at the reaction interface will form".
  - Too much frit: the frit–dielectric reaction becomes so large "that excessive stresses will build". The stress can be relieved by a crack between termination and body, which lowers adhesion and admits plating solution.
- [us8941971] Table 1 (fired glass/Cu ratio, 2012 chips; header order confirmed from [us20130135788]: connectivity /100 | defective plating /200 | defective chip bonding /10000 | high-temp IR /40):

  | Glass/Cu | Connectivity | Plating | Chip bonding | High-temp IR |
  |---|---|---|---|---|
  | 0.3 | 0/100 | 0/200 | 2/10000 | 2/40 |
  | 0.4 | 0 | 0 | 0 | 0 |
  | 0.7 | 0 | 0 | 0 | 0 |
  | 1.0 | 0 | 0 | 0 | 0 |
  | 2.0 | 0 | 0 | 0 | 0 |
  | 2.1 | 8/100 | 6/200 | 726/10000 | 0/40 |

  - Text for ratio 2.1 [us20130135788]: "connectivity between the ceramic main body and the external electrodes, plating, and chip bonding were defective". The same sentence also says the high-temp IR test had defects, although the IR cell reads 0/40 (inconsistency inside the source).
  - Too much glass: "an increase in defective non-plating due to glass elution".
- [us8941971] Table 3 (glass area at mid-thickness): 20 % → IR 8/40; 25–30 % → 2/40; 35–80 % → 0; 85 % → plating 8/2000 and capacity contact 2/200; 90 % → plating 184/2000 and capacity contact 136/200.

Direction lines:
- Direction: STATED — frit content ↑ (from too low) → fired-film density / plating-solution barrier ↑ [us7147804][us7083744]. [verified 2026-12-09]
- Direction: STATED — frit content ↑ (above window) → glass rise/exudation to surface ↑ → plating adhesion ↓ / non-plating ↑ [us7147804][us7083744][us8941971]. [verified 2026-12-09]
- Direction: STATED + table — fired glass/Cu ratio: threshold behaviour, window 0.4–2.0. Above it, connectivity, plating and chip-bonding defects rise [us8941971 T1]. [verified 2026-12-09: column order re-read on US8941971B2 and US20130135788A1]
- Direction: STATED + table — glass area 35–80 % window. Below it IR (air-tightness) fails. Above it plating and capacitance-contact fail [us8941971 T3]. [verified 2026-12-09]
- Direction: STATED (Ag, air-fired) — frit content ↑ above optimum → interface reaction stress ↑ → termination/body cracking ↑ [us5363271]. [verified 2026-12-09]
- Direction: STATED — frit content ↓ below 5 wt% → adhesion ↓ [us7147804]. [verified 2026-12-09]

**Frit softening point**
- [us7147804] DTA softening point 530–650 °C (550–620 especially preferred).
  - Above 650 °C: "terminal electrodes having a dense structure cannot be achieved".
  - Too low: "the glass begins to flow before the bonding associated with alloying" with Ni, which forms a thin dielectric layer, i.e. poor Ni contact.
  - Table 2 ratings (5 = best) for comparative glasses CE1/CE2/CE5 with softening points 479/496/462 °C:
    - Ni bondability 1/2/3, against 4–5 for the invention glasses at 589–595 °C.
    - Blistering 1/2/4, against 5.
    - Composition also differs between rows, so the ratings do not isolate softening point.
- [us7083744]: "Too high a softening point inhibits sintering, whereas too low a softening point promotes sintering." Window 500–650 °C.
- [us5363271] (Ag, air-fired), dilatometric softening point ≥ ~400 °C.
  - Too low → bleed-out: "accumulation of the frit on the fired termination surface which renders the surface non-conductive and unplateable".
  - Upper limit 700 °C, pref. ≤600 °C, "lest the interface reactions become inadequate".
  - Table 1 crack rates on 1206 X7R, about 400 parts each, wave-soldered: CaO glasses (492, 501 °C) 0.00 %; Pb-borosilicate (512 °C) 0.48–0.51 %; ZnO glasses (451, 452 °C) 0.24–0.64 %; ZnO-rich glass 1.26 %. These are composition effects, not a clean softening-point trend.

Direction lines:
- Direction: STATED — softening point ↑ (above window) → termination density ↓ [us7147804][us7083744]. [verified 2026-12-09]
- Direction: STATED — softening point ↓ (below window) → glass bleed-out to surface ↑ → plateability ↓ [us5363271]. Also → glass flows ahead of Cu–Ni alloying → inner-electrode contact ↓ [us7147804]. [verified 2026-12-09; source says "internal electrode conductor", Ni is implied by its Ni-bondability test, not named in that sentence]
- Direction: NOT FOUND — softening point → plating-solution ingress, as a measured relation. [unverifiable: absence claim; the search was not repeated.]

**Glass composition / additives**
- [us7147804]:
  - Na₂O above 7 % raises the risk of TCE above the limit, and flow becomes excessive, causing blistering (Detailed Description, paraphrase).
  - BaO+SrO below 30 % gives "a very poor acid resistance". Acid weight loss that is too high means "the glass becomes too easily eroded by the plating process".
- [us7083744] Table 1, 5 = best (re-read): an oxide additive (SnO₂ 0.7–2, V₂O₅ 1.0, MoO₃ 1.4 wt%) holds the glass-rise rating at 775 °C at 4–5. With no oxide (Comp. 6) it drops to 2. At 11.4 wt% SnO₂ (Comp. 5): "at more than 10 wt %, the resistivity of the fired film rises" (resistivity rating 1).
- [us6982864]: glass B₂O₃/SiO₂ molar "ratio over 0.7 and preferably over 1.0 providing adequate or superior copper densification". Required Cu densification ≥ ~90 %.
- [us9842698] sample 11: glass with only 16 mol% BaO+SrO lost capacitance, attributed to "dissolution of the joint between the external electrode and the internal electrode" (paraphrase).

Direction lines:
- Direction: STATED — metal-oxide additive (≤ ~2 wt%) → glass rise at high firing T ↓. Additive >10 wt% → film resistivity ↑ [us7083744]. Threshold behaviour. [verified 2026-12-09]
- Direction: STATED — glass acid resistance ↓ → glass erosion in plating ↑ [us7147804]. [verified 2026-12-09]
- Direction: STATED — Na₂O >7 % → glass flow ↑ → blistering ↑ [us7147804]. [verified 2026-12-09]
- Direction: STATED — B₂O₃/SiO₂ ratio ↑ (to >0.7–1.0) → Cu densification ↑ [us6982864]. The source says it is "believed to play a role", so this is a weak statement. [verified 2026-12-09]

**Cu powder content and particle size**
- [us7147804]: total inorganic solids (Cu + glass) 55–85 wt% (pref. 65–76).
  - Below 55 %: "a dense terminal electrode cannot be formed".
  - Above 85 %, paste viscosity is out of range.
  - "Paste metal particles that are too large compromise the density of the terminal electrode." Same statement in [us7083744].
- [us9842698] Table 3, Cu powder size at 800 °C firing (2.0 × 1.2 × 1.2 mm chips):

  | Cu powder | Cu→Ni diffusion | Cracks | Result |
  |---|---|---|---|
  | 0.6 µm | 8 µm | yes | — |
  | 1.0 µm | 5 µm | no | pass |
  | 1.8 µm | 5 µm | no | pass |
  | 3.8 µm | 3 µm | no | pass |
  | 4.6 µm | 2 µm | — | "the contact is inadequate between the external electrode and the internal electrode" |

  - Preferred: "a Cu powder with an average particle size in the range of 1.0 to 3.8 μm".
- [us8941971] Table 2 (re-read), particle mix in parts by weight:
  - 100 % ≥1.0 µm → connectivity defects 12/100.
  - 100 % ≤0.3 µm → plating 3/200 and chip bonding 368/10000.
  - Mixes from 90/10 to 10/90 → 0 defects.
- [us10510496] Table 1: "Large" Cu powder → capacitance "Poor" (2 comparative examples). "Small" → "Good".

Direction lines:
- Direction: STATED + table — Cu particle size ↓ → Cu diffusion into inner Ni electrodes ↑ → radiating cracks ↑ (at 0.6 µm, 800 °C) [us9842698]. [verified 2026-12-09; source frames the cause as "believed"]
- Direction: STATED + table — Cu particle size ↑ → inner-electrode contact ↓, capacitance loss [us9842698][us8941971][us10510496]. Combined with the line above this is an optimum window: 1.0–3.8 µm [us9842698]. [verified 2026-12-09]
- Direction: STATED — Cu particle size too large → termination density ↓ [us7147804][us7083744]. [verified 2026-12-09]
- Direction: STATED — inorganic solids ↓ (<55 wt%) → density ↓ [us7147804]. [verified 2026-12-09]

**Adhesion and termination cracking**
- [us6982864] acceptance: peel strength "must be greater than 1.5 pounds" on 1206 (derived: 1.5 lbf × 4.448 N/lbf = 6.7 N). Glass gives adhesion: "glass plays a major role in providing adhesion to the capacitor body".
- Direction: STATED — glass → adhesion. Quantitative frit → peel strength: NOT FOUND, apart from the [us7147804] knife-cut ratings (2–4). [verified 2026-12-09]

### Q2. Termination firing (temperature, time, atmosphere, vehicle burnout)

**Peak temperature**
- [us9842698] Table 3 (Cu 3.8 µm paste, N₂, 2.0 × 1.2 × 1.2 mm):

  | Firing T | Cu→Ni diffusion | Interfacial glass | Cracks | Result |
  |---|---|---|---|---|
  | 650 °C | <1 µm | no | — | capacitance fail; moisture "—" in table, text says "unsatisfactory moisture resistance" |
  | 700 °C | 1 µm | — | — | pass |
  | 750 °C | 2 µm | — | — | pass |
  | 800 °C | 3 µm | — | — | pass |
  | 850 °C | 5 µm | — | — | pass |
  | 900 °C | 7 µm | — | yes | fail (cracks; moisture test passed) (corrected 2026-12-09: was "moisture fail"; Table 3 sample 6 marks capacitance and moisture ◯, determination X for crack C) |

  - At 650 °C the "glass insufficiently softened because of the lack of heat quantity".
  - At 900 °C: "with excessive diffusion of the Cu consisting the external electrodes". The stated failure is crack C, not moisture.
  - Preferred: "desirably adapted to fall within the range of 700 to 850° C".
  - Background: prior art at 600–670 °C "has the problem of insufficient degreasing". High temperature also risks "eluting the internal electrodes into glass".
- [us9892854] baking temperature "preferably not lower than about 700° C. and not higher than about 900° C." Background: Cu–Ni diffusion "may cause expansion of the internal electrodes", which can crack the body, and lowering the baking temperature to limit diffusion hurt joint reliability (paraphrase).
  - Table 2, internal-side Cu–Ni diffusion layer thickness:

    | Layer | Cracks | Zero-Ω discharge defects |
    |---|---|---|
    | 0.2 µm | 0 | 4/20 |
    | 0.5, 3, 5 µm | 0 | 0 |
    | 7 µm | 7/20 areas | 0 |

  - Table 1, external-side diffusion ratio:
    - ≤1 % → zero-Ω defects 3/20.
    - 2.5–33.3 % → 0/20.
    - 44.6 % → high-temp load 14/20; 50 % → 10/20.
- [us11322302] Background: "copper (Cu) diffuses toward the internal electrode during firing of the external electrode", which "causes an increase in the short rate". Detailed Description: "the diffusion coefficient of copper (Cu) at 750° C. is about 100 times larger than that of nickel (Ni)". Linked to dielectric ≤0.41 µm and parts ≤0402 (0.4 × 0.2 mm).
  - Inner-electrode Cu doping lowered the electrode end/centre thickness ratio and the short rate: 0 wt% Cu → 1.56 and 30 %; 5 % → 1.42 and 28 %; 10 % → 1.33 and 20 %; 15 % → 1.21 and 15 %; 20 % → 1.12 and 11 %.
  - The source's own text calls Ex. 3–4 ">10.0 wt%" (internal inconsistency).
- [us8941971]: "fired at the temperature of 750° C. or lower so as to prevent connection defects". This is tied to its fine-particle (≤0.3 µm) fraction: a Cu–Ni alloy forms before the glass softens (paraphrase).
- [us6982864]:
  - Typical firing is "from about 750° C. to about 900° C." Example optimum windows are 790–825 °C (Table 3).
  - The window is 10 °C below the temperature where glassing appears and 10 °C above minimum densification: "If glassing is evident at 820° C. and not 810° C., then 810° C. is the upper limit". The defect is described as: "no glass beads or blisters". Window width: "about 10° C. to about 30° C."
- [us10510496]: base-layer peak "preferably about 700° C. or higher and about 900° C. or lower".
- [kumar-apec-2002] (snippet): Cu termination processable at 800–825 °C.

Direction lines:
- Direction: STATED + table — firing T ↑ → Cu→Ni interdiffusion depth ↑, monotonic over 650–900 °C [us9842698 T3]. [verified 2026-12-09]
- Direction: STATED + table — interdiffusion ↑ beyond a threshold → inner-electrode expansion → body cracks ↑ [us9842698][us9892854][us11322302]. Thresholds: 7 µm at 900 °C [us9842698]; internal-side layer >5 µm [us9892854]. [verified 2026-12-09]
- Direction: STATED + table — interdiffusion too small → contact failure (capacitance / zero-Ω defects) [us9842698 650 °C][us9892854 0.2 µm]. Optimum window: firing 700–850 °C [us9842698], 700–900 °C [us9892854][us10510496]; internal diffusion layer 0.5–5 µm [us9892854]. [verified 2026-12-09]
- Direction: STATED — firing T ↑ → densification ↑. Lower window limit = densification ≥90 % [us6982864]. [verified 2026-12-09]
- Direction: STATED — firing T ↑ (above window) → glassing/blistering ↑. Upper window limit [us6982864]. Also glass rise at 775 °C without oxide [us7083744]. [verified 2026-12-09]
- Direction: STATED — firing T too low → insufficient degreasing (vehicle burnout), glass not softened [us9842698]. [verified 2026-12-09; "insufficient degreasing" is said of prior-art firing at 600–670 °C]
- Direction: STATED — external-side Cu–Ni diffusion ratio ↑ above ~33 % → high-temperature load (IR) failures ↑ [us9892854 T1]. The patent does not state the mechanism. [verified 2026-12-09]
- Direction: NOT FOUND — firing time (dwell) → any property, as a stated direction. Only ranges: 15–70 min [us4517155]; 5–6 min for Ag/Pt [eq-09]. [unverifiable: absence claim; the search was not repeated. Supporting fact checked: 15–70 min in [us4517155].]
- Direction: NOT FOUND — firing thermal profile (ramp, cooling) → chip cracking by thermal stress. The cracks above are attributed to Cu diffusion, not thermal shock. [unverifiable: absence claim; the search was not repeated.]

**Atmosphere (O₂ / PO₂) and burnout**
- [us4517155] (re-read):
  - Burnout O₂ is needed "to protect the ceramic dielectric from chemical reduction of its constituent oxides by the gaseous decomposition products".
  - Bi and Cd oxides "have been found to be particularly susceptible to reduction under firing in nitrogen atmosphere".
  - Too much O₂: "Higher partial pressures of oxygen which lead to oxidation of the copper constituent", "resulting in increaseed [sic] resistivity and poor solderability".
  - Drying above ~120 °C: "the copper film has a tendency to oxidize, producing dark colored copper-terminated parts".
  - Table C vs Table D (X7R):
    - N₂ with <10 ppm O₂: IR at 25 °C of 28 and 9 GΩ, "Reduced, Dark Color".
    - Controlled O₂ (corrected 2026-12-09: was "30–180 ppm per description"; Table D firing O₂ was 50–70 ppm, burnout 80–150 ppm): 110–130 GΩ, peel 1.14–1.79 (unit not labelled in Tables C/D; lb_f in Table B), "Good".
    - Caveat: Tables C and D are different lots. The air-fired Ag X7R control reads 93 GΩ in Table C and 130 GΩ in Table D, so part of the C/D gap may be lot-to-lot.
    - NPO: 30 GΩ against 190–200 GΩ.
- [us10510496]: water added "in the later stage of the period during which the peak temperature is maintained" (1–6 cc/min). Table 1 (small Cu powder):

  | Water addition | Ni diffusion ratio (centre / outermost) | Moisture resistance |
  |---|---|---|
  | high | 38 % / 28 % | excellent |
  | medium | 54 % / 48 % | excellent |
  | low | 59 % / 55 % | good |
  | none | 64 % / 66 % | poor |

  - Mechanism: "hydrogen ions are introduced into the multilayer body through Ni diffused in the base layers".
- [us12424387]: heat treatment of the metal film before the second Ni film at 450–800 °C, 5–30 min, O₂ ≤ 30 ppm.

Direction lines:
- Direction: STATED + table (derived ratio) — O₂ too low (<10 ppm) in firing → dielectric/glass reduction → IR ↓ (X7R about 9–28 GΩ vs 110–130 GΩ: roughly 4–14× lower, derived) [us4517155 T-C/T-D]. [corrected 2026-12-09: arithmetic checks (110/28 = 3.9×, 130/9 = 14.4×); Table D O₂ was 50–70 ppm firing, and the Ag control also differs between tables (93 vs 130 GΩ), so the ratio is not a clean atmosphere effect]
- Direction: STATED — O₂ too high → Cu oxidation ↑ → resistivity ↑, solderability ↓ [us4517155]. Optimum window 30–180 ppm (pref. 40–80) [us4517155, from 60-notes]. [verified 2026-12-09; the oxidation sentence refers to the burn-out stage]
- Direction: STATED — drying T >120 °C → Cu film oxidation (dark parts) [us4517155]. [verified 2026-12-09]
- Direction: STATED + table — water (humidity) added at peak → Ni diffusion into the Cu base layer ↓ → moisture-load IR ↑ [us10510496]. [verified 2026-12-09]
- Direction: NOT FOUND — atmosphere → blistering. Blistering is tied only to glass chemistry and over-temperature [us7147804][us6982864]. [unverifiable: absence claim; the search was not repeated. Supporting facts checked in [us7147804][us6982864].]

### Q3. Soft (conductive-resin) termination

**Structure**
- [prymak-carts-2009] Purpose: the epoxy layer is there "to allow a break to occur in the termination and not in the ceramic". Conductive epoxy is "a conductive flake laden epoxy" applied after the fired Cu and before Ni/Sn.
- [tdk-cn-2021]: resin "between the two layers of plating" (TDK's wording). [mouser-tdk-soft-2025]: "between the Cu and Ni layers".

**Resin thickness → flex and ESR**
- [us11107633] Table 1. ta = base electrode, tb = resin. ESR pass ≤28.5 mΩ. Flex: "a distance to a central portion at which pressure is applied when the substrate is bent was set to 6 mm" (corrected 2026-12-09: was "board pushed 6 mm"; the source wording does not clearly say deflection).
  - 1.5 × 0.78 mm chip:
    - ta 10 / tb 5 µm → flex NG.
    - All tested combinations with ta+tb ≥35 µm → flex OK and ESR OK (tb up to 55 µm). Sums between 15 and 35 µm were not tested.
  - 3.3 × 2.5 mm chip:
    - ta 20 / tb 20 → flex NG.
    - tb 80 or 110 µm → ESR NG for every ta (20, 50, 80).
    - tb 20–50 µm with ta ≥20 µm (sum ≥70 µm) → both OK.
  - Text: a thicker resin layer means "equivalent series resistance (ESR) may become significantly high". tb <80 µm, "more desirable ... 70 μm or less". Claims 40–55 µm.
  - Background: "a conductive resin layer has high resistance".
  - Below (ta+tb)/L×50 = 1 the thickness "may be insufficient to absorb stress, which may lead to degradation of flexural strength" (corrected 2026-12-09: was "Flex needs ... ≥1" and the quote dropped "may be"; the ratio only reproduces with L in mm and thicknesses in µm. A second criterion (ta+tb)/W×100 ≥2 is also given).
- [us12444538]: first resin layer T1 "may be, for example, 9 μm or less". A conductive resin with many metal particles lowers adhesion to the body (paraphrase), so a separate resin layer secures adhesion. Bending test to 6 mm, 60 chips each:
  - Comparative: 3 strong peel-offs, 11 weak peel-offs, 3 body cracks, 14 plating separations.
  - Example: 1 strong peel-off and 1 body crack at ≥5 mm.
- [us11763988]: resin layer about 50–150 µm in the centre (length direction) and 15–60 µm in the other directions.
- [vishay-tn0029] p. 2 table, polymer termination (codes B, W): thick-film end-termination thickness "0.003 min." in. Derived: 0.003 in × 25.4 mm/in = 76.2 µm, against 0.001 in = 25.4 µm for plain fired Ag.

Direction lines:
- Direction: STATED + table — resin layer thickness ↑ → ESR ↑, threshold: tb ≥80 µm fails 28.5 mΩ on a 3.3 × 2.5 mm chip [us11107633]. [verified 2026-12-09; the source describes a threshold at 80 µm, not a continuous trend]
- Direction: STATED + table — total electrode+resin thickness ↑ (relative to L, W) → flex capability ↑, threshold: (ta+tb)/L×50 ≥1 [us11107633]. [verified 2026-12-09; source hedges with "may"]
- Direction: STATED — full-coverage resin → ESR ↑. Quote: "Conventional designs that coat the electrodes completely with resin, however, lead to higher ESR and losses" [tdk-cn-2018]. Also "soft termination has a slightly higher terminal electrode resistance" [tdk-cn-2021]. [verified 2026-12-09]

**Filler loading, contact, cure**
- [us11763988]:
  - Background: "when the contact probability of the conductive fillers is low, equivalent series resistance (ESR) becomes high".
  - Filler covered by resin at the surface means "plating hardly deposits on the covered portion".
  - Filler 35–75 vol% (pref. 40–60); filler size 0.5–20 µm.
  - Heat treatment "at a temperature of about 250° C. or higher and about 550° C. or lower".
- [us11107633]: filler Cu, Ag, Ni or alloys. No loading given.
- [us9336952] (60-notes): cure <300 °C, typically 150–200 °C.
- [prymak-carts-2009] Fig. 4 (TGA): above "250°C, for timeframes > 20 minutes, can lead to a degradation of the microstructure". ≤150 °C causes no degradation.

Direction lines:
- Direction: STATED — filler contact probability ↓ → ESR ↑ [us11763988]. [verified 2026-12-09]
- Direction: STATED — resin-covered filler at the surface → plating deposition ↓ [us11763988]. [verified 2026-12-09]
- Direction: NOT FOUND — Ag (or Cu) filler loading → flex capability or humidity reliability, as data. [unverifiable: absence claim; the search was not repeated.]
- Direction: NOT FOUND — cure temperature/time → flex, ESR or adhesion. Only ranges and the TGA degradation limit are available. [unverifiable: absence claim; the search was not repeated.]

**Moisture / humidity**
- [mukhtar-jt-2026], 0402, Cu-epoxy soft termination, MSL 1. 50 parts at 85 °C/85 % RH for 168 h, then reflow (peak about 245 °C). Inspection by 3D X-ray, FESEM, EDX and FIB.
  - "All 50 conditioned MLCC samples tested in this study consistently exhibited similar defects, with delamination at the Cu-epoxy/Cu interface being the most prominent failure mode."
  - Control parts (reflow only, no humidity) stayed intact.
  - Conclusion: "moisture acts as the primary driver of interfacial weakening, while thermal cycling accelerates the propagation".
  - The Cu-epoxy/Ni interface stayed intact. The authors attribute this to Cu surface oxidation, which is their interpretation.
  - The text reports no electrical measurement, although the abstract says "compromising ... electrical performance".
- Ag-epoxy migration / Cu-epoxy switch: already in `dr-03` [semco-dew-2024][brock-umd-2009]. Not repeated here.

Direction lines:
- Direction: STATED — humidity exposure (85/85, 168 h) of Cu-epoxy → moisture uptake in the epoxy → Cu-epoxy/Cu interface delamination on reflow [mukhtar-jt-2026]. Single study, n = 50, structural evidence only. [verified 2026-12-09]
- Direction: NOT FOUND — resin thickness or filler loading → moisture uptake. [unverifiable: absence claim; the search was not repeated.]

**ESR stability and flex**
- [prymak-carts-2009]:
  - Fig. 3, 1206 X7R 1 µF before and after 1000 h at 125 °C: "There is no increase in ESR attributable to the insertion of the conductive epoxy in the termination layers." The comparison is before vs after the life test, not standard vs flex termination.
  - Flex: 2225 2.2 µF, first crack 2.25 mm (standard) vs 8.20 mm (flexible). Already in `dr-04`.
  - Repeated 3 mm flexes (Table 1): standard 80–90 % failures regardless of the number of cycles; flexible essentially none. The text says "the group tested at 10 mm showed a failure", probably 10 cycles.
  - Shear strength decays with −55/165 °C cycling, "but the decay is faster with the standard terminations" (Fig. 11).

Direction lines:
- Direction: STATED — soft termination → shear-strength decay under temperature cycling slower than standard [prymak-carts-2009]. [verified 2026-12-09]

**ESL (asked explicitly)**
- [digikey-tdk-cnc]: resin "applied to the bottom side of the MLCC only". The design "greatly improves electrical performance by providing lower parasitic resistance and inductance". Feature list: "Low ESR and low ESL". No numbers.
- Search snippets (TDK 2019 slide, blocked) give about 60 % lower impedance/ESR for CNA vs conventional soft termination on 3216 10 µF. **Snippet only; the slide could not be fetched.**
- Direction: STATED (qualitative, vendor marketing) — bottom-only resin → lower parasitic resistance and inductance [digikey-tdk-cnc]. Comparator INFERRED: the page names no baseline. No measured values. [corrected 2026-12-09: was "has lower ESL than conventional full-coverage soft termination"; quotes verified, but "than conventional full-coverage soft termination" is not on the page]
- Direction: NOT FOUND — soft termination vs standard termination → ESL. No source compares them. [us11107633] and [us11763988] do not mention ESL. [verified 2026-12-09 for [us11107633] (full text) and the first 100k characters of [us11763988]]

**Adhesion**
- Direction: STATED — conductive resin with high metal content → adhesion to the body ↓, so a separate thin resin layer is added [us12444538]. [verified 2026-12-09]
- Direction: STATED (authors' mechanism) — Cu-epoxy/Cu interface is weaker than Cu-epoxy/Ni after humidity [mukhtar-jt-2026]. [verified 2026-12-09]

### Q4. Barrel plating

**Bath and current density → thickness**
- [us7765661] examples, Cu-terminated MLCC (the main text says "Copper paste"; a summary bullet in the same document says nickel paste, an internal inconsistency):
  - Ni barrel "at an electric current density at cathode of 0.2 A/dm2".
  - Sn barrel at 0.05 A/dm²; "Tin films having an average thickness in the range of 2.5 to 3.0 μm were formed". Time and temperature are not stated.
  - Bath: Sn²⁺ 0.03–0.51 mol/L, sulfate 0.005–0.31 mol/L, B/A <1, pH 6.1–10.5 (pref. 6.1–7.5).
- Earlier sources (eq-09): [us6358390] Ni citrate pH 7.0 at 60 °C, 0.5 → 2.0 A/dm² for 1 h → ~3 µm; Sn 0.25 A/dm² for 1 h → ~4 µm. [us6558524] Sn 0.1 A/dm² for 60 min → 2.37–2.56 µm.
- Derived (Faraday, 100 % efficiency, dense metal): 1 A·h/dm² deposits about 12.3 µm Ni (58.69 g/mol, n = 2, 8.9 g/cm³) or about 30 µm Sn (118.71 g/mol, n = 2, 7.29 g/cm³).
  - [us6358390] Ni charge with a linear ramp ("gradually increased so as to be 2.0 A/dm2 after an elapse of 10 minutes") ≈ 1.25 × 1/6 h + 2.0 × 5/6 h = 1.875 A·h/dm² → ~23 µm theoretical vs ~3 µm reported (corrected 2026-12-09: was "0.5 × 1/6 h + 2.0 × 5/6 h = 1.75 A·h/dm² → ~21.5 µm", which treats the ramp as a step; conclusion unchanged).
  - [us6358390] Sn 0.25 A·h/dm² → ~7.6 µm theoretical vs ~4 µm.
  - [us6558524] Sn 0.10 A·h/dm² → ~3.0 µm theoretical vs 2.4–2.6 µm.
  - So the nominal barrel "current density" cannot be read as a chip-surface deposition rate. The reference area (chips, media, or barrel) and the current efficiency are not stated. This is my arithmetic, not a source claim.

Direction lines:
- Direction: INFERRED (Faraday's law, not stated by any MLCC source) — charge (current × time) ↑ → plating thickness ↑. No MLCC source gives a thickness-vs-current-density or thickness-vs-time series. [verified 2026-12-09: Faraday constants re-computed (12.3 µm Ni, 30.4 µm Sn per A·h/dm²); source inputs re-read in [us6358390] and [us6558524]]
- Direction: NOT FOUND — barrel current density → plating thickness uniformity or grain structure in MLCCs. [us11515093] gives 0.1–0.3 A/dm² for a growth-inhibited Ni, but in a Pd/conductive-adhesive context with no out-of-range data. [unverifiable: absence claim; the search was not repeated. Supporting fact checked: 0.1–0.3 A/dm² and Pd outer layer in [us11515093].]

**Bath pH / chemistry → solderability, ceramic attack**
- [us7765661]:
  - "a pH of less than 6.1 results in poor solderability of a tin-plated electrode". Data (bath X): pH 5.0 → 102/1000 solderability defects; pH 6.0 → 26/1000; pH 6.1–10.5 → mostly 0/1000. Bath Y: pH 5.0 → 220/1000; pH 6.0 → 31/1000 (corrected 2026-12-09: was "pH 6.1–10.5 → 0/1000"; samples 16 and 34 at pH 6.5 read 5/1000 and 4/1000 in the extracted table).
  - pH >10.5 → "precipitation of tin ions in the plating bath".
  - Sulfamic or alkanesulfonate baths "may cause elution of barium in the bath", which "results in erosion of the ceramics". Sulfate 0.003 mol/L → Ba eluted 100 ppm and 5/100 high-temperature failures.
  - Sulfate/Sn ratio B/A of one or more → chips stick together (15–77/1000) (corrected 2026-12-09: was "B/A >1 → 25–112/1000"; the 112/1000 is sample 15 at B/A 0.5, attributed to low Sn concentration 0.02 mol/L).

Direction lines:
- Direction: STATED + table — Sn bath pH ↓ (below 6.1) → solderability defects ↑ [us7765661]. [verified 2026-12-09]
- Direction: STATED + table — sulfate ↓ (in that bath) → Ba elution / ceramic erosion ↑ → high-temperature failures ↑ [us7765661]. [verified 2026-12-09]
- Direction: STATED — B/A ↑ (≥1) → chip sticking ↑ [us7765661]. [corrected 2026-12-09: threshold is "one or more", not >1; counts 15–77/1000]

**Hydrogen uptake → IR**
- [us9633793]: "much of hydrogen generated in the plating step is once occluded into an external electrode or an internal electrode". It diffuses to the dielectric when temperature or voltage rises.
  - PCBT 125 °C/95 % RH, 3.2 V, 72 h, n = 20; 1.0 × 0.5 × 0.5 mm, 10 µF 6.3 V.
  - Table 1 (paste additive): Sn 0/20, Bi 0/20, Ag 3/20, Pd 14/20, none 6/20. Sn/Bi films on the electrode (Tables 2, 4) → 0; films between the plating layers (Table 5) → Sn 1/20, Bi 2/20 (corrected 2026-12-09: was "Sn or Bi in the paste or as a film → 0 failures").
  - Failure criterion: log IR drop of 0.5 from the start value.
- [us10510496] Summary: "hydrogen ions are generated due to the plating reaction" and "hydrogen ions are introduced into the multilayer body through Ni diffused in the base layers". Where the base layer is thin, "hydrogen ions easily reach outermost ceramic layers". Example: Ni and Sn each ~3.5 µm; base layer max 8–12 µm.
- [us12424387]: first Ni film "1.0 μm or greater and 10.0 μm or less, more preferably 1.0 μm or greater and 4.5 μm or less".
  - ≥1.0 µm for "effectively suppressing diffusion of hydrogen".
  - ≤10 µm so that "the amount of hydrogen generated by the formation of the first Ni films ... can be reduced". The film is electrolytic.
- [us11810726]: hydrogen "occluded in the Ni-plated layer 61 is released to the outer surface" through an intermetallic permeation path; the preferred compound 622 has "a needle shape which is continuous from the surface of the Ni-plated layer 61 to the outer surface of the Sn-plated layer 62", while NiSn₄ itself is described as "a flat or substantially flat shape (plate shape)" (corrected 2026-12-09: was "needle-shaped NiSn₄"). Above ~130 °C Ni₃Sn₄ forms instead. Heat treatment ≤ ~120 °C for 10–120 h forms NiSn₄; ≥ ~130 °C prevents it. Ni and Sn each preferably 1–15 µm.
- [us10290424] (Taiyo Yuden, co-fired Mo-containing ground layer at 1100–1300 °C, Cu/Ni/Sn plated): 85 °C/85 % RH, 10 V, 100 h, 0.6 × 0.3 × 0.3 mm. Failure incidence 18 % with 0 wt% MoO₃ vs 0–2 % with 0.1–3.0 wt%. Not a fired-Cu-paste termination.

Direction lines:
- Direction: STATED — Ni film thickness ↑ → hydrogen generated during plating ↑, and Ni thickness ≥1 µm → hydrogen diffusion blocked. Optimum window 1–10 µm (pref. 1–4.5) [us12424387]. Patent rationale, no data seen. [verified 2026-12-09; no Ni-thickness data found in the first 100k characters]
- Direction: STATED — base-layer (Cu) thickness ↓ locally → hydrogen reaches the ceramic more easily → moisture-load IR ↓ [us10510496]. [verified 2026-12-09]
- Direction: STATED + table — Ni diffused into the Cu base layer ↑ → hydrogen path ↑ → moisture IR ↓ [us10510496]. [verified 2026-12-09]
- Direction: NOT FOUND — plating current density, time or bath temperature → hydrogen uptake or IR. Searched explicitly; no source. [unverifiable: absence claim; the search was not repeated.]

**Plating thickness ranges**
- [vishay-tn0029] p. 2 table:
  - Ni plate "50 min." µin. Derived: 50 × 0.0254 = 1.27 µm.
  - Sn plate "100 min." µin = 2.54 µm (derived).
  - Sn/Pb solder coat 60 µin min = 1.52 µm (derived).
  - Fired Ag thick film 0.001 in min = 25.4 µm (derived).
- Patent examples: Ni/Sn 3 µm each [us9633793 evaluation]; 3.5 µm each [us10510496]; Sn 2.5–3.0 µm [us7765661]; Ni 2–7 µm [us11515093].

**Sn whiskers**
- [panashchenko-ectc-2009], **Olin 194 Cu-alloy coupons, not MLCCs**. Commercial matte Sn 4.5–9.5 µm, Ni 1.2–1.4 µm in the text (1.3–1.6 µm per sample in Table 4). 1000 cycles −55/+85 °C, then 2 months at 60 °C/85 % RH.
  - "Samples with the Ni underlayer had a greater average whisker density (around 2900 whiskers/mm2) compared with samples where the Sn was plated directly on the Cu (around 1800 whiskers/mm2)."
  - Whiskers longer than 200 µm grew "exclusively on samples with a Ni underlayer" during the humidity exposure.
  - 4.5 µm Sn gave fewer whiskers (<200/mm² vs 2000–4000), "However, longer whiskers were found on the thinner plating."
  - (added 2026-12-09) The density quote above is verbatim from the abstract, but the paper's own Table 3 gives Sn on Cu 2707/3216/2987 and Sn on Ni 1535/1906/1864 whiskers/mm² (500 cycles / 1000 cycles / after humidity). Table 4 per-sample densities average ~1874 (Ni, samples 1–6) vs ~2966 (Sn on Cu, samples 7–12). The abstract appears to have the labels swapped. Both 4.5 µm Sn samples (126 and 185/mm²) are in the Ni group, so Ni and Sn thickness are confounded.
  - Table 4 maximum lengths: Ni samples 3–6 reach 213–256 µm; Sn-on-Cu samples 20–39 µm, consistent with the ">200 µm exclusively on Ni" statement.
- MLCC-specific whisker data: only [brusse-whisker-2002] (60-notes). Not re-read.

Direction lines:
- Direction: STATED (non-MLCC substrate) — a thin Ni underlayer (~1.3 µm) did not prevent long whiskers: whiskers >200 µm appeared only with Ni [panashchenko-ectc-2009]. [corrected 2026-12-09: was "density ↑ and the longest whiskers appeared with Ni"; the "density ↑ with Ni" part is contradicted by the paper's Tables 3–4 (Ni ~1860–1870 vs Sn-on-Cu ~2970–2990/mm²), and the Ni group holds both 4.5 µm samples, so Ni vs length is confounded with Sn thickness]
- Direction: STATED (non-MLCC) — Sn thickness ↓ (4.5 vs 6.7–9.5 µm) → whisker density ↓ but whisker length ↑ [panashchenko-ectc-2009]. Mixed / non-monotonic in outcome. [verified 2026-12-09; both 4.5 µm samples also had the Ni underlayer, n = 2]
- Direction: NOT FOUND — Sn thickness or anneal → whiskers on MLCC terminations, with data newer than 2002. [unverifiable: absence claim; the search was not repeated.]

**Leaching resistance**
- [vishay-tn0029] calls Ni a "barrier" layer under the Sn finish (table and figure labels) but states no leaching mechanism.
- A TDK FAQ snippet says the electroplated Ni protects against solder-heat leaching (snippet, TDK blocked).
- Direction: NOT FOUND — Ni thickness → leaching resistance, as data. Only minima (Vishay 1.27 µm) and generic statements. [verified 2026-12-09 for the Vishay part: "barrier" appears in the table header and termination descriptions]

**Plating creep / spread onto ceramic**
- [us7813104] (**ZnO-varistor body, not MLCC**; 1608):
  - Spread occurs "if the ceramic layer does not have enough insulation resistance".
  - Spread is defined as plating 20 µm beyond the base electrode, and "These phenomena are considered problems which can cause external electrode shorts".
  - A sputtered SiO₂ protective layer ≥9 µg/cm² Si suppressed it; the comparative example at 6.2–8.6 µg/cm² showed more spread. The comparative layer was formed by laser ablation, not sputtering, so method also differs.
- [us10529491]: if the resin layer is discontinuous over the rounded corner, "the rounded corner 140 may be a permeation path of humidity and plating liquid".
- US9978521 (snippet): over-coating external electrodes → "extension of plating" → conduction between electrodes.

Direction lines:
- Direction: STATED (varistor) — body surface insulation ↓ → plating spread ↑ → shorts [us7813104]. Transfer to BaTiO₃ MLCCs is INFERRED. [verified 2026-12-09]
- Direction: NOT FOUND — plating current density / time → plating creep on MLCC bodies. [unverifiable: absence claim; the search was not repeated.]

### Q5. Band width and termination thickness

**Band length → flex crack**
- [us10529491] Table 2. La = 3.2 mm chip length; BWd = external-electrode band length; Lb = gap between bands. Flex criterion 6 mm, n = 20 (corrected 2026-12-09: was "5 mm displacement"; the source gives 5 mm for Table 1 and "a determination criterion of the flexural strength is 6 mm" for Table 2). Construction includes a conductive resin layer.

  | BWd (mm) | 0.20 | 0.25 | 0.30 | 0.35 | 0.40 | 0.45 | 0.50 | 0.55 | 0.60 | 0.65–0.80 |
  |---|---|---|---|---|---|---|---|---|---|---|
  | cracks /20 | 10 | 9 | 7 | 6 | 4 | 3 | 2 | 1 | 1 | 0 |

  - "when Lb/La is 0.6 or less, cracking did not occur in 20 flexural strength measurements".
  - Derived check: Lb = La − 2·BWd (3.2 − 2 × 0.20 = 2.8 mm ✓).
  - Crack type 2 "may be adjacent to an edge of a base electrode layer in a length direction".
  - Table 1, resin band length BWb vs corner radius RC:
    - BWb/RC 30–60 (BWb 300–600 µm at RC 10 µm) → flex NG.
    - BWb/RC 2.0–3.3 → reliability NG. The patent explains resin discontinuity on large-radius corners in general terms but does not tie it to these samples explicitly.
    - Window: "BWb/RC is 4 or more to 22 or less".
- [us12444538] Background:
  - "a factor that greatly affects the bending strength of the MLCC may be a length of a band portion".
  - "more stress acting on the external electrode may be dispersed as the band portion has a longer length".
  - "a peeling-off phenomenon may occur, in which an end of the band portion is separated".
- [us12125643] null result: no band-length statement (flex attributed to dummy electrodes).

Direction lines:
- Direction: STATED + table — band length ↑ (gap Lb/La ↓) → flex-crack count ↓. Threshold: Lb/La ≤0.6 at La = 3.2 mm [us10529491 T2]; mechanism: stress dispersion [us12444538]. [verified 2026-12-09; test criterion is 6 mm, not 5 mm]
- Direction: STATED + table — resin band length / corner radius: optimum window 4–22. Too long relative to RC → flex NG; too short → moisture/plating-liquid path [us10529491 T1]. Non-monotonic. [verified 2026-12-09]
- Direction: STATED — flex-crack location = near the band (base-electrode) edge [us10529491]. Consistent with `board-flex-cracking-mlcc.md` line 20. [verified 2026-12-09]

**Band length → joint strength**
- [us11264176] (LICC, 1005):
  - Increasing BW/L enlarges solder contact, "increasing the adhesive strength between the multilayer ceramic capacitor and the substrate".
  - Data: BW/L 0.90 → 4.98 N (SW/W 0.07) and 5.71 N (SW/W 0.11); BW/L 0.10 → 5.17 N (SW/W 0.46).
  - Ranges: SW/W >0.11 and <0.46; BW/L >0.10 and <0.90.
  - "When the SW/W becomes too high, a short circuit may occur". Bands must be spaced ≥0.08 W apart.
- [us9583267] (3-terminal, 1608):
  - Band height d ≥73.4 µm; below it "adhesion strength defects may occur".
  - d 49.4 µm → adhesion NG 2/10. No bands → 10/10.
  - Gap between adjacent external electrodes ≥126.9 µm; 95.7 µm → shorts 47/100.

Direction lines:
- Direction: STATED + partial data — band length/area ↑ → board adhesion strength ↑ [us11264176][us9583267]. Undersized band → weak adhesion [us9336952, 60-notes]. [verified 2026-12-09]
- Direction: STATED + table — band-to-band gap ↓ (band too wide) → mounting shorts ↑. Threshold 126.9 µm on 1608 3-terminal [us9583267]; SW/W too high [us11264176]. [verified 2026-12-09; [us9583267] is inconsistent on whether the smaller or larger of b1/b2 must be ≥126.9 µm]

**Band geometry → ESL**
- [us11264176], LICC: "since a distance between the first and second external electrodes 131 and 132 is reduced", "a current path may be reduced, thereby reducing a current loop and thus reducing the inductance". No ESL values. (corrected 2026-12-09: was "wider bands mean ..."; the cause in the source is the short electrode-to-electrode distance of the LICC layout, not band width.)
- [us9583267], 3-terminal 1608, lead-portion spacing (not band length of a 2-terminal part):
  - 500.7 µm → 46.3 pH; 599.3 µm → 57.0 pH.
  - Above 500.7 µm "it may be difficult to satisfy equivalent series inductance (ESL) of 50 pH or less".
- [us10026550], 1005 vertical lead-out (internal geometry, not band): ESL rises from 6.0 to 123.5 pH as Mb/Ts goes from 0.0014 to 0.3944, with capacitance falling from 99.7 % to 21.1 %.

Direction lines:
- Direction: STATED (qualitative, LICC) — external-electrode spacing ↓ (LICC layout) → current loop ↓ → inductance ↓ [us11264176]. Band width → ESL: NOT FOUND in this source. [corrected 2026-12-09: was "band width ↑ → current loop ↓ → ESL ↓"]
- Direction: STATED + data — terminal/lead spacing ↑ → ESL ↑ on 3-terminal parts [us9583267]. Transfer to a 2-terminal band length is INFERRED. [verified 2026-12-09]
- Direction: NOT FOUND — band length (µm) → ESL for a standard 2-terminal MLCC, as data. [unverifiable: absence claim; the search was not repeated.]
- Direction: NOT FOUND — termination thickness → ESL. [unverifiable: absence claim; the search was not repeated.]

**Tombstoning**
- [us10199170] Background: LW-reversed (W > L) parts are subject to the tombstone ("Manhattan") phenomenon at a higher rate than L > W parts. The prior-art fix makes the band clearance as short as possible.
  - Prototype: 600 × 1000 × 125 µm; band centre length 230 µm; clearance 140 µm.
  - No tombstone rate given.
- Oversized bands → tombstone and pick-up defects [us9336952, 60-notes].
- Direction: STATED (qualitative) — oversized band → tombstoning ↑ [us9336952]. LW reversal → tombstoning ↑ [us10199170]. [verified 2026-12-09]
- Direction: NOT FOUND — band width in µm → tombstone rate. [verified 2026-12-09 for [us10199170]: no rate given]

**Termination thickness → joint strength**
- Direction: NOT FOUND for fired Cu or plating thickness. Soft-termination thickness → flex is under Q3 [us11107633]. [unverifiable: absence claim; the search was not repeated.]

### Q6. Detection of termination voids, poor coverage, plating defects

| Defect | Test / method | Source | Notes |
|---|---|---|---|
| Non-plating (glass on surface) | "immersing the multilayer ceramic capacitor in a solder pot", strip Sn, inspect Ni; or XRF | [us8941971] | re-read; quote in 60-notes |
| Glass rise, blistering, density, Ni bonding | SEM cross-section (blistering, denseness, Ni bondability); microscopy (glass rise); knife-cut (adhesion); acid immersion + tape peel (acid resistance) | [us7147804] Test Results | paste qualification, 1–5 ratings |
| Glassing / blistering | visual: "no glass beads or blisters"; densification ≥90 % | [us6982864] | sets firing window |
| Ni engross into termination | cross-section depth "should not exceed 10% of the thickness of the end termination" | [us6982864] | |
| Termination adhesion | peel strength >1.5 lb on 1206 (derived 6.7 N) | [us6982864] | |
| Termination–inner-electrode contact | capacitance loss (≥5 % decrease = defect); "zero-Ω discharge" defect count | [us9892854] | contact failure screen |
| Contact failure | capacitance not ensured | [us9842698][us10510496] | |
| Capacitance contact | "capacity contact" defect count /200 | [us8941971] T3 | |
| Plating-solution / hydrogen ingress | moisture-load IR: PCBT 125 °C/95 % RH, 3.2 V, 72 h, ΔlogIR ≥0.5 [us9633793]; 125 °C/95 % RH, 3.2 V, log IR <7.5 [us10510496]; 85/85, 10 V, 100 h [us10290424] | as listed | |
| Soft-termination delamination | 3D X-ray, then FESEM/EDX/FIB cross-section | [mukhtar-jt-2026] | |
| Plating spread | definition 20 µm beyond the base electrode; protective-layer Si by XRF (50 µm spot, 9 points × 5 samples) | [us7813104] | varistor |
| Solderability | 230 °C, 2 s dip in Sn-3Ag-0.5Cu (corrected 2026-12-09: was "245 °C dip"), pH-dependent defect counts /1000 | [us7765661] | |
| Qualification set | External Visual (test 9, MIL-STD-883 M2009), Solderability (18, J-STD-002 B1/D, 50×), Resistance to Soldering Heat (15, MIL-STD-202 M210), Terminal Strength SMD (22, AEC-Q200-006), DPA (5, EIA-469), Board Flex (21) | [aec-q200-rev-e-2023] local lines 775–792, 1040–1160 | |
| Flex-crack detection | capacitance monitored during bend; DPA confirmation | [prymak-carts-2009] | |
| Line inspection | visual inspection machine with reject of smeared terminations | US6294747 (snippet) | not verified |

Direction lines:
- Direction: STATED — non-plating from glass exudation is detectable by solder-pot immersion and by XRF [us8941971]. [verified 2026-12-09]
- Direction: STATED — termination–inner-electrode contact failure shows as capacitance loss [us9892854][us9842698]. [verified 2026-12-09]
- Direction: STATED — plating-solution and hydrogen ingress shows in humidity-load IR tests [us9633793][us10510496]. [corrected 2026-12-09: "not at initial test" was not found in either source as read and is removed from the STATED part]
- Direction: NOT FOUND — detection rate or escape rate of AOI/visual inspection for termination voids or thin corners. [unverifiable: absence claim; the search was not repeated.]
- Direction: NOT FOUND — whether a 100 % capacitance check catches termination voids. Cracks are known to escape capacitance checks (`80-test-sort-and-packaging.md`), but no source addresses termination voids. [unverifiable: absence claim; the search was not repeated.]

## Parameter ranges
_Checked 2026-12-09: every row was compared with its source (patent text via Google Patents, Vishay PDF). Rows not marked "corrected" matched._

| parameter | value | key | conditions / notes |
|---|---|---|---|
| Cu paste frit | 5–20 wt% (pref. 7–15) | [us7147804] | <5: not dense, poor adhesion; >20: glass rise |
| Cu paste frit (Ferro) | 1–22 wt% | [us6982864] | |
| Cu paste Cu content | 55–85 wt% (pref. 70–80) | [us6982864] | Cu 0.1–40 µm |
| Inorganic solids | 55–85 wt% (pref. 65–76) | [us7147804] | |
| Frit softening (DTA) | 530–650 °C (550–620 especially preferred) | [us7147804] | >650 not dense |
| Frit softening (dilatometric, Ag paste) | ≥400, ≤700 (pref. ≤600) °C | [us5363271] | air-fired Ag |
| Glass B₂O₃/SiO₂ molar | >0.7 (pref. >1.0) | [us6982864] | Cu densification |
| Na₂O in glass | ≤7 % (2–5 % preferred) | [us7147804] | >7 → blistering |
| Cu powder (Murata example) | 1.0–3.8 µm | [us9842698] | 0.6 µm → 8 µm diffusion + cracks; 4.6 µm → poor contact |
| Termination firing | 700–850 °C (N₂) | [us9842698] | 650 fails; 900 cracks |
| Termination firing | 700–900 °C | [us9892854][us10510496] | |
| Termination firing (Ferro inks) | 790–825 °C windows, 10–30 °C wide | [us6982864] | |
| Cu→Ni diffusion depth vs T | <1 / 1 / 2 / 3 / 5 / 7 µm at 650 / 700 / 750 / 800 / 850 / 900 °C | [us9842698] T3 | Cu 3.8 µm |
| Internal-side Cu–Ni diffusion layer | 0.5–5 µm | [us9892854] | 0.2 → contact defects; 7 → cracks |
| External-side diffusion ratio | 2.5–33.3 % of sintered layer | [us9892854] | ≥44.6 % → HT load failures |
| Ni diffusion depth in base layer | 2.5–33.3 % of max base thickness (description, "preferably") | [us10510496] | examples 28–59 % pass. (corrected 2026-12-09: was "(claimed)"; the claims state no Ni-diffusion range, they claim Cu powder 0.5–2.0 µm) |
| Water addition at peak | 1–6 cc/min | [us10510496] | lowers Ni diffusion |
| Cu D (Cu vs Ni) at 750 °C | ~100× | [us11322302] | |
| Soft-term resin thickness tb | <80 µm (pref. ≤70; claims 40–55) | [us11107633] | ≥80 µm → ESR >28.5 mΩ (3.3 × 2.5 mm) |
| Soft-term resin thickness | 50–150 µm centre; 15–60 µm sides | [us11763988] | |
| Resin adhesion layer T1 | ≤9 µm | [us12444538] | |
| Polymer termination thickness (Vishay) | ≥0.003 in = 76.2 µm (derived) | [vishay-tn0029] | includes fired Ag + polymer |
| Resin filler | 35–75 vol% (pref. 40–60); 0.5–20 µm | [us11763988] | |
| Resin heat treatment | 250–550 °C | [us11763988] | cf. 150–200 °C [us9336952]; TGA degradation >250 °C/20 min [prymak-carts-2009] |
| Ni plate min | 50 µin = 1.27 µm (derived) | [vishay-tn0029] | |
| Sn plate min | 100 µin = 2.54 µm (derived) | [vishay-tn0029] | |
| First Ni film | 1.0–10.0 µm (pref. 1.0–4.5) | [us12424387] | H blocking vs H generation |
| Ni, Sn (patent examples) | 3 / 3 µm; 3.5 / 3.5 µm; Sn 2.5–3.0 µm | [us9633793][us10510496][us7765661] | |
| Sn bath pH | 6.1–10.5 (pref. 6.1–7.5) | [us7765661] | <6.1 poor solderability |
| Barrel CD Ni / Sn | 0.2 / 0.05 A/dm² | [us7765661] | |
| Band gap Lb/La (flex) | ≤0.6 | [us10529491] | La 3.2 mm, 6 mm criterion (corrected 2026-12-09: was "5 mm bend") |
| Resin band / corner radius | BWb/RC 4–22 | [us10529491] | |
| LICC band ratios | SW/W 0.11–0.46; BW/L 0.10–0.90 | [us11264176] | 1005; open intervals in the description ("exceeding 0.11 and less than 0.46"); claims allow BW/L up to 1.00 |
| Band height (3-terminal 1608) | ≥73.4 µm | [us9583267] | adhesion |
| Electrode gap (3-terminal 1608) | ≥126.9 µm | [us9583267] | shorts |
| Peel strength accept | >1.5 lb (6.7 N, derived) | [us6982864] | 1206 |

## Contradictions

1. **Wiki misreads the [us8941971] Table 1 column.**
   - Wiki: `wiki/concepts/termination-and-plating.md` line 54 says "glass/Cu = 2.1 produced 726 IR failures per 10,000, against 2 per 10,000 at 0.3".
   - The same claim appears in `wiki/sources/mlcc-termination-plating-research-notes.md` line 21 and `resources/manufacturing/60-termination-and-plating.md` line 50 (raw note, not edited).
   - Source: in the header order "Connectivity | Defective plating | Defective chip bonding | Reliability (high temperature IR)" ([us20130135788] / [us8941971] Table 1), 726/10000 and 2/10000 sit under **defective chip bonding**. The IR column is 2/40 (0.3) and 0/40 (2.1).
   - The source is itself inconsistent: its text says the 2.1 sample also failed the high-temperature IR test, while the cell reads 0/40.
   - The column mapping comes from Google Patents' extracted text. Verify on the PDF (USPTO PDF was blocked) before correcting the wiki.
   - [verified 2026-12-09] Same column order and cells on both US8941971B2 and US20130135788A1. Independent check: the IR column has denominator /40, so 726 cannot be an IR count; the text for ratio 0.3 names "chip bonding" and IR defects, matching 2/10000 and 2/40. The wiki number entered via `60-termination-and-plating.md` line 50, which labels the chip-bonding cells "IR failures". The wiki's "2 per 10,000 at 0.3" is also the chip-bonding cell (IR was 2/40). PDF image not checked (USPTO blocked).
2. **Sn finish thickness.** Wiki `termination-and-plating.md` lines 23 and 39 give "5–10 µm". Patent examples use 2.5–3.5 µm Sn ([us7765661], [us10510496], [us9633793]; [us6558524] 2.37–2.56 µm in eq-09). Vishay's minimum is 2.54 µm [vishay-tn0029]. The 5–10 µm figure traces to manufacturer claims quoted in [brusse-whisker-2002]. Observed range at least 2.4–10 µm. Not resolved. [verified 2026-12-09: wiki lines 23 and 39 read "5–10 µm"; Brusse 2002 slide 9 lists "'Thick' Matte Tin Plating (5 - 10 µm)" as a claim from two manufacturer papers (1990, 1997); patent and Vishay values re-read]
3. **Ni barrier thickness.** Wiki `termination-and-plating.md` lines 25 and 38 give "2–3 µm". The new values sit inside or below the existing contradiction box (lines 56–62): Vishay minimum 1.27 µm [vishay-tn0029]; Taiyo Yuden preferred 1.0–4.5 µm [us12424387]; Murata example 3.5 µm [us10510496]; Ni 2–7 µm [us11515093]. Add them to that box. [verified 2026-12-09: wiki lines 25 and 38 read "2–3 µm"; box at lines 56–62; all four values re-read in their sources]
4. **Firing temperature ceiling.** Wiki `termination-and-plating.md` line 48 cites "≤750 °C to avoid connection defects" [us8941971]; research-notes line 20 says only "or at ≤750 °C" (corrected 2026-12-09: the "to avoid connection defects" wording is on the concept page only). Murata passes 700–850 °C [us9842698] and gives 700–900 °C [us9892854][us10510496]. Ferro inks fire at 790–825 °C [us6982864]. The ≤750 °C limit is specific to [us8941971]'s fine-particle paste, not a general ceiling. [verified 2026-12-09: wiki wording matches [us8941971] ("750° C. or lower so as to prevent connection defects"); the conflict is one of scope, not a misquote. The link to the fine-particle fraction is in the source but loosely worded]
5. **Soft-termination ESR.** TDK says full-coverage resin gives "higher ESR and losses" [tdk-cn-2018], consistent with wiki line 95. KEMET says "There is no increase in ESR attributable to the insertion of the conductive epoxy" [prymak-carts-2009 Fig. 3]. The KEMET statement compares before vs after 1000 h life, not standard vs flex parts, so the conflict is apparent rather than real. Do not cite Prymak as "soft termination adds no ESR". [verified 2026-12-09: wiki line 95 says flex termination "raises ESR slightly"; Prymak Fig. 3 is before vs after 1000 h life on flexible parts only]
6. **Resin cure / heat-treatment temperature.** 150–200 °C (<300 °C) [us9336952] against 250–550 °C [us11763988]. The epoxy degrades above 250 °C for more than 20 min (TGA) [prymak-carts-2009]. The resin chemistries probably differ; unresolved. [verified 2026-12-09: 150–200 °C and <300 °C [us9336952], 250–550 °C [us11763988] and the TGA sentence [prymak-carts-2009] re-read]
7. **Soft-termination flex numbers.** Wiki `termination-and-plating.md` line 75: 5 mm vs 2 mm (AVX rating). TDK: standard cracks at about 4 mm, soft termination survives "more than 10mm" [mouser-tdk-soft-2025]. KEMET first crack: 2.25 vs 8.20 mm [prymak-carts-2009]. These are different tests and rating philosophies (guaranteed minimum vs measured onset). Not a factual conflict, but the wiki gives only one pair. [verified 2026-12-09 with one fix: wiki line 75 says "5 mm PCB flex vs 2 mm for standard" and does not name AVX; TDK "around 4mm" / "more than 10mm" and KEMET 2.25 / 8.20 mm re-read]
8. **Soft-termination filler.** Wiki `termination-and-plating.md` line 75 says the epoxy "is silver-filled". Cu-filled epoxy is documented ([mukhtar-jt-2026]; SEMCO's switch in `dr-03`), and [us11107633] lists Cu, Ag, Ni or alloys. [verified 2026-12-09: wiki line 75 says "The epoxy is silver-filled"; Mukhtar uses Cu-epoxy as "an alternative to Ag-based terminations"]
9. **Internal source inconsistencies (not wiki).**
   - [us11322302] calls its 15 and 20 wt% examples ">10.0 wt%".
   - [us9892854] text gives main-body thicknesses that differ from its Table 1 (10/5 µm vs 40/30 µm).
   - [us11264176] text says SW/W must exceed 0.46 to pass 5 N at BW/L 0.10, but its table shows 5.17 N at 0.46. [verified 2026-12-09, all three]
   - (added 2026-12-09) [panashchenko-ectc-2009]: abstract says Ni-underlayer samples had higher whisker density (~2900 vs ~1800/mm²); its Tables 3–4 show the reverse (Sn on Cu ~2970–2990, Ni ~1860–1870).
   - (added 2026-12-09) [us9583267]: description says the smaller of b1/b2 must be ≥126.9 µm, the experimental example says the larger.
   - (added 2026-12-09) [us12424387]: says thickness "4.5 μm or greater" reduces electrode thickness, apparently meaning "or less".

## Still open

Looked for and not found:
- Firing dwell time → any property; firing ramp/cooling → chip thermal-stress cracking; firing atmosphere → blistering.
- Barrel current density / time / bath temperature → hydrogen uptake, thickness uniformity, plating creep on BaTiO₃ bodies.
- Ni thickness → leaching resistance (data); Sn thickness or anneal → whiskers on MLCCs after 2002; MLCC Sn-whisker mitigation data.
- Ag or Cu filler loading → flex, ESR or humidity, as data; cure temperature/time → properties; soft vs standard termination ESL (measured).
- Band length (µm) → ESL for 2-terminal MLCCs; termination thickness → ESL or joint strength; band width (µm) → tombstone rate.
- AOI/visual detection or escape rates for termination voids and thin corners.
- Full text of [kumar-apec-2002] (mooning/peaking vs rheology): DOAJ 403, no open PDF located.
- TDK pages and the TDK 2019 slide with the ~60 % ESR figure (403).
- Clemson EPEP07 inductance study (TLS error).

Search terms used: "copper termination paste glass frit softening point plating solution density adhesion"; "conductive resin layer thickness bending strength ESR silver filler"; "external electrode band width ESL"; "nickel plating hydrogen insulation resistance barrel current density"; "Cu Ni inner electrode diffusion termination firing crack"; "copper termination firing nitrogen oxygen ppm blistering dew point"; "soft termination ESL ESR measured"; "TDK low resistance soft termination 60%"; "conductive resin moisture resistance bending strength silver wt% curing"; "SEMCO Cu epoxy dew test"; "plating current density A/dm2 nickel barrel plating elongation"; "nickel barrier thickness solder leaching 260 °C"; "plating spread / extension / creep ceramic body short"; "tin whisker MLCC matte tin nickel underlayer anneal"; "band length ESL pH table"; "tombstoning termination band length"; "band portion length bending strength flex crack"; "MLCC external electrode defect inspection appearance"; "Kumar 2002 copper end termination paste"; "Vishay/Johanson/Knowles termination nickel barrier minimum µm".

## Verification (2026-12-09)

Method: each cited patent was re-read on Google Patents through WebFetch (100k-character window; offsets used where a table sat past it). The PDFs ([prymak-carts-2009], [mukhtar-jt-2026], [panashchenko-ectc-2009], [vishay-tn0029], [brusse-whisker-2002]) were fetched and converted with `pdftotext` so quotes could be matched as text. The TDK, Digi-Key and Mouser pages were fetched directly. Local files checked: `60-termination-and-plating.md`, `eq-09-termination-plating.md`, `dr-03-life-and-humidity-reliability.md`, `aec-q200-rev-e-2023.md`, and the wiki pages named in Contradictions. No source was blocked during this check. [kumar-apec-2002] and the snippet-only leads carry no direction line and were not re-checked.

**Counts (78 direction lines)**
- Verified: 56 (2 of them are NOT FOUND lines confirmed for the sources they name).
- Corrected: 6.
- Rejected: 0. One sub-claim was removed inside a corrected line (see Panashchenko below).
- Unverifiable: 16. All are NOT FOUND absence claims; the literature search was not repeated.
- Contradictions: 9 of 9 confirmed against the wiki and the source. Two needed a wording fix in the note (entries 4 and 7).
- Parameter table: all rows compared; 2 corrected, 1 qualified.

**Corrections to direction lines**
- O₂ <10 ppm → IR ↓ [us4517155]: Table D fired at 50–70 ppm, not "30–180 ppm". The Ag control also differs between Tables C and D (93 vs 130 GΩ), so the 4–14× ratio mixes atmosphere with lot. Arithmetic itself is right.
- Bottom-only resin → lower ESL [digikey-tdk-cnc]: the quotes are real, but the page names no baseline. "Than conventional full-coverage soft termination" was the note's inference.
- B/A → chip sticking [us7765661]: the threshold is B/A "one or more", with counts 15–77/1000. The 112/1000 came from a B/A 0.5 sample with too little Sn.
- Ni underlayer → whiskers [panashchenko-ectc-2009]: "density ↑ with Ni" is removed. The abstract sentence is verbatim, but the paper's Tables 3–4 show the reverse (Ni ~1860–1870 vs Sn on Cu ~2970–2990/mm²). ">200 µm whiskers only with Ni" holds, but both 4.5 µm Sn samples were in the Ni group, so Ni is confounded with Sn thickness.
- Band width → ESL [us11264176]: the source attributes the smaller current loop to the short distance between the external electrodes in the LICC layout, not to band width. Restated, and band width → ESL is moved to NOT FOUND.
- Ingress shows in humidity IR "not at initial test" [us9633793][us10510496]: the "not at initial test" part was not found and is removed.

**Corrections to findings and parameters**
- [us9842698] Table 3, 900 °C: moisture passed. The sample failed on cracks only.
- [us11107633]: the 6 mm flex value is "a distance to a central portion at which pressure is applied", not clearly a push depth. The (ta+tb)/L×50 ≥1 criterion is hedged with "may" and needs L in mm.
- [us6358390] Faraday check: the 0.5 → 2.0 A/dm² change was a 10-min ramp, so the charge is ~1.875 A·h/dm² (~23 µm theoretical), not 1.75 (~21.5 µm). Conclusion unchanged.
- [us7765661]: pH 6.1–10.5 is mostly but not always 0/1000 (two pH 6.5 samples read 5 and 4/1000). The solderability dip is 230 °C for 2 s, not 245 °C.
- [us9633793]: Sn and Bi films between the plating layers gave 1/20 and 2/20. Only the paste additive and the on-electrode films gave 0.
- [us11810726]: NiSn₄ is described as plate-shaped. The needle shape belongs to the preferred permeation compound 622.
- [us10529491] Table 2: the flex criterion is 6 mm, not 5 mm (5 mm belongs to Table 1).
- [us10510496]: the 2.5–33.3 % Ni-diffusion range is a "preferably" statement in the description, not a claim.
- Contradiction 4: research-notes line 20 says only "or at ≤750 °C". The "to avoid connection defects" wording is on the concept page.
- Contradiction 7: wiki line 75 does not name AVX.

**Check 2 (the "726 IR failures" claim): confirmed as a misread.** On both US8941971B2 and US20130135788A1, Table 1 reads in this order: connectivity /100, defective plating /200, defective chip bonding /10000, high-temperature IR /40. Ratio 0.3 reads 0/100, 0/200, 2/10000, 2/40. Ratio 2.1 reads 8/100, 6/200, 726/10000, 0/40. The 726 belongs to **defective chip bonding**. It cannot be an IR count, because the IR denominator is 40. The wiki's "2 per 10,000 at 0.3" is also the chip-bonding cell. The error starts in `60-termination-and-plating.md` line 50, which labels the chip-bonding cells "IR failures". `wiki/concepts/termination-and-plating.md` line 54 and `wiki/sources/mlcc-termination-plating-research-notes.md` line 21 copy it. The patent text for ratio 2.1 also claims IR defects although the cell reads 0/40. That inconsistency is in the source itself. The USPTO PDF image was not checked.

**New issues found**
- [panashchenko-ectc-2009]'s abstract contradicts its own density tables (above). Do not cite "Ni underlayer increases whisker density" from this paper.
- [us9583267]: the description says the smaller of b1/b2 must be ≥126.9 µm, but the experimental example says the larger.
- [us12424387]: one sentence says "4.5 μm or greater" where "or less" is meant.
- [us8941971] Table 2: the 100 % ≥1.0 µm sample also had chip-bonding defects (2/10000). The note omits this; it does not change any direction.
