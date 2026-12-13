"""
Heatmap of tag fill rates from script 34, Part 1 (by month).

Rows are months, columns are boards, with one panel each for occupations, sectors and skills.
Each cell is the share (%) of sampled postings with a non-empty tag list. Grey cells with a
dash have no data: the API returned no postings that month, the month was not fetched, or
the tag field is missing from the saved corpus.

Usage, from the repo root, after running script 34 with --part 1:
    python deliverables/Month-2/scripts/tag_fill_heatmap.py
    python deliverables/Month-2/scripts/tag_fill_heatmap.py --source kariera.gr jobs.de --from 2025-01 --to 2025-12

Input: data/raw/tag_fill.json
Output: deliverables/Month-2/figures/tag_fill_heatmap.png (+ .csv with the plotted values)
"""

import argparse
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

STORE = Path("data/raw/tag_fill.json")
OUT = Path("deliverables/Month-2/figures/tag_fill_heatmap.png")
BOARDS = ["kariera.gr", "lesjeudis.com", "jobbland.se", "jobs.de"]
TAGS = [("occ", "Occupations"), ("sec", "Sectors"), ("sk", "Skills")]
NO_DATA = "#e6e6e6"

CHART_CONFIG = {
    "theme": "whitegrid",
    "dpi": 150,
    "rc_params": {
        "font.family": ["DM Sans", "Liberation Sans"],
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
    },
    "title": {"loc": "left", "fontsize": 13, "fontweight": "bold", "pad": 15},
    "labels": {"fontweight": "bold", "labelpad": 8},
    "legend": {"facecolor": "white", "edgecolor": "none"},
    "xtick_rotation": 90,          # 0 or 90, nothing in between
}


def apply_style():
    try:
        import seaborn as sns
        sns.set_theme(style=CHART_CONFIG["theme"])
    except ImportError:
        pass
    rc = dict(CHART_CONFIG["rc_params"])
    installed = {f.name for f in font_manager.fontManager.ttflist}
    rc["font.family"] = [f for f in rc["font.family"] if f in installed] or ["sans-serif"]
    plt.rcParams.update(rc)


def month_range(first, last):
    y, m = int(first[:4]), int(first[5:])
    out = []
    while f"{y}-{m:02d}" <= last:
        out.append(f"{y}-{m:02d}")
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", nargs="+", default=BOARDS)
    ap.add_argument("--from", dest="first", default="2024-08")
    ap.add_argument("--to", dest="last", default="2026-04")
    ap.add_argument("--cmap", default="YlGn")
    ap.add_argument("--store", type=Path, default=STORE)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    apply_style()

    store = json.loads(args.store.read_text(encoding="utf-8"))
    months, boards = month_range(args.first, args.last), args.source
    data = {t: np.full((len(months), len(boards)), np.nan) for t, _ in TAGS}
    for i, ym in enumerate(months):
        for j, b in enumerate(boards):
            v = store.get(f"{b}|month|{ym}") or {}
            if v.get("n"):                       # n == 0: API had no postings -> no data
                for t, _ in TAGS:
                    if v.get(t) is not None:
                        data[t][i, j] = v[t]

    cmap = plt.get_cmap(args.cmap).copy()
    cmap.set_bad(NO_DATA)
    fig, axes = plt.subplots(1, 3, figsize=(10, 0.3 * len(months) + 3.2), sharey=True,
                             dpi=CHART_CONFIG["dpi"])
    fig.subplots_adjust(left=0.1, right=0.98, top=1 - 1.95 / fig.get_figheight(),
                        bottom=1.25 / fig.get_figheight(), wspace=0.06)
    for k, (ax, (t, title)) in enumerate(zip(axes, TAGS)):
        im = ax.imshow(np.ma.masked_invalid(data[t]), cmap=cmap, vmin=0, vmax=100, aspect="auto")
        ax.grid(False)
        ax.set_title(title, **CHART_CONFIG["title"])
        ax.set_xticks(range(len(boards)), boards, rotation=CHART_CONFIG["xtick_rotation"])
        ax.set_yticks(range(len(months)), months)
        ax.set_xticks(np.arange(-.5, len(boards)), minor=True)
        ax.set_yticks(np.arange(-.5, len(months)), minor=True)
        ax.grid(which="minor", color="white", linewidth=1.2)
        ax.tick_params(which="both", length=0)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.set_xlabel("Board", **CHART_CONFIG["labels"])
        if k == 0:
            ax.set_ylabel("Month", **CHART_CONFIG["labels"])
        for i in range(len(months)):
            for j in range(len(boards)):
                v = data[t][i, j]
                if np.isnan(v):
                    ax.text(j, i, "–", ha="center", va="center", fontsize=8, color="#888")
                else:
                    r, g, b_, _ = cmap(v / 100)
                    dark = 0.299 * r + 0.587 * g + 0.114 * b_ < 0.55
                    ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=8,
                            color="white" if dark else "#222")

    # figure title and legend: above the chart, aligned left
    left = axes[0].get_position().x0
    top = axes[0].get_position().y1
    h = fig.get_figheight()
    fig.text(left, top + 1.45 / h, f"Fill rates by job board, {args.first} to {args.last}",
             ha="left", va="bottom", fontsize=CHART_CONFIG["title"]["fontsize"],
             fontweight=CHART_CONFIG["title"]["fontweight"])
    cax = fig.add_axes([left, top + 0.8 / h, 0.3, 0.12 / h])
    cb = fig.colorbar(im, cax=cax, orientation="horizontal")
    cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=9, length=0)
    cb.ax.xaxis.set_ticks_position("top")
    cb.set_label("Postings with field populated (%)", fontsize=9, labelpad=4)
    cb.ax.xaxis.set_label_position("top")
    nd = fig.add_axes([left + 0.33, top + 0.8 / h, 0.02, 0.12 / h])
    nd.set_facecolor(NO_DATA)
    nd.set_xticks([]), nd.set_yticks([])
    for s in nd.spines.values():
        s.set_visible(False)
    fig.text(left + 0.355, top + 0.86 / h, "No data", ha="left", va="center", fontsize=9)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.out, dpi=CHART_CONFIG["dpi"], facecolor="white")
    with args.out.with_suffix(".csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["month", "board", "occupations", "sectors", "skills"])
        for i, ym in enumerate(months):
            for j, b in enumerate(boards):
                w.writerow([ym, b] + ["" if np.isnan(data[t][i, j]) else int(data[t][i, j]) for t, _ in TAGS])
    print(f"Written: {args.out} and {args.out.with_suffix('.csv')}")


if __name__ == "__main__":
    main()
