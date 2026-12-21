"""
Script 65c: line charts of the Skill Surge Index, one chart per event, from the CSVs of script 65b.

Reads data/tagged/ssi_jobbland.se.csv and data/tagged/ssi_lesjeudis.com.csv and writes
deliverables/Month-3/figures/ssi_<board>_<event>.png (one per event, four in all).

Each figure has one panel per channel and one for the total (all six channels, whatever the number of
baseline postings, which is given in the panel title; Lesjeudis defense at medium or high intensity).
The index uses Laplace (add-one) smoothed shares (script 65b), so it is defined for every channel.
Each panel shows, per quarter:
  - the index as a line, with its 95% interval as a shaded band;
  - a dashed line at 1 (share unchanged from the baseline): a filled marker means the 95% interval
    lies wholly above or below 1, a hollow marker that it includes 1;
  - grey shading over the quarters that contain baseline days, and a dotted vertical line at the
    quarter of the event.

The y axis of each panel follows ylim = (0, max(values + [1]) * 1.25 + 0.5) on the point estimates;
interval bands above that are cut at the top of the panel (the full intervals are in the appendix tables).

Run from the project root:  python deliverables/Month-3/scripts/65c_ssi_charts.py
Also writes the four appendix tables to deliverables/Month-3/ssi_appendix_tables.qmd (--tables).
Options: --csv (one or more 65b CSVs), --out (folder, default deliverables/Month-3/figures), --dpi (default 200).
"""

import argparse
import csv
import math
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import MultipleLocator, FormatStrFormatter

FONTS = ["DM Sans", "Liberation Sans", "DejaVu Sans"]

# All six channels and the total are shown, whatever the number of baseline postings; the panel
# title gives the number of tagged postings in the baseline (the index is defined for every channel
# because 65b smooths the shares). On Lesjeudis, defense is read at medium or high intensity (Month 3 report).
ALL_JOBBLAND = [("reshoring", "any", "Reshoring"), ("defense", "any", "Defense"), ("critical materials", "any", "Critical materials"),
        ("energy security", "any", "Energy security"), ("trade compliance", "any", "Trade compliance"),
        ("diversification", "any", "Diversification"), ("any channel", "any", "Any channel")]
ALL_LESJEUDIS = [("defense", "mh", "Defense (medium/high)") if s == "defense" else (s, r, l)
                 for s, r, l in ALL_JOBBLAND]
SERIES = {
    "jobbland.se": {
        "CRMA": ("Jobbland: Skill Surge Index against the Critical Raw Materials Act baseline (Jan to Apr 2024)", ALL_JOBBLAND),
        "AccelerateEU": ("Jobbland: Skill Surge Index against the AccelerateEU baseline (Sep to Dec 2024)", ALL_JOBBLAND),
    },
    "lesjeudis.com": {
        "InvestAI": ("Lesjeudis: Skill Surge Index against the InvestAI baseline (Aug 2024 to Jan 2025)", ALL_LESJEUDIS),
        "AIAct": ("Lesjeudis: Skill Surge Index against the AI Act baseline (Aug 2024 to Jul 2025)", ALL_LESJEUDIS),
    },
}
COLORS = ["#2a6fdb", "#444444"]   # channels, any channel


def set_font():
    have = {f.name for f in font_manager.fontManager.ttflist}
    family = [f for f in FONTS if f in have] or ["sans-serif"]
    plt.rcParams["font.family"] = family
    return family[0]


def num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return math.nan
    return v


def load(paths):
    """(board, event) -> {(series, reading, quarter): row}"""
    data = defaultdict(dict)
    for p in paths:
        with open(p, encoding="utf-8") as f:
            for r in csv.DictReader(f):
                data[(r["board"], r["event"])][(r["series"], r["reading"], r["quarter"])] = r
    return data


