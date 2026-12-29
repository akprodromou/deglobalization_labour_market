"""
Month 4 figure: a two-dimensional UMAP map of one board's title embeddings (input A), with the seven named occupations marked and, optionally,
the selected flagged clusters coloured. The map is for validation and illustration only (the clusters themselves come from the 10-dimensional
UMAP of script 92). A posting is marked as a named occupation when the regex of script 92 matches its cleaned title (never forced).
Every marked posting is labelled with its cleaned title; the colours are those of the legend. Dots that cover each other share one label, which
lists all their titles; "(2x)" = two postings with the same title. The report lists every marked posting with its label number, cluster and coordinates.

The final clustering (default, --clustering v3) is drawn from saved coordinates, so UMAP is not run and no GPU is needed.
Reads:  titles_<board>_v2_en.jsonl, labels_<board>_A.jsonl and umap2d_<board>.npy, all three from data/cluster_v3 (or data/recluster_v3)
Writes: docs/fig/umap_<board>_v3.png, docs/umap_named_<board>_v3.md (named-occupation counts and the share of each that sits in one cluster)
Run (project root, venv active):
    python -m diagnostics.112_umap_map --board lesjeudis          (also: jobsde, jobbland)

The first version of the titles: add --clustering month4. It reads and writes the same files as before:
Reads: data/cluster/emb_<board>.npy (script 92, same order as the titles file), data/tagged/titles_<board>.jsonl (or --titles),
       data/cluster/labels_<board>_A.jsonl (cluster of each posting).
Writes: data/cluster/umap2d_<board>.npy (coordinates, so the map can be redrawn without the UMAP run), docs/fig/umap_<board>.png,
        docs/umap_named_<board>.md.
    python -m diagnostics.112_umap_map --clustering month4 --board lesjeudis --clusters 33 68 137 130 139
(jobbland: add --titles data/tagged/titles_jobbland_inf.jsonl --redraw)

With --tagged a second figure is drawn on the same saved coordinates, and nothing above is rewritten: one dot per cluster over the grey postings,
coloured by the cluster's share of tagged postings.
    position = the median of the coordinates of the cluster's postings. UMAP is never run again here. "Spread" in the table is the median distance of
               the postings to their dot, as a share of the map's diagonal; a cluster with a large spread lies in several places and its dot in between.
    colour   = weighted tagged postings / all weighted postings of the cluster, as on the skill map (script 132: same files, weights, tags, colours).
               A ring marks 1 to 4 tagged postings, a grey dot none.
    label    = a name for the whole cluster, written by hand from its most frequent titles (CLUSTER_NAMES), because one title can stand for few of its
               postings. It is used only if the cluster has the number of postings it was written for; otherwise the most frequent title is shown.
               The table gives both, the share of the postings that carry that title, and the next most frequent ones.
    labelled = the --label-top highest tagged shares, plus clusters that stand apart on the map and have at least 10% and twice the board's share.
    check    = the coordinates carry no posting ids, so their length must equal the titles file, and postings with the same title must lie close together.
Also reads:  what script 132 reads, except the skills (needs 132_skill_map.py and 93_cluster_series.py next to this script).
Clusters:    --clustering v3 (default: titles, labels and coordinates of data/recluster_v3) or month4 (those of the report), as in script 132.
Writes:      docs/fig/umap_tagged_<board>_v3.png, docs/umap_tagged_<board>_v3.md, data/cluster/umap_tagged_<board>_v3.csv (no _v3 for month4)
    python -m diagnostics.112_umap_map --board lesjeudis --tagged          (also: jobsde, jobbland)
"""
import argparse
import csv
import importlib.util
import json
import textwrap
from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


