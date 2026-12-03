"""
Month 4: the Occupation Emergence Rate figure per board (docs/fig/<board>_oer.png), from the emergence report of script 93.

Bars = clusters newly crossing the share line (0.10% of the quarter) in that quarter. The first four usable quarters of a board are its
baseline and are shaded: crossings there are not counted. A board with fewer than four usable quarters cannot have a new crossing; the
figure then says so.

Run (project root, venv active), one line per board:
    python -m diagnostics.128_oer_figures --board lesjeudis
    python -m diagnostics.128_oer_figures --board jobsde --tag jobsde_A_0000-00-00_2025-03-31
    python -m diagnostics.128_oer_figures --board jobbland
Reads docs/emergence_<tag>.md (default tag <board>_A); writes docs/fig/<board>_oer.png.
"""
import argparse
import re
from pathlib import Path


def read_table(path):
    s = open(path, encoding="utf-8").read()
    m = re.search(r"## Occupation Emergence Rate\s*\n\n\|(.*?)\n\|[-| ]+\n(.*?)\n\n", s, re.S)
    head = [x.strip() for x in m.group(1).split("|")]
    j = head.index("newly crossing (share)")      # read the column by its name
    rows = []
    for line in m.group(2).split("\n"):
        c = [x.strip() for x in line.strip("|").split("|")]
        rows.append((c[0], int(c[j])))             # quarter, newly crossing (share line)
    n_base = 4
    mb = re.search(r"first (\d+) usable periods", s)
    if mb:
        n_base = int(mb.group(1))
    short = "no crossing can be called new" in s
    return rows, n_base, short


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True)
    ap.add_argument("--tag")
    ap.add_argument("--min-history", type=int, default=4)
    a = ap.parse_args()
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    tag = a.tag or f"{a.board}_A"
    rows, n_base, short = read_table(f"docs/emergence_{tag}.md")
    q = [r[0] for r in rows]
    v = [r[1] for r in rows]
    fig, ax = plt.subplots(figsize=(7, 3.2))
    ax.bar(range(len(q)), v, 0.6, color="#40798C")
    nb = len(q) if short else min(a.min_history, len(q))
    ax.axvspan(-0.5, nb - 0.5, color="#bbbbbb", alpha=0.35, linewidth=0)
    top = max(v + [1])
    ax.set_ylim(0, top * 1.25 + 0.5)
    ax.text((nb - 1) / 2, ax.get_ylim()[1] * 0.92, "baseline: crossings not counted" if not short else "fewer than four usable quarters:\nno crossing can be called new",
            ha="center", va="top", fontsize=8)
    for i, x in enumerate(v):
        if not (i < nb) and x:
            ax.text(i, x + top * 0.02, str(x), ha="center", fontsize=8)
    ax.set_xticks(range(len(q)))
    ax.set_xticklabels(q, rotation=0, fontsize=7)
    ax.set_ylabel("clusters newly crossing")
    ax.set_title(f"{a.board}: Occupation Emergence Rate per quarter (share line 0.10%)", fontsize=10)
    fig.tight_layout()
    Path("docs/fig").mkdir(parents=True, exist_ok=True)
    fig.savefig(f"docs/fig/{a.board}_oer.png", dpi=200)
    print(f"docs/fig/{a.board}_oer.png written")


if __name__ == "__main__":
    main()
