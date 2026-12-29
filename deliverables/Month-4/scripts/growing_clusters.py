"""Growing and emerging clusters of the analysis over time in the Month 4 report, and the small multiples of the growing clusters with tagged postings.

    growing        Fisher's exact test (two-sided) on the sampled postings, without weights: postings of the cluster against all other postings
                   of the board, first against last period. Significant after the Benjamini-Hochberg correction over all clusters of the
                   board (false discovery rate 10%), and a higher share of the sampled postings in the last period.
    emerging       growing, and the 95% interval of the average share in the first period (whole weeks redrawn) includes zero.
Tagged = postings assigned to one of the six deglobalisation channels. The lines are the share of ALL postings of a cluster, not of the tagged
ones. Blue = the tagged share of the cluster is above that of the whole board, grey = it is below.

Reads   data/cluster_v3/series_<board>_A_wht.csv, summary_<board>_A_wht.csv, growth_<board>_A_wht.csv (script 93, day-calibrated weights)
In the .qmd (chunks fig-growing-jobbland and fig-growing-lesjeudis):
    from growing_clusters import make_growing_figure ; make_growing_figure("jobbland")
To list the growing clusters with their p-values and save the figures as images (project root):
    python deliverables/Month-4/scripts/growing_clusters.py          writes figures/<board>_growing_tagged_clusters.png
"""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from scipy.stats import fisher_exact

HERE = Path(__file__).resolve().parent                              # deliverables/Month-4/scripts
DATA = HERE.parents[2] / "data" / "cluster_v3"                      # found from this file, whatever the working directory
PERIODS = {   # the two periods that are compared: the first and the last usable quarters (growth section of the script 93 reports)
    "jobbland": (("2024-Q1", "2024-Q2", "2024-Q3", "2024-Q4"), ("2025-Q4", "2026-Q1", "2026-Q2", "2026-Q3")),
    "lesjeudis": (("2024-Q3", "2024-Q4", "2025-Q1"), ("2025-Q3", "2025-Q4", "2026-Q1"))}
NAMES = {   # panel names, written by hand from the titles: cluster: (postings, name). Used only if the size fits, otherwise the most frequent title
    "jobbland": {
        17: (65, "Fitters, card dealers"), 98: (111, "Accounting economists"), 156: (66, "Psychologists"), 164: (45, "Summer jobs, regions"),
        179: (129, "Special teachers"), 182: (135, "Summer workers"), 184: (93, "Nurses, summer"), 189: (67, "Teachers of Swedish"),
        272: (50, "Section managers"), 285: (140, "School administrators"), 306: (529, "Coordinators"), 322: (126, "Heads of unit"),
        333: (273, "Project managers, mix")},
    "lesjeudis": {
        6: (99, "IVVQ engineers"), 11: (62, "Product owners, data"), 35: (62, "Product owners"), 37: (104, "DevOps, cloud eng."),
        38: (421, "DevOps engineers"), 45: (66, "Data architects"), 48: (75, "Product owners"), 91: (206, "C# developers"),
        108: (64, "QA automation eng."), 109: (87, "QA testers"), 111: (86, "Data scientists"), 157: (211, "IT experts, mixed"),
        159: (56, "Data scientists, ML"), 168: (75, "Functional consultants"), 171: (61, "Transformation mgrs"),
        174: (335, "SAP consultants"), 180: (97, "Digital consultants"), 181: (378, "IT, data consultants"), 183: (171, "Digital marketing")}}
FDR, COLS = 0.10, 4                                                 # false discovery rate; panels per row
BLUE, INK, GREY, MUTED = "#257de0", "#191919", "#666666", "#9a9a9a"


def _rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return {int(r["cluster"]): r for r in csv.DictReader(f)}


