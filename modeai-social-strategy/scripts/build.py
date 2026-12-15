"""Regenerate the concept sections of strategy.md, data/concepts.json and page/index.html.

Usage: python3 scripts/build.py   (from the modeai-social-strategy folder or anywhere)
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from concepts import CONCEPTS  # noqa: E402

START_FIRST = {1, 3, 7, 9, 10, 16}


def md_table():
    rows = ["| # | Concept | Grade | Job | Start | Keyword | Sells |", "|---|---|---|---|---|---|---|"]
    for c in CONCEPTS:
        rows.append(f"| {c['n']} | {c['name']} | {c['grade']} | {c['tier']} | {c['start']} | {c['key']} | {c['sells']} |")
    return "\n".join(rows)


def md_concepts():
    out = []
    for c in CONCEPTS:
        first = " · start first" if c["n"] in START_FIRST else ""
        out.append(f"### {c['n']}. {c['name']}\n")
        out.append(f"**Grade {c['grade']} · {c['tier']} · {c['start']}{first}**\n")
        out.append(f"{c['idea']}\n")
        out.append(f"- **Buyer:** {c['buyer']}")
        out.append(f"- **Sells:** {c['sells']}")
        out.append(f"- **Platforms and format:** {c['platforms']}")
        out.append(f"- **How it is made:** {c['make']}")
        out.append("- **Hook templates:**")
        for h in c["hooks"]:
            out.append(f"  - \"{h}\"")
        out.append(f"- **Call to action:** {c['cta']}")
        out.append("- **Evidence:**")
        for e in c["evidence"]:
            out.append(f"  - {e}")
        out.append(f"- **Why it lasts:** {c['long_term']}")
        out.append(f"- **Measure:** {c['kpi']}")
        out.append(f"- **Cut or change when:** {c['kill']}")
        if c.get("risk"):
            out.append(f"- **Watch out:** {c['risk']}")
        out.append("")
    return "\n".join(out)


def replace_between(text, tag, body):
    pattern = re.compile(rf"(<!-- {tag}:START -->)(.*?)(<!-- {tag}:END -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"marker {tag} not found")
    return pattern.sub(lambda m: f"{m.group(1)}\n{body}\n{m.group(3)}", text)


def main():
    md_path = ROOT / "strategy.md"
    md = md_path.read_text()
    md = replace_between(md, "TABLE", md_table())
    md = replace_between(md, "CONCEPTS", md_concepts())
    md_path.write_text(md)

    data = [dict(c, first=c["n"] in START_FIRST) for c in CONCEPTS]
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "concepts.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")

    tpl = (ROOT / "page" / "template.html").read_text()
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    if "__CONCEPTS_JSON__" not in tpl:
        raise SystemExit("placeholder missing in template")
    (ROOT / "page" / "index.html").write_text(tpl.replace("__CONCEPTS_JSON__", blob))
    print(f"built {len(CONCEPTS)} concepts")


if __name__ == "__main__":
    main()
