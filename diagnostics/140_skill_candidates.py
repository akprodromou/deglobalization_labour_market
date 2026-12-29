"""
Month 4: candidate skills for the heatmap "which skills do the clusters linked to deglobalisation share?" (first step, for review; no figure yet).

Clusters    the --top clusters with the highest tagged share (day-calibrated weights, script 93) among those with at least 10 tagged postings,
            plus the growing clusters (Fisher's test of the report) with at least 5 tagged postings and a tagged
            share of at least 10% and above that of the whole board.
Skills      ESCO skills of script 69b. For each cluster the --per-cluster skills that are most over-represented (share in the cluster minus share
            on the board, times the inverse document frequency), found in at least 10% and 5 of its postings; and skills found in at least 10% of
            four or more of these clusters and at least twice as often as on the board. Generic skills, common on the whole board, drop out.
Share       postings of the cluster with the skill / all its postings. Every posting counts once.

Wrong skills. The extractor assigns skills that no ad asks for ("feed concrete mixer" to IT consultants), and the Laplacian Score does not remove
them. Two numbers point to them, over the postings of the shown clusters that carry the skill:
    words      share whose description contains a main word of the skill's name. Near 0% = the ads never mention it. A high value is no proof:
               "bicycle" is in the text when the employer offers bicycle leasing.
    repeated   share whose first sentence with such a word is the same sentence: one repeated paragraph, not many ads asking for the skill.
The column "use" holds a proposal: no = named in KNOWN_WRONG or fewer than 20% with a main word; check = fewer than 50%, or 30% or more
repeated; yes = the rest. The decision is made by reading, and the final list of excluded skills goes into the report.

Reads   data/recluster_v3 (or data/cluster_v3): labels_<board>_A.jsonl, titles_<board>_v2_en.jsonl; data/cluster_v3: summary_, series_ and growth_<board>_A_wht.csv;
        data/tagged/skills_local_full_<board>_t0.60.jsonl; the corpus files; the ESCO labels
Writes  docs/cluster_v3/skill_candidates_<board>.md        to read: one row per skill with examples from the ads
        data/cluster_v3/skill_heatmap_<board>.csv          one row per cluster and skill, for the figure

Run (project root, venv active):
    python -m diagnostics.140_skill_candidates
"""
import argparse
import csv
import importlib
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.append("deliverables/Month-4/scripts")
import growing_clusters as gc                                       # noqa: E402

m = importlib.import_module("diagnostics.132_skill_map")
ads139 = importlib.import_module("diagnostics.139_sample_ads_crossings")
MIN_TAGGED, GROWING_TAGGED, GROWING_SHARE, MIN_SHARE, MIN_POSTINGS = 10, 5, 0.10, 0.10, 5
KNOWN_WRONG = m.NOT_DUTIES | {"quantum mechanics", "feed concrete mixer", "patient autonomy", "mobility as a service", "macro-regional strategy", "improve chemical processes"}
GENERIC = set("""manage management managing perform performing provide providing use using apply applying carry ensure develop developing create creating make making maintain
maintaining monitor monitoring work working with within from into the and for other others their them your basic related techniques technique methods method principles activities activity
processes process systems system services service types skills knowledge various different general interpret interact execute conduct handle operate prepare engineering engineer technology technologies""".split())
NAMES = {"lesjeudis": {6: (99, "IVVQ engineers"), 158: (48, "Radar and radio system engineers"), 162: (76, "System engineers"), 100: (51, "Test engineers"),
        151: (68, "Naval and mechanical design engineers"), 152: (97, "Engineering managers"), 137: (209, "Embedded software engineers"),
        145: (52, "Software project managers"), 99: (103, "Validation engineers"), 161: (69, "Electronics hardware engineers"),
        140: (70, "Software development engineers"), 143: (117, "Cybersecurity engineers"), 135: (65, "PLM specialists"),
        55: (75, "Software and application architects"), 149: (66, "Program and cloud project managers"), 94: (109, "Project management officers (PMO)"),
        54: (241, "IT and system architects"), 80: (58, "Systems engineers"), 82: (49, "Cybersecurity GRC consultants"), 144: (55, "Quality engineers"),
        138: (214, "C++ developers"), 156: (45, "Cybersecurity experts and auditors"), 150: (90, "Electrical and installation designers"),
        170: (41, "Product series and planning leads"), 134: (234, "Project managers"), 175: (110, "Cybersecurity and compliance consultants"),
        118: (63, "Data engineers and scientists")},
         "jobbland": {317: (101, "Systems engineers"), 316: (64, "Electronics engineers"), 287: (82, "Security, safety and network engineers"),
        255: (62, "Quality engineers"), 389: (46, "Security consultants"), 334: (88, "Mechanical designers"), 35: (71, "Technical project managers"),
        336: (75, "Development and calculation engineers"), 253: (57, "Quality managers"), 229: (40, "Mechanical design engineers"),
        308: (83, "Mechanical and mechatronics engineers"), 373: (96, "Electricity and energy project managers"), 338: (57, "Process engineers"),
        378: (112, "DevOps engineers"), 335: (268, "Electrical and electronics designers"), 103: (96, "Production technicians"),
        281: (41, "Embedded software engineers"), 272: (50, "Section managers"), 29: (47, "Strategic buyers"), 28: (57, "Operational buyers"),
        99: (146, "Automation engineers"), 261: (103, "Operations technicians"), 210: (56, "Recruiters and staffing assistants"),
        59: (47, "HR generalists and other specialists"), 348: (201, "Senior engineers (process, mechanical, electrical)"),
        388: (129, "IT security and network specialists"), 339: (143, "Electrical and power engineers"), 288: (56, "Operations and control engineers"),
        186: (257, "Production, project and traffic planners"), 128: (40, "Security technicians"), 360: (107, "Compliance, security and IT managers"),
        362: (205, "Warehouse, logistics and purchasing managers"), 337: (92, "Senior embedded developers"), 298: (87, "Product managers"),
        364: (48, "C++ developers"), 88: (59, "System administrators"), 114: (95, "Software engineers"), 355: (159, "Software developers"),
        321: (47, "Heads of department"), 333: (273, "Mixed titles, partly project managers"), 240: (68, "Registrars and archivists"),
        145: (153, "Senior project managers"), 331: (244, "Project managers"), 357: (83, "Embedded developers"), 356: (402, "Business and data analysts"),
        325: (130, "SAP consultants and architects"), 322: (126, "Heads of unit"), 282: (84, "Automation and electric power technicians")}}


