"""
Month 4 figure: a two-dimensional UMAP map of one board's title embeddings (input A), with the seven named occupations marked and, optionally,
the selected flagged clusters coloured. The map is for validation and illustration only (the clusters themselves come from the 10-dimensional
UMAP of script 92). A posting is marked as a named occupation when the regex of script 92 matches its cleaned title (never forced).

Reads: data/cluster/emb_<board>.npy (script 92, same order as the titles file), data/tagged/titles_<board>.jsonl (or --titles),
       data/cluster/labels_<board>_A.jsonl (cluster of each posting; only needed for --clusters).
Writes: data/cluster/umap2d_<board>.npy (coordinates, so the map can be redrawn without the UMAP run), docs/fig/umap_<board>.png,
        docs/umap_named_<board>.md (named-occupation counts and the share of each that sits in one cluster).

Run (project root, venv active; on Colab from /content/work):
    python -m diagnostics.112_umap_map --board lesjeudis --clusters 33 68 137 130 139
(jobbland: add --titles data/tagged/titles_jobbland_inf.jsonl --redraw)
(on Colab the script is run as: python 112_umap_map.py --board lesjeudis --clusters 33 68 137 130 139)

With --tagged a second figure is drawn on the same saved coordinates, and nothing above is rewritten: one dot per cluster over the grey postings,
coloured by the cluster's share of tagged postings.
    position = the median of the coordinates of the cluster's postings. UMAP is never run again here. "Spread" in the table is the median distance of
               the postings to their dot, as a share of the map's diagonal; a cluster with a large spread lies in several places and its dot in between.
    colour   = weighted tagged postings / all weighted postings of the cluster, as on the skill map (script 132: same files, weights, tags, colours).
               A ring marks 1 to 4 tagged postings, a grey dot none.
    label    = the most frequent title. The table gives the share of the postings that carry it, and the next most frequent ones: a cluster may be mixed.
    check    = the coordinates carry no posting ids, so their length must equal the titles file, and postings with the same title must lie close together.
Also reads:  what script 132 reads, except the skills (needs 132_skill_map.py and 93_cluster_series.py next to this script).
Writes:      docs/fig/umap_tagged_<board>.png, docs/umap_tagged_<board>.md, data/cluster/umap_tagged_<board>.csv
    python -m diagnostics.112_umap_map --board lesjeudis --tagged          (also: jobsde, jobbland_inf)
"""
import argparse
import csv
import importlib.util
import json
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def load_script(file, name):
    here = Path(__file__).resolve().parent
    for cand in (here / file, Path(file)):
        if cand.exists():
            spec = importlib.util.spec_from_file_location(name, cand)
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            return m
    raise SystemExit(f"{file} not found next to this script")


def load_92():
    return load_script("92_cluster_postings.py", "cp92")


