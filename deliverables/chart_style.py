"""One look for all charts of the report: left-aligned titles, DM Sans, the font sizes of fig-oer, axis lines only left and bottom, no grid lines.

Every chart script draws inside this style, so a change here changes all charts. The colours of the data stay in the scripts.
    from chart_style import style, TITLE, AXIS, NOTE, TICK, WIDTH
    with style():
        fig, ax = plt.subplots(figsize=(WIDTH, 3.2))
        ...
        fig.canvas.draw()          the tick labels are made here, while the style still applies
Font sizes only match between charts if all of them are WIDTH inches wide and are shown at that width. The resolution of a chart drawn in the
.qmd is set by Quarto (96 dpi in HTML, 300 in PDF), as for fig-oer. Image files are saved with DPI and included with {width=7in}.
"""
import matplotlib.pyplot as plt
from matplotlib import font_manager

FONTS = ["DM Sans", "Helvetica Neue", "Arial", "DejaVu Sans"]       # the first one that is installed is used
TITLE, AXIS, NOTE, TICK = 10, 10, 8, 7                              # title; axis names; text in the chart, legends, panel titles; tick labels
WIDTH, DPI = 7, 300                                                 # inches; dots per inch of the image files
INK, GREY, LINE = "#191919", "#666666", "#bbbbbb"                   # text; secondary text; axis lines


def font():
    installed = {f.name for f in font_manager.fontManager.ttflist}
    return next(f for f in FONTS if f in installed)                 # DejaVu Sans comes with matplotlib


def style():
    return plt.rc_context({
        "font.family": font(), "font.size": AXIS, "font.weight": "normal", "text.color": INK, "axes.unicode_minus": False,
        "axes.titlelocation": "left", "axes.titlesize": TITLE, "axes.titleweight": "normal", "axes.titlecolor": INK, "axes.titlepad": 10,
        "axes.labelsize": AXIS, "axes.labelcolor": GREY, "axes.edgecolor": LINE, "axes.linewidth": 0.8,
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": True, "axes.spines.bottom": True, "axes.grid": False,
        "xtick.labelsize": TICK, "ytick.labelsize": TICK, "xtick.color": LINE, "ytick.color": LINE, "xtick.labelcolor": GREY, "ytick.labelcolor": GREY,
        "xtick.major.size": 3, "ytick.major.size": 3,
        "legend.fontsize": NOTE, "legend.title_fontsize": NOTE, "legend.frameon": False,
        "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white"})
