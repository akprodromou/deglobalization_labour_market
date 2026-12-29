"""
Month 4: the tables of Appendix A (Laplacian Score of the ESCO skills on jobbland) for the final titles.

Nothing is scored again: the scores come from the Colab run of script 137 (data/cluster_v3/138_item_scores_jobbland.csv) and are joined with the skill
names and with the titles of the postings that carry each skill. A title is compared in lower case.

Reads   data/cluster_v3/138_item_scores_jobbland.csv, lexicon/skills.csv, data/tagged/skills_local_full_jobbland_t0.60.jsonl,
        data/cluster_v3/titles_jobbland_v2_en.jsonl
Writes  docs/cluster_v3/laplacian_appendix_jobbland.md

Run (project root, venv active, no GPU):
    python -m diagnostics.138_laplacian_appendix
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

LS_MAX, BANDS = 0.8, ((1, 2), (3, 4), (5, 9), (10, 19), (20, 49), (50, 199), (200, 10 ** 9))
CHECKED = ("give interviews to media", "improve chemical processes")      # the two skills discussed in the appendix


def jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def key(s):
    return (s.get("uri") or s.get("id") or s.get("label") or "") if isinstance(s, dict) else str(s)


def main():
    with open("data/cluster_v3/138_item_scores_jobbland.csv", encoding="utf-8") as f:
        score = {r["item"]: (int(r["postings"]), float(r["score"]), r["above_fence"] == "1") for r in csv.DictReader(f)}
    with open("lexicon/skills.csv", encoding="utf-8-sig", newline="") as f:
        names = {r["id"]: r.get("description") or r["id"] for r in csv.DictReader(f)}
    title = {str(r["id"]): ((r.get("title_clean") or r.get("desc_start") or "").strip().lower()) for r in jsonl("data/cluster_v3/titles_jobbland_v2_en.jsonl")}
    of = defaultdict(Counter)
    for r in jsonl("data/tagged/skills_local_full_jobbland_t0.60.jsonl"):
        if str(r["id"]) in title:
            for s in {key(x) for x in r["skills"]} - {""}:
                of[s][title[str(r["id"])]] += 1
    wrong = [s for s in set(score) | set(of) if score.get(s, (0,))[0] != sum(of[s].values())]
    if wrong:
        sys.exit(f"{len(wrong)} skills have another number of postings here than in the Colab run. Nothing was written.")

    def row(i, s):
        n, x, _ = score[s]
        t, c = of[s].most_common(1)[0]
        return f"| {i} | {names.get(s, s)[:60]} | {n:,} | {x:.3f} | {t[:60].replace('|', '/')} ({c / n:.0%}) | {'kept' if x < LS_MAX else 'dropped'} |"

    head = ["| # | skill | postings | score | most common title (share of these postings) | decision |", "|---|---|---|---|---|---|"]
    kept = {s for s, v in score.items() if v[1] < LS_MAX}
    common = {s for s, v in score.items() if v[2]}
    md = ["# Appendix A: Laplacian Score, jobbland, final titles", "",
          f"{len(score):,} skills scored, {len(kept)} kept in D v2, {len(kept - common)} in D v3; {len(common)} above the fence, {len(kept & common)} of them would be kept. "
          f"Median score {median(v[1] for v in score.values()):.3f}.", "", "## By number of postings", "",
          "| postings per skill | skills | kept | share kept | median score | median share of the most common title | median distinct titles per posting |", "|---|---|---|---|---|---|---|"]
    for a, b in BANDS:
        x = [s for s, v in score.items() if a <= v[0] <= b]
        if x:
            md.append(f"| {a} to {b} | {len(x):,} | {sum(s in kept for s in x)} | {sum(s in kept for s in x) / len(x):.0%} | {median(score[s][1] for s in x):.3f} | "
                      f"{median(max(of[s].values()) / score[s][0] for s in x):.0%} | {median(len(of[s]) / score[s][0] for s in x):.2f} |")
    by_n = lambda s: (-score[s][0], s)
    for name, order in (("The 15 lowest scores", sorted(score, key=lambda s: score[s][1])[:15]), ("The 15 most frequent skills, D v2", sorted(score, key=by_n)[:15]),
                        ("The 15 most frequent skills after the cut, D v3", sorted(set(score) - common, key=by_n)[:15])):
        md += ["", f"## {name}", "", *head, *(row(i, s) for i, s in enumerate(order, 1))]
    md += ["", "## The two skills checked in the text", "", *head]
    for c in CHECKED:
        for s in sorted(score, key=by_n):
            if names.get(s, "").lower().startswith(c):
                md.append(row("", s) + f" {len(of[s]):,} distinct titles")
    out = Path("docs/cluster_v3/laplacian_appendix_jobbland.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{len(score):,} skills, {len(kept)} kept. Written: {out}")


if __name__ == "__main__":
    main()
