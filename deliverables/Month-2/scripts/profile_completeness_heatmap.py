"""Heatmap of field completeness by profile source label (Month 2).
Usage, from the repo root (both arguments optional):
    python profile_completeness_heatmap.py [data/raw/profiles_sample.jsonl] [figures/profile_completeness.png]
"""
import json, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path
from matplotlib.colors import ListedColormap, rgb_to_hsv, hsv_to_rgb

src = sys.argv[1] if len(sys.argv) > 1 else "data/raw/profiles_sample.jsonl"
out = sys.argv[2] if len(sys.argv) > 2 else "figures/profile_completeness.png"
Path(out).parent.mkdir(parents=True, exist_ok=True)
df = pd.read_json(src, lines=True)
FIELDS = ["skills", "occupation_uris", "content", "description", "location", "startdate", "source_id", "url"]

def present(s):
    def ok(v):
        if v is None or (isinstance(v, float) and np.isnan(v)): return False
        if isinstance(v, str): return v.strip() != "" and v.strip().lower() != "empty"
        if isinstance(v, (list, dict)): return len(v) > 0
        return True
    return s.map(ok)

share = pd.DataFrame({f: present(df[f]).groupby(df["source"]).mean() * 100 for f in FIELDS})
n = df["source"].value_counts()
pairs = ["biology", "chemistry", "earthscience", "electronics", "interpersonal", "law", "linguistics",
         "literature", "math", "philosophy", "physics", "politics", "sports", "stackoverflow"]
upper = {"biology": "STACK-Biology", "chemistry": "STACK-Chemistry", "earthscience": "STACK-Earth Science",
         "electronics": "STACK-Electrical Engineering", "interpersonal": "STACK-Interpersonal Skills",
         "law": "STACK-Law", "linguistics": "STACK-Linguistics", "literature": "STACK-Literature",
         "math": "STACK-Mathematics", "philosophy": "STACK-Philosophy", "physics": "STACK-Physics",
         "politics": "STACK-Politics", "sports": "STACK-Sports", "stackoverflow": "STACK-Stack Overflow"}
order = ["linkedin", "revelio"] + [x for p in pairs for x in (f"stack-{p}", upper[p])]
share = share.loc[order]

# RdYlGn with the saturation halved
rgba = plt.get_cmap("RdYlBu")(np.linspace(0, 1, 256))
rgba[:, 3] = 0.5  # set alpha (0 = transparent, 1 = opaque)
cmap = ListedColormap(rgba)

fig, ax = plt.subplots(figsize=(9, 10))
im = ax.pcolormesh(share.values, cmap=cmap, vmin=0, vmax=100, edgecolors="white", linewidth=2)
ax.set_xlim(0, len(FIELDS)); ax.set_ylim(len(order), 0)
ax.set_xticks(np.arange(len(FIELDS)) + 0.5, FIELDS, rotation=0, fontsize=8)
ax.set_yticks(np.arange(len(order)) + 0.5, [f"{s} (n={n[s]})" for s in order], fontsize=8)
ax.xaxis.tick_top()
ax.tick_params(length=0)
ax.grid(False)
for sp in ax.spines.values():
    sp.set_visible(False)
for i in range(share.shape[0]):
    for j in range(share.shape[1]):
        ax.text(j + 0.5, i + 0.5, f"{share.values[i, j]:.0f}", ha="center", va="center", fontsize=8)
# Create a small horizontal colorbar axis at the top left above the heatmap
cax = ax.inset_axes([0.0, 1.06, 0.30, 0.018])  # [x0, y0, width, height] in axes coordinates
cb = plt.colorbar(im, cax=cax, orientation="horizontal")
cb.ax.xaxis.set_ticks_position("top")
cb.ax.xaxis.set_label_position("top")
cb.set_label("filled values (%)", fontsize=8, labelpad=4)
cb.ax.tick_params(labelsize=8, length=2, color="white")

# Replace the default black outline with a white border
cb.outline.set_edgecolor("white")
cb.outline.set_linewidth(1.5)

plt.savefig(out, dpi=200, bbox_inches="tight")
