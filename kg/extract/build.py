"""Build the MLCC knowledge graph into kg/build/ (regenerated every run, never committed).

Layers, in order (later layers win on id collisions):
  1. wiki pages        -> WikiPage nodes + `mentions` edges (rule)
  2. entity pages      -> Company/Series/Material/... nodes by class tag (rule)
  3. vendor parts      -> Part/Series/Company/DielectricClass nodes (rule, from skills/mlcc-part data)
  4. registry/*.yaml   -> curated semantic nodes and typed edges (manual)
  5. overrides/*.yaml  -> local corrections (same format as registry)
  6. crosswalk (opt.)  -> external column names as scoped aliases; private, never in the repo

usage: python3 kg/extract/build.py [--crosswalk PATH]
       crosswalk default: $MLCC_DATA_DIR/kg/crosswalk.csv if it exists
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter

from common import (BUILD, LINK_RE, OVERRIDES, ROOT, load_schema, load_yaml, read_registry,
                    redirect_map, slug_to_seg, wiki_id, wiki_pages, write_jsonl)

PARTS_JSON = os.path.join(ROOT, "skills", "mlcc-part", "data", "vendor_parts.json")
# vendor name in parts data -> wiki entity slug
MFR_PAGE = {"Murata": "murata", "Samsung": "samsung-electro-mechanics", "TDK": "tdk", "KEMET": "kemet",
            "Taiyo Yuden": "taiyo-yuden", "Yageo": "yageo"}
# (vendor, PN letter prefix) -> wiki series slug, where a page exists
SERIES_PAGE = {("Murata", "GRM"): "murata-grm-series", ("Samsung", "CL"): "samsung-cl-series"}
# node fields that hold a reference to another node -> relation emitted
REF_FIELDS = {"part_of": "part_of", "about": "about"}
REL_KEYS = ("from", "rel", "to")


class Graph:
    def __init__(self, schema):
        self.schema = schema
        self.nodes = {}
        self.edges = {}
        self.redirects = redirect_map(schema["redirects"])

    def rid(self, nid):
        return self.redirects.get(nid, nid)

    def add_node(self, node, origin):
        node = dict(node)
        node["id"] = self.rid(node["id"])
        node.setdefault("extracted_by", origin)
        old = self.nodes.get(node["id"])
        if old:
            merged = dict(old)
            merged.update(node)
            node = merged
        self.nodes[node["id"]] = node
        return node["id"]

    def add_edge(self, src, rel, dst, origin, **attrs):
        src, dst = self.rid(src), self.rid(dst)
        key = (src, rel, dst)
        edge = dict(self.edges.get(key, {}))
        edge.update({"from": src, "rel": rel, "to": dst})
        edge.setdefault("extracted_by", origin)
        edge.update({k: v for k, v in attrs.items() if v is not None})
        self.edges[key] = edge


def entity_id(types, cls, slug):
    t = types["entity_class_map"][cls]
    return types["types"][t]["id_prefix"] + "." + slug_to_seg(slug), t


def layer_wiki(g, types, owned):
    """owned: wiki slug -> registry id for entity pages a curated node already represents."""
    slugs, entity_nodes = {}, {}
    pages = list(wiki_pages())
    for slug, rel, fm, _ in pages:
        slugs[slug] = rel
        g.add_node({"id": wiki_id(slug), "type": "WikiPage", "label": fm.get("title", slug),
                    "path": "wiki/" + rel, "page_type": fm.get("type"), "status": fm.get("status")}, "rule")
    dangling = Counter()
    for slug, rel, fm, body in pages:
        for m in LINK_RE.finditer(body):
            target = m.group(1).strip()
            if target == slug:
                continue
            if target in slugs:
                g.add_edge(wiki_id(slug), "mentions", wiki_id(target), "rule")
            else:
                dangling[target] += 1
        if fm.get("type") == "entity":
            classes = [t for t in (fm.get("tags") or []) if t in types["entity_class_map"]]
            if len(classes) == 1:
                nid, t = entity_id(types, classes[0], slug)
                if slug in owned:
                    entity_nodes[slug] = owned[slug]
                    continue
                entity_nodes[slug] = nid
                g.add_node({"id": nid, "type": t, "label": fm.get("title", slug), "described_by": slug,
                            "status": "provisional"}, "rule")
    return slugs, entity_nodes, dangling


def layer_parts(g, slugs, entity_nodes):
    if not os.path.exists(PARTS_JSON):
        return 0
    with open(PARTS_JSON, encoding="utf-8") as f:
        parts = json.load(f)["parts"]
    for p in parts:
        mfr, pn = p["mfr"], p["pn"]
        page = MFR_PAGE.get(mfr)
        company = entity_nodes.get(page) or g.add_node(
            {"id": "company." + slug_to_seg(mfr), "type": "Company", "label": mfr}, "rule")
        prefix = re.match(r"[A-Z]+", pn).group()
        spage = SERIES_PAGE.get((mfr, prefix))
        series = entity_nodes.get(spage) or g.add_node(
            {"id": "series.%s.%s" % (company.split(".", 1)[1], prefix.lower()), "type": "Series",
             "label": "%s %s" % (mfr, prefix)}, "rule")
        cls_id = "class." + p["cls"].lower()
        cls_page = p["cls"].lower() + "-dielectric"
        g.add_node({"id": cls_id, "type": "DielectricClass", "label": p["cls"],
                    "described_by": cls_page if cls_page in slugs else None}, "rule")
        part = g.add_node({"id": "part.%s.%s" % (company.split(".", 1)[1], slug_to_seg(pn)), "type": "Part",
                           "label": pn, "case": p.get("case"), "rated_v": p.get("V"), "c_uf": p.get("C_uF")}, "rule")
        g.add_edge(company, "makes", series, "rule")
        g.add_edge(series, "contains", part, "rule")
        g.add_edge(part, "has_class", cls_id, "rule")
    return len(parts)


def load_records(paths_glob, origin_dir):
    recs = []
    for path in sorted(glob.glob(paths_glob)):
        data = load_yaml(path, {}) or {}
        for key in ("nodes", "edges"):
            for rec in data.get(key) or []:
                rec = dict(rec)
                rec["_file"] = os.path.relpath(path, origin_dir)
                rec["_kind"] = key[:-1]
                recs.append(rec)
    return recs


def layer_records(g, records, slugs, origin):
    for rec in records:
        rec = {k: v for k, v in rec.items() if not k.startswith("_")}
        if "rel" in rec:
            attrs = {k: v for k, v in rec.items() if k not in REL_KEYS and k != "extracted_by"}
            g.add_edge(rec["from"], rec["rel"], rec["to"], rec.get("extracted_by", origin), **attrs)
            continue
        nid = g.add_node(rec, rec.get("extracted_by", origin))
        page = rec.get("described_by")
        if page and page in slugs:
            g.add_edge(nid, "described_by", wiki_id(page), "rule")
        for field, rel in REF_FIELDS.items():
            if rec.get(field):
                g.add_edge(nid, rel, rec[field], "rule")
        ev = rec.get("evidence") or {}
        if ev.get("page") in slugs:
            g.add_edge(nid, "supported_by", wiki_id(ev["page"]), "rule")
    # entity-page nodes: link back to their wiki page
    for nid, node in list(g.nodes.items()):
        page = node.get("described_by")
        if node["type"] != "WikiPage" and page in slugs:
            g.add_edge(nid, "described_by", wiki_id(page), "rule")


def layer_crosswalk(g, path):
    """Rows (system, table, column, id). Kept out of the repo; adds scoped aliases only."""
    rows = []
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(r for r in f if not r.lstrip().startswith("#")):
            nid = g.rid(row["id"].strip())
            rows.append({"system": row["system"], "table": row["table"], "column": row["column"], "id": nid})
            node = g.nodes.get(nid)
            if node is not None:
                aliases = list(node.get("aliases") or [])
                aliases.append({"term": row["column"], "lang": "en",
                                "scope": "%s.%s" % (row["system"], row["table"])})
                node["aliases"] = aliases
    return rows


def main():
    schema = load_schema()
    types = schema["types"]
    g = Graph(schema)
    registry = read_registry()
    entity_types = set(types["entity_class_map"].values())
    owned = {r["described_by"]: r["id"] for r in registry
             if r.get("type") in entity_types and r.get("described_by")}
    slugs, entity_nodes, dangling = layer_wiki(g, types, owned)
    n_parts = layer_parts(g, slugs, entity_nodes)
    layer_records(g, registry, slugs, "manual")
    layer_records(g, load_records(os.path.join(OVERRIDES, "*.yaml"), OVERRIDES), slugs, "override")

    cw_path = None
    if "--crosswalk" in sys.argv:
        cw_path = sys.argv[sys.argv.index("--crosswalk") + 1]
    elif os.environ.get("MLCC_DATA_DIR"):
        cand = os.path.join(os.environ["MLCC_DATA_DIR"], "kg", "crosswalk.csv")
        cw_path = cand if os.path.exists(cand) else None
    cw_rows = layer_crosswalk(g, cw_path) if cw_path else []

    nodes = sorted(g.nodes.values(), key=lambda n: n["id"])
    edges = sorted(g.edges.values(), key=lambda e: (e["rel"], e["from"], e["to"]))
    write_jsonl(os.path.join(BUILD, "nodes.jsonl"), [{k: v for k, v in n.items() if v is not None} for n in nodes])
    write_jsonl(os.path.join(BUILD, "edges.jsonl"), edges)
    cw_out = os.path.join(BUILD, "crosswalk.jsonl")
    if cw_rows:
        write_jsonl(cw_out, cw_rows)
    elif os.path.exists(cw_out):
        os.remove(cw_out)  # never leave a stale private mapping behind

    report = {
        "nodes_by_type": dict(Counter(n["type"] for n in nodes).most_common()),
        "edges_by_rel": dict(Counter(e["rel"] for e in edges).most_common()),
        "edges_by_origin": dict(Counter(e["extracted_by"] for e in edges).most_common()),
        "vendor_parts": n_parts,
        "crosswalk_rows": len(cw_rows),
        "dangling_wikilinks": dict(dangling.most_common(10)),
    }
    with open(os.path.join(BUILD, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=2)
    print("nodes %d, edges %d -> %s" % (len(nodes), len(edges), os.path.relpath(BUILD, ROOT)))
    for k in ("nodes_by_type", "edges_by_rel", "edges_by_origin"):
        print("  %s: %s" % (k, ", ".join("%s %d" % kv for kv in report[k].items())))
    if cw_rows:
        print("  crosswalk: %d rows from %s" % (len(cw_rows), cw_path))


if __name__ == "__main__":
    main()
