"""
Month 4, test: a map of the occupation clusters by the skills in their postings, coloured by the share of tagged postings.

One dot = one cluster of script 92. Clusters whose postings ask for similar skills are placed close together; the colour is
the weighted share of the cluster's postings that carry a Month 3 tag. Nothing is marked as rising, growing or new.
The existing UMAP (script 112) places single postings by job title only, so it cannot show closeness in skills.

--board picks the files (see BOARDS), --clustering the clusters:
    v3 (default) = the reclustering on the corrected titles, folder data/recluster_v3: lesjeudis 184 clusters, jobbland 391, jobsde 97.
    month4       = the clustering of the Month 4 report: lesjeudis 182 (input A), jobbland 344 (input inf_A), jobsde 82 (input A).
Cluster numbers of the two have nothing to do with each other. Output of v3 carries _v3 in its name, so Month 4 files stay as they are.
On jobsde postings after 2025-03-31 are left out in both, as in the report.

How a cluster gets its position
    1. ESCO skills of every posting (script 69b, full text, similarity 0.60). Title embeddings are not used.
    2. Skills left out: those in fewer than 5 postings, language skills, and the false matches named in NOT_DUTIES (benefits
       and hiring text). The report lists what was removed. Other false matches of the extractor remain.
    3. Skill profile of a cluster = how much more often each skill appears in its postings than on the whole board (share in
       the cluster minus share on the board, zero if lower; every posting counts once), times the skill's inverse document
       frequency. A generic skill that is equally common everywhere therefore drops out by itself. The Tukey fence of input
       Dv3 is not used here: on lesjeudis it would also remove cyber security and DevOps, which do tell clusters apart.
       Only skills found in at least 3 postings of the cluster count: otherwise one-off matches dominate the small clusters.
    4. Distance between clusters = 1 - cosine of the profiles, drawn in two dimensions with UMAP (or t-SNE, --method tsne).
       Noise (label -1) is left out.

How a cluster gets its colour
    Weighted tagged postings / all weighted postings of the cluster, with the design weights of script 93 (whole period, any
    intensity; --min-intensity medium drops the low tags). A cluster with 1 to 4 tagged postings is drawn as an open
    ring, because its share rests on very little; a cluster without any is grey.

Test on the full skill profiles (not on the picture)
    Group = clusters with a tagged share above the board's and at least 5 tagged postings; stricter cut-offs of 2 and 3 times the
    board's share are shown next to it. Two questions, both on the cosine similarity of the profiles of step 3:
    Grouping: is the mean similarity between the clusters of the group higher than in random sets of as many clusters?
    Openness: of the 10 closest clusters of each cluster in the group, how many are outside the group, against random sets?
    Random sets hold as many clusters of each size quarter as the group does, because small clusters have noisier profiles. p is
    one-sided: the share of random sets at least as similar (grouping) or with as few neighbours outside (openness).
    Limit: tags and skills are read from the same text, so one employer's standard paragraphs can give its postings both the
    same tag and the same skills. The test is therefore repeated with profiles built from the untagged postings only (clusters
    with 20 or more of them). That removes the tagged texts themselves, not every effect of an employer.

How to read it
    Only closeness means something: the axes, the empty space and the orientation do not. The map loses information, so the
    report gives the "neighbours kept": of the 10 clusters closest in skills, how many are also among the 10 closest on the map.
    The csv lists the closest clusters measured on the full profiles; use it, not the picture, for a statement in the text.

Output
    docs/fig/skill_map_<tag>.png      figure
    docs/skill_map_<tag>.html         same map, hover a dot for titles, tagged share, skills and closest clusters
    data/cluster/skill_map_<tag>.csv  one row per cluster
    docs/skill_map_<tag>.md           counts, removed skills, neighbours kept, clusters with the highest tagged share

Run (project root, venv active):
    python -m diagnostics.132_skill_map --board lesjeudis
    python -m diagnostics.132_skill_map --board jobbland
    python -m diagnostics.132_skill_map --board jobsde
"""

import argparse
import csv
import html
import importlib
import json
import re
import sys
import warnings
from collections import Counter
from pathlib import Path

import numpy as np

try:
    s93 = importlib.import_module("diagnostics.93_cluster_series")
except ImportError:
    s93 = importlib.import_module("93_cluster_series")

