# Authoring the MLCC knowledge graph

How nodes and edges are written, checked and built into the graph. The design and its reasons are in
[PLAN.md](PLAN.md); the command list is in [README.md](README.md). This file is the working procedure.

## 1. Pipeline at a glance

```
wiki/**/*.md ──────────────┐  (rule)   pages, wikilinks, entity pages
skills/mlcc-part/data ─────┤  (rule)   parts, series, companies, dielectric classes
kg/registry/*.yaml ────────┤  (manual) semantic nodes, claims, typed edges   ← you edit these
kg/overrides/*.yaml ───────┤  (manual) local corrections, same format
$MLCC_DATA_DIR/kg/crosswalk.csv ┘ (private, optional) column names as scoped aliases
            │
            ▼  extract/build.py
kg/build/nodes.jsonl, edges.jsonl, report.json      (regenerated, never committed)
            │
            ├─ extract/lint.py      schema, ids, aliases, evidence quotes   (exit 1 on errors)
            ├─ extract/query.py     show / find / upstream / downstream / path
            └─ extract/viewer.py    kg/build/viewer.html (single-file viewer)
```

Rules that hold everywhere:

- **The registry is the source of truth** for semantic nodes and typed edges. Everything in `build/` is derived.
- **The graph holds definitions, not values.** A sheet thickness is a `ParameterDef`; "0.5–30 µm in a patent" is a `Claim` about it. Real specs, recipes and measured data never enter this repo; they live under `$MLCC_DATA_DIR`.
- **Every causal edge carries a verbatim quote** from a wiki page (or a repo file) that lint can find.
- **All names are provisional** until reconciled with in-house terms. Rename with `migrate.py`, never by hand-editing ids.

## 2. Layers and who writes them

| Layer | Node types | Written by | Where |
|---|---|---|---|
| Document | `WikiPage` | build (rule) | one per wiki page; wikilinks become `mentions` |
| Entities | `Company`, `Series`, `Material`, `Standard`, `Person`, `Org` | build (rule) from the entity page's class tag | override by a registry node with the same `described_by` |
| Products | `Part`, `Series`, `Company`, `DielectricClass` | build (rule) from `vendor_parts.json` | `MFR_PAGE` / `SERIES_PAGE` in `build.py` map vendors to entity pages |
| Domain | `ProcessStep`, `Property`, `Mechanism`, `FailureMode`, `Mitigation`, `Test`, `Standard`, `Model` | hand | `registry/concepts.yaml` |
| Process | `SubStep` | seeded once by `seed_substeps.py`, then hand | `registry/substeps.yaml` |
| Process | `ParameterDef` | hand | `registry/params.yaml` |
| Process | `MeasurementItem`, `Equipment` | hand | `registry/measurements.yaml` |
| Evidence | `Claim` | hand | `registry/claims.yaml` |
| Edges | all typed relations | hand | `registry/edges.yaml` (or an `edges:` list in any registry file) |

Any registry file may hold both `nodes:` and `edges:`. Split files by topic when one passes ~300 lines.

## 3. Adding a node

### 3.1 Pick the type

| If the thing is… | Type | Required fields (besides `id`, `type`, `label`) |
|---|---|---|
| a line step (tape casting, firing) | `ProcessStep` | `described_by` |
| an operation inside a step (drying, coating) | `SubStep` | `part_of` (a `step.*` id) |
| a quantity you set, design or get out of a step | `ParameterDef` | `role`, `definition`, `unit` |
| how a quantity is measured, with method and condition | `MeasurementItem` | `definition`, `unit`, `method` |
| a machine or gauge | `Equipment` | — |
| a product characteristic (C, IR, DC-bias loss) | `Property` | `described_by` |
| a way parts fail (flex crack, IR degradation) | `FailureMode` | `described_by` |
| a physical cause behind a failure (O-vacancy migration) | `Mechanism` | `described_by` |
| a design or process countermeasure | `Mitigation` | `described_by` |
| a qualification or inspection method | `Test` | `described_by` |
| an equation or model | `Model` | `described_by` |
| a value reported by a source | `Claim` | `about`, `value_text`, `grade`, `evidence` |

`ParameterDef.role` is one of `design` (chosen at design time: layer count, margins), `setpoint` (machine setting: blade gap, peak temperature), `material` (formulation: binder content) or `output` (result of a step: dry thickness, shrinkage).

Allowed units, roles, grades and statuses are listed in `schema/node_types.yaml`. Add a unit there before using it.

