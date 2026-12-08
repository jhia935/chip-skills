"""Rename a KG id without breaking anything that still uses the old one.

  1. append {from, to, date, reason} to schema/id_redirects.yaml (old ids are never reused)
  2. rewrite the id in registry/*.yaml, overrides/*.yaml and, with --private DIR, in DIR/**/*.csv|yaml
     (whole-id matches only: param.a.b does not touch param.a.b_c)
  3. log the decision in schema/decisions.md

Splits/merges are not renames: add the new nodes, link them with broader/narrower/same_as,
and mark the old node status: deprecated instead.

usage: python3 kg/extract/migrate.py OLD NEW --reason "why" [--dry-run] [--private DIR]
"""
import argparse
import datetime
import glob
import os
import re
import sys

from common import KG, OVERRIDES, REGISTRY, SCHEMA, load_schema, load_yaml, dump_yaml, read_registry, redirect_map


def id_regex(old):
    # an id is bounded by anything that cannot continue an id segment
    return re.compile(r"(?<![a-z0-9_.])" + re.escape(old) + r"(?![a-z0-9_])(?!\.[a-z0-9_])")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("--reason", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--private", help="private data dir (e.g. $MLCC_DATA_DIR) whose crosswalk to rewrite")
    a = ap.parse_args()

    schema = load_schema()
    if not schema["id_pattern"].match(a.new):
        sys.exit("new id %r breaks the id grammar %s" % (a.new, schema["id_pattern"].pattern))
    if a.old.split(".")[0] != a.new.split(".")[0]:
        sys.exit("prefix changes mean a type change; that is not a rename (deprecate + same_as instead)")
    ids = {r["id"] for r in read_registry() if r["_kind"] == "node"}
    if a.old not in ids:
        sys.exit("%s is not a registry node id" % a.old)
    if a.new in ids:
        sys.exit("%s already exists; use same_as / deprecate for a merge" % a.new)
    used = {r["from"] for r in schema["redirects"]}
    if a.new in used:
        sys.exit("%s was retired earlier; ids are never reused" % a.new)
    trial = schema["redirects"] + [{"from": a.old, "to": a.new}]
    redirect_map(trial)  # raises on cycles

    files = glob.glob(os.path.join(REGISTRY, "*.yaml")) + glob.glob(os.path.join(OVERRIDES, "*.yaml"))
    if a.private:
        for ext in ("csv", "yaml", "yml"):
            files += glob.glob(os.path.join(a.private, "**", "*." + ext), recursive=True)
    rx = id_regex(a.old)
    total = 0
    for path in sorted(files):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        new_text, n = rx.subn(a.new, text)
        if n:
            total += n
            label = os.path.relpath(path, KG) if path.startswith(KG) else path
            print("%-40s %d occurrence(s)" % (label, n))
            if not a.dry_run:
                with open(path, "w", encoding="utf-8") as f:
                    f.write(new_text)

    today = datetime.date.today().isoformat()
    if a.dry_run:
        print("dry run: %d occurrence(s) would change; redirect %s -> %s not written" % (total, a.old, a.new))
        return
    red_path = os.path.join(SCHEMA, "id_redirects.yaml")
    data = load_yaml(red_path, {}) or {}
    data["redirects"] = (data.get("redirects") or []) + [
        {"from": a.old, "to": a.new, "date": today, "reason": a.reason}]
    dump_yaml(red_path, data)
    with open(os.path.join(SCHEMA, "decisions.md"), "a", encoding="utf-8") as f:
        f.write("- %s | rename | %s -> %s | %s | migrate.py\n" % (today, a.old, a.new, a.reason))
    print("rewrote %d occurrence(s); redirect and decision logged" % total)


if __name__ == "__main__":
    main()
