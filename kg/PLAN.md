# MLCC Knowledge Graph — Plan

_Status: plan only, nothing built yet. Created 2026-12-08._

## 1. Goal

Turn the MLCC wiki (`wiki/`, 264 pages, ~3 000 directed wikilinks) into a typed knowledge graph that:

1. links process → structure → property → failure mode → mitigation → test, so multi-hop questions can be answered by graph traversal (e.g. "C is out of spec — which upstream measurement items should be checked first?");
2. carries a **low-level process layer** (sub-steps, parameter definitions, measurement items) that real production data can later attach to;
3. keeps every value traceable to a source, and keeps proprietary data out of the repo.

Approach agreed: **extract the type layer from the wiki now with provisional names, and reconcile names against real data later.**

## 2. What the wiki already provides

| Asset | Count | Becomes |
|---|---|---|
| Pages by type | 115 concept, 91 source, 50 entity, 4 query, 1 comparison | nodes |
| Wikilinks | ~3 000 unique directed (untyped) | `mentions` edges; candidates for typed edges |
| Frontmatter | type, sources, entity class tag | node type, provenance |
| `Contradiction` callouts | 30 | `contradicts` edges between Claims |
| Cited numeric statements | ~270 lines | Claim nodes |
| Sub-step table (`wiki/queries/mlcc-process-substeps-and-equipment.md`) | ~44 rows, 16 steps | SubStep + Equipment nodes |
| Design parameters (`mlcc-design` skill, `simulator/`) | green dielectric / electrode thickness, print pattern, margins, layer count, cover, shrinkage | ParameterDef (role = design), with formulas |
| Measurement methods named in wiki | ~20–25 | MeasurementItem nodes |
| Process set-points with literature ranges | ~80–120 (estimate) | ParameterDef (role = setpoint) + Claim |
| `skills/mlcc-part/data/*.json` | 29 parts, class and code tables | Part, DielectricClass instances |

Weak spots: binder burnout, re-oxidation, chamfering and cutting have few parameter tables; stay at ProcessStep level until more sources exist. Most numeric ranges are patent embodiments or equipment specs, **not production settings**.

## 3. Decisions

| # | Decision | Alternatives considered | Why |
|---|---|---|---|
| D1 | Store as **JSON** (JSONL nodes/edges), load with NetworkX or similar | Kùzu (embedded graph DB), Neo4j | Smallest setup; diffable; can move to a DB later without changing the source files |
| D2 | **Regenerate `build/` every time**; commit only sources and build scripts | Commit build output | No drift between sources and graph; review happens on sources |
| D3 | Labels in **English**, **Korean as aliases** | Korean-first; English only | Wiki and literature are English; in-house data is likely Korean, so Korean aliases help mapping |
| D4 | **Semantic IDs, migratable** (redirect table + migration script) | Opaque type-prefixed numbers (`PRM-0042`) | Readable in reviews and diffs; real terminology may differ from the wiki because of domain differences and organizational silos, so IDs must be re-keyable without breaking references |
| D5 | Low-level definitions live in **`kg/registry/` (YAML)**, not inside wiki pages | Dataview inline fields in every page | Hundreds of parameter definitions would clutter narrative pages; registry is easier to validate and migrate. Wiki pages link to registry entries; page-level typed relations may still use inline fields |
| D6 | **Graph for definitions and relations, tables for values** | One node per measurement | 100 % sort runs at ~10⁶ parts/h; per-value nodes would explode the graph. KG holds lot-level aggregates and pointers only |
| D7 | Literature ranges are **Claims**, never Specs | Treat ranges as spec limits | They are patent examples / vendor specs, not this organization's limits |
| D8 | Public graph in repo + **private overlay** from `$MLCC_DATA_DIR` | Everything in repo | Follows the existing data-governance rule: measured/proprietary data never committed |

## 4. Schema v0

### 4.1 Node types

Upper layer (page level):

| Type | Examples |
|---|---|
| Material | BaTiO₃, Ni, CaZrO₃, Dy dopant |
| ProcessStep | slurry, tape casting, electrode printing, lamination, cutting, binder burnout, sintering, re-oxidation, chamfering, termination, plating, test/sort |
| Property | capacitance, DC-bias loss, TCC, ageing, ESR, IR, breakdown voltage |
| Mechanism | oxygen-vacancy migration, domain-wall motion, core-shell formation |
| FailureMode | flex crack, thermal-shock crack, IR degradation, delamination |
| Mitigation | soft termination, keep-out rule, preheat rule |
| Model | Prokopowicz-Vaskas, Weibull, two-mode BME model |
| Test / Standard | AEC-Q200 #21, IEC 60384-22 damp heat / AEC-Q200, IEC 60384 |
| Company / Series / Part / DielectricClass | Murata / GCM / GCM21BC71E106KE36L / X7S |
| Person / Org | from entity pages |
| Source | wiki source page or raw note |
| Claim | reified statement: subject, value, unit, conditions, grade, source |