### 3.2 Write the id

Grammar: `^[a-z]+(\.[a-z0-9_]+){1,2}$`, that is `<prefix>.<name>` or `<prefix>.<area>.<name>`.

- The prefix comes from the type (`param`, `meas`, `substep`, `fail`, …; see `id_prefix` in `node_types.yaml`).
- The area is a **process step or domain area** (`slurry`, `tape_casting`, `sintering`, `design`, `test`), **never a sub-step**. Sub-step membership is an edge (`has_param`, `part_of`), because sub-step boundaries differ between organizations.
- The name is semantic, snake_case, English: `param.tape_casting.dry_thickness`, not `param.p017`.
- An id is never reused for another meaning, even after it is retired.

### 3.3 Fill the record

```yaml
- {id: param.tape_casting.dry_thickness, type: ParameterDef, role: output, unit: µm,
   described_by: tape-casting-mlcc,
   label: Dry green-sheet thickness,
   definition: "Dielectric green-sheet thickness after drying, before printing and lamination.",
   aliases: [{term: 건조 시트 두께, lang: ko, scope: wiki},
             {term: h_BT, lang: en, scope: mlcc-design}],
   status: provisional}
```

- `label` is the English display name. `definition` anchors the meaning; two silos' terms are matched on definition, unit and condition, not on the name.
- `described_by` is a wiki slug (no path, no extension). Lint fails if the page does not exist.
- **Aliases are scoped.** `scope: wiki` for the wiki's own terms, the tool name for a tool's vocabulary (`mlcc-design`), `<system>.<table>` for in-house columns (added automatically from the crosswalk). The same term in one scope may point to one id only; the same term in different scopes may point to different ids (lint reports these homonyms as INFO).
- Korean terms go in as aliases with `lang: ko`. They are searchable in `query.py` and the viewer.
- `MeasurementItem` may carry a `condition:` map (frequency, voltage, preconditioning…). Keep it as data, not prose.
- `status`: `provisional` (default for everything taken from the wiki) → `confirmed` (checked against real data) → `deprecated` (kept as a tombstone).

### 3.4 Claims

A `Claim` records what a source says about a node. It is never this project's spec.

```yaml
- {id: claim.slurry.filter_rating, type: Claim, about: param.slurry.filter_rating, grade: patent_example,
   value_text: "1–2 µm", value: {min: 1, max: 2, unit: µm},
   sources: [sem-us7229035, tdk-us7632369],
   evidence: {page: slurry-preparation-mlcc, quote: "Filter rating | 1–2 µm"}}
```

- `grade`, strongest first: `standard`, `vendor_spec`, `peer_reviewed`, `textbook`, `patent_example`, `derived`, `general_practice`, `superseded`. Wiki statements marked **(g)** are `general_practice`.
- `value` is optional structured data (`min`/`max`/`nominal`, `unit`); `value_text` keeps the wording.
- `sources` uses the wiki's citation keys; `wiki` when the value is the wiki's own synthesis.
- Two claims that disagree get a `contradicts` edge. The weaker or outdated one is graded `superseded`, never deleted. Every `> [!warning] Contradiction` callout in the wiki is a candidate pair.

### 3.5 Granularity (detailed)

The graph is built at fine granularity, because in-house data is recorded per step, per zone and per condition. Coarse concepts stay as the generic parents.

- **Process defects are area-scoped**: `fail.<area>.<defect>` (`fail.tape_casting.pinhole`, `fail.lamination.delamination`, `fail.sintering.delamination`). Each links `broader` to the generic failure mode when one exists (`fail.sintering.delamination -broader-> fail.delamination`; A broader B means B is the more general concept). A process defect that can become a field failure gets `can_induce` to it (`fail.sintering.internal_void -can_induce-> fail.ir_degradation`).
- **One parameter per controllable or measurable quantity**, not per topic: binder burnout heating rate, hold temperature, hold time and atmosphere are four `ParameterDef`s, not one "burnout profile". Split by profile segment or zone when the wiki gives separate values.
- **One measurement item per method and condition** (`meas.test.ir_25c` vs `meas.test.ir_125c` if the wiki gives both).
- **Mitigations are area-scoped when they are process actions** (`mitig.sintering.slow_cooling`) and global when they are part or board design choices (`mitig.soft_termination`, `mitig.flex_layout`).
- **Every number on a page becomes a `Claim`** on the node it describes, with grade and quote.
- Field-level properties, mechanisms, tests, models and standards are global (`prop.*`, `mech.*`, `test.*`, `model.*`, `std.*`, `fail.<name>`); check `query.py find` before creating one.