def chart(board, event, rows, out, dpi):
    """One figure per event, one panel per series (small multiples), same quarters on every panel."""
    title, series = SERIES[board][event]
    quarters = sorted({k[2] for k in rows})
    first_b = next(q for q in quarters if "B" in next(r["mark"] for k, r in rows.items() if k[2] == q))
    quarters = [q for q in quarters if q >= first_b]
    x = list(range(len(quarters)))
    marks = {q: next(r["mark"] for k, r in rows.items() if k[2] == q) for q in quarters}

    ncol = 1
    nrow = math.ceil(len(series) / ncol)
    fig, axes = plt.subplots(nrow, ncol, figsize=(10, 3.1 * nrow + 0.6), squeeze=False)
    left = axes[0][0].get_position().x0
    handles, labels_ = None, None
    for j, (ser, rd, label) in enumerate(series):
        ax = axes[j // ncol][j % ncol]
        color = COLORS[-1] if ser == "any channel" else COLORS[0]
        v, lo, hi = [], [], []
        for q in quarters:
            r = rows.get((ser, rd, q))
            v.append(num(r["ssi"]) if r else math.nan)
            lo.append(num(r["ssi_lo"]) if r else math.nan)
            hi.append(num(r["ssi_hi"]) if r else math.nan)
        nb = next((int(float(r["baseline_tagged_taken"])) for k, r in rows.items()
                   if k[0] == ser and k[1] == rd and r.get("baseline_tagged_taken") not in (None, "")), None)
        nb_txt = "" if nb is None else f" ({nb} tagged posting{'s' if nb != 1 else ''} in baseline)"
        v = [a if math.isfinite(a) else math.nan for a in v]
        top = max([a for a in v if math.isfinite(a)] + [1]) * 1.25 + 0.5

        for i, q in enumerate(quarters):
            if "B" in marks[q]:
                ax.axvspan(i - 0.5, i + 0.5, color="#000000", alpha=0.07, lw=0,
                           label="Baseline quarter" if i == min(k for k, qq in enumerate(quarters) if "B" in marks[qq]) else None)
            if "E" in marks[q]:
                ax.axvline(i, color="#555555", ls=":", lw=1, label="Event quarter")
        ax.axhline(1, color="#555555", ls="--", lw=0.8, label="Baseline level (1)")
        ax.fill_between(x, lo, [min(h, top * 10) if math.isfinite(h) else top * 10 for h in hi],
                        color=color, alpha=0.15, lw=0, label="95% interval")
        ax.plot(x, v, color=color, lw=1.6, label="Index", zorder=3)
        for i in x:
            if math.isfinite(v[i]):
                sig = (lo[i] > 1) or (hi[i] < 1)
                ax.plot(i, v[i], "o", ms=4, color=color, mfc=color if sig else "white", mew=1.2, zorder=4)

        ax.set_ylim(0, top)
        step = 0.5 if top <= 4 else (5 if top <= 40 else 25)
        ax.yaxis.set_major_locator(MultipleLocator(step))
        ax.yaxis.set_major_formatter(FormatStrFormatter("%.1f"))
        ax.set_xlim(-0.5, len(x) - 0.5)
        ax.set_xticks(range(len(quarters)))
        ax.set_xticklabels(quarters, rotation=0, fontsize=8)
        ax.tick_params(axis="y", labelsize=8)
        ax.set_title(label + nb_txt, loc="left", fontsize=11, pad=8)
        if handles is None:
            handles, labels_ = ax.get_legend_handles_labels()
        for sp in ("top", "right"):
            ax.spines[sp].set_visible(False)
    for j in range(len(series), nrow * ncol):
        axes[j // ncol][j % ncol].axis("off")

    fig.suptitle(title, x=left, ha="left", fontsize=14)
    # one shared legend under the title, above the panels (the per-axis legend does not fit in a grid)
    fig.legend(
        handles,
        labels_,
        loc="upper left",
        bbox_to_anchor=(left, 1 - 0.6 / (3 * nrow)),
        ncol=5,
        frameon=False,
        fontsize=10,
        handlelength=1.6,
        columnspacing=1.2,
    )
    # fig.text(0.01, 0.005, "Index = channel share in the quarter / share in the baseline (add-one smoothed). Shaded band: 95% week-level "
    #          "bootstrap interval (cut at the top of the panel). Filled marker: the interval excludes 1.",
    #          fontsize=8, color="#555555", ha="left", va="bottom")
    fig.tight_layout(rect=(0, 0.02, 1, 1 - 0.75 / (3.1 * nrow + 0.6)))
    path = out / f"ssi_{board}_{event}.png"
    fig.savefig(path, dpi=dpi)
    plt.close(fig)
    return path



# ---------------------------------------------------------------- appendix tables

PERIODS = {
    ("jobbland.se", "CRMA"): ("Jobbland", "the Critical Raw Materials Act baseline (January to April 2024)",
                              {"2024Q1": "Baseline", "2024Q2": "Baseline (April); event (23 May)"}, "tbl-ssi-jobbland-crma"),
    ("jobbland.se", "AccelerateEU"): ("Jobbland", "the AccelerateEU baseline (September to December 2024)",
                                      {"2024Q3": "Baseline (September)", "2024Q4": "Baseline", "2026Q2": "Event (22 April)"},
                                      "tbl-ssi-jobbland-accelerateeu"),
    ("lesjeudis.com", "InvestAI"): ("Lesjeudis", "the InvestAI baseline (August 2024 to January 2025)",
                                    {"2024Q3": "Baseline", "2024Q4": "Baseline",
                                     "2025Q1": "Baseline (January); event (11 February)"}, "tbl-ssi-lesjeudis-investai"),
    ("lesjeudis.com", "AIAct"): ("Lesjeudis", "the AI Act baseline (August 2024 to July 2025)",
                                 {"2024Q3": "Baseline", "2024Q4": "Baseline", "2025Q1": "Baseline", "2025Q2": "Baseline",
                                  "2025Q3": "Baseline (July); event (2 August)"}, "tbl-ssi-lesjeudis-aiact"),
}
ORDER = [("jobbland.se", "CRMA"), ("jobbland.se", "AccelerateEU"), ("lesjeudis.com", "InvestAI"), ("lesjeudis.com", "AIAct")]


def f2(x):
    v = num(x)
    return "\u221e" if v == math.inf else f"{v:.2f}"


def tables(data, path):
    """Quarto tables for the appendix, one per event, intervals as [lo, hi]."""
    L = []
    for key in ORDER:
        if key not in data:
            continue
        rows = data[key]
        name, base, per, label = PERIODS[key]
        _, series = SERIES[key[0]][key[1]]
        cols = []
        for ser, rd, lab in series:
            nb = next((int(float(r["baseline_tagged_taken"])) for k, r in rows.items() if k[0] == ser and k[1] == rd), 0)
            cols.append((ser, rd, f"{lab} ({nb:,})"))
        quarters = sorted({k[2] for k in rows})
        L += ["| Quarter | Period | Postings taken | " + " | ".join(c[2] for c in cols) + " |",
              "|:---|:---|---:|" + "---|" * len(cols)]
        for q in quarters:
            p = per.get(q, "")
            taken = int(float(rows[("any channel", "any", q)]["taken"]))
            cells = []
            for ser, rd, _ in cols:
                r = rows[(ser, rd, q)]
                cells.append(f"{f2(r['ssi'])} [{f2(r['ssi_lo'])}, {f2(r['ssi_hi'])}]")
            ql = f"**{q}**" if "event" in p.lower() else q
            L.append(f"| {ql} | {p} | {taken:,} | " + " | ".join(cells) + " |")
        intens = ("Defense at medium or high intensity, the other series at any intensity" if key[0] == "lesjeudis.com"
                  else "Any intensity")
        L += ["", f": Skill Surge Index on {name} against {base}, with 95% week-level bootstrap intervals in brackets. "
                  f"{intens}. Shares are add-one (Laplace) smoothed. The number after each channel is the number of tagged "
                  f"postings taken in the baseline. The event quarter is in bold. {{#{label}}}", ""]
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text("\n".join(L), encoding="utf-8")
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--csv", nargs="+", default=["data/tagged/ssi_jobbland.se.csv", "data/tagged/ssi_lesjeudis.com.csv"])
    ap.add_argument("--out", default="deliverables/Month-3/figures")
    ap.add_argument("--dpi", type=int, default=150)
    ap.add_argument("--tables", default="deliverables/Month-3/ssi_appendix_tables.qmd",
                    help="where to write the appendix tables (Quarto markdown)")
    args = ap.parse_args()
    print("font:", set_font())
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    data = load([p for p in args.csv if Path(p).exists()])
    for (board, event), rows in sorted(data.items()):
        if board in SERIES and event in SERIES[board]:
            print("wrote", chart(board, event, rows, out, args.dpi))
    print("wrote", tables(data, args.tables))


if __name__ == "__main__":
    main()
