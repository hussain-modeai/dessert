"""Regenerate the concept sections of strategy.md, creative-direction.md, data/*.json and page/index.html.

Usage: python3 scripts/build.py   (from the modeai-social-strategy folder or anywhere)
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from concepts import CONCEPTS  # noqa: E402
import creative  # noqa: E402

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


SET_NAMES = {s["key"]: s["name"] for s in creative.SETS}


def md_signatures():
    return "\n".join(f"- **{g['name']}.** {g['what']} *Why:* {g['why']}" for g in creative.SIGNATURES)


def md_sets():
    out = []
    names = {c["n"]: c["name"] for c in CONCEPTS}
    for s in creative.SETS:
        used = ", ".join(f"{n}. {names[n]}" for n in s["used_by"])
        out.append(f"### {s['name']} ({s['kind'].lower()})\n")
        out.append(f"- **Where:** {s['where']}")
        out.append(f"- **Environment:** {s['environment']}")
        out.append(f"- **Camera:** {s['camera']}")
        out.append(f"- **Sound:** {s['sound']}")
        out.append(f"- **Mode:** {s['mode']}")
        out.append(f"- **Copy from:** {s['copy']}")
        out.append(f"- **Evidence:** {s['evidence']}")
        out.append(f"- **Used by:** {used}")
        out.append("")
    return "\n".join(out)


def md_looks():
    out = ["| # | Concept | Set | Copy from | Lead platforms |", "|---|---|---|---|---|"]
    for c in creative.LOOKS:
        sets = " + ".join(SET_NAMES[k] for k in c["sets"])
        out.append(f"| {c['n']} | {c['name']} | {sets} | {c['ref']} | {c['lead']} |")
    out.append("")
    for c in creative.LOOKS:
        sets = " + ".join(SET_NAMES[k] for k in c["sets"])
        out.append(f"### {c['n']}. {c['name']}\n")
        out.append(f"- **Copy from:** {c['copy']}")
        out.append(f"- **Our touch:** {c['touch']}")
        out.append(f"- **Set:** {sets}")
        out.append(f"- **Mode:** {c['mode']}")
        out.append(f"- **First frame:** {c['first']}")
        out.append(f"- **Lead platforms:** {c['lead']}")
        out.append("")
    out.append(creative.REST)
    return "\n".join(out)


def md_skins():
    rows = ["| Market | Props and sound | Words | Time stamps | Mode |", "|---|---|---|---|---|"]
    for k in creative.SKINS:
        rows.append(f"| {k['market']} | {k['props']} | {k['words']} | {k['time']} | {k['mode']} |")
    return "\n".join(rows)


def md_donts():
    return "\n".join(f"- **Don't {d[0][0].lower() + d[0][1:]}.** {d[1]}" for d in creative.DONTS)


def md_sources():
    return "\n".join(f"- {t}: {u}" for t, u in creative.SOURCES)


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

    cd_path = ROOT / "creative-direction.md"
    cd = cd_path.read_text()
    for tag, fn in [("SIGNATURES", md_signatures), ("SETS", md_sets), ("LOOKS", md_looks),
                    ("SKINS", md_skins), ("DONTS", md_donts), ("SOURCES", md_sources)]:
        cd = replace_between(cd, tag, fn())
    cd_path.write_text(cd)

    data = [dict(c, first=c["n"] in START_FIRST) for c in CONCEPTS]
    (ROOT / "data").mkdir(exist_ok=True)
    (ROOT / "data" / "concepts.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n")

    look = {k: getattr(creative, k) for k in ("MODE_LINE", "SIGNATURES", "SETS", "LOOKS", "REST", "SKINS", "DONTS", "SOURCES")}
    (ROOT / "data" / "creative.json").write_text(json.dumps(look, indent=1, ensure_ascii=False) + "\n")

    tpl = (ROOT / "page" / "template.html").read_text()
    for ph in ("__CONCEPTS_JSON__", "__CREATIVE_JSON__"):
        if ph not in tpl:
            raise SystemExit(f"placeholder {ph} missing in template")
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    cblob = json.dumps(look, ensure_ascii=False).replace("</", "<\\/")
    (ROOT / "page" / "index.html").write_text(tpl.replace("__CONCEPTS_JSON__", blob).replace("__CREATIVE_JSON__", cblob))
    print(f"built {len(CONCEPTS)} concepts and {len(creative.LOOKS)} creative directions")


if __name__ == "__main__":
    main()