def load_jsonl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True)
    ap.add_argument("--clusters", type=int, nargs="*", default=[])
    ap.add_argument("--n-neighbors", type=int, default=30)
    ap.add_argument("--min-dist", type=float, default=0.1)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--max-bg", type=int, default=20000, help="background points drawn (all points are in the UMAP)")
    ap.add_argument("--redraw", action="store_true", help="reuse data/cluster/umap2d_<board>.npy")
    ap.add_argument("--titles", help="default data/tagged/titles_<board>.jsonl; for jobbland use data/tagged/titles_jobbland_inf.jsonl (the titles the embeddings were made from)")
    ap.add_argument("--tagged", action="store_true", help="draw the clusters coloured by tagged share on the saved coordinates, to its own files")
    ap.add_argument("--coords", help="with --tagged: the saved coordinates, default data/cluster/umap2d_<board>.npy")
    ap.add_argument("--label-top", type=int, default=15, help="with --tagged: clusters named on the figure (highest tagged shares, 5 or more tagged postings)")
    a = ap.parse_args()
    if a.tagged:
        return tagged_map(a)
    cp = load_92()
    recs = load_jsonl(a.titles or f"data/tagged/titles_{a.board}.jsonl")
    e = np.load(f"data/cluster/emb_{a.board}.npy")
    assert len(e) == len(recs), f"embeddings {len(e)} and titles {len(recs)} differ in length"
    cache = Path(f"data/cluster/umap2d_{a.board}.npy")
    if a.redraw and cache.exists():
        xy = np.load(cache)
    else:
        import umap
        xy = umap.UMAP(n_neighbors=a.n_neighbors, n_components=2, min_dist=a.min_dist, metric="cosine", random_state=a.seed).fit_transform(e)
        np.save(cache, xy.astype("float32"))
    lab = np.full(len(recs), -1)
    if a.clusters:
        by_id = {str(r["id"]): int(r["cluster"]) for r in load_jsonl(f"data/cluster/labels_{a.board}_A.jsonl")}
        lab = np.array([by_id.get(str(r["id"]), -1) for r in recs])
    texts = [cp.text_a(r) for r in recs]
    named = {k: np.array([bool(rx.search(t)) for t in texts]) for k, rx in cp.NAMED_RX.items()}

    FONT_BASE = 9

    plt.rcParams["axes.grid"] = True
    plt.rcParams["grid.color"] = "#dddddd"
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = [
        "Source Sans Pro",
        "Source Sans 3",
        "Segoe UI",
        "Roboto",
        "Helvetica Neue",
        "Arial",
        "DejaVu Sans",
    ]
    plt.rcParams["font.weight"] = "normal"
    plt.rcParams["axes.titleweight"] = "normal"
    plt.rcParams["text.color"] = "#373a3c"
    plt.rcParams["axes.labelcolor"] = "#373a3c"
    plt.rcParams["xtick.color"] = "#373a3c"
    plt.rcParams["ytick.color"] = "#373a3c"

    palette = ["#40798C", "#a170a9", "#798c40", "#70A9A1", "#a98570"]

    plt.rcParams["axes.spines.right"] = False
    plt.rcParams["axes.spines.top"] = False

    rng = np.random.default_rng(a.seed)
    bg = np.arange(len(xy))

    if len(bg) > a.max_bg:
        bg = rng.choice(bg, a.max_bg, replace=False)

    fig, ax = plt.subplots(figsize=(4, 3), dpi=150)

    # Background: all postings
    ax.scatter(
        xy[bg, 0], xy[bg, 1],
        s=2,
        c="#cccccc",
        alpha=0.5,
        linewidths=0,
        rasterized=True,
        label="All postings (sample)"
    )

    # Clusters
    for i, c in enumerate(a.clusters):
        m = lab == c
        if m.any():
            ax.scatter(
                xy[m, 0], xy[m, 1],
                s=9,
                c=palette[i % len(palette)],
                alpha=0.85,
                linewidths=0,
                label=f"Cluster {c} (n={int(m.sum())})"
            )

    # Named occupations
    # one colour per named occupation (Okabe-Ito, colour-blind safe, none close to the grey background)
    named_colors = ["#0072B2", "#E69F00", "#009E73", "#D55E00", "#CC79A7", "#56B4E9", "#332288"]

    md = [
        f"# Named occupations on the UMAP map: {a.board}",
        "",
        "| named occupation | postings with a title match | in noise (no cluster) | largest cluster (id, share of matches) |",
        "|---|---|---|---|"
    ]

    allc = np.array(_all_clusters(a, recs))

    for j, (k, m) in enumerate(named.items()):
        n = int(m.sum())

        if n:
            ax.scatter(
                xy[m, 0], xy[m, 1],
                s=30,
                marker="o",
                c=named_colors[j % len(named_colors)],
                edgecolors="white",
                linewidths=0.5,
                alpha=0.95,
                label=f"{k} (n={n})",
            )

            cs = allc[m]
            noise = int((cs < 0).sum())
            cnt = Counter(cs[cs >= 0].tolist())

            big = (
                f"{cnt.most_common(1)[0][0]}, "
                f"{cnt.most_common(1)[0][1]}/{n}"
                if cnt else "none"
            )

            md.append(f"| {k} | {n} | {noise} | {big} |")
        else:
            md.append(f"| {k} | 0 | | |")

    # Axis labels and title
    ax.set_xlabel("UMAP 1", fontsize=FONT_BASE * 0.8, labelpad=6)
    ax.set_ylabel("UMAP 2", fontsize=FONT_BASE * 0.8, labelpad=6)

    ax.set_title(
        f"Two-dimensional UMAP of the title embeddings (input A, {a.board})",
        fontsize=FONT_BASE * 0.9,
        fontweight="normal",
        pad=10
    )

    # Tick labels
    ax.tick_params(
        axis="both",
        labelsize=FONT_BASE * 0.8
    )

    # Grid
    ax.grid(alpha=0.4, linestyle=":")

    # Legend
    ax.legend(
        fontsize=FONT_BASE * 0.7,
        markerscale=1.5,
        loc="best",
        frameon=False
    )

    fig.tight_layout()

    Path("docs/fig").mkdir(parents=True, exist_ok=True)

    fig.savefig(
        f"docs/fig/umap_{a.board}.png",
        dpi=150,
        bbox_inches="tight"
    )
    Path(f"docs/umap_named_{a.board}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"docs/fig/umap_{a.board}.png written")


def same_title_distance(xy, titles, rng):
    """Median distance between two postings with the same title, divided by that between two random postings: near 0 = right order, near 1 = wrong."""
    groups = {}
    for i, t in enumerate(titles):
        if t:
            groups.setdefault(t.lower(), []).append(i)
    pairs = np.array([rng.choice(g, 2, replace=False) for g in groups.values() if len(g) > 1])
    if len(pairs) < 20:
        return None
    other = rng.integers(0, len(xy), (20000, 2))
    dist = lambda p: float(np.median(np.linalg.norm(xy[p[:, 0]] - xy[p[:, 1]], axis=1)))
    return dist(pairs) / dist(other)


def tagged_map(a):
    m = load_script("132_skill_map.py", "sm132")
    board = a.board.removesuffix("_inf")                                            # jobbland and jobbland_inf are the same map: the one with inferred titles
    if board not in m.BOARDS:
        raise SystemExit(f"--tagged knows the boards {', '.join(m.BOARDS)}")
    b = m.BOARDS[board]
    name = b["titles"].removeprefix("titles_").removesuffix(".jsonl")               # as in the saved files: lesjeudis, jobsde, jobbland_inf
    corpus, tags = [m.RAW + p for p in b["corpus"]], [m.TAGGED + p for p in b["tags"]]
    labels_p, titles_p = f"{m.CLUSTER}labels_{board}_{b['input']}.jsonl", a.titles or m.TAGGED + b["titles"]
    coords_p = a.coords or f"{m.CLUSTER}umap2d_{name}.npy"
    m.need(corpus + tags + [labels_p, titles_p, coords_p])

    # ---- saved coordinates, checked against the titles file
    recs = load_jsonl(titles_p)
    xy = np.load(coords_p)
    if xy.shape != (len(recs), 2):
        raise SystemExit(f"{coords_p} has the shape {xy.shape}, but {titles_p} has {len(recs):,} titles. They do not belong together.")
    title = {str(r["id"]): (r.get("title_clean") or r.get("title") or "").strip() for r in recs}
    at = {str(r["id"]): i for i, r in enumerate(recs)}
    rng = np.random.default_rng(a.seed)
    near = same_title_distance(xy, [title[str(r["id"])] for r in recs], rng)
    if near is not None and near > 0.5:
        raise SystemExit(f"Postings with the same title lie {near:.0%} as far apart as random postings, so {coords_p} is not in the order of {titles_p}.")

    # ---- postings, clusters, tags and weights, as in script 132
    rows, _ = m.s93.load_all(corpus)
    rows = [r for r in rows if r["day"] <= b["to"]]
    ids = [str(r["item"]["id"]) for r in rows]
    w = m.design_weights(rows)
    lab = {str(r["id"]): int(r["cluster"]) for r in m.jsonl(labels_p)}
    cl = np.array([lab.get(i, -2) for i in ids])
    chan = {str(r["posting_id"]): r["channel"] for p in tags for r in m.jsonl(p) if r.get("ok") and r.get("channel") in m.s93.CH}
    y = np.array([i in chan for i in ids])
    clusters = sorted(c for c in set(cl.tolist()) if c >= 0)
    lost = sum(i not in at for i in ids)
    if lost > 0.01 * len(ids):
        raise SystemExit(f"{lost:,} of {len(ids):,} postings are not in {titles_p}, so they have no coordinates.")
    notes = []
    if lost:
        notes.append(f"NOTE: {lost} postings have no coordinates and do not count for the position of their cluster.")
    if len(clusters) != b["clusters"] or len(rows) != b["postings"]:
        notes.append(f"WARNING: {len(clusters)} clusters and {len(rows):,} postings, but the Month 4 report has {b['clusters']} and {b['postings']:,}. Check the input files.")
    if (cl == -2).any():
        notes.append(f"WARNING: {(cl == -2).sum():,} postings have no cluster label.")

    # ---- one record per cluster
    diagonal = float(np.linalg.norm(np.ptp(xy, axis=0)))
    out = []
    for c in clusters:
        ix = np.where(cl == c)[0]
        p = xy[[at[ids[j]] for j in ix if ids[j] in at]]
        if not len(p):
            notes.append(f"NOTE: cluster {c} has no coordinates and is not on the map.")
            continue
        mid = np.median(p, axis=0)
        count = Counter(title.get(ids[j]) or (rows[j]["item"].get("title") or "").strip() for j in ix)
        count.pop("", None)
        top = count.most_common(4) or [("(no title)", 0)]
        out.append({"cluster": c, "title": top[0][0], "title_share": top[0][1] / len(ix), "next_titles": " / ".join(t for t, _ in top[1:]),
                    "postings": len(ix), "tagged": int(y[ix].sum()), "share": float((w[ix] * y[ix]).sum() / w[ix].sum()),
                    "top_channel": Counter(chan[ids[j]] for j in ix if y[j]).most_common(1)[0][0] if y[ix].any() else "",
                    "x": float(mid[0]), "y": float(mid[1]), "spread": float(np.median(np.linalg.norm(p - mid, axis=1))) / diagonal})
    board_share = float((w * y).sum() / w.sum())

    # ---- output
    png, report, table = f"docs/fig/umap_tagged_{name}.png", f"docs/umap_tagged_{name}.md", f"{m.CLUSTER}umap_tagged_{name}.csv"
    Path("docs/fig").mkdir(parents=True, exist_ok=True)
    bg = np.arange(len(xy))
    if len(bg) > a.max_bg:
        bg = np.random.default_rng(a.seed).choice(bg, a.max_bg, replace=False)      # the same sample as in the figure of the named occupations
    named, skipped = draw_tagged(png, m, xy, bg, out, a.label_top, f"{b['name']}: clusters on the title map, coloured by tagged share",
                                 f"Two-dimensional UMAP of the title embeddings (input A). One dot = one cluster ({len(out)}). Whole board: {board_share:.1%} tagged.")
    if skipped:
        notes.append(f"NOTE: {skipped} of the {named + skipped} clusters to be named had no room on the figure; they are in the table.")
    out.sort(key=lambda r: -r["share"])
    with open(table, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(out[0]))
        wr.writeheader()
        wr.writerows(out)
    cell = lambda t: t.replace("|", "/")
    strong = [r for r in out if r["tagged"] >= m.FEW_TAGGED]
    order = "too few repeated titles to check the order" if near is None else f"postings with the same title lie {near:.0%} as far apart as random postings (a wrong order gives about 100%)"
    md = [f"# Clusters on the title map, coloured by tagged share: {b['name']}", "", *[n + "\n" for n in notes],
          f"{len(rows):,} postings, {len(clusters)} clusters ({(cl == -1).mean():.1%} of the postings are noise and have no dot). Coordinates: {coords_p}, saved by script 112; UMAP was not run again.", "",
          f"- Order check: {len(xy):,} coordinates and {len(recs):,} titles; {order}",
          f"- Tagged share of the whole board: {board_share:.1%}",
          f"- Clusters with {m.FEW_TAGGED} or more tagged postings: {len(strong)}; with 1 to {m.FEW_TAGGED - 1}: {sum(0 < r['tagged'] < m.FEW_TAGGED for r in out)}; with none: {sum(r['tagged'] == 0 for r in out)}",
          f"- Grey points: {len(bg):,} of {len(xy):,} postings", "",
          "The position comes from the titles only. Distances on the map do not show how close two clusters are in the ten dimensions used for the clustering, nor whether they ask for similar skills.", "",
          f"## Clusters with the highest tagged share (at least {m.FEW_TAGGED} tagged postings)", "",
          "Title share = the postings that carry exactly the most frequent title; if it is low, read the next titles before naming the cluster. Spread = median distance of the postings to their dot, as a share of the map's diagonal.", "",
          "| cluster | tagged share | tagged / postings | mostly | most frequent title | title share | next most frequent titles | spread |", "|---|---|---|---|---|---|---|---|"]
    md += [f"| {r['cluster']} | {r['share']:.1%} | {r['tagged']} / {r['postings']} | {r['top_channel']} | {cell(r['title'])} | {r['title_share']:.0%} | {cell(r['next_titles'])} | {r['spread']:.1%} |" for r in strong[:30]]
    Path(report).write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(notes + [f"{len(out)} clusters on the map, {named} named; order check: {order}", *(f"  {p}" for p in (png, report, table))]))


