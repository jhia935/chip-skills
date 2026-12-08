"""Lint the KG: registry records (source of truth) and the built graph (kg/build/).

Run build.py first. Exit code 1 if any ERROR.
usage: python3 kg/extract/lint.py [--quiet]
"""
import os
import sys
from collections import defaultdict

from common import (BUILD, KG, ROOT, load_schema, normalize, read_jsonl, read_registry, redirect_map,
                    split_frontmatter, wiki_pages)

CAUSAL = {"propagates_to", "affects", "can_induce", "causes", "mitigated_by"}
REF_FIELDS = ("part_of", "about")


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, code, where, msg):
        self.items.append((level, code, where, msg))

    def count(self, level):
        return sum(1 for i in self.items if i[0] == level)


def main():
    quiet = "--quiet" in sys.argv
    schema = load_schema()
    types, rels, pat = schema["types"], schema["relations"], schema["id_pattern"]
    tdefs = types["types"]
    r = Report()

    # --- redirects ---
    try:
        redirects = redirect_map(schema["redirects"])
    except ValueError as e:
        r.add("ERROR", "redirect-cycle", "schema/id_redirects.yaml", str(e))
        redirects = {}

    # --- wiki text for evidence checks ---
    page_text, page_exists = {}, set()
    for slug, rel, fm, body in wiki_pages():
        page_exists.add(slug)
        page_text[slug] = normalize(body)

    def file_text(path):
        full = os.path.join(ROOT, path)
        if not os.path.exists(full):
            return None
        with open(full, encoding="utf-8") as f:
            return normalize(split_frontmatter(f.read())[1])

    # --- registry records ---
    registry = read_registry()
    seen = {}
    for rec in registry:
        where = rec["_file"]
        if rec["_kind"] == "edge":
            for k in ("from", "to"):
                if rec.get(k) in redirects:
                    r.add("WARN", "stale-id", where, "%s uses redirected id %s (run migrate.py)" % (k, rec[k]))
            ev = rec.get("evidence")
            if rec.get("rel") in CAUSAL and not ev:
                r.add("WARN", "no-evidence", where, "%s -%s-> %s has no evidence quote" % (rec["from"], rec["rel"], rec["to"]))
            if ev:
                check_evidence(r, where, "%s -%s-> %s" % (rec["from"], rec["rel"], rec["to"]), ev, page_text, file_text)
            if rec.get("sign") and not rels.get(rec.get("rel"), {}).get("signed"):
                r.add("WARN", "sign-on-unsigned", where, "%s carries a sign but %s is unsigned" % (rec["from"], rec["rel"]))
            continue
        nid, t = rec.get("id"), rec.get("type")
        where = "%s:%s" % (rec["_file"], nid)
        if nid in seen:
            r.add("ERROR", "dup-id", where, "also defined in " + seen[nid])
        seen[nid] = rec["_file"]
        if nid in redirects:
            r.add("ERROR", "redirected-id-defined", where, "id was redirected to %s; rename the record" % redirects[nid])
        if t not in tdefs:
            r.add("ERROR", "unknown-type", where, str(t))
            continue
        for f in tdefs[t].get("required") or []:
            if not rec.get(f):
                r.add("ERROR", "missing-field", where, f)
        if not rec.get("label") and t != "Claim":
            r.add("WARN", "missing-label", where, "")
        if rec.get("status") and rec["status"] not in types["statuses"]:
            r.add("ERROR", "bad-status", where, rec["status"])
        if t == "ParameterDef" and rec.get("role") not in types["parameter_roles"]:
            r.add("ERROR", "bad-role", where, str(rec.get("role")))
        if t == "Claim" and rec.get("grade") not in types["claim_grades"]:
            r.add("ERROR", "bad-grade", where, str(rec.get("grade")))
        unit = rec.get("unit") or (rec.get("value") or {}).get("unit")
        if unit and unit not in types["units"]:
            r.add("ERROR", "bad-unit", where, unit)
        page = rec.get("described_by")
        if page and page not in page_exists:
            r.add("ERROR", "missing-page", where, "described_by " + page)
        for f in REF_FIELDS:
            if rec.get(f) in redirects:
                r.add("WARN", "stale-id", where, "%s uses redirected id %s" % (f, rec[f]))
        if rec.get("evidence"):
            check_evidence(r, where, nid, rec["evidence"], page_text, file_text)

    # --- built graph ---
    nodes_path = os.path.join(BUILD, "nodes.jsonl")
    if not os.path.exists(nodes_path):
        r.add("ERROR", "no-build", "kg/build", "run build.py first")
        return finish(r, quiet)
    nodes = {n["id"]: n for n in read_jsonl(nodes_path)}
    edges = read_jsonl(os.path.join(BUILD, "edges.jsonl"))

    for nid, n in nodes.items():
        if not pat.match(nid):
            r.add("ERROR", "id-grammar", nid, "does not match " + pat.pattern)
        t = tdefs.get(n["type"])
        if t and nid.split(".", 1)[0] != t["id_prefix"]:
            r.add("ERROR", "id-prefix", nid, "type %s expects prefix %s" % (n["type"], t["id_prefix"]))

    for e in edges:
        where = "%s -%s-> %s" % (e["from"], e["rel"], e["to"])
        spec = rels.get(e["rel"])
        if spec is None:
            r.add("ERROR", "unknown-rel", where, "")
            continue
        a, b = nodes.get(e["from"]), nodes.get(e["to"])
        if a is None or b is None:
            r.add("ERROR", "dangling-edge", where, "missing node " + (e["from"] if a is None else e["to"]))
            continue
        for end, node, allowed in (("domain", a, spec["domain"]), ("range", b, spec["range"])):
            if "*" not in allowed and node["type"] not in allowed:
                r.add("ERROR", "bad-" + end, where, "%s not in %s" % (node["type"], allowed))
        for node in (a, b):
            if node.get("status") == "deprecated" and e["extracted_by"] != "rule":
                r.add("WARN", "deprecated-ref", where, node["id"] + " is deprecated")

    # --- aliases: collisions inside a scope are errors; homonyms across scopes are info ---
    by_scope = defaultdict(set)
    by_term = defaultdict(set)
    for nid, n in nodes.items():
        for a in n.get("aliases") or []:
            key = a["term"].casefold()
            by_scope[(a.get("scope", "wiki"), key)].add(nid)
            by_term[key].add((a.get("scope", "wiki"), nid))
    for (scope, term), ids in sorted(by_scope.items()):
        if len(ids) > 1:
            r.add("ERROR", "alias-collision", "scope " + scope, "'%s' -> %s" % (term, sorted(ids)))
    for term, pairs in sorted(by_term.items()):
        ids = {p[1] for p in pairs}
        if len(ids) > 1 and len({p[0] for p in pairs}) > 1:
            r.add("INFO", "homonym", term, "; ".join("%s=%s" % p for p in sorted(pairs)))

    # --- crosswalk (private, optional) ---
    cw_path = os.path.join(BUILD, "crosswalk.jsonl")
    if os.path.exists(cw_path):
        for row in read_jsonl(cw_path):
            if row["id"] not in nodes:
                r.add("ERROR", "crosswalk-missing-id", "%s.%s.%s" % (row["system"], row["table"], row["column"]), row["id"])

    # --- coverage hints ---
    params = [n for n in nodes.values() if n["type"] == "ParameterDef"]
    measured = {e["from"] for e in edges if e["rel"] == "measured_by"}
    unmeasured = [p["id"] for p in params if p["id"] not in measured and p.get("role") != "design"]
    if unmeasured:
        r.add("INFO", "unmeasured-param", "%d non-design params" % len(unmeasured), ", ".join(unmeasured))
    return finish(r, quiet)


def check_evidence(r, where, what, ev, page_text, file_text):
    quote = normalize(ev.get("quote", ""))
    if ev.get("page"):
        text = page_text.get(ev["page"])
        src = "page " + ev["page"]
    else:
        text = file_text(ev.get("file", ""))
        src = "file %s" % ev.get("file")
    if text is None:
        r.add("ERROR", "evidence-missing-source", where, "%s: %s not found" % (what, src))
    elif quote not in text:
        r.add("ERROR", "evidence-not-found", where, "%s: quote not in %s: \"%s\"" % (what, src, quote[:90]))


def finish(r, quiet):
    order = {"ERROR": 0, "WARN": 1, "INFO": 2}
    for level, code, where, msg in sorted(r.items, key=lambda i: (order[i[0]], i[1])):
        if quiet and level == "INFO":
            continue
        print("%-5s %-24s %s  %s" % (level, code, where, msg))
    print("\n%d errors, %d warnings, %d info" % (r.count("ERROR"), r.count("WARN"), r.count("INFO")))
    return 1 if r.count("ERROR") else 0


if __name__ == "__main__":
    sys.exit(main())
