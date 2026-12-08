# Term and ID decisions

Record every decision about which term becomes canonical, every re-key, merge and split.
Format: `- YYYY-MM-DD | <change> | <ids> | <why> | <who/which silo>`

- 2026-12-08 | initial ids | all registry ids | taken from wiki terminology as provisional names; to be reconciled against in-house data (PLAN.md §5) | wiki
- 2026-12-08 | rename | fail.cast_pinhole -> fail.tape_casting.pinhole | area-scoped process defects (detailed granularity) | migrate.py
- 2026-12-08 | rename | fail.sheet_crack_curl -> fail.tape_casting.crack_curl | area-scoped process defects (detailed granularity) | migrate.py
- 2026-12-08 | consolidate | 38 shared nodes from 7 topic files | parallel authoring declared them in `shared_nodes:`; moved to one owner file so each id is declared once | integration
- 2026-12-08 | merge | param.sintering.electrode_shrinkage_onset -> param.electrode_printing.paste_shrinkage_onset_temperature; param.sintering.electrode_free_shrinkage -> param.electrode_printing.paste_linear_shrinkage | the same free-paste quantity was declared by two topic files (linked same_as); kept the paste-area id since it is a paste property set at paste making | integration
- 2026-12-08 | consolidate | mech.sn_compressive_stress, mech.sn_surface_oxidation (proc_term_test), mech.pyrolysis_gas_pressure, mech.binder_gradient_shrinkage (proc_thermal) | shared_nodes folded into the declaring file's nodes; no other file declares them | integration