### 3.6 Files and shared nodes

Topic files live side by side in `registry/` (`proc_thermal.yaml`, `rel_electrical.yaml`, …); `build.py` reads them all. A file defines its own area's nodes under `nodes:`. Cross-cutting nodes it needs but does not own (a property, a generic failure mode, a test) go under `shared_nodes:`: several files may declare the same shared id, and the loader keeps the first declaration of that id and type. Consolidate shared nodes into `concepts.yaml` during review. `gaps:` (free text, not loaded) records relations the wiki implies but does not state.

Set `KG_BUILD_DIR` to build into another directory (for example when several people build at once).

## 4. Adding an edge

```yaml
- {from: param.slurry.binder_content, rel: propagates_to, to: param.tape_casting.green_density,
   sign: "-", extracted_by: manual,
   evidence: {page: green-density-vs-shrinkage, quote: "Higher binder content → lower green density"}}
```

### 4.1 Pick the relation

| Relation | From → to | Use when | Signed |
|---|---|---|---|
| `propagates_to` | ParameterDef → ParameterDef | an upstream quantity sets a downstream one (often with a formula) | yes |
| `affects` | ParameterDef, Material → Property, FailureMode | a quantity changes a product property or failure rate | yes |
| `can_induce` | ProcessStep, SubStep, ParameterDef, Mitigation, FailureMode → FailureMode | a step, setting or countermeasure can create a defect; a process defect can turn into a field failure (a risk, not a slope) | no |
| `causes` | Mechanism → FailureMode, Property | physical mechanism behind a failure | no |
| `mitigated_by` | FailureMode → Mitigation | countermeasure | no |
| `detected_by` | FailureMode → Test, MeasurementItem | how the failure is found | no |
| `defines` | Standard → Test | the standard specifies the test | no |
| `has_param` | ProcessStep, SubStep → ParameterDef | where a parameter lives | no |
| `measured_by` | ParameterDef, Property → MeasurementItem | how a quantity is measured | no |
| `uses_equipment` | SubStep, MeasurementItem → Equipment | machine used | no |
| `part_of` | SubStep, MeasurementItem, ParameterDef → ProcessStep, SubStep | membership (usually set with the node's `part_of` field) | no |
| `precedes` | ProcessStep, SubStep → same | line order | no |
| `contradicts` | Claim → Claim | sources disagree | no |
| `broader` / `narrower` / `same_as` | any → any | splits, merges, equivalences | no |

`makes`, `contains`, `has_class`, `about`, `described_by`, `supported_by` and `mentions` are produced by the build; do not write them by hand.

How to choose between the influence relations:

- Is there a monotone "more → more/less" statement or a formula between two quantities? Use `propagates_to` (both ends are parameters) or `affects` (the end is a property or failure rate), with a sign.
- Does the source only say "X can cause defect Y" (a risk, a defect table row)? Use `can_induce`, no sign.
- Is the from-end a mechanism, not a quantity? Use `causes`.

### 4.2 Attributes

| Field | Meaning |
|---|---|
| `sign` | `"+"` more → more, `"-"` more → less. Only on signed relations (lint warns otherwise). Quote it: YAML reads a bare `-` as a list. |
| `formula` | the relation as written in the source, e.g. `"C = εr·ε0·A·N/d"`, `"s = 1 − (ρg/ρf)^(1/3)"` |
| `evidence` | `{page: <wiki slug>, quote: "<verbatim text>"}` or `{file: <repo path>, quote: ...}` |
| `confidence` | 0–1, only when the link is an inference rather than a statement |
| `note` | short caveat (scope, anisotropy, which test) |
| `extracted_by` | `manual` for hand-written edges |

### 4.3 Evidence quotes

Lint normalizes both the page and the quote before matching: wikilinks become their label (`[[slug|label]]` → `label`), markdown links become their text, `**`, `*` and backticks are removed, and all whitespace collapses to single spaces. So:

- Copy the sentence from the page and drop the markup; table cells keep their `|` separators (`"Cracks, curl | Uneven or too-fast drying"`).
- Quote the shortest span that states the relation. Do not paraphrase.
- Causal relations (`propagates_to`, `affects`, `can_induce`, `causes`, `mitigated_by`) without evidence get a WARN. Fix it or leave it with a `note` and `confidence` saying why.
- If the wiki does not state the relation, add it to the wiki first (with its own citation) and then quote the wiki.

## 5. Finding candidates in the wiki

Where edges and claims hide, roughly in order of yield (counts as of 2026-12-08):

| Pattern | Size | Becomes |
|---|---|---|
| Arrow sentences ("Higher binder content → lower green density") | ~300 lines on 92 concept pages | `propagates_to` / `affects` with sign |
| Defect tables (`Defect \| Cause`, `Too much X \| effect`) | ~40 rows on 10 pages | `can_induce` (+ new `FailureMode` nodes) |
| Formulas in `$$` blocks | many | `propagates_to` / `affects` with `formula` |
| Mitigation and test sections of design-rule / reliability pages | ~11 pages | `mitigated_by`, `detected_by`, `defines` |
| `> [!warning] Contradiction` callouts | ~30 | two `Claim`s + `contradicts` |
| `Parameter \| Value \| Source` tables | ~10 tables | `Claim`s, not edges |
| `mlcc-process-substeps-and-equipment` query page | 44 rows | `SubStep` (seeded) and `Equipment` / `MeasurementItem` |

Many arrow sentences restate one relation or explain rather than assert; expect far fewer edges than candidate lines.

A candidate extractor (`extract/candidates.py`, writing `kg/candidates/*.yaml` with quote, page and alias-based node guesses for review) is planned but not written yet. Until then, grep is enough:

```bash
grep -n "→" wiki/concepts/<page>.md
grep -nE "^\| *(Defect|Cause|Too )" wiki/concepts/*.md
grep -rn "\[!warning\] Contradiction" wiki/
```

### 5.1 Filling gaps from new sources (research → verify → ingest → KG)

When the wiki gives a value but no stated direction, do not encode a guess. Close the gap in four steps, each done by a different pass so one reader's misreading cannot reach the graph unchecked:

1. **Research note** (`resources/<area>/gap-NN-*.md`): primary sources only; every finding has a location and a short verbatim quote; every relation is labelled STATED, DERIVED (arithmetic shown), INFERRED or NOT FOUND; contradictions with sources and with the wiki are listed, not resolved.
2. **Verification** (same file): a separate pass re-opens every cited source and tags each direction line `[verified]`, `[corrected: …]`, `[rejected: …]` or `[unverifiable: …]`, then appends a `## Verification` section with counts. Blocked or snippet-only sources can never verify a line.
3. **Wiki ingest**: only verified or corrected items become facts, each relation written as one self-contained sentence with conditions and a citation key (so it can be quoted as evidence). Old wiki wording that turns out wrong stays visible in a `Correction` callout.
4. **KG**: encode from those sentences; a corrected value supersedes the old claim (`grade: superseded`, quote pointing at the correction callout) instead of deleting it; INFERRED, unverifiable and not-found items go to `gaps:`.

The 2026-12-09 pass used this on six areas; the verification step changed or rejected about 1 in 7 direction lines, and several errors already in the wiki were found this way (see wiki/log.md 2026-12-09).

## 6. Procedure for one process step or topic

1. Read the step's wiki page(s) and list the quantities, defects, measurements and countermeasures they name.
2. Add missing nodes: `ParameterDef` (with role, unit, definition), `MeasurementItem`, `Equipment`, `FailureMode`, `Mitigation`. Give each a Korean alias.
3. Place parameters: `has_param` from the `SubStep` where they are set or produced; `measured_by` to their measurement.
4. Add influence edges with sign, formula and evidence quote.
5. Add `Claim`s for the numbers the pages give, with grade and evidence.
6. Run `build.py` and `lint.py` until there are 0 errors; read every WARN.
7. Check the chain reads right: `query.py upstream <property>` and the viewer's column map. The net signs must make physical sense.
8. Log naming decisions that were not obvious in `schema/decisions.md`.

## 7. Renaming, merging, splitting

| Change | Do |
|---|---|
| Better label or extra synonym | edit `label` / add an alias. The id stays. |
| Re-key to an in-house term | `python3 kg/extract/migrate.py OLD NEW --reason "..."` (try `--dry-run` first; add `--private $MLCC_DATA_DIR` to rewrite the private crosswalk too) |
| Merge two nodes | keep the survivor, set the other `status: deprecated`, link `same_as` |
| Split one node | add the new nodes, link them `narrower` from the old one, mark the old one `deprecated`, reassign its edges |

`migrate.py` rewrites whole-id matches in `registry/`, `overrides/` and the optional private dir, appends `{from, to, date, reason}` to `schema/id_redirects.yaml`, and logs a line in `schema/decisions.md`. It refuses a prefix change (that is a type change), an existing target id, a retired target id and anything that would form a redirect cycle. The build resolves redirects, so old ids in queries and crosswalks still find the new node. It does not yet rewrite ids inside wiki pages (none exist there today).

## 8. Private data

- The crosswalk `(system, table, column) → id` lives in `$MLCC_DATA_DIR/kg/crosswalk.csv`. `build.py` reads it automatically when the variable is set, or takes `--crosswalk PATH`. See `examples/crosswalk.example.csv` for the format (fictional rows).
- With a crosswalk, `build/` contains private column names. `viewer.py` refuses to bake a page in that state; rebuild without the crosswalk before sharing a viewer.
- Specs, recipes, lots and measurements are never written to `registry/`. They are instance data for the private overlay (PLAN.md §5, Phase 5).

## 9. Build, inspect, view

```bash
python3 kg/extract/build.py                 # base graph + registry -> kg/build/
python3 kg/extract/lint.py                  # add --quiet to hide INFO
python3 kg/extract/query.py upstream prop.capacitance
python3 kg/extract/query.py show 소성 수축률
python3 kg/extract/query.py path param.tape_casting.blade_gap prop.dc_bias_loss
python3 kg/extract/viewer.py                # kg/build/viewer.html
```

`build.py` layers, later ones winning on id collisions: wiki pages → entity pages → vendor parts → registry → overrides → crosswalk aliases. `report.json` lists counts by type, relation and origin, plus the top dangling wikilinks.

The viewer (`viewer/template.html`, baked by `viewer.py`) has a column map from process steps to failures and countermeasures, a force-directed view of the whole graph, a detail panel (definition, aliases, claims with quotes, signed upstream/downstream chains) and alias search.

## 10. Lint reference

| Code | Level | Fix |
|---|---|---|
| `id-grammar`, `id-prefix` | ERROR | rename the id to the grammar / the type's prefix |
| `dup-id` | ERROR | one id per node across all registry files |
| `unknown-type`, `unknown-rel` | ERROR | use the vocabulary in `schema/`, or extend it there first |
| `bad-domain`, `bad-range` | ERROR | wrong relation for these node types (see §4.1) |
| `dangling-edge` | ERROR | the edge points at an id that no layer defines |
| `missing-field`, `bad-role`, `bad-grade`, `bad-status`, `bad-unit` | ERROR | complete the record; add new units to `node_types.yaml` |
| `missing-page` | ERROR | `described_by` slug does not exist in `wiki/` |
| `evidence-not-found`, `evidence-missing-source` | ERROR | the quote is not verbatim (after normalization) in the cited page or file |
| `alias-collision` | ERROR | one term, one scope, two ids: rename one alias or narrow its scope |
| `redirect-cycle`, `redirected-id-defined` | ERROR | fix `id_redirects.yaml` / rename the record |
| `crosswalk-missing-id` | ERROR | a crosswalk row points at an unknown id |
| `stale-id` | WARN | a record still uses a redirected id; run `migrate.py` |
| `no-evidence` | WARN | add a quote, or a `note` + `confidence` |
| `sign-on-unsigned` | WARN | remove the sign or use a signed relation |
| `deprecated-ref` | WARN | a hand-written edge touches a deprecated node |
| `homonym` | INFO | same term, different ids in different scopes; expected across silos, check it is intended |
| `unmeasured-param` | INFO | non-design parameter without `measured_by` |

## Change history

- 2026-12-09: Added §5.1, the research → verify → ingest → KG procedure for closing gaps; superseded claims quote the wiki correction callout.
- 2026-12-08: Integration notes: when two topic files declare the same quantity, link them `same_as` and let the integrator merge (redirect + decisions.md); a non-monotonic relation keeps its signed edge with a `note` and lower `confidence`.
- 2026-12-08: Topic files no longer keep `shared_nodes:` after integration; un-owned shared nodes move to `concepts.yaml`/`params.yaml` or the owning topic file. Unit list and relation domains extended (affects, causes, has_param, measured_by).
- 2026-12-08: Added §3.5 granularity rules, §3.6 topic files and shared_nodes; can_induce may start at a FailureMode.
- 2026-12-08: Created. Pipeline, node and edge authoring rules, evidence normalization, candidate sources, per-topic procedure, migration, private data, lint reference.
