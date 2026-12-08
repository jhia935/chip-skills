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

## Pilot coverage (2026-12-08)

- Chain: binder content / blade gap -> wet -> dry sheet thickness, green density -> shrinkage -> fired
  dielectric thickness -> capacitance, field at rated voltage -> DC-bias loss, IR degradation.
- Board-flex design-rule area: flex crack, soft termination (and its Ag-migration side effect), layout,
  detection tests; AEC-Q200 life-voltage contradiction (2x superseded by 1x).
- Names are provisional; rename with `migrate.py` once real fab terms are known.
