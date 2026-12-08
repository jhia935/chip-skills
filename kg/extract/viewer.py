"""Bake kg/build/*.jsonl into a single self-contained HTML viewer: kg/build/viewer.html.

Run build.py first. The page template is kg/viewer/template.html; data is inlined as JSON.
Never bake a private crosswalk into a page you share: run build.py without --crosswalk first
(this script refuses if build/crosswalk.jsonl exists, unless --allow-private).

usage: python3 kg/extract/viewer.py [--allow-private]
"""
import datetime
import json
import os
import sys
from collections import Counter

from common import BUILD, KG, read_jsonl

TEMPLATE = os.path.join(KG, "viewer", "template.html")
OUT = os.path.join(BUILD, "viewer.html")
DROP_FIELDS = {"id", "type", "label", "extracted_by", "path"}
DROP_RELS = {"described_by", "supported_by"}  # shown as node fields instead


def main():
    if os.path.exists(os.path.join(BUILD, "crosswalk.jsonl")) and "--allow-private" not in sys.argv:
        sys.exit("build/ holds a crosswalk (private aliases); rebuild without --crosswalk first")
    nodes = read_jsonl(os.path.join(BUILD, "nodes.jsonl"))
    edges = read_jsonl(os.path.join(BUILD, "edges.jsonl"))
    idx = {n["id"]: i for i, n in enumerate(nodes)}
    out_nodes = [{"id": n["id"], "t": n["type"], "l": n.get("label", n["id"]),
                  "d": {k: v for k, v in n.items() if k not in DROP_FIELDS and v is not None}} for n in nodes]
    mentions, typed, desc = [], [], []
    for e in edges:
        if e["rel"] == "described_by":
            desc.append([idx[e["from"]], idx[e["to"]]])  # layout springs only
        if e["rel"] in DROP_RELS:
            continue
        a, b = idx[e["from"]], idx[e["to"]]
        if e["rel"] == "mentions":
            mentions.append([a, b])
            continue
        extra = {k: v for k, v in e.items() if k not in ("from", "rel", "to", "extracted_by")}
        typed.append([a, e["rel"], b, extra] if extra else [a, e["rel"], b])
    data = {
        "built": datetime.date.today().isoformat(),
        "counts": {"nodes": len(nodes), "edges": len(edges), "typed": len(typed), "mentions": len(mentions),
                   "manual": sum(1 for e in edges if e["extracted_by"] == "manual")},
        "types": dict(Counter(n["type"] for n in nodes)),
        "nodes": out_nodes, "edges": typed, "mentions": mentions, "desc": desc,
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    marker = "/*__KG_DATA__*/null"
    if marker not in html:
        sys.exit("template has no data marker")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html.replace(marker, blob))
    print("wrote %s (%d KB): %d nodes, %d typed edges, %d mentions"
          % (os.path.relpath(OUT, os.path.dirname(KG)), os.path.getsize(OUT) // 1024,
             len(out_nodes), len(typed), len(mentions)))


if __name__ == "__main__":
    main()