RAW, TAGGED, CLUSTER = "data/raw/", "data/tagged/", "data/cluster/"
BOARDS = {
    "lesjeudis": {
        "name": "Lesjeudis", "input": "A", "to": "9999-99-99", "clusters": 182, "postings": 22468,
        "corpus": ["corpus_lesjeudis.com_2024-08_2025-04.jsonl", "corpus_lesjeudis.com_2025-05_2025-09.jsonl", "corpus_lesjeudis.com_2025-10_2026-03.jsonl"],
        "tags": ["tags_v12_lesjeudis.com_2024-08_2025-04.r71.post.jsonl", "tags_v12_lesjeudis.com_2025-05_2025-09.r71.post.jsonl", "tags_v12_lesjeudis.com_2025-10_2026-03.post.jsonl"],
        "titles": "titles_lesjeudis.jsonl"},
    "jobbland": {
        "name": "Jobbland", "input": "inf_A", "to": "9999-99-99", "clusters": 344, "postings": 53959,
        "corpus": ["corpus_jobbland.se_2024-01_2024-12.jsonl", "corpus_jobbland.se_2025-01_2025-12.jsonl", "corpus_jobbland.se_2026-01_2026-08.jsonl", "corpus_jobbland.se_2026-09_2026-09.jsonl"],
        "tags": ["tags_v12_jobbland.final.post.jsonl"],
        "titles": "titles_jobbland_inf.jsonl"},
    "jobsde": {
        "name": "Jobs.de", "input": "A", "to": "2025-03-31", "clusters": 82, "postings": 11894,
        "corpus": ["corpus_jobs.de_2024-08_2025-04.jsonl"],
        "tags": ["tags_v12_jobs.de_2024-08_2025-04.r71.post.jsonl"],
        "titles": "titles_jobsde.jsonl"},
}
V3 = "data/recluster_v3/"                                              # all files of a board from this one folder: the same names exist in older runs
V3_CLUSTERS = {"lesjeudis": 184, "jobbland": 391, "jobsde": 97}
# Files that may hold ESCO skill labels: (path, uri column, label column). All that exist are read.
LABEL_FILES = [("lexicon/skills.csv", "conceptUri", "preferredLabel"), ("data/esco_dataset/skills_en.csv", "conceptUri", "preferredLabel"),
               ("data/esco_dataset/occupationSkillRelations_en.csv", "skillUri", "skillLabel"), ("data/raw/occupationSkillRelations_en.csv", "skillUri", "skillLabel")]
# Matches the Month 4 notes trace to benefits, equal-opportunity or hiring text and not to duties.
NOT_DUTIES = {"support employability of people with disabilities", "develop pension schemes", "sell bicycles", "give interviews to media",
              "recruit personnel", "gender studies"}
LANGUAGE = re.compile(r"\b(swedish|english|french|german|danish|norwegian|finnish|dutch|spanish|italian|portuguese|polish|arabic|russian|chinese|foreign languages?)\b", re.I)

MIN_POSTINGS, MIN_IN_CLUSTER, FEW_TAGGED, NEIGHBOURS = 5, 3, 5, 10
CUTS, DRAWS, MIN_UNTAGGED = [1, 2, 3], 5000, 20                       # test: multiples of the board's share, random sets
STEPS = [0.05, 0.10, 0.20, 0.40]                                      # same colour steps on every board
COLORS = ["#fde725", "#5ec962", "#21918c", "#3b528b", "#440154"]      # inverse Viridis: yellow = low, purple = high
STEP_NAMES = ["under 5%", "5-10%", "10-20%", "20-40%", "40% or more"]
GREY, EDGE, INK, INK2 = "#d4d4d4", "#7a7a7a", "#191919", "#666666"


