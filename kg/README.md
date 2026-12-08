# MLCC knowledge graph (pilot)

Design and decisions: [PLAN.md](PLAN.md). How to write nodes and edges: [AUTHORING.md](AUTHORING.md). This file is the command list.

## Run

```bash
python3 kg/extract/build.py      # wiki + entity pages + vendor parts + registry -> kg/build/*.jsonl
python3 kg/extract/lint.py       # schema, ids, aliases, evidence quotes; exit 1 on errors
python3 kg/extract/query.py upstream prop.capacitance
python3 kg/extract/query.py show "h_BT"        # any alias, any scope or language
python3 kg/extract/migrate.py OLD NEW --reason "..." --dry-run
python3 kg/extract/viewer.py     # kg/build/viewer.html, single-file graph viewer
```

Python 3.9 + PyYAML only. `kg/build/` is regenerated every run and is not committed.

## Files

| Path | What | Edited by |
|---|---|---|
| `schema/node_types.yaml`, `relations.yaml`, `id_rules.yaml` | types, relation domain/range, id grammar, units | hand |
| `schema/id_redirects.yaml`, `decisions.md` | renamed ids and term decisions (append-only) | `migrate.py` |
| `registry/substeps.yaml` | 44 sub-steps seeded from the process query page | seeded once (`seed_substeps.py`), then hand |
| `registry/concepts.yaml` | process steps, properties, failure modes, mitigations, tests | hand |
| `registry/params.yaml`, `measurements.yaml` | ParameterDef, MeasurementItem, Equipment (definitions only, no values) | hand |
| `registry/claims.yaml` | literature values with grade and evidence quote | hand |
| `registry/edges.yaml` | typed edges (pilot chain + board-flex area) with evidence | hand |
| `overrides/` | local corrections, same format as registry | hand |
| `examples/crosswalk.example.csv` | fictional column-to-id mapping | — |
| `viewer/template.html` | viewer page; `viewer.py` inlines `build/` data into it | hand |

The real crosswalk and any measured values live in `$MLCC_DATA_DIR/kg/` and never enter this repo.
`build.py` picks up `$MLCC_DATA_DIR/kg/crosswalk.csv` automatically, or takes `--crosswalk PATH`.

## Coverage (2026-12-08)

Build: 2,365 nodes, 8,096 edges (1,794 hand-authored typed edges with evidence); lint 0 errors, 0 warnings.
Typed nodes: 1,095 Claims, 359 ParameterDefs, 102 FailureModes, 88 Mitigations, 80 MeasurementItems,
79 Equipment, 46 Mechanisms, 38 Tests, 23 Models, 16 DielectricClasses, 44 SubSteps.

| Registry file | Area | Nodes / Claims / Edges |
|---|---|---|
| `concepts.yaml`, `substeps.yaml`, `params.yaml`, `measurements.yaml`, `claims.yaml`, `edges.yaml` | pilot chain (sheet thickness -> shrinkage -> capacitance, DC-bias, IR) and board flex; shared nodes consolidated from the topic files | — |
| `proc_front.yaml` | powder, slurry, tape casting | 121 / 134 / 210 |
| `proc_print_stack.yaml` | electrode printing and paste, stacking and lamination, cutting; design-geometry parameters | 121 / 190 / 238 |
| `proc_thermal.yaml` | binder burnout, sintering (incl. two-step), reoxidation, chamfering | 103 / 109 / 292 |
| `proc_term_test.yaml` | termination and plating, electrical test, burn-in, taping | 91 / 148 / 183 |
| `rel_electrical.yaml` | breakdown, ESD, surge, self-heating, capacitance drift; life, Weibull and aging models; life and ESD tests | 111 / 187 / 247 |
| `rel_mech_env.yaml` | board flex and placement cracks, thermal shock and cycling, soldering, humidity and migration, acoustic noise; environmental and inspection tests | 134 / 176 / 285 |
| `dielectric.yaml` | dielectric physics: core-shell, Curie point, domain walls, size effect, DC-bias, TCC, aging; 16 dielectric classes | 89 / 138 / 282 |
| `geometry.yaml` | green-to-fired geometry: cut size, attached side-margin sheet, green stack and cover thickness (set at the final press), green margins; shrinkage to fired chip L/W/T, margins, cover, overlap | 7 / 0 / 31 |

- Upstream chains (query.py `upstream`): capacitance 280 nodes, TCC 182, DC-bias loss 176,
  IR degradation 261, short circuit 196, flex crack 67, fired chip thickness 61. The dielectric layer links powder and sintering
  parameters (core size, shell thickness, dopants, grain size) through permittivity and domain-wall
  terms to TCC, DC-bias loss and aging.
- 77 `contradicts` edges record disagreements between wiki pages, e.g. c/a at 200 nm grains, EIA 0.5 vs
  1.0 Vrms, Ni barrier thickness. One was a wiki arithmetic error (field-induced Curie shift given as
  +130 mK per V/um instead of +13 degC per V/um); the wiki was corrected and the old figure is kept as
  a superseded claim.
- 211 non-design parameters still have no measurement item (lint INFO `unmeasured-param`); mostly furnace and
  line setpoints the wiki gives no method for. About 100 `gaps:` entries list what the wiki does not support yet.
- Viewer: the causal map shows only the selected node's upstream/downstream chain; tick "모든 노드" for
  the whole map. Claims are hidden in the full graph unless "문헌 값" is ticked.
- Names are provisional; rename with `migrate.py` once real fab terms are known.