def main_words(label):
    ws = re.findall(r"[^\W_][\w+#.&-]*", re.sub(r"\(.*?\)", " ", label))
    ws = [w for w in ws if w.lower() not in GENERIC and (len(w) >= 4 or w.isupper() or re.search(r"[+#]", w))]
    return ws or re.findall(r"\w{4,}", label)


def pattern(label):
    stems = [w.lower() if len(w) < 6 else w.lower()[:max(5, len(w) - 3)] for w in main_words(label)]
    return re.compile(r"(?<!\w)(?:" + "|".join(re.escape(s) for s in stems) + ")", re.I) if stems else None


def sentence(text, rx):
    """The first sentence of the ad with a main word of the skill."""
    for s in re.split(r"(?<=[.!?;•])\s+|\n+", text):
        if rx.search(s):
            k = rx.search(s).start()
            return re.sub(r"\s+", " ", s[max(0, k - 90):k + 110]).strip()
    return ""


def run(board, a, names):
    src = Path("data/cluster_v3")
    growing, _, _, _, _, summary = gc.classify(src, board)
    tagged, share = (lambda c: int(summary[c]["flagged_taken"])), (lambda c: float(summary[c]["flagged_share"]))
    order = sorted((c for c in summary if c >= 0), key=lambda c: (-share(c), c))
    chosen = [c for c in order if tagged(c) >= MIN_TAGGED][:a.top]
    chosen += [c for c in growing if c not in chosen and tagged(c) >= GROWING_TAGGED and share(c) >= max(GROWING_SHARE, gc.board_tagged_share(summary))]
    d = ads139.folder(board)
    cluster = {str(r["id"]): int(r["cluster"]) for r in m.jsonl(d / f"labels_{board}_A.jsonl")}
    if len(set(cluster.values()) - {-1}) != m.V3_CLUSTERS[board] or any(sum(v == c for v in cluster.values()) != int(summary[c]["taken"]) for c in chosen):
        sys.exit(f"{board}: the labels in {d} and the series in {src} are not from the final clustering.")
    skills = {str(r["id"]): {m.skill_id(s) for s in r["skills"]} - {""} for r in m.jsonl(m.skills_file(board, None))}
    gap = sum(i not in skills for i in cluster)
    if gap:
        sys.exit(f"{board}: {gap:,} postings are missing from the skills file, so the shares would be too low.")
    corpus = [m.RAW + p for p in m.BOARDS[board]["corpus"]]
    m.need(corpus)
    members = {c: [i for i, k in cluster.items() if k == c] for c in chosen}
    wanted = {i for c in chosen for i in members[c]}
    text = {}
    for r in m.s93.load_all(corpus)[0]:
        i = str(r["item"]["id"])
        if i in wanted:
            text[i] = r["item"].get("description") or ""

    N = len(cluster)
    base = Counter(s for i in cluster for s in skills[i])
    count = {c: Counter(s for i in members[c] for s in skills[i]) for c in chosen}
    part = lambda c, s: count[c][s] / len(members[c])
    label = lambda s: names.get(s, s.rsplit("/", 1)[-1])
    enough = lambda c, s: part(c, s) >= MIN_SHARE and count[c][s] >= MIN_POSTINGS
    picked = defaultdict(set)
    for c in chosen:
        lift = {s: (part(c, s) - base[s] / N) * math.log(N / base[s]) for s in count[c] if enough(c, s) and part(c, s) > base[s] / N and not m.LANGUAGE.search(label(s))}
        for s in sorted(lift, key=lambda s: (-lift[s], s))[:a.per_cluster]:
            picked[s].add(c)
    for s in {s for c in chosen for s in count[c]}:
        if not m.LANGUAGE.search(label(s)) and sum(enough(c, s) and part(c, s) >= 2 * base[s] / N for c in chosen) >= 4:
            picked[s] |= set()

    rows = []
    for s in picked:
        rx, carry = pattern(label(s)), [i for i in sorted(wanted) if s in skills[i]]
        found = [x for x in (sentence(text.get(i, ""), rx) for i in carry) if x] if rx else []
        same = Counter(re.sub(r"\W+", " ", x.lower()).strip() for x in found).most_common(1)
        words, rep = len(found) / len(carry), (same[0][1] / len(carry) if same and same[0][1] > 1 else 0.0)
        low = label(s).lower()
        use = "no" if any(low.startswith(k) for k in KNOWN_WRONG) or words < 0.2 else "check" if words < 0.5 or rep >= 0.3 else "yes"
        examples = list(dict.fromkeys(found))
        examples = [examples[k] for k in sorted({0, len(examples) // 2})] if examples else []
        rows.append({"id": s, "skill": label(s), "use": use, "clusters": sum(enough(c, s) for c in chosen), "carry": len(carry), "board": base[s] / N, "words": words, "repeated": rep,
                     "top": sorted(chosen, key=lambda c: -part(c, s))[:3], "examples": examples})
    rows.sort(key=lambda r: ({"yes": 0, "check": 1, "no": 2}[r["use"]], -r["clusters"], -r["carry"], r["skill"]))

    given = {**gc.NAMES.get(board, {}), **NAMES[board]}              # names written by hand for the maps, or for the figure of the growing clusters
    name = lambda c: given[c][1] if given.get(c, (0,))[0] == len(members[c]) else summary[c]["top_titles"].split(" | ")[0]
    pct = lambda x: f"{x:.0%}"
    cell = lambda t: re.sub(r"\s+", " ", t).replace("|", "/")
    md = [f"# Candidate skills for the heatmap: {board}", "", f"{len(chosen)} clusters, {len(rows)} skills. Columns and rules: see the top of script 140.", "", "## Clusters", "",
          "| cluster | name | postings | tagged | tagged share (weighted) | growing |", "|---:|---|---:|---:|---:|---|"]
    md += [f"| {c} | {cell(name(c))} | {len(members[c])} | {tagged(c)} | {share(c):.1%} | {'yes' if c in growing else ''} |" for c in chosen]
    md += ["", "## Skills", "", "clusters = in how many of these clusters at least 10% of the postings carry the skill; board = share of all postings of the board.", "",
           "| use | skill | clusters | highest in | board | words | repeated | examples from the ads |", "|---|---|---:|---|---:|---:|---:|---|"]
    md += [f"| {r['use']} | {cell(r['skill'])} | {r['clusters']} | " + ", ".join(f"{c} ({pct(part(c, r['id']))})" for c in r["top"]) + f" | {r['board']:.1%} | {pct(r['words'])} | {pct(r['repeated'])} | "
           + " // ".join(cell(x) for x in r["examples"]) + " |" for r in rows]
    p = Path(f"docs/cluster_v3/skill_candidates_{board}.md")
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(md) + "\n", encoding="utf-8")
    with open(src / f"skill_heatmap_{board}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["cluster", "name", "postings", "tagged_postings", "tagged_share", "growing", "skill", "uri", "use", "postings_with_skill", "share", "share_board"])
        for c in chosen:
            for r in rows:
                w.writerow([c, name(c), len(members[c]), tagged(c), round(share(c), 4), int(c in growing), r["skill"], r["id"], r["use"], count[c][r["id"]], round(part(c, r["id"]), 4), round(r["board"], 5)])
    n = Counter(r["use"] for r in rows)
    print(f"{board}: {len(chosen)} clusters, {len(rows)} skills (yes {n['yes']}, check {n['check']}, no {n['no']})\n  {p}\n  {src}/skill_heatmap_{board}.csv")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", choices=list(NAMES), help="default: both")
    ap.add_argument("--top", type=int, default=12, help="clusters with the highest tagged share")
    ap.add_argument("--per-cluster", type=int, default=6)
    a = ap.parse_args()
    names = m.skill_labels()
    if not names:                                                   # no file with ESCO labels: the beginning of the description, which starts with the label
        print("No file with ESCO labels found; names are the beginning of the description in lexicon/skills.csv")
        with open("lexicon/skills.csv", encoding="utf-8-sig", newline="") as f:
            names = {r["id"]: " ".join((r.get("description") or r["id"]).split()[:4]) for r in csv.DictReader(f)}
    for board in [a.board] if a.board else NAMES:
        run(board, a, names)


if __name__ == "__main__":
    main()
