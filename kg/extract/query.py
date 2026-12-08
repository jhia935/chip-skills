"""Small query CLI over kg/build/ (run build.py first).

  show ID|TERM          node, aliases, claims and typed edges (WikiPage mentions omitted)
  find TERM             ids whose label or alias contains TERM (any scope, any language)
  upstream ID           what drives ID: reverse walk over propagates_to/affects/causes,
                        with the sub-step each parameter lives in and how it is measured
  downstream ID         what ID drives
  path A B              shortest typed path (ignores mentions/described_by)

usage: python3 kg/extract/query.py show param.tape_casting.dry_thickness
"""
import os
import sys
from collections import defaultdict, deque

from common import BUILD, load_schema, read_jsonl, redirect_map

INFLUENCE = ("propagates_to", "affects", "causes", "can_induce")
SKIP_IN_PATH = ("mentions", "described_by", "supported_by")


def load():
    nodes = {n["id"]: n for n in read_jsonl(os.path.join(BUILD, "nodes.jsonl"))}
    edges = read_jsonl(os.path.join(BUILD, "edges.jsonl"))
    out, inc = defaultdict(list), defaultdict(list)
    for e in edges:
        out[e["from"]].append(e)
        inc[e["to"]].append(e)
    return nodes, out, inc


def resolve(term, nodes):
    term = redirect_map(load_schema()["redirects"]).get(term, term)
    if term in nodes:
        return term
    hits = find(term, nodes)
    exact = [h for h in hits if h[1].startswith("=")]
    if len(exact) == 1:
        return exact[0][0]
    if not exact and len(hits) == 1:
        return hits[0][0]
    cands = exact or hits
    sys.exit("'%s' is ambiguous or unknown; pick an id:\n  " % term
             + "\n  ".join("%s  %s" % h for h in cands[:10]))


def find(term, nodes):
    """Exact alias hits first (every scope), then substring hits on aliases or label."""
    t = term.casefold()
    exact, partial = [], []
    for nid, n in nodes.items():
        if n["type"] == "WikiPage":
            continue
        aliases = n.get("aliases") or []
        tag = lambda a: "alias '%s' [%s/%s]" % (a["term"], a.get("lang"), a.get("scope"))
        hit = [a for a in aliases if a["term"].casefold() == t]
        if hit:
            exact.append((nid, "= " + "; ".join(tag(a) for a in hit)))
            continue
        hit = [a for a in aliases if t in a["term"].casefold()]
        if hit:
            partial.append((nid, "~ " + tag(hit[0])))
        elif t in str(n.get("label", "")).casefold():
            partial.append((nid, "~ label"))
    return exact + partial


def fmt_edge(e, other):
    extra = []
    if e.get("sign"):
        extra.append(e["sign"])
    if e.get("formula"):
        extra.append(e["formula"])
    return "%s %s" % (other, "(%s)" % "; ".join(extra) if extra else "")


def show(nid, nodes, out, inc):
    n = nodes[nid]
    print("%s  [%s]  %s" % (nid, n["type"], n.get("label", "")))
    for k in ("role", "unit", "definition", "method", "condition", "described_by", "equipment_text",
              "case", "rated_v", "c_uf", "status"):
        if n.get(k):
            print("  %-14s %s" % (k, n[k]))
    for a in n.get("aliases") or []:
        print("  alias          %s  [%s/%s]" % (a["term"], a.get("lang"), a.get("scope")))
    claims = [nodes[e["from"]] for e in inc[nid] if e["rel"] == "about"]
    for c in claims:
        print("  claim          %s  (%s; %s)" % (c["value_text"], c["grade"], ", ".join(c.get("sources") or [])))
    for e in out[nid]:
        if e["rel"] not in SKIP_IN_PATH:
            print("  -%s-> %s" % (e["rel"], fmt_edge(e, e["to"])))
    for e in inc[nid]:
        if e["rel"] not in SKIP_IN_PATH + ("about",):
            print("  <-%s- %s" % (e["rel"], fmt_edge(e, e["from"])))


def context(pid, nodes, out, inc):
    where = [e["from"] for e in inc[pid] if e["rel"] == "has_param"]
    meas = [e["to"] for e in out[pid] if e["rel"] == "measured_by"]
    bits = []
    if where:
        bits.append("in " + ", ".join(where))
    if meas:
        bits.append("measured by " + ", ".join(meas))
    return ("  [" + "; ".join(bits) + "]") if bits else ""


def walk(start, nodes, out, inc, reverse):
    print("%s %s" % ("upstream of" if reverse else "downstream of", start))
    seen = {start}

    def rec(nid, depth, sign):
        edges = inc[nid] if reverse else out[nid]
        for e in edges:
            if e["rel"] not in INFLUENCE:
                continue
            nxt = e["from"] if reverse else e["to"]
            s = e.get("sign", "?")
            net = "?" if "?" in (sign, s) else ("+" if (sign == "+") == (s == "+") else "-")
            mark = " (seen above)" if nxt in seen else ""
            print("%s%s %s  [net %s]%s%s" % ("  " * depth, "<-" if reverse else "->", nxt, net,
                                           context(nxt, nodes, out, inc), mark))
            if nxt not in seen:
                seen.add(nxt)
                rec(nxt, depth + 1, net)

    rec(start, 1, "+")


def path(a, b, out, inc):
    prev = {a: None}
    q = deque([a])
    while q:
        cur = q.popleft()
        if cur == b:
            break
        for e in out[cur] + inc[cur]:
            if e["rel"] in SKIP_IN_PATH:
                continue
            nxt = e["to"] if e["from"] == cur else e["from"]
            if nxt not in prev:
                prev[nxt] = (cur, e)
                q.append(nxt)
    if b not in prev:
        print("no typed path")
        return
    steps, cur = [], b
    while prev[cur]:
        cur0, e = prev[cur]
        steps.append("%s -%s-> %s" % (e["from"], e["rel"], e["to"]))
        cur = cur0
    print("\n".join(reversed(steps)))


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, args = sys.argv[1], sys.argv[2:]
    nodes, out, inc = load()
    if cmd == "find":
        for nid, how in find(" ".join(args), nodes):
            print("%-45s %s" % (nid, how))
    elif cmd == "show":
        show(resolve(" ".join(args), nodes), nodes, out, inc)
    elif cmd in ("upstream", "downstream"):
        walk(resolve(" ".join(args), nodes), nodes, out, inc, cmd == "upstream")
    elif cmd == "path":
        path(resolve(args[0], nodes), resolve(args[1], nodes), out, inc)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
