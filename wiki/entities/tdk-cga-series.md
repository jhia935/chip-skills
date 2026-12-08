---
title: TDK CGA Series (Automotive MLCC)
type: entity
created: 2026-05-19
updated: 2026-12-08
sources:
  - octopart-tdk-cga8l3c0g-product-guide.md
  - aec-q200-rev-e-2023.md
tags:
  - series
status: complete
importance: high
---

# TDK CGA Series (Automotive MLCC)

[[tdk]]'s AEC-Q200-qualified automotive MLCC family, the auto-grade analogue of the commercial [[octopart-tdk-cga8l3c0g-product-guide|C-series]]. CGA = Capacitor Ceramic Automotive Grade. The most relevant TDK MLCC line for any application that will see ≥ 125 °C ambient, vibration, or thermal-cycle stress beyond commercial limits.

## Variants
- **CGA general grade** — full case-size + temperature-characteristic matrix (C0G, X7R, X8R) AEC-Q200 qualified.
- **CGA soft-termination** — conductive resin layer between Cu termination and Ni barrier for [[board-flex-cracking-mlcc|flex-crack]] mitigation up to 5 mm PCB flex; AEC-Q200.
- **CGA conductive-epoxy** — AgPdCu termination for conductive-glue mounting, reduced silver migration risk.
- **CGA mid-voltage / high-voltage** — purpose-built for automotive battery line, OBC, BMS applications. Marketed as "Excellent DC bias properties" — engineered to flatten the VCC sigmoid.

## Range (per TDK product line-up 2012 + 2025 catalog updates)
| Spec | Range |
|---|---|
| Case size (EIA) | 0402 – 2220 |
| Temperature characteristic | C0G, X7R, X8R, X7T |
| Voltage rating | 6.3 V – 630 V (mid-voltage extends higher) |
| Capacitance | up to 47 µF |
| Qualification | **AEC-Q200**, **CDF AEC Q-200** |
| Reliability claim | "Guaranteed TC Bias and Hot IR performance" |

## See also
- [[tdk]]
- [[aec-q200-rev-e-2023]]
- [[termination-and-plating]] — soft-termination details
- [[case-size-geometry]]

## References
- [[octopart-tdk-cga8l3c0g-product-guide]] — TDK 2012 full product line-up
