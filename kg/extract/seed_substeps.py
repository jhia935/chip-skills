"""One-time seed: parse the sub-step tables of the process query page into registry/substeps.yaml.

After seeding, registry/substeps.yaml is hand-curated (renames go through migrate.py),
so this script refuses to overwrite it unless --force is given.

usage: python3 kg/extract/seed_substeps.py [--force] [--stdout]
"""
import os
import re
import sys

from common import REGISTRY, WIKI, dump_yaml, normalize, split_frontmatter

PAGE = "mlcc-process-substeps-and-equipment"
OUT = os.path.join(REGISTRY, "substeps.yaml")

# section number prefix in the page heading -> process step id
SECTION_STEP = {
    "1": "step.powder",
    "2": "step.slurry",
    "3": "step.tape_casting",
    "4": "step.electrode_printing",
    "5–6": "step.stacking_lamination",
    "7": "step.cutting",
    "8–10": None,  # mixed section: resolved per row below
    "11": "step.chamfering",
    "12–14": "step.termination_plating",
    "15–16": "step.test_sort",
}
# rows of the mixed thermal section, matched on the start of the sub-step text
ROW_STEP = {
    "Chip loading": "step.binder_burnout",
    "Binder burnout": "step.binder_burnout",
    "Co-firing": "step.sintering",
    "Re-oxidation": "step.reoxidation",
}
# hand-picked short names where the automatic one would be unclear
NAME_OVERRIDE = {
    "BaTiO₃ synthesis": "synthesis",
    "(Class II)": "deaging_bake",
    "C/DF, IR, flash test + binning": "electrical_test_binning",
    "Ni plating, Sn plating": "ni_sn_plating",
    "(Optional) conductive-resin layer": "conductive_resin_layer",
    "Classification, powder QC": "powder_qc",
}
STOP = {"and", "the", "for", "of", "a", "an", "with", "both", "ends"}


def auto_name(text):
    for key, name in NAME_OVERRIDE.items():
        if text.startswith(key):
            return name
    text = re.sub(r"\([^)]*\)", " ", text).replace("₃", "3")
    words = [w for w in re.split(r"[^a-z0-9]+", text.lower()) if w and w not in STOP]
    return "_".join(words[:3])


def parse(body):
    rows, step, section = [], None, None
    for line in body.splitlines():
        m = re.match(r"^## ([0-9–]+)\. ", line)
        if m:
            section = m.group(1)
            step = SECTION_STEP.get(section)
            continue
        if line.startswith("## "):
            section = None
            continue
        if section is None or not line.startswith("| ") or line.startswith("| Sub-step"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
        if len(cells) != 2:
            continue
        sub, equip = normalize(cells[0]), normalize(cells[1])
        row_step = step
        if row_step is None:
            row_step = next(v for k, v in ROW_STEP.items() if sub.startswith(k))
        rows.append((row_step, sub, equip))
    return rows


def main():
    force = "--force" in sys.argv
    to_stdout = "--stdout" in sys.argv
    if os.path.exists(OUT) and not (force or to_stdout):
        sys.exit("refusing to overwrite %s (curated); use --force or --stdout" % OUT)
    path = os.path.join(WIKI, "queries", PAGE + ".md")
    with open(path, encoding="utf-8") as f:
        _, body = split_frontmatter(f.read())
    nodes, seen = [], set()
    for step, sub, equip in parse(body):
        area = step.split(".", 1)[1]
        name = auto_name(sub)
        nid = "substep.%s.%s" % (area, name)
        n = 2
        while nid in seen:
            nid = "substep.%s.%s_%d" % (area, name, n)
            n += 1
        seen.add(nid)
        nodes.append({
            "id": nid, "type": "SubStep", "label": sub, "part_of": step,
            "described_by": PAGE, "equipment_text": equip, "status": "provisional",
        })
    data = {"nodes": nodes}
    if to_stdout:
        import yaml
        print(yaml.safe_dump(data, allow_unicode=True, sort_keys=False, width=110))
    else:
        dump_yaml(OUT, data)
        print("wrote %d sub-steps to %s" % (len(nodes), OUT))


if __name__ == "__main__":
    main()
