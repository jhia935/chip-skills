---
title: Surge, Pulse and ESD Robustness (MLCC)
type: concept
created: 2026-12-08
updated: 2026-12-08
sources:
  - resources/design-rules/dr-02-electrical-stress-design-rules.md
tags: []
status: complete
importance: high
---

# Surge, Pulse and ESD Robustness (MLCC)

Transient overstress on an MLCC: switching and hot-plug surges, fast dV/dt pulses, and electrostatic discharge. Source: [[mlcc-electrical-stress-research-notes]].

## Surge

- **There is no general MLCC surge rating.** Murata, TDK, KYOCERA and KEMET say surge, static and switching transients count as applied voltage and must stay ≤ U_R. The often-quoted "1.2-1.5 × U_R surge" was not found in any vendor source [dr-02].
- [[aec-q200-rev-e-2023]] Table 2 (ceramics) has no surge test; "Surge Voltage" (test 27) applies to aluminum electrolytics only.
- **DWV is a screen, not a rating.** AEC-Q200 and Samsung: 250 % U_R (Class 2), Samsung 300 % (Class 1); Vishay VJ: 250 % for ≤ 250 V, ≥ 150 % at 500 V, ≥ 120 % at 630/1 000 V; KYOCERA AVX HV C0G ≥ 120 %, 5 s, ≤ 50 mA [dr-01][dr-02]. TDK frames withstand voltage as tolerance to a single abnormal event; repeated events must stay within U_R.

> [!warning] Contradiction: HV DWV multiple
> Vishay commercial 2014 sheet: ≥ 120 % at 630/1 000 V; Vishay Hi-Rel and older X7R HV sheets: 150 % at 1 000 V and 200 % at 500 V; KYOCERA AVX: 120 % [dr-02]. The multiple is a vendor choice, not a standard value.

### Hot-plug and inrush
A low-ESR ceramic input capacitor plus cable inductance rings to **almost twice** the DC value at plug-in (TI): a 12 V system (18 V max) can see ≈ 36 V; a 54 V input can exceed 100 V and kill 80 V parts. Fix: a damping capacitor C_d ≥ 3 × C1 with series R ≈ Z_o, or a TVS/clamp [dr-02].

Design rule (derived): for hot-plugged inputs either U_R ≥ 2 × V_in,max, or damp/clamp so the peak stays ≤ U_R (space: ≤ derated value + 10 % or 80 % U_R, whichever is lower, per ECSS).

## dV/dt and pulse

- ESA requires the dV/dt capability to be respected. TDK snubber tests at 400 and 4 000 V/µs: higher dV/dt → higher temperature rise; keep ΔT ≤ 20 °C ([[ripple-current-self-heating]]) [dr-02].
- C0G is strong at high dV/dt, X7R weak (KEMET). Discharge current i = C·dV/dt.
- Purpose-built parts: KEMET C0G pulse-discharge series, 1 000-3 500 V, ≈ 100 ns pulses, 2824-3640 cases [dr-02].
- Class 2 stores less energy than ½CV² at nameplate C suggests, because C falls with V ([[dc-bias-derating]]).

## ESD

### Test models
| Standard | C / R | Levels |
|---|---|---|
| AEC-Q200-002 (HBM) | 150 pF / 2 kΩ | contact to 8 kV, air 12-25 kV |
| IEC 61000-4-2 | 150 pF / 330 Ω | contact 2/4/6/8 kV, air 2/4/8/15 kV (L1-L4) |

AEC-Q200-002 classes: 1A < 0.5 kV, 1B 0.5-1 kV, 1C 1-2 kV, 2 2-4 kV, 3 4-6 kV, 4 6-8 kV (contact); 5A 8-12 kV, 5B 12-16 kV, 5C 16-25 kV, 6 ≥ 25 kV (air) [dr-02]. Pass = initial limits (AEC-Q200 test 17); Vishay fails on a one-decade IR drop.

### What sets ESD withstand
- **Capacitance first.** Charge sharing puts V_DUT ≈ V_ch · C_gun/(C_gun + C_DUT) on the part. 8 kV from 150 pF gives ≈ 4.8 kV on 100 pF, ≈ 1.0 kV on 1 nF, ≈ 120 V on 10 nF (derived, lossless) [dr-02]. Small-C, small-size parts take most of the gun voltage; Panasonic saw characteristic shifts at ≥ 8 kV contact and shorts after repeated hits.
- Dielectric thickness and type matter too, so the trend is not universal.
- Rated voltage is not an ESD rating (TDK).
- Data point: Vishay automotive X7R PME ESD series all reach AEC-Q200-002 class 6; IEC 61000-4-2 level 3-4 depending on C and case [dr-02].

> [!warning] Contradiction: MLCC as an ESD shunt
> Murata and KYOCERA say static electricity is an abnormal voltage that must not exceed U_R; Vishay sells 100-200 V MLCCs specifically as ESD absorbers rated class 6 [dr-02]. For connector-side ESD caps, use a part with a published ESD rating, or a TVS, rather than relying on U_R.

## Design rules (g)

1. List every transient source (plug-in, load dump, inductive kick, switching edge, ESD at connectors) and its peak at the capacitor.
2. Keep the peak ≤ U_R, or clamp it; do not count on DWV margin.
3. Connector/ESD positions: prefer ≥ 1 nF, ≥ 50-100 V parts, or ESD-rated series; put the TVS first.
4. Snubbers and pulse circuits: C0G/U2J, check ΔT at the real dV/dt and repetition rate.

## References

- [[mlcc-electrical-stress-research-notes]] · [[mlcc-standards-measurement-research-notes]]
- [[voltage-derating-mlcc]] · [[high-voltage-and-safety-mlcc]] · [[dielectric-breakdown]] · [[mlcc-design-rule-checklist]]
