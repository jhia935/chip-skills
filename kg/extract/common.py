"""Shared helpers for the MLCC knowledge-graph scripts (Python 3.9, stdlib + PyYAML)."""
import os
import re
import glob
import json

import yaml

KG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(KG)
WIKI = os.path.join(ROOT, "wiki")
SCHEMA = os.path.join(KG, "schema")
REGISTRY = os.path.join(KG, "registry")
OVERRIDES = os.path.join(KG, "overrides")
BUILD = os.environ.get("KG_BUILD_DIR") or os.path.join(KG, "build")

LINK_RE = re.compile(r"\[\[([^\]|#\\]+)(?:\\?\|([^\]]*))?\]\]")


def load_yaml(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return default if data is None else data


def dump_yaml(path, data):
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False, width=110)


def load_schema():
    return {
        "types": load_yaml(os.path.join(SCHEMA, "node_types.yaml")),
        "relations": load_yaml(os.path.join(SCHEMA, "relations.yaml"))["relations"],
        "id_pattern": re.compile(load_yaml(os.path.join(SCHEMA, "id_rules.yaml"))["pattern"]),
        "redirects": load_yaml(os.path.join(SCHEMA, "id_redirects.yaml"), {}).get("redirects") or [],
    }


def redirect_map(redirects):
    """old -> final new id, collapsing chains. Raises on cycles."""
    direct = {r["from"]: r["to"] for r in redirects}
    final = {}
    for start in direct:
        seen, cur = [start], direct[start]
        while cur in direct:
            if cur in seen:
                raise ValueError("redirect cycle: " + " -> ".join(seen + [cur]))
            seen.append(cur)
            cur = direct[cur]
        final[start] = cur
    return final


def slug_to_seg(slug):
    """wiki slug (kebab) -> id segment (snake)."""
    return re.sub(r"[^a-z0-9]+", "_", slug.lower()).strip("_")


def wiki_id(slug):
    return "wiki." + slug_to_seg(slug)


def split_frontmatter(text):
    if not text.startswith("---"):
        return {}, text
    end = text.index("\n---", 3)
    try:
        fm = yaml.safe_load(text[4:end]) or {}
    except yaml.YAMLError:
        fm = {}
    return fm, text[end + 4:]


def wiki_pages():
    """Yield (slug, relpath, frontmatter, body) for every wiki page."""
    for path in sorted(glob.glob(os.path.join(WIKI, "**", "*.md"), recursive=True)):
        rel = os.path.relpath(path, WIKI)
        slug = os.path.splitext(os.path.basename(path))[0]
        with open(path, encoding="utf-8") as f:
            fm, body = split_frontmatter(f.read())
        yield slug, rel, fm, body


def normalize(text):
    """Strip markdown emphasis/links so evidence quotes can be matched against page text."""
    text = LINK_RE.sub(lambda m: (m.group(2) or m.group(1)), text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = text.replace("**", "").replace("`", "")
    text = re.sub(r"(?<![\w*])\*(?!\s)([^*\n]+?)\*(?!\w)", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def read_registry():
    """All registry records from kg/registry/*.yaml as a flat list, each tagged with its file.

    `shared_nodes:` holds cross-cutting nodes (properties, field failure modes, tests...) that
    several files may need. A shared node is dropped if the same id is already declared (as a
    node or another shared node) with the same type, so parallel authors can each declare it;
    a type mismatch is kept so lint reports it as dup-id.
    """
    records, shared = [], []
    for path in sorted(glob.glob(os.path.join(REGISTRY, "*.yaml"))):
        data = load_yaml(path, {}) or {}
        for key in ("nodes", "shared_nodes", "edges"):
            for rec in data.get(key) or []:
                rec = dict(rec)
                rec["_file"] = os.path.relpath(path, KG)
                rec["_kind"] = "edge" if key == "edges" else "node"
                (shared if key == "shared_nodes" else records).append(rec)
    types = {r["id"]: r.get("type") for r in records if r["_kind"] == "node"}
    for rec in shared:
        if types.get(rec["id"]) == rec.get("type"):
            continue
        types.setdefault(rec["id"], rec.get("type"))
        rec["_shared"] = True
        records.append(rec)
    return records


def write_jsonl(path, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]