Low-level process layer:

| Type | Content |
|---|---|
| SubStep | sub-step of a ProcessStep (e.g. tape casting → coating, drying, winding, sheet inspection) |
| Equipment | equipment class (doctor-blade caster, β-gauge, XRF gauge, rotary test handler) |
| ParameterDef | a controllable or designed quantity; `role` ∈ {design, setpoint, material, output} |
| MeasurementItem | what is measured, how, where and when (method, instrument, condition) |
| Spec / Recipe | *(Phase 5)* target and limits per product, versioned with validity dates |
| Lot | *(Phase 5, private)* instance reference only |

`DesignParam` from the first sketch is folded into `ParameterDef(role=design)`.

### 4.2 Relation vocabulary (v0, ~20)

`part_of`, `precedes`, `uses_equipment`, `used_in`, `has_param`, `measured_by`, `propagates_to` (with sign and optional formula), `controls`, `affects` (sign), `explains`, `causes`, `can_induce`, `mitigated_by`, `detected_by`, `defines`, `qualified_to`, `makes`, `contains`, `has_class`, `predicts`, `supported_by`, `contradicts`, `mentions` (untyped fallback), plus SKOS-style `broader` / `narrower` / `same_as` for reconciliation.

Every extracted edge carries `evidence` (quoted span), `source` (citation key), `extracted_by` (rule / llm / manual) and `status`.

### 4.3 Node record (registry)

```yaml
- id: param.tape_casting.dry_thickness
  type: ParameterDef
  role: setpoint
  label: Dry green-sheet thickness
  aliases:
    - {term: "건조 두께", lang: ko, scope: wiki}
  definition: Thickness of the cast dielectric sheet after drying, before stacking.
  unit: µm
  measurement_condition: inline gauge after dryer
  status: provisional        # provisional | confirmed | deprecated
  evidence: [{source: tdk-us7632369, quote: "..."}]
```

## 5. IDs, migration and silos

### 5.1 ID grammar
- `<type>.<process-or-area>.<name>`, lowercase snake_case segments. Examples: `param.tape_casting.dry_thickness`, `meas.plating.ni_thickness_xrf`, `substep.tape_casting.coating`.
- Encode only the process / area, **never the sub-step**; sub-step membership is a `part_of` edge (sub-step boundaries differ between organizations).
- An ID is never reused for a different meaning; retired IDs stay as `deprecated` tombstones.

### 5.2 Migration (re-key)
- `kg/schema/id_redirects.yaml`: `old_id → new_id`, date, reason.
- `kg/extract/migrate.*` rewrites every ID holder in one pass: `registry/`, `overrides/`, inline relations in wiki pages, and (when run with access) the private crosswalk.
- Build resolves redirects; chains A→B→C collapse to A→C; cycles are errors.

| Change | Handling |
|---|---|
| Rename | change `label` / `aliases` only — no ID change |
| Re-key (adopt in-house term) | redirect + migration |
| Merge | both IDs redirect to the survivor |
| Split | old ID kept as `broader`; new IDs `narrower`; references to the old ID flagged "reassign" |

