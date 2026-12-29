"""
Month 4: shares for the heatmap "which skills do the clusters linked to deglobalisation share?" (second step, after script 140).

The skills are the ones chosen by hand from the candidates of script 140: technical or otherwise learnable skills. Left out are the wrong matches (e.g.
"quantum mechanics", "aerodynamics"), the general ones ("show initiative") and "defense system", which only repeats the tag.

A posting counts for a skill when all three hold:
    1. the extractor assigned the skill (script 69b)
    2. its description contains the words of the pattern given below (e.g. "embedded" for embedded systems)
    3. at least one of these mentions is outside a repeated passage. Company paragraphs give every ad of an employer the same skills ("Defense & Security,
       Aeronautics & Space, and Cybersecurity & Digital Identity"). A mention is in a repeated passage when seven words in a row that include it
       are found in ads with at least 5 different titles, among the ads of the board that carry the skill. The same ad published several times keeps
       one title, so it isn't affected.
Share = these postings / all postings of the cluster. Every posting counts once.

Clusters: the 12 with the highest tagged share among those with at least 10 tagged postings. On Jobbland "Development and calculation engineers" (336) isn't one
occupation and is replaced by "Electrical and electronics designers" (335). The next in order is 373, a third cluster of project managers; it is only counted
as a spare.

Other skills: the same count for every other ESCO skill that the extractor finds in at least 8% and 5 of the postings of a cluster, so that a skill of the figure can be
replaced without another run. Their pattern is made from the main words of the skill's name (script 140).

Reads   data/cluster_v3/summary_<board>_A_wht.csv (tagged shares), skill_heatmap_<board>.csv (script 140: ids of the skills), and what script 140 reads
Writes  data/cluster_v3/skill_shares_<board>.csv          for the figure (deliverables/Month-4/scripts/skill_heatmap.py)
        data/cluster_v3/skill_shares_other_<board>.csv    the other skills and the spare cluster
        docs/cluster_v3/skill_shares_other_<board>.md     the same to read, with examples from the ads
        docs/cluster_v3/skill_shares_check_<board>.md     share before and after steps 2 and 3, with the most repeated passages

Run (project root, venv active):
    python -m diagnostics.141_skill_shares
"""
import csv
import importlib
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

m = importlib.import_module("diagnostics.132_skill_map")
ads139 = importlib.import_module("diagnostics.139_sample_ads_crossings")
s140 = importlib.import_module("diagnostics.140_skill_candidates")
WINDOW, MIN_TITLES = 7, 5
CLUSTERS = {"lesjeudis": [6, 158, 151, 152, 162, 100, 137, 99, 145, 161, 143, 135], "jobbland": [317, 316, 287, 255, 338, 145, 35, 378, 334, 308, 253, 335]}
SPARE = {"lesjeudis": [], "jobbland": [373]}
OTHER_SHARE, OTHER_POSTINGS = 0.08, 5
# Strict patterns: wording about managing or analysing risks; the field of electronics, not names such as "Electronic Surveillance"; documentation, not "user" or "documents"
RISK = (r"\brisk[- ]?(?:manag|analy|assess|mitigat|evaluat|reduc)\w*|"
        r"\b(?:manag|analy[sz]|assess|mitigat|identif|evaluat|handl|minimi[sz]|reduc)\w*\W+(?:\w+\W+){0,4}?risks?\b")
ELECTRONICS = (r"\belectronics\b(?!\W+(?:and\W+)?(?:defen[cs]e|AB|group|company)\b)|"
               r"\belectronic\W+(?:design|engineer|construct|develop|component|circuit|product|hardware|equipment|board|card|system)\w*")
