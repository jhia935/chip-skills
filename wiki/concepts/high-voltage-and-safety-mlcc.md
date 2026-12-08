---
title: High-Voltage and Safety-Rated (X/Y) MLCCs
type: concept
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-02-electrical-stress-design-rules.md
  - resources/design-rules/dr-01-standards-and-measurement.md
tags: []
status: complete
importance: medium
---

# High-Voltage and Safety-Rated (X/Y) MLCCs

Design rules specific to MLCCs at hundreds to thousands of volts: surface arc-over, board layout and coating, internal designs that avoid coating, and mains safety classes. Source: [[mlcc-electrical-stress-research-notes]].

## Surface arc-over (flashover)

The field across the chip surface ionizes air between opposite terminations, or between a termination and the nearest opposite-polarity electrode. Humidity, flux residue and solder balls lower the inception voltage. High-K and high-C parts are more susceptible; C0G is usually not affected (Knowles) [dr-02].

> [!warning] Contradiction: arc-over onset voltage
> Vishay says risk rises above 1 000 V, yet shows an arc-over failure on an 1812 X7R 100 nF **500 V** part; KYOCERA AVX advises coating for its 600-5 000 V range. The 250-500 V threshold often repeated online was not found in vendor text [dr-02].

Rule of thumb for spacing: ≈ 1 mm per 1 000 V (third-party KEMET webinar snippet only; not checked against IPC-2221 or IEC 60664).

## Board layout and coating (Knowles AN0043)

- Space the pads, radius the corners, maximize creepage. The PCB pad fillets are often the shortest flashover path.
- No vias or buried copper under the chip.
- In order of preference: slot routed fully under the chip → routed recess → solder-mask removed under the chip.
- Water-soluble flux residue promotes migration under HV fields; clean thoroughly.
- Conformal coating after assembly is required for most vendors' HV MLCCs. Pre-coated parts may not survive reflow and cleaning; coated boards cannot be reworked, and voids under the coating defeat it [dr-02].

## Internal designs that avoid coating

- **Serial (floating) electrode:** N internal series sections cut the field per section; C drops to C/N, voltage capability rises, and [[board-flex-cracking-mlcc|flex-crack]] failure probability falls ([[kemet-mlcc-design-and-characteristics]]).
- **Shield electrodes:** [[kemet-arcshield]] (500-1 000 V, 0603-2225), Vishay HVArc Guard (C0G/X7R, 250-2 500 V, 0805-2225) remove the need to coat [dr-02].
- Discrete parts in series on the board need balancing resistors (KYOCERA).
- Partial-discharge testing: NASA requires it only for HV parts rated ≥ 1 000 V (MIL-PRF-49467 type), done by the manufacturer.

## Safety-rated parts (IEC 60384-14)

| Class | Impulse test voltage | Position |
|---|---|---|
| X1 | 4.0 kV | across the line |
| X2 | 2.5 kV | across the line |
| Y1 | 8.0 kV | line to ground |
| Y2 | 5.0 kV | line to ground |

Impulse levels are snippet-level from a Vishay datasheet [dr-02]; the standard text was not read ([[iec-60384]]). The 2023 edition + AMD1:2025 is current [dr-01].

- Example family (Knowles SYX/UYX): Y2/X1, 250/305 VAC, 5 kV impulse, 1808-2220, 4 mm guaranteed creepage, 100 % DWV at 4 kV, certified UL/EN 60384-14.
- Margin data: 2220 X7R 250 VAC X1/Y2 parts from four vendors averaged 6.1 to > 8.5 kV impulse breakdown, falling as C rose from 1 to 4.7 nF [dr-02].
- **An ordinary HV MLCC is not a substitute** for a certified X/Y part in a mains position; certification is per part.
- AC supply positions: allow +10 % on nominal mains (KYOCERA).

## Ripple at high voltage

HV X7R parts are usually heat-limited above a few tens of kHz; HV C0G/U2J can exceed the 20 °C self-heating guideline per Murata. See [[ripple-current-self-heating]].

## References

- [[mlcc-electrical-stress-research-notes]] · [[mlcc-standards-measurement-research-notes]]
- [[surge-esd-robustness-mlcc]] · [[dielectric-breakdown]] · [[humidity-reliability-mlcc]] · [[mlcc-design-rule-checklist]]