### 5.3 Silo handling
- **Scoped aliases** (`term`, `lang`, `scope` = wiki / team / system) cover synonyms across departments.
- **Homonyms** (same term, different meaning by scope) are flagged by lint when one term maps to different IDs.
- **Crosswalk keyed by location, not name:** `(system, table, column) → id`, stored only in `$MLCC_DATA_DIR/kg/crosswalk.csv`.
- **Meaning is anchored by definition**, unit and measurement condition, not by the name; reconciliation compares these fields.
- **Term decisions are logged** (`kg/schema/decisions.md`: which silo's term became canonical, when, why).

## 6. Layout

```
kg/
  PLAN.md          this file
  AUTHORING.md     how to write nodes, claims and edges; lint reference
  README.md        commands and file map
  schema/          node types, relation vocabulary, ID grammar, id_redirects.yaml, decisions.md
  registry/        concepts, substeps, params, measurements (+ equipment), claims, edges (source of truth)
  extract/         build, lint, migrate, query, viewer, seed_substeps (candidate extractor planned)
  overrides/       manual corrections that survive re-extraction
  viewer/          viewer page template
  examples/        fictional crosswalk
  build/           generated nodes.jsonl / edges.jsonl / viewer.html (gitignored)

$MLCC_DATA_DIR/kg/ (private, never committed)
  crosswalk.csv    (system, table, column) → id
  instances/       specs, recipes, lots, aggregates
```

## 7. Phases

| Phase | Work | Output | Done when |
|---|---|---|---|
| 0 | Fix schema v0, relation vocabulary, ID grammar, statuses, layout | `kg/schema/*` | schema files validate a hand-written sample |
| 1 | Deterministic base graph: pages → nodes, wikilinks → `mentions`, frontmatter → type/provenance, `mlcc-part` JSON → Part | `build/` from script | ~300 nodes / ~3 000 edges, zero dangling refs |
| 2 | Process layer extraction (all `provisional`, each with evidence): (1) SubStep + Equipment from the sub-step page; (2) design ParameterDefs from `mlcc-design` / simulator with units and formulas; (3) MeasurementItems with named methods; (4) set-point ParameterDefs + literature-range Claims for the pilot chain | `registry/*.yaml` | pilot chain fully represented |
| 3 | Typed relations: pilot chain (`propagates_to`, `measured_by`, `can_induce` from defect tables) and design-rule / reliability area (`affects`, `mitigated_by`, `detected_by`) | typed edges with evidence | ~10 % sample reviewed by a person |
| 4 | Validation: schema, units, orphans, KG lint (§8); demo multi-hop queries | lint report, example queries | lint clean; queries return sensible paths |
| 5 | *(later, with real data)* crosswalk, `provisional → confirmed`, splits/merges, Spec/Recipe/Lot tables, predicted-vs-measured link to the simulator | private overlay | first real data set mapped |

**Pilot chain:** slurry viscosity → wet thickness (blade gap) → wet area weight (β/X-ray gauge) → dry thickness → green density → firing shrinkage *s* → fired dielectric thickness *d* (design: green = fired ÷ (1 − s)) → capacitance *C* and field *E* (DC-bias loss, breakdown).

## 8. KG lint checks

- ID grammar violations
- references to deprecated or redirected IDs
- redirect cycles and chains longer than one hop
- alias collisions within a scope; homonyms across scopes
- nodes missing `definition` or `unit` (ParameterDef, MeasurementItem)
- data still pointing at a split (`broader`) node
- edges without evidence or source
- relation types outside the vocabulary; type constraints (e.g. `measured_by` must end at a MeasurementItem)

## 9. Open questions

- Exact relation constraints per type pair (domain/range table) — settle in Phase 0.
- Whether page-level typed relations also go into wiki pages as Dataview inline fields, or only into `overrides/`.
- Scope values for aliases (team names vs system names) — depends on the organization.
- Which in-house systems (MES, SPC, QA) will supply the first crosswalk.
- Claim grading scale (standard / vendor spec / peer-reviewed / patent example / general practice).

## Change history

- 2026-12-08: Plan created. Decisions D1–D8, schema v0, semantic migratable IDs, silo handling, phases 0–5.
- 2026-12-08: Local pilot implemented (Phases 0–3, partial data): schema files, 44 seeded sub-steps, 18 ParameterDefs, 8 MeasurementItems, 13 Claims, 47 typed edges with evidence; build/lint/migrate/query scripts; see README.md.
- 2026-12-08: Added AUTHORING.md (node/edge authoring procedure) and the single-file viewer (viewer/template.html, extract/viewer.py); §6 layout updated to the implemented files.
- 2026-12-08: Detailed expansion: seven topic registries (process front/print-stack/thermal/termination-test, electrical and mechanical-environmental reliability, dielectric physics); 1,882 nodes, 1,130 typed edges, 786 claims. Units and relation domains extended; viewer map now focuses on the selected chain. See README.md Coverage.
- 2026-12-08: Added registry/geometry.yaml: green chip size (incl. attached side-margin sheet), green stack thickness set at the final press (layers, sheet and electrode thickness, press compaction) and green margins, and shrinkage edges to fired chip L/W/T, margins, cover and overlap (previously shrinkage reached only dielectric thickness and overlap area).
- 2026-12-09: Gap-closing pass: six research notes (printing → electrode thickness, tape/lamination/cutting, reoxidation/burnout/chamfering, termination/plating, dielectric/reliability, measurement methods), each verified against its sources before wiki ingest, then encoded: 2,781 nodes, 2,104 typed edges, 1,399 claims (68 superseded), 126 contradicts. Errors found on the way include NaNbO₃ direction, Zr/Sn T_C slopes, E_k 2.8 → 2.58 eV, a stainless-steel binder-burnout recipe carried into MLCC pages, and a mislabelled 726-per-10,000 IR figure.
- 2026-12-08: Nine wiki errors found during the build (PO₂, Polotai rate, Zr/Sr direction, X7R/X8R T_C, Chun 2024, NEPP 0.999²⁰⁰, flex-termination ESL) re-checked and corrected in the wiki; the old figures stay as `superseded` claims quoting the correction notes and their `contradicts` edges are marked resolved.
- 2026-12-08: Expansion pass over all topic files (gaps, isolated nodes, measurement items, new wiki content): 2,364 nodes, 1,794 typed edges, 1,094 claims, 77 contradicts; green cover thickness added; two duplicate paste-shrinkage parameters merged; schema units extended.
