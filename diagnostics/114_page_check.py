"""Month 4: how often does the randomly drawn page of script 52 turn out to be a short last page, and what does it do to the weights?

A day with total T is cut into P = ceil(T / page size) pages; script 52 draws one page at random, so every posting of the day
has the same chance 1/P of being taken. The last page holds T - page_size * (P - 1) postings, which can be 1 or 2. The weights
used so far, T / (postings taken), always add up to T, but when a short page is drawn each of its few postings stands for
T / n postings, far more than the P a posting stands for under the design.

Per board it reports: days, days where the last page was drawn, days where that page was short (fewer than 100 postings),
the weight a posting gets now against the design weight P, and the share of the board's weight carried by such days.

Run (project root, venv active):
    python -m diagnostics.114_page_check --board lesjeudis --corpus data/raw/corpus_lesjeudis.com_2024-08_2025-04.jsonl data/raw/corpus_lesjeudis.com_2025-05_2025-09.jsonl
Output: docs/page_check_<board>.md
"""

import argparse
import json
import math
from pathlib import Path

import numpy as np


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--board", required=True)
    ap.add_argument("--corpus", nargs="+", required=True)
    ap.add_argument("--page-size", type=int, default=100)
    a = ap.parse_args()

    days = {}
    for p in a.corpus:
        for l in open(p, encoding="utf-8"):
            if not l.strip():
                continue
            r = json.loads(l)
            if not r.get("total"):
                continue
            d = days.setdefault(r["day"], {"total": r["total"], "taken": 0, "pages": set()})
            d["taken"] += len(r["items"])
            d["pages"].add(r["page"])
    rows = []
    for day, d in sorted(days.items()):
        T, n = d["total"], d["taken"]
        P = max(1, math.ceil(T / a.page_size))
        last_size = T - a.page_size * (P - 1)
        rows.append((day, T, P, n, last_size, T / max(n, 1)))
    arr = np.array([(r[1], r[2], r[3], r[4], r[5]) for r in rows], dtype=float)
    T, P, n, last, wnow = arr.T
    multi = P > 1
    short = n < np.minimum(T, a.page_size)          # drawn page holds fewer than a full page although the day has more
    tiny = short & (n <= 10)
    wshare = lambda m: (T[m].sum() / T.sum()) if T.sum() else 0
    ratio = wnow / P
    md = [f"# Page check: {a.board}", "",
          f"{len(rows):,} sampled days, {int(T.sum()):,} postings in the day totals, {int(n.sum()):,} postings taken.", "",
          "| measure | days | share of days | share of the board's postings (day totals) |", "|---|---|---|---|",
          f"| days with more than one page | {int(multi.sum())} | {multi.mean():.0%} | {wshare(multi):.0%} |",
          f"| drawn page shorter than a full page | {int(short.sum())} | {short.mean():.0%} | {wshare(short):.0%} |",
          f"| drawn page of 10 postings or fewer | {int(tiny.sum())} | {tiny.mean():.0%} | {wshare(tiny):.0%} |", "",
          "Weight of a posting now (day total / postings taken) against the design weight (number of pages P), as a ratio:", "",
          "| statistic | ratio now / design |", "|---|---|"]
    for lab, v in [("minimum", ratio.min()), ("5th percentile", np.percentile(ratio, 5)), ("median", np.median(ratio)),
                   ("95th percentile", np.percentile(ratio, 95)), ("maximum", ratio.max())]:
        md.append(f"| {lab} | {v:.2f} |")
    md += ["", "A ratio of 1 means the two weights agree. Days where a short page was drawn have a ratio far above 1: their few postings",
           "decide the day's whole composition. Compare the shares of script 93 with `--weight-mode page` to see whether it matters for the series.", "",
           "Ten days with the largest ratio:", "", "| day | total | pages | taken | last page holds | weight now | design weight |", "|---|---|---|---|---|---|---|"]
    for i in np.argsort(-ratio)[:10]:
        r = rows[i]
        md.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]:.1f} | {r[2]} |")
    Path("docs").mkdir(exist_ok=True)
    out = Path(f"docs/page_check_{a.board}.md")
    out.write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"\nwritten {out}")


if __name__ == "__main__":
    main()
