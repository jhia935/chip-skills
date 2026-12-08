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

## Coverage (2026-12-09)

Build: 2,781 nodes, 9,414 edges (2,104 hand-authored typed edges with evidence); lint 0 errors, 0 warnings.
Typed nodes: 1,399 Claims (68 superseded), 405 ParameterDefs, 121 FailureModes, 102 Mitigations, 103 MeasurementItems,
79 Equipment, 46 Mechanisms, 38 Tests, 23 Models, 16 DielectricClasses, 44 SubSteps.

| Registry file | Area | Nodes / Claims / Edges |
|---|---|---|
| `concepts.yaml`, `substeps.yaml`, `params.yaml`, `measurements.yaml`, `claims.yaml`, `edges.yaml` | pilot chain (sheet thickness -> shrinkage -> capacitance, DC-bias, IR) and board flex; shared nodes consolidated from the topic files | — |
| `proc_front.yaml` | powder, slurry, tape casting, release film | 298 / 163 / 243 |
| `proc_print_stack.yaml` | electrode printing and paste, electrode coverage, stacking, lamination and sheet transfer, cutting; design-geometry parameters | 389 / 244 / 317 |
| `proc_thermal.yaml` | binder burnout, sintering (incl. two-step), reoxidation, chamfering, kiln monitoring | 263 / 147 / 330 |
| `proc_term_test.yaml` | termination paste and firing, soft termination, plating, electrical test, sort, burn-in, taping | 359 / 237 / 266 |
| `rel_electrical.yaml` | breakdown, ESD, surge, self-heating, capacitance drift; life, Weibull and aging models; impedance and life tests | 345 / 227 / 269 |
| `rel_mech_env.yaml` | board flex and placement cracks, thermal shock and cycling, soldering, humidity and migration, acoustic noise; environmental and inspection tests | 322 / 187 / 292 |
| `dielectric.yaml` | dielectric physics: core-shell, Curie point and dopant slopes, domain walls, size effect, DC-bias, TCC, aging; 16 dielectric classes | 278 / 178 / 324 |
| `geometry.yaml` | green-to-fired geometry: cut size, attached side-margin sheet, green stack and cover thickness (set at the final press), green margins, electrode thickness ratio; shrinkage to fired chip L/W/T, margins, cover, overlap | 11 / 3 / 38 |

The 2026-12-09 pass came from six research notes that were verified against their sources before they reached the wiki (`resources/*/gap-0N-*.md`, wiki `sources/gap-0N-*-research-notes.md`); see AUTHORING.md §5.1.

- Upstream chains (distinct nodes reached by a reverse walk over propagates_to / affects / causes / can_induce):
  capacitance 167, IR degradation 177, short circuit 182, TCC 101, flex crack 60, fired chip thickness 51.
  The dielectric layer links powder and sintering parameters (core size, shell thickness, dopants, grain size)
  through permittivity and domain-wall terms to TCC, DC-bias loss and aging.
- 126 `contradicts` edges record disagreements between wiki pages or sources, e.g. c/a at 200 nm grains, EIA 0.5 vs
  1.0 Vrms, Ni barrier thickness. One was a wiki arithmetic error (field-induced Curie shift given as
  +130 mK per V/um instead of +13 degC per V/um); the wiki was corrected and the old figure is kept as
  a superseded claim.
- 244 non-design parameters still have no measurement item (lint INFO `unmeasured-param`); mostly furnace and
  line setpoints the wiki gives no method for. About 170 `gaps:` entries list what the wiki does not support yet, or what was searched for and not found.
- Viewer: the causal map shows only the selected node's upstream/downstream chain; tick "모든 노드" for
  the whole map. Claims are hidden in the full graph unless "문헌 값" is ticked.
- Names are provisional; rename with `migrate.py` once real fab terms are known.