def jsonl(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def preset(board, clustering):
    """BOARDS entry plus the files of the chosen clustering, the cluster count they must have, and the ending of the output names."""
    b = dict(BOARDS[board])
    if clustering == "v3":
        b.update(input="A", clusters=V3_CLUSTERS[board], source="reclustering v3", end="_v3", labels_p=f"{V3}labels_{board}_A.jsonl",
                 titles_p=f"{V3}titles_{board}_v2_en.jsonl", coords_p=f"{V3}umap2d_{board}.npy", name_out=board)
    else:
        name = b["titles"][len("titles_"):-len(".jsonl")]
        b.update(source="Month 4 report", end="", labels_p=f"{CLUSTER}labels_{board}_{b['input']}.jsonl", titles_p=TAGGED + b["titles"],
                 coords_p=f"{CLUSTER}umap2d_{name}.npy", name_out=name)
    return b


def check_counts(b, lab, n_rows):
    n = len(set(lab.values()) - {-1})
    if n == b["clusters"] and n_rows == b["postings"]:
        return []
    return [f"WARNING: {n} clusters and {n_rows:,} postings, but the {b['source']} has {b['clusters']} and {b['postings']:,}. Check the input files."]


def need(paths):
    missing = [p for p in paths if not Path(p).exists()]
    if missing:
        sys.exit("Not found (run from the project root):\n  " + "\n  ".join(missing))


def skills_file(board, given):
    if given:
        need([given])
        return given
    p = Path(TAGGED) / f"skills_local_full_{board}_t0.60.jsonl"
    if p.exists():
        return str(p)
    near = sorted(str(x) for x in Path(TAGGED).glob("skills_local*"))
    sys.exit(f"Not found: {p}\nGive the output of script 69b for this board with --skills. Skill files in {TAGGED}:\n  " + ("\n  ".join(near) or "(none)"))


def skill_id(s):
    return (s.get("uri") or s.get("id") or s.get("label") or "") if isinstance(s, dict) else str(s)


def skill_labels():
    out = {}
    for path, uri, label in LABEL_FILES:
        if Path(path).exists():
            with open(path, encoding="utf-8-sig", newline="") as f:
                for r in csv.DictReader(f):
                    if r.get(uri) and r.get(label):
                        out.setdefault(r[uri].strip(), r[label].strip())
    return out


def design_weights(rows, page_size=100):
    """Script 93, --weight-mode page: every posting of a day weighs ceil(day total / page size)."""
    total = Counter()
    for r in rows:
        total[r["day"]] += r["w"]
    return np.array([max(1.0, np.ceil(total[r["day"]] / page_size - 1e-9)) for r in rows])


def profiles(rows_of, kept, base, n_items):
    """Cluster x skill matrix, rows of unit length (a cluster without any usable skill stays zero)."""
    P = np.zeros((len(rows_of), n_items))
    for k, members in enumerate(rows_of):
        for j in members:
            P[k, kept[j]] += 1
        P[k, P[k] < MIN_IN_CLUSTER] = 0
        P[k] /= len(members)
    X = np.maximum(P - base, 0) * np.log(1 / base)
    n = np.linalg.norm(X, axis=1, keepdims=True)
    return P, X, np.divide(X, n, out=np.zeros_like(X), where=n > 0)


def project(D, method, seed):
    k = min(15, len(D) - 1)
    if method == "umap":
        try:
            import umap
        except ImportError:
            sys.exit("umap-learn is not installed here. Either run  pip install umap-learn  or add  --method tsne  (needs scikit-learn).")
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")          # notices on precomputed distances and on the fixed seed
            return umap.UMAP(n_components=2, n_neighbors=k, min_dist=0.3, metric="precomputed", random_state=seed).fit_transform(D)
    try:
        from sklearn.manifold import TSNE
    except ImportError:
        sys.exit("scikit-learn is not installed here: pip install scikit-learn")
    return TSNE(n_components=2, metric="precomputed", init="random", perplexity=min(20, (len(D) - 1) / 3), random_state=seed).fit_transform(D)


def nearest(D, k):
    D = D.copy()
    np.fill_diagonal(D, np.inf)
    return np.argsort(D, axis=1, kind="stable")[:, :k]


def grouping_test(S, group, size, rng):
    """Mean similarity inside the group and share of its nearest neighbours outside it, against random sets of the same size mix."""
    n, g = len(S), int(group.sum())
    if g < 3 or n - g < 3:
        return None
    k = min(NEIGHBOURS, n - 1)
    A = np.zeros((n, n))
    np.put_along_axis(A, nearest(1 - S, k), 1, axis=1)
    quarter = np.searchsorted(np.quantile(size, [0.25, 0.5, 0.75]), size, side="left")
    pools = [(np.where(quarter == q)[0], int((group & (quarter == q)).sum())) for q in range(4)]

    def stats(ix):
        sub = np.ix_(ix, ix)
        return (S[sub].sum() - np.trace(S[sub])) / (g * (g - 1)), 1 - A[sub].sum() / (g * k)
    sim, out = stats(np.where(group)[0])
    sims, outs = np.array([stats(np.concatenate([rng.choice(p, m, replace=False) for p, m in pools])) for _ in range(DRAWS)]).T
    return {"n": n, "g": g, "sim": sim, "sim_random": sims.mean(), "p_sim": (1 + (sims >= sim - 1e-12).sum()) / (DRAWS + 1),
            "out": out, "out_random": outs.mean(), "p_out": (1 + (outs <= out + 1e-12).sum()) / (DRAWS + 1)}


def step(v):
    return int(np.searchsorted(STEPS, v, side="right"))


def short(t, n):
    return t if len(t) <= n else t[:n - 1].rstrip() + "…"


def draw_png(path, recs, title, sub, n_labels):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    fig, ax = plt.subplots(figsize=(11, 8.6))
    for r in sorted(recs, key=lambda r: (r["tagged"] > 0, r["share"])):
        c = COLORS[step(r["share"])]
        if r["tagged"] == 0:
            ax.scatter(r["x"], r["y"], s=42, color=GREY, linewidths=0, zorder=1)
        elif r["tagged"] < FEW_TAGGED:
            ax.scatter(r["x"], r["y"], s=60, color=EDGE, linewidths=0, zorder=2)
            ax.scatter(r["x"], r["y"], s=40, facecolor="white", edgecolor=c, linewidths=2, zorder=2)
        else:
            ax.scatter(r["x"], r["y"], s=85, color=c, edgecolor=EDGE, linewidths=0.6, zorder=3)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.margins(0.09)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.10)
    fig.text(0.03, 0.965, title, fontsize=14, color=INK, weight="bold", va="center")
    fig.text(0.03, 0.932, sub, fontsize=9.5, color=INK2, va="center")

    # labels: highest tagged shares first, each at the first free place around its dot, left out if there is none
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    from matplotlib.transforms import Bbox
    pts = ax.transData.transform([(r["x"], r["y"]) for r in recs])
    u = fig.dpi / 72
    frame, taken, lines, skipped = ax.get_window_extent(rend), [], [], 0
    inside = lambda box, line: any(box.x0 < x < box.x1 and box.y0 < y < box.y1 for x, y in line)
    strong = sorted((r for r in recs if r["tagged"] >= FEW_TAGGED), key=lambda r: -r["share"])[:n_labels]
    for r in strong:
        at = ax.transData.transform((r["x"], r["y"]))
        text, done = f"{r['cluster']} {short(r['title'], 30)}", False
        for d in (8, 20, 34, 50):
            for dx, dy, ha, va in ((d, 0, "left", "center"), (-d, 0, "right", "center"), (0, d, "center", "bottom"), (0, -d, "center", "top"),
                                   (d, d, "left", "bottom"), (d, -d, "left", "top"), (-d, d, "right", "bottom"), (-d, -d, "right", "top")):
                t = ax.annotate(text, (r["x"], r["y"]), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va, fontsize=8, color=INK, zorder=5,
                                arrowprops=dict(arrowstyle="-", color="#9c9c9c", lw=0.6, shrinkA=0, shrinkB=4, relpos=({"left": 0, "right": 1, "center": 0.5}[ha], {"bottom": 0, "top": 1, "center": 0.5}[va])) if d > 8 else None)
                t.update_positions(rend)
                b = matplotlib.text.Text.get_window_extent(t, rend)
                grown = Bbox.from_extents(b.x0 - 3 * u, b.y0 - 3 * u, b.x1 + 3 * u, b.y1 + 3 * u)
                end = at + np.array([dx, dy]) * u                       # leader line from the dot to the label
                line = [at + (end - at) * f for f in np.linspace(0, 1, 25)] if d > 8 else []
                clear = not inside(grown, pts) and not any(inside(o, line) for o in taken) and not any(inside(grown, o) for o in lines)
                if clear and frame.x0 <= b.x0 and b.x1 <= frame.x1 and frame.y0 <= b.y0 and b.y1 <= frame.y1 and not any(b.overlaps(o) for o in taken):
                    taken.append(grown)
                    lines.append(line)
                    done = True
                    break
                t.remove()
            if done:
                break
        skipped += not done
    dot = lambda **k: Line2D([], [], ls="", marker="o", **k)
    h = [dot(mfc=c, mec=EDGE, mew=0.6, ms=9, label=n) for c, n in zip(COLORS, STEP_NAMES)]
    h += [dot(mfc="white", mec=COLORS[2], mew=1.6, ms=7, label=f"ring: only 1-{FEW_TAGGED - 1} tagged postings"), dot(color=GREY, ms=7, label="no tagged posting")]
    fig.legend(handles=h, loc="lower left", bbox_to_anchor=(0.02, 0.015), ncol=8, frameon=False, fontsize=9, labelcolor=INK2, handletextpad=0.2, columnspacing=1.4,
               title="Share of the cluster's postings that are tagged", title_fontsize=9, alignment="left")
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=200, facecolor="white")
    plt.close(fig)
    return len(strong) - skipped, skipped


