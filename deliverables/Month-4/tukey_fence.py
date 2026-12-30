import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path += [str(p) for d in Path(__file__).resolve().parents[:4] for p in (d, d / "deliverables")]     # finds deliverables/chart_style.py
from chart_style import DPI, WIDTH, style

HERE = Path(__file__).resolve().parent                    # the folder of this script: the data of the report live here, nothing outside the repository is read
CSV = HERE / "data" / "df_items_lesjeudis_esco.csv"       # copy of data/cluster/df_items_lesjeudis_esco.csv (script 125 --board lesjeudis --min-count 1)
N_POSTINGS = 22_468                                       # all postings of lesjeudis (final clustering input)
MIN_COUNT = 1                                             # no minimum: all skills of the board (script 92 --min-items 1, script 125 --min-count 1)


def make_tukey_fence_plot():
    palette = ["#40798C", "#a170a9", "#798c40", "#70A9A1", "#a98570"]

    # 1. Real shares: postings with the skill / all postings, for all skills (MIN_COUNT = 1)
    df = pd.read_csv(CSV)
    df = df[df["postings"] >= MIN_COUNT]
    shares = df["postings"].to_numpy() / N_POSTINGS * 100          # in %

    # 2. Upper Tukey fence on the logarithm of the shares (same rule as scripts 92 and 125)
    log_shares = np.log10(shares)
    q1, q3 = np.percentile(log_shares, [25, 75])
    fence_pct = 10 ** (q3 + 1.5 * (q3 - q1))
    n_removed = int((shares > fence_pct).sum())

    # 3. Figure
    with style():                                         # the look of all charts of the report
        fig, ax = plt.subplots(figsize=(WIDTH, 3.2))
        ax.hist(shares, bins=45, color=palette[0], edgecolor="white", alpha=0.9)
        ax.axvline(fence_pct, color=palette[1], linestyle="--", linewidth=1.8,
                   label=f"Upper Tukey fence ({fence_pct:.2f}%)")
        ax.axvspan(fence_pct, shares.max() * 1.02, color=palette[1], alpha=0.18,
                   label=f"Removed skills ({n_removed})")
        ax.set_title("Share of postings per ESCO skill (lesjeudis board)")
        ax.set_xlabel("Share of postings, %")
        ax.set_ylabel("Number of ESCO skills")
        ax.set_xlim(left=0)
        ax.set_ylim(bottom=0)
        ax.legend(
            loc="upper right",
            bbox_to_anchor=(0.95, 1.0)
        )
        fig.tight_layout()
        fig.canvas.draw()
    # print(f"skills: {len(shares)}, median share {np.median(shares):.3f}%, fence {fence_pct:.3f}%, removed {n_removed}")
    return fig


if __name__ == "__main__":
    fig = make_tukey_fence_plot()
    fig.savefig("tukey_fence_lesjeudis.png", dpi=DPI)