def draw_tagged(path, m, xy, bg, recs, n_labels, title, sub):
    from matplotlib.lines import Line2D
    from matplotlib.transforms import Bbox
    fig, ax = plt.subplots(figsize=(10, 7.8))
    fig.subplots_adjust(left=0.06, right=0.98, top=0.90, bottom=0.15)
    ax.scatter(xy[bg, 0], xy[bg, 1], s=2, c="#cccccc", alpha=0.5, linewidths=0, rasterized=True)
    for r in sorted(recs, key=lambda r: (r["tagged"] > 0, r["share"])):
        c = m.COLORS[m.step(r["share"])]
        if r["tagged"] == 0:
            ax.scatter(r["x"], r["y"], s=26, color="#b0b0b0", edgecolor="white", linewidths=0.6, zorder=2)
        elif r["tagged"] < m.FEW_TAGGED:
            ax.scatter(r["x"], r["y"], s=52, color=m.EDGE, linewidths=0, zorder=3)
            ax.scatter(r["x"], r["y"], s=34, facecolor="white", edgecolor=c, linewidths=1.8, zorder=3)
        else:
            ax.scatter(r["x"], r["y"], s=75, color=c, edgecolor=m.EDGE, linewidths=0.6, zorder=4)
    ax.margins(0.06)
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    ax.tick_params(labelsize=8, colors=m.INK2)
    ax.set_xlabel("UMAP 1", fontsize=8.5, color=m.INK2)
    ax.set_ylabel("UMAP 2", fontsize=8.5, color=m.INK2)
    fig.text(0.03, 0.965, title, fontsize=13, color=m.INK, weight="bold", va="center")
    fig.text(0.03, 0.932, sub, fontsize=9, color=m.INK2, va="center")

    # names: highest tagged shares first, each at the first free place around its dot, left out if there is none
    fig.canvas.draw()
    rend, u = fig.canvas.get_renderer(), fig.dpi / 72
    frame, dots = ax.get_window_extent(rend), ax.transData.transform([(r["x"], r["y"]) for r in recs])
    boxes, lines, named = [], [], 0
    hit = lambda box, pts: any(box.x0 < px < box.x1 and box.y0 < py < box.y1 for px, py in pts)
    strong = sorted((r for r in recs if r["tagged"] >= m.FEW_TAGGED), key=lambda r: -r["share"])[:n_labels]
    tagged_dots = ax.transData.transform([(r["x"], r["y"]) for r in recs if r["tagged"] >= m.FEW_TAGGED])

    def misleads(line, start):
        """The line crosses another one, or passes over the dot of another tagged cluster, so that the name could be read as belonging to that one."""
        if not line:
            return False
        pts = np.array(line)
        others = tagged_dots[np.linalg.norm(tagged_dots - start, axis=1) > 1e-6]
        if len(others) and np.linalg.norm(pts[:, None] - others[None], axis=2)[3:].min() < 5.5 * u:
            return True
        side = lambda p, q, r: np.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]))
        p, q = pts[0], pts[-1]
        return any(side(p, q, o[0]) != side(p, q, o[-1]) and side(o[0], o[-1], p) != side(o[0], o[-1], q) for o in lines if o)
    places = [(d * np.cos(t), d * np.sin(t)) for d in (9, 22, 38, 56, 76, 98, 122) for t in np.arange(0, 2 * np.pi, np.pi / 12)]
    for r in strong:
        start = ax.transData.transform((r["x"], r["y"]))
        text = f"{r['cluster']} {m.short(r['title'], 34)}"
        for dx, dy in places:
            ha, va = "center" if abs(dx) < 4 else "left" if dx > 0 else "right", "center" if abs(dy) < 4 else "bottom" if dy > 0 else "top"
            t = ax.text(*ax.transData.inverted().transform(start + np.array([dx, dy]) * u), text, ha=ha, va=va, fontsize=8, color=m.INK, zorder=6,
                        bbox=dict(boxstyle="square,pad=0.12", facecolor="white", alpha=0.8, linewidth=0))
            e = t.get_window_extent(rend)
            box = Bbox.from_extents(e.x0 - 3 * u, e.y0 - 2 * u, e.x1 + 3 * u, e.y1 + 2 * u)
            clear = Bbox.from_extents(e.x0 - 5.5 * u, e.y0 - 5.5 * u, e.x1 + 5.5 * u, e.y1 + 5.5 * u)      # no dot, not even its edge, under a name
            line = [start + np.array([dx, dy]) * u * f for f in np.linspace(0, 1, 25)] if np.hypot(dx, dy) > 10 else []
            if (frame.x0 <= box.x0 and box.x1 <= frame.x1 and frame.y0 <= box.y0 and box.y1 <= frame.y1 and not hit(clear, dots) and not any(box.overlaps(o) for o in boxes)
                    and not any(hit(o, line) for o in boxes) and not any(hit(box, o) for o in lines) and not misleads(line, start)):
                if line:
                    ax.plot(*ax.transData.inverted().transform([line[0], line[-1]]).T, color="#8a8a8a", lw=0.6, zorder=3.5, scalex=False, scaley=False)
                boxes.append(box)
                lines.append(line)
                named += 1
                break
            t.remove()
    dot = lambda **k: Line2D([], [], ls="", marker="o", **k)
    h = [dot(mfc=c, mec=m.EDGE, mew=0.6, ms=8.5, label=n) for c, n in zip(m.COLORS, m.STEP_NAMES)]
    h += [dot(mfc="white", mec=m.COLORS[2], mew=1.6, ms=6.5, label=f"ring: only 1-{m.FEW_TAGGED - 1} tagged postings"),
          dot(color="#b0b0b0", ms=6, label="no tagged posting"), dot(color="#cccccc", ms=2.5, label="single postings" + (" (sample)" if len(bg) < len(xy) else ""))]
    fig.legend(handles=h, loc="lower left", bbox_to_anchor=(0.02, 0.005), ncol=8, frameon=False, fontsize=8, labelcolor=m.INK2, handletextpad=0.2, columnspacing=1.2,
               title="Share of the cluster's postings that are tagged", title_fontsize=8.5, alignment="left")
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    return named, len(strong) - named


def _all_clusters(a, recs):
    by_id = {str(r["id"]): int(r["cluster"]) for r in load_jsonl(f"data/cluster/labels_{a.board}_A.jsonl")}
    return [by_id.get(str(r["id"]), -1) for r in recs]


if __name__ == "__main__":
    main()
