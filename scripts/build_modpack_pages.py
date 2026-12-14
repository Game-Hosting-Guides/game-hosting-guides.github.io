#!/usr/bin/env python3
"""
Generate one page per modpack in _modpacks/ from _data/modpacks.yml.

The page body is rendered by _layouts/modpack.html from the data file (and
host prices from _data/host_plans.yml); this script only writes each page's
front matter (title, description, dates, FAQ for the FAQPage schema).
Re-run after adding or editing packs in _data/modpacks.yml.
"""
import datetime, json, pathlib, sys
try:
    import yaml  # PyYAML
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

ROOT = pathlib.Path(__file__).resolve().parent.parent
data = yaml.safe_load((ROOT / "_data/modpacks.yml").read_text())
out = ROOT / "_modpacks"
out.mkdir(exist_ok=True)
today = datetime.date.today().isoformat()

def q(v):
    return json.dumps(v, ensure_ascii=False)

for pack in data["packs"]:
    slug, name = pack["slug"], pack.get("display_name") or pack["name"]
    path = out / f"{slug}.md"
    published = today
    if path.exists():  # keep the original publish date
        for line in path.read_text().splitlines():
            if line.startswith("date:"):
                published = line.split(":", 1)[1].strip()
    med = pack["ram_recommended"]["medium"]
    title = f"{name} Server Hosting: Requirements & Best Hosts (2027)"
    desc = (f"{name} server requirements ({med} GB RAM for 6-15 players, Java and loader "
            f"versions) and what the best Minecraft hosts charge at that size.")
    lines = ["---", f"title: {q(title)}", f"description: {q(desc)}", f"pack: {q(slug)}",
             f"date: {published}", f"last_updated: {today}"]
    if pack.get("faq"):
        lines.append("faq:")
        for item in pack["faq"]:
            lines += [f"  - question: {q(item['question'])}", f"    answer: {q(item['answer'])}"]
    lines += ["---", ""]
    path.write_text("\n".join(lines))
    print(f"wrote {path.relative_to(ROOT)}")