def growth_test(src, board, growth):
    """Fisher's exact test per cluster: {cluster: (p, q, "up", "down" or "")}, and the sampled postings of the board in the two periods."""
    total = [0, 0]                                                  # all sampled postings, also those without a cluster (-1)
    with open(src / f"series_{board}_A_wht.csv", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            for k in (0, 1):
                if r["quarter"] in PERIODS[board][k]:
                    total[k] += int(r["taken"])
    count = {c: (int(r["taken_base"]), int(r["taken_last"])) for c, r in growth.items()}
    p = {c: fisher_exact([[a, total[0] - a], [b, total[1] - b]])[1] for c, (a, b) in count.items()}
    q, low = {}, 1.0
    order = sorted(p, key=p.get)
    for rank in range(len(order), 0, -1):                           # Benjamini-Hochberg, from the largest p-value down
        low = min(low, p[order[rank - 1]] * len(order) / rank)
        q[order[rank - 1]] = low
    way = {c: "" if q[c] > FDR else "up" if b / total[1] > a / total[0] else "down" for c, (a, b) in count.items()}
    return {c: (p[c], q[c], way[c]) for c in p}, total


def classify(src=None, board="jobbland"):
    """Growing clusters (highest tagged share first), the emerging ones among them, the test, and the growth and summary rows of every cluster."""
    src = Path(src or DATA)
    summary = _rows(src / f"summary_{board}_A_wht.csv")
    growth = {c: r for c, r in _rows(src / f"growth_{board}_A_wht.csv").items() if c >= 0}
    test, total = growth_test(src, board, growth)
    growing = sorted((c for c in growth if test[c][2] == "up"), key=lambda c: (-float(summary[c]["flagged_share"]), c))
    emerging = [c for c in growing if float(growth[c]["base_lo_C"]) <= 0]
    return growing, emerging, test, total, growth, summary


def board_tagged_share(summary):
    """Weighted share of tagged postings of the whole board, with the postings outside the clusters."""
    w = {c: float(r["weighted_total"]) for c, r in summary.items()}
    return sum(w[c] * float(r["flagged_share"]) for c, r in summary.items()) / sum(w.values())


def make_growing_figure(board="jobbland", src=None):
    """Small multiples of the growing clusters of a board that have at least one tagged posting."""
    src = Path(src or DATA)
    growing, _, _, _, growth, summary = classify(src, board)
    show = [c for c in growing if int(summary[c]["flagged_taken"]) > 0]
    if not show:
        raise ValueError(f"No growing cluster with tagged postings in {src} for {board}")
    average, window = board_tagged_share(summary), len(PERIODS[board][0])
    series = defaultdict(dict)
    with open(src / f"series_{board}_A_wht.csv", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            series[int(r["cluster"])][r["quarter"]] = 100 * float(r["share"])

    installed = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Inter", "Helvetica Neue", "Arial") if f in installed), "DejaVu Sans")
    style = {"font.family": font, "font.size": 7, "text.color": INK, "axes.edgecolor": "#cfcfcf", "axes.grid": False, "xtick.color": GREY, "ytick.color": GREY}
    n_rows = -(-len(show) // COLS)
    with plt.rc_context(style):                                     # the other figures of the report keep their own style
        fig, axes = plt.subplots(n_rows, COLS, figsize=(7, 1.62 * n_rows), squeeze=False, facecolor="white")
        for ax in axes.flat[len(show):]:
            ax.set_visible(False)
        for i, (ax, c) in enumerate(zip(axes.flat, show)):
            q, g = sorted(series[c]), growth[c]
            y = [series[c][k] for k in q]
            colour = BLUE if float(summary[c]["flagged_share"]) > average else MUTED
            for start, p in ((0, "base"), (len(q) - window, "last")):       # the average share of each of the two periods
                ax.plot([start - 0.2, start + window - 0.8], [100 * float(g[f"share_{p}"])] * 2, color=INK, lw=1.2, zorder=4)
            ax.plot(range(len(q)), y, color=colour, lw=1.3, solid_capstyle="round", solid_joinstyle="round", zorder=3)
            size, name = NAMES[board].get(c, (None, ""))
            if size != int(summary[c]["taken"]):
                name = summary[c]["top_titles"].split(" | ")[0][:24]
            ax.set_title(f"{name} ({c})", fontsize=7, loc="left", pad=11)
            ax.text(0, 1.035, f"{summary[c]['flagged_taken']} of {summary[c]['taken']} tagged ({float(summary[c]['flagged_share']):.1%})",
                    transform=ax.transAxes, fontsize=6.2, color=GREY, va="bottom")
            ax.set_ylim(0, 1.08 * max(y))
            ax.set_xlim(-0.3, len(q) - 0.7)
            ticks = [j for j, k in enumerate(q) if k.endswith("Q1")]
            ax.set_xticks(ticks, [f"Q1 {q[j][:4]}" for j in ticks], fontsize=5.8)
            ax.yaxis.set_major_locator(plt.MaxNLocator(3))
            ax.tick_params(length=2, labelsize=5.8)
            if i % COLS == 0:
                ax.set_ylabel("% of postings", fontsize=6, color=GREY)
            for side in ("top", "right"):
                ax.spines[side].set_visible(False)
        fig.tight_layout(h_pad=1.2, w_pad=0.6)
        fig.canvas.draw()                                           # ticks are made here, while the style still applies
    return fig


if __name__ == "__main__":
    (HERE.parent / "figures").mkdir(exist_ok=True)
    for name in PERIODS:
        growing, emerging, test, total, rows, table = classify(board=name)
        print(f"{name}: {total[0]} sampled postings in the first period, {total[1]} in the last. Growing {len(growing)} "
              f"({sum(int(table[k]['flagged_taken']) > 0 for k in growing)} with tagged postings), declining {sum(t[2] == 'down' for t in test.values())}, "
              f"emerging {len(emerging)}. Tagged share of the board {board_tagged_share(table):.1%}")
        for k in growing:
            print(f"  {k}: {rows[k]['taken_base']} and {rows[k]['taken_last']} postings, p = {test[k][0]:.2g}, corrected {test[k][1]:.2g}; "
                  f"{table[k]['flagged_taken']} of {table[k]['taken']} tagged ({float(table[k]['flagged_share']):.1%}); {table[k]['top_titles'][:60]}"
                  + ("  <- emerging" if k in emerging else ""))
        out = HERE.parent / "figures" / f"{name}_growing_tagged_clusters.png"
        make_growing_figure(name).savefig(out, dpi=200)
        print("Wrote", out)
