"""Occupation Emergence Rate figure per board, drawn from the emergence report of script 93 (docs/emergence_<tag>.md).

Bars = clusters newly crossing the share line (0.10% of the quarter) in that quarter. The first four usable quarters are the baseline
(grey): crossings there are not counted. A board with fewer than four usable quarters cannot have a new crossing; the figure says so.
Use in Quarto:  from oer_figure import make_oer_figure ; fig = make_oer_figure("lesjeudis")
"""
import re
import sys
from pathlib import Path

import matplotlib.pyplot as plt

sys.path += [str(p) for d in Path(__file__).resolve().parents[:4] for p in (d, d / "deliverables")]     # finds deliverables/chart_style.py
from chart_style import NOTE, WIDTH, style

TAGS = {"lesjeudis": "lesjeudis_A_wht", "jobbland": "jobbland_inf_A_wht", "jobsde": "jobsde_A_wht_0000-00-00_2025-03-31"}
NAMES = {"lesjeudis": "Lesjeudis", "jobbland": "Jobbland", "jobsde": "Jobs.de"}


def _read(path):
    s = open(path, encoding="utf-8").read()
    m = re.search(r"## Occupation Emergence Rate\s*\n\n\|(.*?)\n\|[-| ]+\n(.*?)\n\n", s, re.S)
    head = [x.strip() for x in m.group(1).split("|")]
    j = head.index("newly crossing (share)")          # read the column by its name, not by its position
    rows = []
    for line in m.group(2).split("\n"):
        c = [x.strip() for x in line.strip("|").split("|")]
        rows.append((c[0], int(c[j])))
    return rows, "no crossing can be called new" in s


def make_oer_figure(board, tag=None, docs=None, min_history=4):
    docs = docs or str(Path(__file__).resolve().parent.parent / "docs")   # project docs folder, whatever the working directory
    rows, short = _read(f"{docs}/emergence_{tag or TAGS[board]}.md")
    q = [r[0] for r in rows]
    v = [r[1] for r in rows]
    with style():
        fig, ax = plt.subplots(figsize=(WIDTH, 3.2))
        ax.bar(range(len(q)), v, 0.6, color="#40798C")
        nb = len(q) if short else min(min_history, len(q))
        ax.axvspan(-0.5, nb - 0.5, color="#767676", alpha=0.35, linewidth=0)
        top = max(v + [1])
        ax.set_ylim(0, top * 1.25 + 0.5)
        ax.text((nb - 1) / 2, ax.get_ylim()[1] * 0.92,
                "fewer than four usable quarters:\nno crossing can be called new" if short else "baseline:\ncrossings not counted",
                ha="center", va="top", fontsize=NOTE)
        for i, x in enumerate(v):
            if i >= nb and x:
                ax.text(i, x + top * 0.02, str(x), ha="center", fontsize=NOTE)
        ax.set_xticks(range(len(q)))
        ax.set_xticklabels(q)
        ax.set_axisbelow(False)
        ax.set_ylabel("clusters newly crossing")
        ax.set_title(f"{NAMES.get(board, board)}: clusters crossing 0.10% per quarter for the first time")
        fig.tight_layout()
        fig.canvas.draw()
    return fig



def make_oer_table(boards=("lesjeudis", "jobsde"), docs=None, min_history=4):
    """Markdown table of the newly crossing clusters per quarter for boards whose figure would be empty (all zeros)."""
    docs = docs or str(Path(__file__).resolve().parent.parent / "docs")
    out = ["| Board | Quarter | Newly crossing | Counted as |", "|:---|:---|---:|:---|"]
    for b in boards:
        rows, short = _read(f"{docs}/emergence_{TAGS[b]}.md")
        nb = len(rows) if short else min(min_history, len(rows))
        for i, (qq, n) in enumerate(rows):
            out.append(f"| {NAMES.get(b, b)} | {qq} | {n} | {'baseline (not counted)' if i < nb else 'new crossing'} |")
    return "\n".join(out)