CLUSTER_NAMES = {   # names for the figure, written by hand from the most frequent titles of each cluster of reclustering v3: cluster: (postings, name)
    "lesjeudis": {
        6: (99, "IVVQ engineers"), 158: (48, "Radar and radio system engineers"), 162: (76, "System engineers"), 100: (51, "Test engineers"),
        151: (68, "Naval and mechanical design engineers"), 152: (97, "Engineering managers"), 137: (209, "Embedded software engineers"),
        145: (52, "Software project managers"), 99: (103, "Validation engineers"), 161: (69, "Electronics hardware engineers"),
        140: (70, "Software development engineers"), 143: (117, "Cybersecurity engineers"), 135: (65, "PLM specialists"),
        55: (75, "Software and application architects"), 149: (66, "Program and cloud project managers"), 94: (109, "Project management officers (PMO)"),
        54: (241, "IT and system architects"), 80: (58, "Systems engineers"), 82: (49, "Cybersecurity GRC consultants"), 144: (55, "Quality engineers"),
        138: (214, "C++ developers"), 156: (45, "Cybersecurity experts and auditors"), 150: (90, "Electrical and installation designers"),
        170: (41, "Product series and planning leads"), 134: (234, "Project managers"), 175: (110, "Cybersecurity and compliance consultants"),
        118: (63, "Data engineers and scientists")},
    "jobbland": {
        317: (101, "Systems engineers"), 316: (64, "Electronics engineers"), 287: (82, "Security, safety and network engineers"), 255: (62, "Quality engineers"),
        389: (46, "Security consultants"), 334: (88, "Mechanical designers"), 35: (71, "Technical project managers"), 336: (75, "Development and calculation engineers"),
        253: (57, "Quality managers"), 229: (40, "Mechanical design engineers"), 308: (83, "Mechanical and mechatronics engineers"),
        373: (96, "Electricity and energy project managers"), 338: (57, "Process engineers"), 378: (112, "DevOps engineers"),
        335: (268, "Electrical and electronics designers"), 103: (96, "Production technicians"), 281: (41, "Embedded software engineers"),
        272: (50, "Section managers"), 29: (47, "Strategic buyers"), 28: (57, "Operational buyers"), 99: (146, "Automation engineers"),
        261: (103, "Operations technicians"), 210: (56, "Recruiters and staffing assistants"), 59: (47, "HR generalists and other specialists"),
        348: (201, "Senior engineers (process, mechanical, electrical)"), 388: (129, "IT security and network specialists"), 339: (143, "Electrical and power engineers"),
        288: (56, "Operations and control engineers"), 186: (257, "Production, project and traffic planners"), 128: (40, "Security technicians"),
        360: (107, "Compliance, security and IT managers"), 362: (205, "Warehouse, logistics and purchasing managers"), 337: (92, "Senior embedded developers"),
        298: (87, "Product managers"), 364: (48, "C++ developers"), 88: (59, "System administrators"), 114: (95, "Software engineers"),
        355: (159, "Software developers"), 321: (47, "Heads of department"), 333: (273, "Mixed titles, partly project managers"), 240: (68, "Registrars and archivists"),
        145: (153, "Senior project managers"), 331: (244, "Project managers"), 357: (83, "Embedded developers"), 356: (402, "Business and data analysts"),
        325: (130, "SAP consultants and architects"), 322: (126, "Heads of unit"), 282: (84, "Automation and electric power technicians")},
    "jobsde": {
        91: (75, "Electronics technicians for energy and building technology"), 94: (126, "Project and product managers"), 63: (84, "Service technicians"),
        79: (166, "Sales representatives"), 89: (147, "Electronics and mechatronics technicians"), 92: (142, "Electronics technicians and electricians"),
        96: (79, "Construction managers"), 34: (552, "Office, commercial and tax clerks")},
}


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
    ap.add_argument("--clustering", choices=["v3", "month4"], default="v3", help="which clusters, titles and coordinates")
    ap.add_argument("--coords", help="with --tagged: other saved coordinates")
    ap.add_argument("--label-top", type=int, default=16, help="with --tagged: clusters named on the figure (highest tagged shares, 5 or more tagged postings)")
    a = ap.parse_args()
    if a.tagged:
        return tagged_map(a)
    cp = load_92()
    if a.clustering == "v3":
        recs, xy, labels_p = final_files(a)
        out_name = f"{a.board}_v3"
    else:
        labels_p, out_name = f"data/cluster/labels_{a.board}_A.jsonl", a.board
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
    by_id = {str(r["id"]): int(r["cluster"]) for r in load_jsonl(labels_p)}
    allc = np.array([by_id.get(str(r["id"]), -1) for r in recs])                    # cluster of every posting, for the table
    lab = allc if a.clusters else np.full(len(recs), -1)
    # the final figure searches the cleaned title only, like the table of script 92; month4 keeps its fallback to the start of the description
    texts = [(r.get("title_clean") or "") if a.clustering == "v3" else cp.text_a(r) for r in recs]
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

    fig, ax = plt.subplots(figsize=(7, 5.4), dpi=150)            # wide enough for the titles of the marked postings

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
        f"# Named occupations on the UMAP map: {out_name}",
        "",
        "| named occupation | postings with a title match | in noise (no cluster) | largest cluster (id, share of matches) |",
        "|---|---|---|---|"
    ]

    marked = []                                                                     # (row of the posting, occupation, colour), for the labels
    for j, (k, m) in enumerate(named.items()):
        n = int(m.sum())
        marked += [(int(i), k, named_colors[j % len(named_colors)]) for i in np.where(m)[0]]

        if n:
            ax.scatter(
                xy[m, 0], xy[m, 1],
                s=30,
                marker="o",
                c=named_colors[j % len(named_colors)],
                edgecolors="white",
                linewidths=0.5,
                alpha=0.95,
                zorder=5,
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

    # Legend, below the map so that it covers neither postings nor titles
    handles, _ = ax.get_legend_handles_labels()
    fig.tight_layout(rect=(0, 0.02 + 0.025 * -(-len(handles) // 3), 1, 1))
    fig.legend(
        handles=handles,
        fontsize=FONT_BASE * 0.65,
        markerscale=1.0,
        loc="lower center",
        ncol=min(3, len(handles)),
        frameon=False,
        handletextpad=0.3,
        labelspacing=0.3,
        columnspacing=1.5
    )

    # Titles of the marked postings
    groups, missing = label_postings(ax, fig, xy, bg, marked, texts)
    md += ["", "## Every marked posting", "", "Postings with the same label number share one label on the map, because their dots cover each other.", "",
           "| label | named occupation | cleaned title | cluster | UMAP 1 | UMAP 2 |", "|---|---|---|---|---|---|"]
    for g, members in enumerate(groups, 1):
        for i, k, _ in members:
            md.append(f"| {g} | {k} | {texts[i].replace('|', '/')} | {allc[i] if allc[i] >= 0 else 'noise'} | {xy[i, 0]:.2f} | {xy[i, 1]:.2f} |")
    if missing:
        md += ["", f"WARNING: no room on the map for label {', '.join(map(str, missing))}."]

    Path("docs/fig").mkdir(parents=True, exist_ok=True)

    fig.savefig(
        f"docs/fig/umap_{out_name}.png",
        dpi=300,
        bbox_inches="tight"
    )
    Path(f"docs/umap_named_{out_name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))
    print(f"docs/fig/umap_{out_name}.png written")


def label_postings(ax, fig, xy, bg, marked, texts, size=7.0, wrap=38):
    """Writes the title of every marked posting next to its dot, joined by a line. Dots that cover each other share one label with one title per line and
    a small dot in the colour of the occupation. A label covers no marked dot and no other label, and is moved away from the grey postings if there is
    room. Returns the groups of postings and the numbers of the labels without room."""
    from matplotlib.offsetbox import AnnotationBbox, DrawingArea, HPacker, TextArea, VPacker
    from matplotlib.patches import Circle
    if not marked:
        return [], []
    fig.canvas.draw()
    rend, u, frame = fig.canvas.get_renderer(), fig.dpi / 72, ax.get_window_extent()
    P = ax.transData.transform(xy[[i for i, _, _ in marked]])
    grey = ax.transData.transform(xy[bg])

    # ---- groups: dots whose centres are closer than one dot width (single linkage)
    group = list(range(len(P)))
    for i in range(len(P)):
        for j in range(i):
            if np.linalg.norm(P[i] - P[j]) < 5.5 * u:
                old, new = group[i], group[j]
                group = [new if g == old else g for g in group]
    ids = [[i for i in range(len(P)) if group[i] == g] for g in dict.fromkeys(group)]
    ids.sort(key=lambda m: tuple(P[m].mean(axis=0)))

    # ---- one box per group, with equal titles counted once
    boxes = []
    for m in ids:
        count, first = Counter(), {}
        for i in m:
            row, k, colour = marked[i]
            key = (k, " ".join(texts[row].split()).lower())
            count[key] += 1
            first.setdefault(key, (" ".join(texts[row].split()), colour))
        lines = []
        for key, (t, colour) in first.items():
            t = textwrap.fill(t + (f" ({count[key]}x)" if count[key] > 1 else ""), wrap)
            mark = DrawingArea(5, 5, 0, 0)
            mark.add_artist(Circle((2.5, 2.3), 2.1, fc=colour, ec="none"))
            lines.append(HPacker(children=[mark, TextArea(t, textprops=dict(size=size, linespacing=1.05))], align="baseline" if "\n" not in t else "top", pad=0, sep=2.5))
        boxes.append(VPacker(children=lines, align="left", pad=0, sep=2))

    # ---- possible places of every box, best first: near the dot, over few grey postings
    pad, options = 2.5 * u, []
    for m, box in zip(ids, boxes):
        start = P[m].mean(axis=0)
        trial = AnnotationBbox(box, start, xycoords="figure pixels", frameon=False, pad=0)
        ax.add_artist(trial)
        e = trial.get_window_extent(rend)
        trial.remove()
        W, H = e.width + 2 * pad, e.height + 2 * pad
        rest = np.delete(P, m, axis=0)
        found = []
        for d in (7, 12, 18, 26, 36, 48, 62, 78, 96, 116, 138, 162, 190, 220):
            for angle in np.arange(0, 2 * np.pi, np.pi / 16):
                c, s = np.cos(angle), np.sin(angle)
                end = start + d * u * np.array([c, s])                              # the line ends here, at the side or the corner of the box
                x0 = end[0] - (0 if c > 0.25 else W if c < -0.25 else W / 2)
                y0 = end[1] - (0 if s > 0.25 else H if s < -0.25 else H / 2)
                b = (x0, y0, x0 + W, y0 + H)
                if b[0] < frame.x0 + 2 * u or b[2] > frame.x1 + 6 * u or b[1] < frame.y0 + 2 * u or b[3] > frame.y1:
                    continue
                within = lambda p, g: (p[:, 0] > b[0] - g) & (p[:, 0] < b[2] + g) & (p[:, 1] > b[1] - g) & (p[:, 1] < b[3] + g)
                if within(P, 3.5 * u).any():
                    continue
                line = np.linspace(start, end, 40)
                if len(rest) and np.linalg.norm(line[:, None] - rest[None], axis=2).min() < min(3.5 * u, 0.6 * np.linalg.norm(rest - start, axis=1).min()):
                    continue
                found.append((d + 250 * within(grey, 0).mean(), b, line))
        options.append(sorted(found, key=lambda o: o[0]))

    def clash(p, q):
        (_, b1, l1), (_, b2, l2) = p, q
        g = 3 * u
        if b1[0] - g < b2[2] and b2[0] - g < b1[2] and b1[1] - g < b2[3] and b2[1] - g < b1[3]:
            return True
        on = lambda b, l: ((l[:, 0] > b[0] - u) & (l[:, 0] < b[2] + u) & (l[:, 1] > b[1] - u) & (l[:, 1] < b[3] + u)).any()
        side = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return on(b1, l2) or on(b2, l1) or (side(l1[0], l1[-1], l2[0]) * side(l1[0], l1[-1], l2[-1]) < 0 and side(l2[0], l2[-1], l1[0]) * side(l2[0], l2[-1], l1[-1]) < 0)

    # ---- the order of placing matters, so several are tried: most labels placed, then the best places
    rng, best, known = np.random.default_rng(1), None, {}
    for k in range(200):
        placed = {}
        for i in (range(len(ids)) if k == 0 else rng.permutation(len(ids)).tolist()):
            for n in range(len(options[i])):
                for j, q in placed.items():
                    key = (i, n, j, q) if i < j else (j, q, i, n)
                    if key not in known:
                        known[key] = clash(options[i][n], options[j][q])
                    if known[key]:
                        break
                else:
                    placed[i] = n
                    break
        score = (len(ids) - len(placed), sum(options[i][n][0] for i, n in placed.items()))
        if best is None or score < best[0]:
            best = (score, placed)

    back, limits = ax.transData.inverted().transform, (ax.get_xlim(), ax.get_ylim())
    for i, n in best[1].items():
        _, b, line = options[i][n]
        ax.plot(*back(line[[0, -1]]).T, color="#555555", lw=0.6, zorder=4)
        ax.add_artist(AnnotationBbox(boxes[i], back((b[0] + pad, b[1] + pad)), box_alignment=(0, 0), pad=2.5 / size, fontsize=size, zorder=6, annotation_clip=False,
                                     bboxprops=dict(boxstyle="square", fc="white", ec="#bbbbbb", lw=0.4, alpha=0.92)))
    ax.set_xlim(limits[0])
    ax.set_ylim(limits[1])
    return [[marked[i] for i in m] for m in ids], [i + 1 for i in range(len(ids)) if i not in best[1]]


FINAL_CLUSTERS = {"lesjeudis": 184, "jobsde": 97, "jobbland": 391}


def final_files(a):
    """Titles, coordinates and labels file of the final clustering, all from one folder and checked against each other."""
    if a.board not in FINAL_CLUSTERS:
        raise SystemExit(f"The final clustering has the boards {', '.join(FINAL_CLUSTERS)}")
    if a.titles or a.coords or a.redraw:
        raise SystemExit("--titles, --coords and --redraw are not used for this figure with the final clustering; for the earlier one add --clustering month4")
    names = [f"titles_{a.board}_v2_en.jsonl", f"umap2d_{a.board}.npy", f"labels_{a.board}_A.jsonl"]
    folders = [Path("data/cluster_v3"), Path("data/recluster_v3")]
    folder = next((d for d in folders if all((d / n).exists() for n in names)), None)
    if folder is None:
        raise SystemExit("These three files must be in one folder, data/cluster_v3 or data/recluster_v3 (on Drive: deglobalization_results/recluster_v3).\n"
                         + "\n".join(f"  {d}: missing {', '.join(n for n in names if not (d / n).exists())}" for d in folders))
    recs, xy = load_jsonl(folder / names[0]), np.load(folder / names[1])
    labels = load_jsonl(folder / names[2])
    found = len({int(r["cluster"]) for r in labels} - {-1})
    if found != FINAL_CLUSTERS[a.board]:
        raise SystemExit(f"{folder / names[2]} has {found} clusters, the final clustering has {FINAL_CLUSTERS[a.board]}")
    if {str(r["id"]) for r in labels} != {str(r["id"]) for r in recs}:
        raise SystemExit(f"{names[0]} and {names[2]} in {folder} hold different postings")
    if xy.shape != (len(recs), 2):
        raise SystemExit(f"{names[1]} has the shape {xy.shape}, but there are {len(recs):,} titles")
    near = same_title_distance(xy, [(r.get("title_clean") or r.get("title") or "").strip() for r in recs], np.random.default_rng(a.seed))
    if near is not None and near > 0.5:
        raise SystemExit(f"Postings with the same title lie {near:.0%} as far apart as random postings, so {names[1]} is not in the order of {names[0]}")
    print(f"{a.board}: {len(recs):,} postings, {found} clusters, from {folder}")
    return recs, xy, folder / names[2]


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
    b = m.preset(board, a.clustering)
    name = b["name_out"] + b["end"]                                                 # lesjeudis_v3; lesjeudis or jobbland_inf for month4
    corpus, tags = [m.RAW + p for p in b["corpus"]], [m.TAGGED + p for p in b["tags"]]
    labels_p, titles_p, coords_p = b["labels_p"], a.titles or b["titles_p"], a.coords or b["coords_p"]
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
    notes = m.check_counts(b, lab, len(rows))
    if lost:
        notes.append(f"NOTE: {lost} postings have no coordinates and do not count for the position of their cluster.")
    if (cl == -2).any():
        notes.append(f"WARNING: {(cl == -2).sum():,} postings have no cluster label.")

    # ---- one record per cluster
    in_file = Counter(lab.values())                                                 # sizes in the labels file, before any cut-off day
    names = {c: t for c, (n, t) in CLUSTER_NAMES.get(board, {}).items() if a.clustering == "v3" and in_file[c] == n}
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
        out.append({"cluster": c, "name": names.get(c, ""), "title": top[0][0], "title_share": top[0][1] / len(ix), "next_titles": " / ".join(t for t, _ in top[1:]),
                    "postings": len(ix), "tagged": int(y[ix].sum()), "share": float((w[ix] * y[ix]).sum() / w[ix].sum()),
                    "top_channel": Counter(chan[ids[j]] for j in ix if y[j]).most_common(1)[0][0] if y[ix].any() else "",
                    "x": float(mid[0]), "y": float(mid[1]), "spread": float(np.median(np.linalg.norm(p - mid, axis=1))) / diagonal})
    board_share = float((w * y).sum() / w.sum())

    # ---- output
    png, report, table = f"docs/fig/umap_tagged_{name}.png", f"docs/umap_tagged_{name}.md", f"{m.CLUSTER}umap_tagged_{name}.csv"
    for p in (png, table):
        Path(p).parent.mkdir(parents=True, exist_ok=True)
    bg = np.arange(len(xy))
    if len(bg) > a.max_bg:
        bg = np.random.default_rng(a.seed).choice(bg, a.max_bg, replace=False)      # the same sample as in the figure of the named occupations
    named, skipped = draw_tagged(png, m, xy, bg, out, a.label_top, board_share, f"{b['name']}: clusters on the title map, coloured by tagged share",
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
          f"{len(rows):,} postings, {len(clusters)} clusters ({(cl == -1).mean():.1%} of the postings are noise and have no dot). Clusters of the {b['source']}. Coordinates: {coords_p}; UMAP was not run again.", "",
          f"- Order check: {len(xy):,} coordinates and {len(recs):,} titles; {order}",
          f"- Tagged share of the whole board: {board_share:.1%}",
          f"- Clusters with {m.FEW_TAGGED} or more tagged postings: {len(strong)}; with 1 to {m.FEW_TAGGED - 1}: {sum(0 < r['tagged'] < m.FEW_TAGGED for r in out)}; with none: {sum(r['tagged'] == 0 for r in out)}",
          f"- Grey points: {len(bg):,} of {len(xy):,} postings", "",
          "The position comes from the titles only. Distances on the map do not show how close two clusters are in the ten dimensions used for the clustering, nor whether they ask for similar skills.", "",
          f"## Clusters with the highest tagged share (at least {m.FEW_TAGGED} tagged postings)", "",
          "Title share = the postings that carry exactly the most frequent title; if it is low, the title says little about the cluster. Name = written by hand from the most frequent titles, only for the clusters likely to be named on the figure. Spread = median distance of the postings to their dot, as a share of the map's diagonal.", "",
          "| cluster | tagged share | tagged / postings | mostly | name | most frequent title | title share | next most frequent titles | spread |", "|" + "---|" * 9]
    md += [f"| {r['cluster']} | {r['share']:.1%} | {r['tagged']} / {r['postings']} | {r['top_channel']} | {r['name'] or '-'} | {cell(r['title'])} | {r['title_share']:.0%} | {cell(r['next_titles'])} | {r['spread']:.1%} |" for r in strong[:30]]
    Path(report).write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(notes + [f"{len(out)} clusters on the map, {named} named; order check: {order}", *(f"  {p}" for p in (png, report, table))]))


def place_names(ax, fig, u, starts, texts, dots, tagged_dots, ink, tries=1000):
    """Writes each text near its dot, joined by a line if it is not next to it. No text covers a dot or another text, no line crosses another line or a
    text. A line never passes behind the dot of another named cluster, and behind that of another tagged one only if there is no other way. The order in which the texts are placed matters, so several are tried: most texts placed first, then shortest lines."""
    rend, frame = fig.canvas.get_renderer(), ax.get_window_extent()
    inside = lambda b, p, pad=0.0: (p[..., 0] > b[0] - pad) & (p[..., 0] < b[2] + pad) & (p[..., 1] > b[1] - pad) & (p[..., 1] < b[3] + pad)
    options = []
    for start, text in zip(starts, texts):
        t = ax.text(0, 0, text, fontsize=8, linespacing=1.05)
        e = t.get_window_extent(rend)
        t.remove()
        apart = lambda z: z[np.linalg.norm(z - start, axis=1) > 1e-6]
        others, named, found = apart(tagged_dots), apart(np.array(starts)), []
        for d in (9, 16, 24, 34, 46, 60, 76, 94, 114, 136, 160, 190, 225):
            for angle in np.arange(0, 2 * np.pi, np.pi / 24):
                end = start + d * u * np.array([np.cos(angle), np.sin(angle)])
                ha = "center" if abs(np.cos(angle)) < 0.25 else "left" if np.cos(angle) > 0 else "right"
                va = "center" if abs(np.sin(angle)) < 0.25 else "bottom" if np.sin(angle) > 0 else "top"
                x = end[0] - {"left": 0, "center": 0.5, "right": 1}[ha] * e.width
                y = end[1] - {"bottom": 0, "center": 0.5, "top": 1}[va] * e.height
                box = (x, y, x + e.width, y + e.height)
                line = np.linspace(start, end, 40)
                if (box[0] < frame.x0 + 2 * u or box[2] > frame.x1 - 2 * u or box[1] < frame.y0 + 2 * u or box[3] > frame.y1 - 2 * u or inside(box, dots, 5.5 * u).any()):
                    continue
                if d > 9 and len(named) and np.linalg.norm(line[:, None] - named[None], axis=2).min() < 6 * u:
                    continue
                over = int((np.linalg.norm(line[:, None] - others[None], axis=2).min(axis=0) < 5 * u).sum()) if d > 9 and len(others) else 0
                found.append((d + 60 * over, box, line if d > 9 else line[:1], end, ha, va))
        options.append(sorted(found, key=lambda p: p[0]))

    def clash(p, q):
        (d1, b1, l1, *_), (d2, b2, l2, *_) = p, q
        g = 4 * u
        if b1[0] - g < b2[2] and b2[0] - g < b1[2] and b1[1] - g < b2[3] and b2[1] - g < b1[3]:
            return True
        if inside(b1, l2, 2 * u).any() or inside(b2, l1, 2 * u).any():
            return True
        side = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return (len(l1) > 1 and len(l2) > 1 and side(l1[0], l1[-1], l2[0]) * side(l1[0], l1[-1], l2[-1]) < 0 and side(l2[0], l2[-1], l1[0]) * side(l2[0], l2[-1], l1[-1]) < 0)
    rng, best, known = np.random.default_rng(1), None, {}
    for k in range(tries):
        order = list(range(len(texts))) if k == 0 else rng.permutation(len(texts)).tolist()
        placed = {}
        for i in order:
            for n, p in enumerate(options[i]):
                for j, q in placed.items():
                    key = (i, n, j, q) if i < j else (j, q, i, n)
                    if key not in known:
                        known[key] = clash(p, options[j][q])
                    if known[key]:
                        break
                else:
                    placed[i] = n
                    break
        score = (len(texts) - len(placed), sum(options[i][n][0] ** 1.5 for i, n in placed.items()))
        if best is None or score < best[0]:
            best = (score, placed)
    back = ax.transData.inverted().transform
    for i, n in (best[1] if best else {}).items():
        d, _, line, end, ha, va = options[i][n]
        ax.text(*back(end), texts[i], ha=ha, va=va, ma={"left": "left", "right": "right", "center": "center"}[ha], fontsize=8, linespacing=1.05, color=ink, zorder=6,
                bbox=dict(boxstyle="square,pad=0.12", facecolor="white", alpha=0.8, linewidth=0))
        if len(line) > 1:
            ax.plot(*back(line[[0, -1]]).T, color="#8a8a8a", lw=0.7, zorder=3.5, scalex=False, scaley=False)
    return len(best[1]) if best else 0


def draw_tagged(path, m, xy, bg, recs, n_labels, board_share, title, sub):
    from matplotlib.lines import Line2D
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

    # names: the highest tagged shares, and tagged clusters that stand apart
    fig.canvas.draw()
    u = fig.dpi / 72
    at = lambda r: ax.transData.transform((r["x"], r["y"]))
    filled = [r for r in recs if r["tagged"] >= m.FEW_TAGGED]
    filled.sort(key=lambda r: -r["share"])
    P = np.array([at(r) for r in filled]).reshape(-1, 2)
    apart = lambda i: len(P) < 2 or np.sort(np.linalg.norm(P - P[i], axis=1))[1] > 0.06 * ax.get_window_extent().width
    chosen = [r for i, r in enumerate(filled) if i < n_labels or (r["share"] >= max(0.10, 2 * board_share) and apart(i))]
    texts = [textwrap.fill(f"{r['cluster']} {r['name'] or r['title']}", 30, max_lines=3, placeholder=" …") for r in chosen]
    named = place_names(ax, fig, u, [at(r) for r in chosen], texts, np.array([at(r) for r in recs]), P, m.INK)
    dot = lambda **k: Line2D([], [], ls="", marker="o", **k)
    h = [dot(mfc=c, mec=m.EDGE, mew=0.6, ms=8.5, label=n) for c, n in zip(m.COLORS, m.STEP_NAMES)]
    h += [dot(mfc="white", mec=m.COLORS[2], mew=1.6, ms=6.5, label=f"ring: only 1-{m.FEW_TAGGED - 1} tagged postings"),
          dot(color="#b0b0b0", ms=6, label="no tagged posting"), dot(color="#cccccc", ms=2.5, label="single postings" + (" (sample)" if len(bg) < len(xy) else ""))]
    fig.legend(handles=h, loc="lower left", bbox_to_anchor=(0.02, 0.005), ncol=8, frameon=False, fontsize=8, labelcolor=m.INK2, handletextpad=0.2, columnspacing=1.2,
               title="Share of the cluster's postings that are tagged", title_fontsize=8.5, alignment="left")
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    return named, len(chosen) - named


if __name__ == "__main__":
    main()