DOCUMENTATION = r"\bdocumentation\b|\bdocumenting\b|\btechnical (?:documents?|manuals?|writing)\b|\b(?:user|operating|instruction|maintenance) manuals?\b"
SHORT = {   # skills agreed for the figure, in the order of the columns: ESCO label: (short name, pattern that the ad itself must contain)
    "lesjeudis": {
        "naval architecture": ("Naval architecture", r"naval|ship"),
        "3D modelling": ("3D modelling", r"\b3D\b|solidworks|catia|creo"),
        "product life-cycle": ("Product life cycle (PLM)", r"\bPLM\b|life[- ]?cycle"),
        "computer simulation": ("Simulation", r"simulat"),
        "hardware architectures": ("Hardware architecture", r"hardware|electronic (?:card|board)|FPGA|VHDL"),
        "radars": ("Radar", r"(?<!\w)radar"),
        "real-time computing": ("Real-time computing", r"real[- ]?time"),
        "embedded systems": ("Embedded systems", r"embedded|on-?board"),
        "C++": ("C++", r"C\s?\+\+"),
        "Python (computer programming)": ("Python", r"python"),
        "analyse software specifications": ("Software specifications", r"specif|requirement"),
        "plan software testing": ("Software testing", r"\btest"),
        "tools for ICT test automation": ("Test automation", r"automat\w* (?:\w+ ){0,3}test|test\w* (?:\w+ ){0,3}automat|\btest (?:tool|bench|script|framework)"),
        "cyber security": ("Cybersecurity", r"cyber|information (?:systems? )?security|IT security"),
        "security engineering": ("Security engineering", r"security"),
        "define firewall rules": ("Firewalls", r"firewall")},
    "jobbland": {
        "perform quality audits": ("Quality audits", r"audit|quality (?:control|inspect|review)"),
        "root cause analysis": ("Root cause analysis", r"root[- ]cause|\b8D\b|\bRCA\b|deviation"),
        "support implementation of quality management systems": ("Quality management systems", r"quality (?:manage|system|assur)|ISO ?\d|\bQMS\b"),
        "CAD software": ("CAD", r"\bCAD\b|solidworks|catia|creo|inventor"),
        "electrical engineering": ("Electrical engineering", r"(?<!\w)electri"),
        "mechanical engineering": ("Mechanical engineering", r"mechanic"),
        "mechatronics": ("Mechatronics", r"mechatronic"),
        "perform project management": ("Project management", r"project (?:manag|lead|plan|coordinat)|manag\w* (?:of )?(?:the )?projects?"),
        "internal risk management policy": ("Risk management", RISK),
        "interact with users to gather requirements": ("Gathering requirements", r"requirement"),
        "MATLAB": ("MATLAB", r"matlab"),
        "consumer electronics": ("Electronics", ELECTRONICS),       # the ads mean electronics in general
        "embedded systems": ("Embedded systems", r"embedded"),
        "hardware architectures": ("Hardware architecture", r"hardware|electronic (?:card|board)|FPGA|VHDL"),
        "safety engineering": ("Safety engineering", r"safety"),
        "security engineering": ("Security engineering", r"security"),
        "Python (computer programming)": ("Python", r"python"),
        "automation technology": ("Automation", r"automat"),
        "provide user documentation": ("Technical documentation", DOCUMENTATION),
        "DevOps": ("DevOps", r"dev(?:sec)?ops|CI ?/ ?CD")},
}
FALLBACK = {"lesjeudis": {}, "jobbland": {"cyber security": ("Cybersecurity", r"cyber|information (?:systems? )?security|IT security")}}      # counted, not in the figure


def mentions(text, rx):
    """Each mention of the skill, with the runs of seven words that include it."""
    out = []
    for k in rx.finditer(text):
        at = max(0, k.start() - 400)
        words = [(at + w.start(), at + w.end(), w.group().lower()) for w in re.finditer(r"\w+(?:\+\+)?", text[at:k.end() + 400])]
        inside = [i for i, (a, b, _) in enumerate(words) if b > k.start() and a < k.end()]
        if inside:
            lo, hi = max(0, inside[-1] - WINDOW + 1), min(inside[0], len(words) - WINDOW)
            out.append((k, {" ".join(w for _, _, w in words[i:i + WINDOW]) for i in range(lo, hi + 1)}))
    return out


