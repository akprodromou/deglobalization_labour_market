"""Heatmap of field completeness by posting source (Month 2).

Two modes:
  table  (default)  uses the values of @tbl-posting-fields in the report
                    (evenly spaced pages per source), typed in below.
  sample            computes the shares from the working sample (first 468
                    postings per source), one row per source label.

Usage, from the repo root (all arguments optional):
    python posting_completeness_heatmap.py [table|sample] [figures/posting_completeness.png] [data/raw/postings_sample.jsonl]
"""
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.colors import ListedColormap

mode = sys.argv[1] if len(sys.argv) > 1 else "table"
out = sys.argv[2] if len(sys.argv) > 2 else "figures/posting_completeness.png"
src = sys.argv[3] if len(sys.argv) > 3 else "data/raw/postings_sample.jsonl"
Path(out).parent.mkdir(parents=True, exist_ok=True)

FIELDS = ["description", "location_code", "nuts1", "occupations", "sectors", "skills", "organization"]

if mode == "table":
    # label, postings sampled, then the seven shares in the order of FIELDS (from @tbl-posting-fields)
    ROWS = [
        ("kariera.gr", "500", [100, 100, 11, 58, 52, 57, 0]),
        ("kariera.fr", "500", [98, 100, 0, 88, 74, 92, 0]),
        ("jobs.de", "500", [100, 100, 0, 83, 77, 80, 0]),
        ("lesjeudis", "500", [100, 100, 0, 98, 96, 99, 0]),
        ("lesjeudis.com", "500", [100, 100, 3, 96, 93, 99, 0]),
        ("jobbguru, jobbguru.se", "219 each", [100, 100, 0, 19, 18, 16, 0]),
        ("jobmedic", "500", [100, 100, 0, 95, 90, 81, 0]),
        ("jobmedic.co.uk", "500", [100, 100, 0, 95, 91, 77, 0]),
        ("jobbland", "500", [100, 100, 0, 92, 86, 93, 0]),
        ("jobbland.se", "500", [100, 100, 40, 39, 38, 38, 0]),
        ("jobscentral", "500", [100, 0, 0, 94, 89, 96, 0]),
        ("brightminds", "1", [100, 0, 0, 100, 100, 100, 0]),
        ("eures", "3,500", [98, 100, 93, 86, 71, 60, 96]),
        ("eures-escox", "200", [100, 100, 84, 42, 40, 100, 86]),
    ]
    labels = [f"{r[0]} (n={r[1]})" for r in ROWS]
    values = np.array([r[2] for r in ROWS], dtype=float)
else:
    df = pd.read_json(src, lines=True)

    def present(s):
        def ok(v):
            if v is None or (isinstance(v, float) and np.isnan(v)): return False
            if isinstance(v, str): return v.strip() != "" and v.strip().lower() != "empty"
            if isinstance(v, (list, dict)): return len(v) > 0
            return True
        return s.map(ok)

    share = pd.DataFrame({f: present(df[f]).groupby(df["source"]).mean() * 100 for f in FIELDS})
    n = df["source"].value_counts()
    order = ["kariera.gr", "kariera.fr", "jobs.de", "lesjeudis", "lesjeudis.com", "jobbguru", "jobbguru.se",
             "jobmedic", "jobmedic.co.uk", "jobbland", "jobbland.se", "jobscentral", "brightminds",
             "eures", "eures-escox", "OJA"]
    share = share.loc[order]
    labels = [f"{s} (n={n[s]})" for s in order]
    values = share.values

rgba = plt.get_cmap("RdYlBu")(np.linspace(0, 1, 256))
rgba[:, 3] = 0.5
cmap = ListedColormap(rgba)

fig, ax = plt.subplots(figsize=(8, 0.42 * len(labels) + 1.5))
im = ax.pcolormesh(values, cmap=cmap, vmin=0, vmax=100, edgecolors="white", linewidth=2)
ax.set_xlim(0, len(FIELDS)); ax.set_ylim(len(labels), 0)
ax.set_xticks(np.arange(len(FIELDS)) + 0.5, FIELDS, rotation=0, fontsize=8)
ax.set_yticks(np.arange(len(labels)) + 0.5, labels, fontsize=8)
ax.xaxis.tick_top()
ax.tick_params(length=0)
ax.grid(False)
for sp in ax.spines.values():
    sp.set_visible(False)
for i in range(values.shape[0]):
    for j in range(values.shape[1]):
        ax.text(j + 0.5, i + 0.5, f"{values[i, j]:.0f}", ha="center", va="center", fontsize=8)

cax = ax.inset_axes([0.0, 1.07, 0.30, 0.018])
cb = plt.colorbar(im, cax=cax, orientation="horizontal")
cb.ax.xaxis.set_ticks_position("top")
cb.ax.xaxis.set_label_position("top")
cb.set_label("filled values (%)", fontsize=8, labelpad=4)
cb.ax.tick_params(labelsize=8, length=2, color="white")
cb.outline.set_edgecolor("white")
cb.outline.set_linewidth(1.5)

plt.savefig(out, dpi=200, bbox_inches="tight")