def draw_html(path, recs, title, sub):
    X, Y = np.array([r["x"] for r in recs]), np.array([r["y"] for r in recs])
    W, H, m = 1100, 760, 30
    px = m + (X - X.min()) / max(np.ptp(X), 1e-9) * (W - 2 * m)
    py = H - m - (Y - Y.min()) / max(np.ptp(Y), 1e-9) * (H - 2 * m)
    out = []
    for i in sorted(range(len(recs)), key=lambda i: (recs[i]["tagged"] > 0, recs[i]["share"])):
        r, c = recs[i], COLORS[step(recs[i]["share"])]
        style = f'r="5" fill="{GREY}"' if r["tagged"] == 0 else f'r="5" fill="#fff" stroke="{c}" stroke-width="3"' if r["tagged"] < FEW_TAGGED else f'r="7.5" fill="{c}" stroke="{EDGE}" stroke-width="0.7"'
        tip = "\n".join([f"Cluster {r['cluster']}: {r['title']}", f"Tagged: {r['share']:.1%} ({r['tagged']} of {r['taken']} postings)" + (f", mostly {r['top_channel']}" if r["tagged"] else ""),
                         f"Titles: {r['titles']}", f"Skills: {r['top_skills']}", f"Closest in skills: {r['closest']}"])
        out.append(f'<circle cx="{px[i]:.1f}" cy="{py[i]:.1f}" {style} data-t="{html.escape(tip, quote=True)}"/>')
    key = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for c, n in zip(COLORS, STEP_NAMES))
    key += f'<span><i style="background:#fff;box-shadow:inset 0 0 0 2px {COLORS[2]}"></i>ring: only 1-{FEW_TAGGED - 1} tagged postings</span><span><i style="background:{GREY}"></i>no tagged posting</span>'
    Path(path).write_text(f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>body{{font:14px system-ui,sans-serif;color:{INK};background:#fff;margin:24px;max-width:1150px}}h1{{font-size:20px;margin:0 0 4px}}p,.key{{color:{INK2};margin:0 0 10px}}
.key span{{margin-right:16px;white-space:nowrap}}.key i{{display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:5px;vertical-align:-1px}}
svg{{width:100%;height:auto}}circle:hover{{stroke:{INK};stroke-width:2}}#tip{{position:fixed;display:none;max-width:420px;white-space:pre-line;background:#fff;border:1px solid #bbb;border-radius:6px;padding:8px 10px;font-size:13px;pointer-events:none}}</style>
<h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p><div class="key">Tagged share: {key}</div>
<svg viewBox="0 0 {W} {H}">{''.join(out)}</svg><div id="tip"></div>
<script>const t=document.getElementById('tip');document.querySelectorAll('circle').forEach(c=>{{c.onmousemove=e=>{{t.textContent=c.dataset.t;t.style.display='block';
t.style.left=Math.max(4,Math.min(e.clientX+14,innerWidth-t.offsetWidth-8))+'px';t.style.top=Math.max(4,Math.min(e.clientY+14,innerHeight-t.offsetHeight-8))+'px'}};c.onmouseleave=()=>t.style.display='none'}})</script></html>""", encoding="utf-8")


def test_report(tests, board_share, k):
    md = ["## Do the tagged clusters form a group of their own? (full skill profiles)", "",
          f"Group = clusters whose tagged share is above the cut-off, with at least {FEW_TAGGED} tagged postings. The first row is the main test; the others show whether it depends on the cut-off or on the tagged texts.", "",
          f"| profiles from | tagged share above | clusters in group / all | mean similarity in group | in random sets | p | {k} closest clusters outside the group | in random sets | p |", "|" + "---|" * 9]
    for src, c, t in tests:
        md.append(f"| {src} | {c * board_share:.1%} ({'board average' if c == 1 else f'{c} x average'}) | " + ("fewer than 3 clusters in or outside the group: not tested" + " |" * 7 if t is None else
                  f"{t['g']}/{t['n']} | {t['sim']:.3f} | {t['sim_random']:.3f} | {t['p_sim']:.4f} | {t['out']:.0%} | {t['out_random']:.0%} | {t['p_out']:.4f} |"))
    return md + ["", f"- **Grouping:** similarity above the random sets with a small p means that the tagged clusters ask for more similar skills than clusters taken at random. p comes from {DRAWS:,} random sets with the same mix of cluster sizes; the smallest possible value is {1 / (DRAWS + 1):.4f}.",
                 "- **Openness:** the share outside the group is the overlap with other occupations. Close to the random sets = the tagged clusters are mixed among the others. Far below = they form a group of their own; the clusters outside that are still among the closest show where it overlaps with other occupations.",
                 "- **Limit:** tags and skills come from the same text, so one employer's standard paragraphs can create both. If the grouping disappears with the untagged postings only, it may come from the tagged texts and not from the occupations. These rows have fewer postings per cluster, so somewhat lower similarities are expected.",
                 "- Similar skills do not show that people move between the occupations or get hired.", ""]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True, choices=list(BOARDS))
    ap.add_argument("--clustering", choices=["v3", "month4"], default="v3")
    ap.add_argument("--method", choices=["umap", "tsne"], default="umap")
    ap.add_argument("--min-intensity", choices=["low", "medium", "high"], default="low", help="count a posting as tagged only at this intensity or higher")
    ap.add_argument("--drop", nargs="*", default=[], metavar="LABEL", help="further ESCO skill labels to leave out, in quotes")
    ap.add_argument("--label-top", type=int, default=20, help="clusters named on the figure: the highest tagged shares among those with 5 or more tagged postings")
    ap.add_argument("--seed", type=int, default=1, help="another seed gives another layout; what is close in one and not in the other is not a finding")
    ap.add_argument("--skills", help="output of script 69b, if it has another name")
    a = ap.parse_args()
    b = preset(a.board, a.clustering)
    corpus, tags = [RAW + p for p in b["corpus"]], [TAGGED + p for p in b["tags"]]
    labels_p, titles_p = b["labels_p"], b["titles_p"]
    need(corpus + tags + [labels_p, titles_p])
    skills_p = skills_file(a.board, a.skills)

    # ---- postings, clusters, tags (as in script 93)
    rows, _ = s93.load_all(corpus)
    rows = [r for r in rows if r["day"] <= b["to"]]
    ids = [str(r["item"]["id"]) for r in rows]
    lab = {str(r["id"]): int(r["cluster"]) for r in jsonl(labels_p)}
    cl = np.array([lab.get(i, -2) for i in ids])
    w = design_weights(rows)
    chan = {}
    for p in tags:
        for r in jsonl(p):
            if r.get("ok") and r.get("channel") in s93.CH and s93.INT_RANK.get(r.get("intensity") or "low", 0) >= s93.INT_RANK[a.min_intensity]:
                chan[str(r["posting_id"])] = r["channel"]
    y = np.array([i in chan for i in ids])
    ttl = {str(r["id"]): r.get("title_clean") or r.get("title") or "" for r in jsonl(titles_p)}
    clusters = sorted(c for c in set(cl.tolist()) if c >= 0)
    notes = check_counts(b, lab, len(rows))
    if (cl == -2).any():
        notes.append(f"WARNING: {(cl == -2).sum():,} postings have no cluster label.")

    # ---- skills
    name = skill_labels()
    label = lambda s: name.get(s, s if not s.startswith("http") else "unlabelled " + s.rsplit("/", 1)[-1][:8])
    want, has = set(ids), {}
    for r in jsonl(skills_p):
        i = str(r["id"])
        if i in want:
            has[i] = {skill_id(s) for s in r.get("skills") or []} - {""}
    if len(has) < 0.95 * len(ids):
        notes.append(f"WARNING: only {len(has) / len(ids):.1%} of the postings are in {skills_p}. The file may belong to another corpus.")
    df = Counter(s for i in ids for s in has.get(i, ()))
    if not df:
        sys.exit(f"No skill of {skills_p} belongs to a posting of the corpus. Check the file with --skills.")
    usual = [s for s, n in df.items() if n >= MIN_POSTINGS]
    drop = NOT_DUTIES | {d.lower() for d in a.drop}
    named = {s for s in usual if label(s).lower() in drop or LANGUAGE.search(label(s))}
    items = sorted(s for s in usual if s not in named)
    ix = {s: k for k, s in enumerate(items)}
    unnamed = sum(s.startswith("http") and s not in name for s in usual)
    if unnamed:
        notes.append(f"NOTE: {unnamed} of {len(usual)} skills have no label, so the language and false-match filter could not check them.")
    unknown = sorted(d for d in {d.lower() for d in a.drop} if d not in {label(s).lower() for s in usual})
    if unknown:
        notes.append("NOTE: --drop labels not found among the skills: " + "; ".join(unknown))
    kept = [[ix[s] for s in has.get(i, ()) if s in ix] for i in ids]
    base = np.array([df[s] / len(ids) for s in items])

    members = [np.where(cl == c)[0] for c in clusters]
    P, X, U = profiles(members, kept, base, len(items))
    empty = [c for c, u in zip(clusters, U) if not u.any()]
    ok = [k for k, u in enumerate(U) if u.any()]
    if empty:
        notes.append(f"NOTE: {len(empty)} clusters have no usable skill and are not on the map: {', '.join(map(str, empty))}")
    if len(ok) < 5:
        sys.exit("Fewer than 5 clusters with usable skills: nothing to map.")
    S = np.clip(U[ok] @ U[ok].T, 0, 1)
    D = 1 - S
    np.fill_diagonal(D, 0)
    xy = project(D, a.method, a.seed)
    k_n = min(NEIGHBOURS, len(ok) - 1)
    near, near2 = nearest(D, k_n), nearest(np.linalg.norm(xy[:, None] - xy[None], axis=2), k_n)
    kept_nb = float(np.mean([len(set(p) & set(q)) / k_n for p, q in zip(near, near2)]))

    # ---- test on the full profiles
    size = np.array([len(members[k]) for k in ok])
    n_tag = np.array([y[members[k]].sum() for k in ok])
    share = np.array([(w[members[k]] * y[members[k]]).sum() / w[members[k]].sum() for k in ok])
    board_share = float((w * y).sum() / w.sum())
    rng = np.random.default_rng(a.seed)
    groups = [(c, (share > c * board_share) & (n_tag >= FEW_TAGGED)) for c in CUTS]
    rest = [m[~y[m]] for m in (members[k] for k in ok)]
    U2 = profiles(rest, kept, base, len(items))[2]
    use = np.array([len(m) >= MIN_UNTAGGED for m in rest]) & U2.any(axis=1)
    S2 = np.clip(U2[use] @ U2[use].T, 0, 1)
    tests = [("all postings", c, grouping_test(S, g, size, rng)) for c, g in groups]
    tests += [("untagged postings only", c, grouping_test(S2, g[use], np.array([len(m) for m in rest])[use], rng)) for c, g in groups]
    in_group = groups[0][1]

    # ---- one record per cluster
    titles = {}
    for k, c in enumerate(clusters):
        count = Counter((ttl.get(ids[j]) or rows[j]["item"].get("title") or "").strip() for j in members[k])
        count.pop("", None)
        titles[c] = [t for t, _ in count.most_common(3)] or ["(no title)"]
    recs = []
    for n, k in enumerate(ok):
        m, c = members[k], clusters[k]
        top = [s for s in np.argsort(-X[k], kind="stable")[:8] if X[k, s] > 0]
        recs.append({"cluster": c, "title": titles[c][0], "titles": " / ".join(titles[c]), "taken": len(m), "tagged": int(y[m].sum()),
                     "share": float(share[n]), "in_test_group": int(in_group[n]), "neighbours_outside_group": int((~in_group[near[n]]).sum()), "top_channel": Counter(chan[ids[j]] for j in m if y[j]).most_common(1)[0][0] if y[m].any() else "",
                     "x": float(xy[n, 0]), "y": float(xy[n, 1]),
                     "top_skills": "; ".join(f"{label(items[s])} ({P[k, s]:.0%})" for s in top),
                     "closest": "; ".join(f"{clusters[ok[q]]} {short(titles[clusters[ok[q]]][0], 40)} ({S[n, q]:.2f})" for q in near[n][:5])})

    # ---- output
    tag = f"{a.board}_{b['input']}{b['end']}" + ("" if a.min_intensity == "low" else f"_int{a.min_intensity}") + ("" if a.method == "umap" else "_tsne") + ("" if a.seed == 1 else f"_seed{a.seed}")
    what = "" if a.min_intensity == "low" else f" ({a.min_intensity} intensity or higher)"
    title = f"{b['name']}: occupation clusters placed by similarity of skills"
    sub = f"{len(recs)} clusters, coloured by share of tagged postings{what}. Whole board: {board_share:.1%}. Close = similar skills; the axes have no meaning."
    png, page, table, report = f"docs/fig/skill_map_{tag}.png", f"docs/skill_map_{tag}.html", f"data/cluster/skill_map_{tag}.csv", f"docs/skill_map_{tag}.md"
    for p in (png, page, table, report):
        Path(p).parent.mkdir(parents=True, exist_ok=True)
    shown, skipped = draw_png(png, recs, title, sub, a.label_top)
    if skipped:
        notes.append(f"NOTE: {skipped} of the {shown + skipped} clusters to be named had no room on the figure; they are in the table below and in the html.")
    draw_html(page, recs, title, sub)
    with open(table, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(recs[0]))
        wr.writeheader()
        wr.writerows(sorted(recs, key=lambda r: -r["share"]))
    pct = lambda s: f"{label(s)} ({df[s] / len(ids):.1%})"
    lst = lambda z: "; ".join(pct(s) for s in sorted(z, key=lambda s: -df[s])) or "none"
    few = sum(0 < r["tagged"] < FEW_TAGGED for r in recs)
    md = [f"# Skill map: {b['name']}, input {b['input']}, clusters of the {b['source']}", "", *[x + "\n" for x in notes],
          f"{len(rows):,} postings, {len(clusters)} clusters ({(cl == -1).mean():.1%} of the postings are noise and left out). Skills: {skills_p}. Layout: {a.method}, seed {a.seed}.", "",
          f"- Tagged share of the whole board{what}: {board_share:.1%}",
          f"- Clusters with {FEW_TAGGED} or more tagged postings: {sum(r['tagged'] >= FEW_TAGGED for r in recs)}; with 1 to {FEW_TAGGED - 1}: {few}; with none: {sum(r['tagged'] == 0 for r in recs)}",
          f"- Neighbours kept: {kept_nb:.0%} of the {k_n} clusters closest in skills are also among the {k_n} closest on the map (chance: {k_n / (len(ok) - 1):.0%})",
          f"- Skills used: {len(items)} of {len(df)}. Left out: {len(df) - len(usual)} in fewer than {MIN_POSTINGS} postings, {len(named)} by name", "",
          f"**Language skills and named false matches left out (share of all postings):** {lst(named)}", "",
          f"**Most frequent skills still used.** If one of them is not a duty or a skill, rerun with --drop and its label: {lst(sorted(items, key=lambda s: -df[s])[:30])}", "",
          *test_report(tests, board_share, k_n),
          f"## Clusters with the highest tagged share ({FEW_TAGGED} or more tagged postings)", "",
          f"| cluster | top titles | tagged / taken | tagged share | top channel | most distinctive skills | closest clusters in skills (cosine) | of its {k_n} closest, outside the test group |", "|" + "---|" * 8]
    cell = lambda t: t.replace("|", "/")
    md += [f"| {r['cluster']} | {cell(r['titles'])[:90]} | {r['tagged']}/{r['taken']} | {r['share']:.1%} | {r['top_channel']} | {cell('; '.join(r['top_skills'].split('; ')[:5]))} | {cell(r['closest'])} | {r['neighbours_outside_group']} |"
           for r in sorted(recs, key=lambda r: -r["share"]) if r["tagged"] >= FEW_TAGGED][:30]
    Path(report).write_text("\n".join(md) + "\n", encoding="utf-8")
    for x in notes:
        print(x)
    t = tests[0][2]
    if t:
        print(f"Test, {t['g']} clusters above the board's tagged share: similarity {t['sim']:.3f} against {t['sim_random']:.3f} in random sets (p {t['p_sim']:.4f}); "
              f"{t['out']:.0%} of their closest clusters are outside the group, against {t['out_random']:.0%} (p {t['p_out']:.4f})")
    print(f"{len(recs)} clusters mapped, {len(items)} skills used, neighbours kept {kept_nb:.0%}\n" + "\n".join(f"  {p}" for p in (png, page, report, table)))


if __name__ == "__main__":
    main()