def passages(text, rx):                                             # also used by script 142
    return [p for _, p in mentions(text, rx)]


def count(rx, carry, text, title, cluster):
    """Postings per cluster: extracted, named, own (see the top); the repeated passages; and the mentions that count."""
    found = {i: mentions(text.get(i, ""), rx) for i in carry}
    titles = defaultdict(set)
    for i, ps in found.items():
        for g in set().union(*(p for _, p in ps)):
            titles[g].add(title.get(i, ""))
    repeated = {g for g, t in titles.items() if len(t) >= MIN_TITLES}
    n, own = {k: Counter() for k in ("extracted", "named", "own")}, {}
    for i, ps in found.items():
        good = [k for k, p in ps if not (p & repeated)]
        n["extracted"][cluster[i]] += 1
        n["named"][cluster[i]] += bool(ps)
        n["own"][cluster[i]] += bool(good)
        if good:
            own[i] = good[0]
    top = sorted(repeated, key=lambda g: (-len(titles[g]), g))[:3]
    return n, [(g, len(titles[g])) for g in top], own


def write(path, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, rows[0])
        w.writeheader()
        w.writerows(rows)


def run(board):
    src = Path("data/cluster_v3")
    m.need([src / f"skill_heatmap_{board}.csv", src / f"summary_{board}_A_wht.csv"])
    with open(src / f"skill_heatmap_{board}.csv", encoding="utf-8-sig", newline="") as f:
        uri = {r["skill"]: r["uri"] for r in csv.DictReader(f)}
    for u, s in m.skill_labels().items():                           # skills chosen from the list of the other skills
        if s in SHORT[board] or s in FALLBACK[board]:
            uri.setdefault(s, u)
    missing = [s for s in {**SHORT[board], **FALLBACK[board]} if s not in uri]
    if missing:
        sys.exit(f"{board}: no such ESCO skill: {', '.join(missing)}")
    with open(src / f"summary_{board}_A_wht.csv", encoding="utf-8-sig", newline="") as f:
        summary = {int(r["cluster"]): r for r in csv.DictReader(f)}
    shown, all_c = CLUSTERS[board], CLUSTERS[board] + SPARE[board]
    d = ads139.folder(board)
    cluster = {str(r["id"]): int(r["cluster"]) for r in m.jsonl(d / f"labels_{board}_A.jsonl")}
    title = {str(r["id"]): (r.get("title_clean") or "").strip().lower() for r in m.jsonl(d / f"titles_{board}_v2_en.jsonl")}
    size = Counter(cluster.values())
    if any(size[c] != int(summary[c]["taken"]) or s140.NAMES[board][c][0] != size[c] for c in all_c):
        sys.exit(f"{board}: the labels in {d} and the series in {src} are not from the final clustering.")
    name = {c: s140.NAMES[board][c][1] for c in all_c}
    has = {str(r["id"]): {m.skill_id(s) for s in r["skills"]} - {""} for r in m.jsonl(m.skills_file(board, None))}
    has = {i: has.get(i, set()) for i in cluster}
    labels = m.skill_labels()
    label = lambda s: labels.get(s, s.rsplit("/", 1)[-1])
    counted = {**SHORT[board], **FALLBACK[board]}
    used = {uri[s] for s in counted}
    per = {c: Counter() for c in all_c}
    for i, c in cluster.items():
        if c in per:
            per[c].update(has[i])
    other = {s for c in all_c for s, k in per[c].items() if s not in used and k >= OTHER_POSTINGS and k / size[c] >= OTHER_SHARE and not m.LANGUAGE.search(label(s))}
    want = used | other
    carry = defaultdict(list)
    for i in cluster:
        for s in has[i] & want:
            carry[s].append(i)
    corpus = [m.RAW + p for p in m.BOARDS[board]["corpus"]]
    m.need(corpus)
    need_text = {i for ids in carry.values() for i in ids}
    text = {}
    for r in m.s93.load_all(corpus)[0]:
        i = str(r["item"]["id"])
        if i in need_text:
            text[i] = r["item"].get("description") or ""

    def row(c, s, short, n):
        return {"cluster": c, "name": name[c], "postings": size[c], "tagged_share": round(float(summary[c]["flagged_share"]), 4), "skill": s, "short": short,
                "postings_with_skill": n["own"][c], "share": round(n["own"][c] / size[c], 4), "share_extracted": round(n["extracted"][c] / size[c], 4), "share_named": round(n["named"][c] / size[c], 4)}

    rows, extra = [], []
    md = [f"# Skill shares before and after the check of the mentions: {board}", "",
          "extracted = the extractor assigned the skill; named = and the ad contains its words; own = and not only in a repeated passage (used in the figure). Share of the cluster's postings.", ""]
    mo = [f"# Other skills of the clusters: {board}", "", "Skills that are not in the figure. Share = named outside a repeated passage; in brackets: as extracted. Only clusters with 5% or more are listed.", "",
          "| skill | share per cluster | examples that count |", "|---|---|---|"]
    clean = lambda t: re.sub(r"\s+", " ", t).replace("|", "/").strip()

    def examples(ids, own, k=3):
        ids = sorted(ids, key=lambda i: (cluster[i], i))
        return [f"[{cluster[i]}] " + clean(text[i][max(0, own[i].start() - 80):own[i].end() + 80]) for i in (ids[:: max(1, len(ids) // k)])[:k]]

    for s, (short, pat) in counted.items():
        n, top, own = count(re.compile(pat, re.I), carry[uri[s]], text, title, cluster)
        md += [f"## {short} ({s})", "", "| cluster | extracted | named | own |", "|---|---:|---:|---:|"]
        md += [f"| {c} {name[c]} | " + " | ".join(f"{n[k][c] / size[c]:.0%}" for k in n) + " |" for c in shown]
        md += ["", "Most repeated passages: " + ("; ".join(f'"{g}" ({k} titles)' for g, k in top) or "none"), "",
               "Examples that count (cluster in brackets):", "", "- " + ("\n- ".join(examples([i for i in own if cluster[i] in shown], own, 15)) or "none"), ""]
        if s in SHORT[board]:
            rows += [row(c, s, short, n) for c in shown]
        extra += [row(c, s, short, n) for c in (SPARE[board] if s in SHORT[board] else all_c)]
    lines = []
    for u in other:
        rx = s140.pattern(label(u))
        if not rx:
            continue
        n, _, own = count(rx, carry[u], text, title, cluster)
        extra += [row(c, label(u), "", n) for c in all_c]
        best = sorted((c for c in all_c if per[c][u] / size[c] >= 0.05), key=lambda c: -n["own"][c] / size[c])
        lines.append((-max(n["own"][c] / size[c] for c in all_c), f"| {clean(label(u))} | " + ", ".join(f"{c} {n['own'][c] / size[c]:.0%} ({per[c][u] / size[c]:.0%})" for c in best) + " | "
                      + " // ".join(examples([i for i in own if cluster[i] in all_c], own)) + " |"))
    mo += [x for _, x in sorted(lines)]
    write(src / f"skill_shares_{board}.csv", rows)
    if extra:
        write(src / f"skill_shares_other_{board}.csv", extra)
    docs = Path("docs/cluster_v3")
    (docs / f"skill_shares_check_{board}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (docs / f"skill_shares_other_{board}.md").write_text("\n".join(mo) + "\n", encoding="utf-8")
    print(f"{board}: {len(shown)} clusters, {len(SHORT[board])} skills in the figure, {len(lines)} other skills")


if __name__ == "__main__":
    for b in SHORT:
        run(b)
