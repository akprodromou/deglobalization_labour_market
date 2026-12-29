"""
Month 4: do the defense tags of a cluster come from the duties of the ads, or from a repeated company paragraph?

For the clusters of the heatmap and the growing clusters above their board's tagged share, counts the ads tagged to defense
    - by the intensity the tagger gave (Month 3: low = the role is in a related sector but its duties are not related to it)
    - whose defense words are ALL inside a repeated passage. A passage is repeated when seven words in a row that include the defense word
      are found in tagged ads with at least 5 different titles (same rule as script 141).
Counts of postings, without weights. The title of the ad is not searched.

Reads   what script 141 reads, and the tags of Month 3 (data/tagged/tags_v12_...)
Writes  docs/cluster_v3/tag_origin.md

Run (project root, venv active):
    python -m diagnostics.142_tag_origin
"""
import importlib
import re
from collections import Counter, defaultdict
from pathlib import Path

m = importlib.import_module("diagnostics.132_skill_map")
ads139 = importlib.import_module("diagnostics.139_sample_ads_crossings")
s141 = importlib.import_module("diagnostics.141_skill_shares")
WORDS = re.compile(r"defen[cs]e|defend our|militar|armed forces|\barm(?:y|ies)\b|armou?red|\bnav(?:al|y)\b|weapon|warfare|missile|munition|armament|artillery|explosives|firearms|submarine|combat|\bnato\b|aeronauti|aerospace|air base", re.I)
CLUSTERS = {
    "lesjeudis": {6: "IVVQ engineers", 158: "Radar and radio system engineers", 151: "Naval and mechanical design engineers", 152: "Engineering managers", 162: "System engineers",
                  100: "Test engineers", 137: "Embedded software engineers", 99: "Validation engineers", 145: "Software project managers", 161: "Electronics hardware engineers",
                  143: "Cybersecurity engineers", 135: "PLM specialists", 157: "IT experts, mixed"},
    "jobbland": {317: "Systems engineers", 316: "Electronics engineers", 287: "Security, safety and network engineers", 255: "Quality engineers", 338: "Process engineers",
                 145: "Senior project managers", 35: "Technical project managers", 336: "Development and calculation engineers", 378: "DevOps engineers", 334: "Mechanical designers",
                 308: "Mechanical and mechatronics engineers", 253: "Quality managers", 272: "Section managers", 333: "Mixed titles, partly project managers", 322: "Heads of unit",
                 306: "Coordinators", 285: "School administrators"},
}


def run(board):
    d = ads139.folder(board)
    cluster = {str(r["id"]): int(r["cluster"]) for r in m.jsonl(d / f"labels_{board}_A.jsonl")}
    title = {str(r["id"]): (r.get("title_clean") or "").strip().lower() for r in m.jsonl(d / f"titles_{board}_v2_en.jsonl")}
    corpus, tags = [m.RAW + p for p in m.BOARDS[board]["corpus"]], [m.TAGGED + p for p in m.BOARDS[board]["tags"]]
    m.need(corpus + tags)
    tag = {}
    for p in tags:
        for r in m.jsonl(p):
            i = str(r["posting_id"])
            if i in cluster and r.get("ok") and r.get("channel") == "defense":
                tag[i] = r.get("intensity") or "low"
    text = {}
    for r in m.s93.load_all(corpus)[0]:
        i = str(r["item"]["id"])
        if i in tag:
            text[i] = r["item"].get("description") or ""
    found = {i: s141.passages(t, WORDS) for i, t in text.items()}
    titles = defaultdict(set)
    for i, ps in found.items():
        for g in set().union(*ps):
            titles[g].add(title.get(i, ""))
    repeated = {g for g, t in titles.items() if len(t) >= s141.MIN_TITLES}
    size = Counter(cluster.values())

    def line(name, ids, n):
        lv = Counter(tag[i] for i in ids)
        only = [i for i in ids if found.get(i) and all(p & repeated for p in found[i])]
        none = sum(not found.get(i) for i in ids)
        k = len(only)
        return f"| {name} | {n} | {len(ids)} | {lv['low']} | {lv['medium']} | {lv['high']} | {k}{f' ({k / len(ids):.0%})' if ids else ''} | {sum(tag[i] != 'low' for i in only)} | {none} |"

    md = [f"## {board}", "", "| cluster | postings | tagged defense | low | medium | high | defense words only in repeated passages | of these, medium or high | no defense word in the description |", "|---|" + "---:|" * 8,
          line("**all postings of the board**", list(tag), len(cluster))]
    for c, name in CLUSTERS[board].items():
        md.append(line(f"{c} {name}", [i for i in tag if cluster[i] == c], size[c]))
    top = sorted(repeated, key=lambda g: (-len(titles[g]), g))[:5]
    return md + ["", "Most repeated passages: " + ("; ".join(f'"{g}" ({len(titles[g])} titles)' for g in top) or "none"), ""]


if __name__ == "__main__":
    out = ["# Where the defense tags of the clusters come from", ""]
    for b in CLUSTERS:
        out += run(b)
    p = Path("docs/cluster_v3/tag_origin.md")
    p.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out) + f"\n{p}")
