"""Heatmap of the Month 4 report: which skills do the clusters linked to deglobalisation share?

One row per cluster, one column per ESCO skill. Colour and number: the share of the cluster's postings that ask for the skill, as counted by script 141
(numbers from 10%). A skill that reaches 10% in none of the clusters is left out. Rows are ordered so that clusters asking for similar skills stand together; the share in brackets is the tagged share of the cluster.

Reads   data/cluster_v3/skill_shares_<board>.csv (script 141)
In the .qmd:
    from skill_heatmap import make_skill_heatmap ; make_skill_heatmap("jobbland")
To save the figures as images (project root):
    python deliverables/Month-4/scripts/skill_heatmap.py          writes figures/<board>_skill_heatmap.png
"""
import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from matplotlib.colors import LinearSegmentedColormap

HERE = Path(__file__).resolve().parent                              # deliverables/Month-4/scripts
DATA = HERE.parents[2] / "data" / "cluster_v3" if len(HERE.parents) > 2 else Path("data/cluster_v3")
RAMP = LinearSegmentedColormap.from_list("blue", ["#ffffff", "#cde2fb", "#86b6ef", "#3987e5", "#1c5cab", "#0d366b"])     # one hue, light to dark
INK, GREY, TOP, SHOWN = "#191919", "#666666", 0.5, 0.10             # colour scale ends at 50%; numbers from 10%


def make_skill_heatmap(board="jobbland", path=None):
    with open(path or DATA / f"skill_shares_{board}.csv", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    skills = list(dict.fromkeys(r["short"] for r in rows))          # the order of the file: related skills next to each other
    info = {int(r["cluster"]): r for r in rows}
    share = {(int(r["cluster"]), r["short"]): float(r["share"]) for r in rows}
    skills = [s for s in skills if max(share[c, s] for c in info) >= SHOWN]     # a skill below 10% in every cluster is left out
    x = np.arange(len(skills))
    centre = {c: np.average(x, weights=np.array([share[c, s] for s in skills]) ** 2 + 1e-9) for c in info}
    order = sorted(info, key=lambda c: (centre[c], c))
    Z = np.array([[share[c, s] for s in skills] for c in order])

    installed = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ("Inter", "Helvetica Neue", "Arial") if f in installed), "DejaVu Sans")
    with plt.rc_context({"font.family": font, "font.size": 7.5, "text.color": INK}):
        fig, ax = plt.subplots(figsize=(7.2, 1.55 + 0.235 * len(order)), facecolor="white")
        im = ax.imshow(Z, cmap=RAMP, vmin=0, vmax=TOP, aspect="auto")
        ax.set_xticks(x, skills, rotation=90, ha="center")
        ax.xaxis.tick_top()
        ax.set_yticks(range(len(order)), [f"{info[c]['name']} ({float(info[c]['tagged_share']):.0%})" for c in order])
        ax.tick_params(length=0, pad=3, colors=INK)
        ax.set_xticks(np.arange(-0.5, len(skills)), minor=True)
        ax.set_yticks(np.arange(-0.5, len(order)), minor=True)
        ax.grid(which="minor", color="#e4e4e4", lw=0.6)
        ax.grid(which="major", visible=False)
        ax.tick_params(which="minor", length=0)
        for s in ax.spines.values():
            s.set_visible(False)
        for i, j in zip(*np.where(Z >= SHOWN - 1e-9)):
            ax.text(j, i, f"{100 * Z[i, j]:.0f}", ha="center", va="center", fontsize=6.5, color="white" if Z[i, j] >= 0.27 else INK)
        bar = fig.colorbar(im, ax=ax, orientation="horizontal", fraction=0.03, pad=0.03, aspect=45, shrink=0.6, extend="max" if Z.max() > TOP else "neither")
        bar.set_ticks([0, 0.1, 0.2, 0.3, 0.4, 0.5], labels=["0", "10", "20", "30", "40", "50"])
        bar.set_label("Postings of the cluster that ask for the skill (%)", fontsize=7, color=GREY)
        bar.ax.tick_params(length=0, labelsize=6.5, colors=GREY)
        bar.outline.set_visible(False)
    return fig


if __name__ == "__main__":
    for b in ("jobbland", "lesjeudis"):
        fig = make_skill_heatmap(b)
        fig.savefig(HERE.parent / "figures" / f"{b}_skill_heatmap.png", dpi=220, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        print(f"{b}_skill_heatmap.png written")
