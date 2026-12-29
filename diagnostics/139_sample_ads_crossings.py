"""
Month 4, check: a few random ads of each of the 43 Jobbland clusters that cross the 0.10% line, to confirm or correct the codes of Appendix F.

The codes O (ordinary occupation), E (employer, chain or season), M (mixed) and N (possible new occupation) were given from the titles only.
For each cluster the report shows the present code, the most frequent titles, and --n ads drawn at random (fixed seed) with the beginning of
their text. Ads that begin with the same 80 characters count as one text, so that one repeated ad does not fill the sample; the number of ads
with that beginning is given. The last line of each cluster is left open for the corrected code.

Reads   data/recluster_v3 (or data/cluster_v3): labels_jobbland_A.jsonl, titles_jobbland_v2_en.jsonl; the corpus files of script 52
Writes  docs/cluster_v3/crossings_sample_ads.md

Run (project root, venv active):
    python -m diagnostics.139_sample_ads_crossings
"""
import argparse
import importlib
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

m = importlib.import_module("diagnostics.132_skill_map")
CROSSINGS = {   # cluster: (postings, occupation, code, review note), from the table of Appendix F
    0: (97, "Summer staff", "E", "season"),
    1: (88, "Nurse", "O", ""),
    55: (43, "Painter", "O", ""),
    70: (51, "Excavator operator", "O", ""),
    76: (40, "Shop assistant, team fresh", "E", "team names of one shop group, Foodora market"),
    87: (51, "Sales, product group", "O", ""),
    125: (78, "Store seller", "O", ""),
    141: (48, "Store employee, summer job", "E", "season"),
    168: (64, "Personal assistant, summer job", "E", "season"),
    176: (40, "Substitute teacher", "O", ""),
    180: (42, "Student assistant", "O", ""),
    183: (52, "Summer job", "E", "season"),
    210: (56, "Recruiter", "O", ""),
    215: (48, "Children's nurse", 'O', ''),
    232: (48, "Forklift driver", "O", ""),
    233: (44, "Baker, confectioner", "O", ""),
    238: (41, "Truck driver, summer job", "E", "season"),
    244: (53, "Shop assistant, extra staff", "E", "wording of ads for flexible extra staff"),
    252: (40, "Breakfast staff", "O", ""),
    291: (51, "Store employee, Byggmax", "E", "mostly one chain (Byggmax)"),
    300: (43, "Maintenance manager", "O", ""),
    128: (40, "Security technician", "O", ""),
    151: (45, "Textile crafts teacher", "O", ""),
    172: (47, "Primary teacher F-3", "O", ""),
    192: (44, "Teacher, grades 7-9", "O", ""),
    245: (42, "CE driver", "O", ""),
    324: (49, "Construction worker", "O", ""),
    77: (54, "X-ray nurse", "O", ""),
    110: (53, "Property technician", "O", ""),
    279: (52, "Industrial staffing pool", "M", "staffing pools, several trades"),
    2: (93, "Nurse", "O", ""),
    17: (65, "Fitter, card dealer", "M", "fitters and 8 blackjack dealers"),
    124: (65, "Store salesperson", "O", ""),
    272: (50, "Section manager", "O", ""),
    6: (57, "Store assistant, summer job", "E", "season, shop chains"),
    108: (40, "Organist, priest", "M", "organists and priests"),
    196: (40, "Store employee, fruit and vegetables", "E", "department names of one shop group"),
    275: (47, "Group leader", "O", ""),
    292: (53, "Shop staff, many chains", "M", "shop staff of many chains"),
    116: (40, "Data centre technician", "O", ""),
    195: (67, "Team manager, fresh produce", "E", "department names of shop chains"),
    15: (40, "Store employee, team colonial", "E", "team names of one shop group"),
    230: (48, "Delivery driver", "O", ""),
}
MEANING = {"O": "ordinary occupation", "E": "employer, chain or season", "M": "mixed", "N": "possible new occupation"}


def one_line(t, n):
    t = re.sub(r"\s+", " ", str(t or "")).strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def folder(board):
    for d in ("data/recluster_v3", "data/cluster_v3"):
        if all((Path(d) / f).exists() for f in (f"labels_{board}_A.jsonl", f"titles_{board}_v2_en.jsonl")):
            return Path(d)
    sys.exit(f"The labels and titles of {board} were not found in data/recluster_v3 or data/cluster_v3. Run from the project root.")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--n", type=int, default=5, help="ads per cluster")
    ap.add_argument("--chars", type=int, default=450, help="characters of the text shown")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    d = folder("jobbland")
    corpus = [m.RAW + p for p in m.BOARDS["jobbland"]["corpus"]]
    m.need(corpus)
    cluster = {str(r["id"]): int(r["cluster"]) for r in m.jsonl(d / "labels_jobbland_A.jsonl")}
    title = {str(r["id"]): r.get("title_clean") or "" for r in m.jsonl(d / "titles_jobbland_v2_en.jsonl")}
    ads = defaultdict(list)
    for r in m.s93.load_all(corpus)[0]:
        c = cluster.get(str(r["item"]["id"]))
        if c in CROSSINGS:
            ads[c].append((str(r["item"]["id"]), r["day"], r["item"].get("title") or "", r["item"].get("description") or ""))
    wrong = [f"{c}: {len(ads[c])} ads, the report has {v[0]}" for c, v in CROSSINGS.items() if len(ads[c]) != v[0]]
    if wrong:
        sys.exit("These are not the final clusters. " + "; ".join(wrong[:5]))

    md = ["# Sample ads of the 43 Jobbland crossings", "",
          "Codes: " + ", ".join(f"**{k}** {v}" for k, v in MEANING.items()) + ".", "",
          f"{a.n} ads per cluster, drawn at random (seed {a.seed}). For each cluster ask: do the ads describe one occupation (O), is the cluster held together by an employer, "
          "a chain or a season (E), or by several occupations (M)? Write only the codes that should change.", ""]
    for c, (n, name, code, note) in CROSSINGS.items():
        start = lambda x: re.sub(r"\W+", " ", x[3][:80].lower()).strip() or x[0]
        same = Counter(start(x) for x in ads[c])
        first = {}
        for x in sorted(ads[c]):
            first.setdefault(start(x), x)
        pick = random.Random(f"{a.seed}-{c}").sample(sorted(first), min(a.n, len(first)))
        tt = Counter(title[x[0]].lower() for x in ads[c]).most_common(6)
        md += [f"## {c}: {name}", "", f"**Code now: {code}** ({MEANING[code]}){'. Note: ' + note if note else ''}", "",
               f"{n} ads, {len(first)} different texts. Most frequent titles: " + "; ".join(f"{one_line(t, 60)} ({k})" for t, k in tt), ""]
        for i, s in enumerate(pick, 1):
            x = first[s]
            md.append(f"{i}. **{one_line(x[2], 110) or 'no title'}** ({x[1]}{f', {same[s]} ads begin like this' if same[s] > 1 else ''}). {one_line(x[3], a.chars)}")
        md += ["", "Code after reading: ", ""]
    out = Path("docs/cluster_v3/crossings_sample_ads.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(CROSSINGS)} clusters written: {out}")


if __name__ == "__main__":
    main()
