"""
Month 4, step 3: quarterly series, emergence, baseline change, channel mix and regional HHI for every cluster.

Reads the clusters of script 92 (labels_<board>_<input>.jsonl), the corpus with day weights, the Month 3 tags and the
NUTS-2 mapping of script 96. A posting stands for (day total / postings taken that day) postings of its day
(duplicates removed, corpus_io.load_corpus). Noise (label -1) is kept as its own row.

Per cluster and quarter (data/cluster/series_<board>_<input>.csv)
    share            weighted share of all postings of the quarter, with two 95% intervals:
                     A = postings redrawn inside each day (independent postings), C = whole ISO weeks redrawn.
                     Report C when judging a change; A is the narrower, optimistic interval (see the sampling check, script 94).
    weighted_sampled share x weighted postings of the sampled days
    weighted_adjusted share x weighted postings x (calendar days / sampled days): an estimate for the whole quarter, valid
                     only if the unsampled days resemble the sampled ones. Edge quarters use the days between the first
                     and last collected day. Every period with at least --min-days (default 1) sampled day is used; the sampled days are printed next to each period.

Emergence (docs/emergence_<board>_<input>.md)
    A cluster crosses when weighted_adjusted >= --threshold (default 100 postings a quarter) or, in the share version,
    when share >= --share-threshold (default 0.001). The first --min-history usable periods (default 4 quarters, one full
    year so every season is seen once) are a baseline: a first crossing there is "present from the start", not new, and only a
    cluster not at or above the line in any earlier period can be new later. Occupation Emergence Rate = clusters newly
    crossing per quarter, next to the number of active clusters. Summary column new_share = 1 for clusters whose first
    share crossing is a new one in this sense.
    No interval is used to assess emergence: a crossing is judged on the point estimate of the share against the line. Clusters
    that were at or above the line earlier, dipped, and came back are listed apart as "returning after a dip" (not new).
    Joint dips: per quarter, the clusters that were at or above the line in an earlier quarter and are below it now. When
    at least --dip-min of them (and --dip-share of those clusters) drop in the same quarter, the report flags the quarter: a common
    cause (a thin quarter, one source missing) is more likely than separate occupations declining.

Baseline (--event NAME=YYYY-MM-DD): share in the --window-days days before the event day (default 90) against the same
number of days from it on, difference and ratio, with a 95% interval for the difference from resampling ISO weeks inside each
period. --window-days 0 uses the whole board on each side.

Channel mix: weighted share of the cluster's postings carrying a Month 3 flag, and its largest channel.
Template check: share of the cluster's taken postings in its largest group of postings with the same first 80
description characters (same-text ads). It is reported, not used to exclude clusters.

Regional HHI (data/cluster/hhi_<board>_<input>.csv): sum of squared weighted regional shares over postings placed in a
NUTS-2 region; unplaced postings (vague, outside, unmatched) are left out and their weighted share is reported. Normalised
HHI = (HHI - 1/R) / (1 - 1/R), R = regions of the country (SE 8, FR 22, DE 38 in the NUTS 2021 files). Compare clusters within a
board, not across boards. The number of placed postings is shown next to each HHI; no reliability cut-off is applied.

Tagged share inside each cluster over time (--tag-trend; a separate mode that writes only its own files and then stops)
    share = weighted tagged postings of the cluster / all weighted postings of the cluster, per period. The denominator is the
    cluster, not the board. Slope = weighted slope of that share on time over the ISO weeks in which the cluster has postings, in
    points per year; p (one-sided, rise) shuffles whole weeks; q = Benjamini-Hochberg over the clusters tested. No event and no
    minimum number of postings. Any intensity and medium or high are both given, whatever --min-intensity says. Each rise is
    repeated without the most repeated ad among the tagged postings and, with --tag-employer REGEX, without that employer.
    Output: docs/tagtrend_<tag>.md, data/cluster/tagtrend_<tag>.csv, data/cluster/tagtrend_series_<tag>.csv

Run (project root, venv active), jobbland example:
    python -m diagnostics.93_cluster_series --board jobbland --country SE --input A --event AccelerateEU=2026-04-22 --corpus data/raw/corpus_jobbland.se_2024-01_2024-12.jsonl data/raw/corpus_jobbland.se_2025-01_2025-12.jsonl data/raw/corpus_jobbland.se_2026-01_2026-08.jsonl data/raw/corpus_jobbland.se_2026-09_2026-09.jsonl --tags data/tagged/tags_v12_jobbland.final.post.jsonl

List the ads of some clusters (--list-ads 92 317; also a separate mode)
    Every ad of the clusters, tagged ones first, with the evidence the tagging gave. Output: docs/ads_<board>_<input>_<clusters>.md and data/cluster/ads_*.csv

New clustering (27 December 2026): --labels and --titles take the new files, --out and --docs send every output to folders of their own. Without --out and
--docs the files go to data/cluster and docs, as before. 93_run_v3.sh runs the three boards on the clusters of recluster_v3.
"""

import argparse
import csv
import json
import re
import tempfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

import numpy as np

try:
    from diagnostics.corpus_io import load_corpus
except ImportError:
    from corpus_io import load_corpus

CH = ["reshoring", "defense", "critical materials", "energy security", "trade compliance", "diversification"]
REGIONS = {"SE": 8, "FR": 22, "DE": 38}


INT_RANK = {"low": 0, "medium": 1, "high": 2}

def load_all(paths):
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8") as tmp:
        for p in paths:
            for line in open(p, encoding="utf-8"):
                if line.strip():
                    tmp.write(line.rstrip("\n") + "\n")
        name = tmp.name
    try:
        return load_corpus(name)
    finally:
        Path(name).unlink()


PERIOD = ["quarter"]


def quarter(day):
    """Period label of a day: quarter (2025-Q4) or, with --period month, month (2025-12). The name is kept for brevity."""
    y, m, _ = day.split("-")
    if PERIOD[0] == "month":
        return f"{y}-{m}"
    return f"{y}-Q{(int(m) - 1) // 3 + 1}"


def qbounds(q):
    if "-Q" not in q:
        y, m = int(q[:4]), int(q[5:7])
        b = date(y + (m == 12), 1 if m == 12 else m + 1, 1)
        return date(y, m, 1), date.fromordinal(b.toordinal() - 1)
    y, n = int(q[:4]), int(q[-1])
    a = date(y, 3 * n - 2, 1)
    b = date(y + (n == 4), 1 if n == 4 else 3 * n + 1, 1)
    return a, date.fromordinal(b.toordinal() - 1)


def week(day):
    y, w, _ = date.fromisoformat(day).isocalendar()
    return f"{y}-W{w:02d}"


def q95(a, axis=0):
    return np.quantile(a, [0.025, 0.975], axis=axis)


def rise(wk, w, y, rng, n_perm):
    """Weighted slope of the tagged share on time (points per year) and the one-sided p of a rise, shuffling whole weeks."""
    t, ix = np.unique(wk, return_inverse=True)
    if len(t) < 3 or y.sum() == 0:
        return float("nan"), float("nan")
    n = np.bincount(ix, weights=w)
    e = np.bincount(ix, weights=w * y) - n * (w * y).sum() / w.sum()    # tagged weight above the cluster's overall share
    x = (t - t.mean()) / 365.25

    def slope(X):
        c = X - (X @ n)[:, None] / n.sum()
        return (c @ e) / (c ** 2 @ n)
    obs = slope(x[None, :])[0]
    sh = slope(rng.permuted(np.tile(x, (n_perm, 1)), axis=1))
    return 100 * obs, (1 + (sh >= obs - 1e-12).sum()) / (n_perm + 1)


def bh(p):
    """Benjamini-Hochberg values; missing p stay missing."""
    p = np.asarray(p, float)
    q = np.full(len(p), np.nan)
    ok = np.where(~np.isnan(p))[0]
    if len(ok):
        o = ok[np.argsort(p[ok])]
        v = p[o] * len(o) / np.arange(1, len(o) + 1)
        q[o] = np.minimum(np.minimum.accumulate(v[::-1])[::-1], 1)
    return q


def tag_trend(a, rows, ids, cl, w, ttl, dup, unl):
    """Tagged share inside each cluster over time (see the module text)."""
    rng = np.random.default_rng(a.seed)
    tagged = {}
    for p in a.tags:
        for l in open(p, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                if r.get("ok") and r.get("channel") in CH:
                    tagged[str(r["posting_id"])] = (r["channel"], r.get("intensity") or "low")
    wk = np.array([(lambda d: d.toordinal() - d.weekday())(date.fromisoformat(r["day"])) for r in rows])
    per = np.array([quarter(r["day"]) for r in rows])
    ps = sorted(set(per))
    desc = [r["item"].get("description") or "" for r in rows]
    ad = np.array([re.sub(r"\W+", " ", d[:80].lower()).strip() or f"__none_{j}" for j, d in enumerate(desc)])
    emp = np.array([bool(a.tag_employer and re.search(a.tag_employer, d[:1500], re.I)) for d in desc])
    ys = {"any": np.array([i in tagged for i in ids], float),
          "medium": np.array([i in tagged and tagged[i][1] in ("medium", "high") for i in ids], float)}
    y = ys["any"]
    chan = np.array([tagged[i][0] if i in tagged else "" for i in ids])
    n = max(1, min(a.growth_window or a.min_history, len(ps) // 2))
    early, late = np.isin(per, ps[:n]), np.isin(per, ps[-n:])
    share = lambda m, v: float((w[m] * v[m]).sum() / w[m].sum()) if m.any() else float("nan")

    out, ser = [], {}
    for c in ["ALL"] + sorted(set(cl.tolist())):
        m = np.ones(len(rows), bool) if c == "ALL" else cl == c
        t = m & (y > 0)
        r = {"cluster": c, "taken": int(m.sum()), "tagged_any": int(t.sum()), "tagged_medium": int(ys["medium"][m].sum()),
             "top_channel": Counter(chan[t].tolist()).most_common(1)[0][0] if t.any() else "",
             "taken_early": int((m & early).sum()), "tagged_early": int((t & early).sum()),
             "taken_late": int((m & late).sum()), "tagged_late": int((t & late).sum())}
        for k, v in ys.items():
            r[f"early_{k}"], r[f"late_{k}"] = share(m & early, v), share(m & late, v)
            r[f"slope_{k}"], r[f"p_{k}"] = rise(wk[m], w[m], v[m], rng, a.tag_perm)
        for k in ("top_ad", "employer"):
            r[f"{k}_share_of_tagged"] = r[f"p_without_{k}"] = float("nan")
        if t.any():
            g, k = Counter(ad[t].tolist()).most_common(1)[0]
            r["top_ad_share_of_tagged"] = k / int(t.sum())
            tests = [("top_ad", ad == g)]
            if a.tag_employer:
                r["employer_share_of_tagged"] = float(emp[t].mean())
                tests.append(("employer", emp))
            for k, drop in tests:
                z = m & ~drop
                if r["slope_any"] > 0 and z.any():
                    r[f"p_without_{k}"] = rise(wk[z], w[z], y[z], rng, a.tag_perm)[1]
        r["titles"] = "whole board" if c == "ALL" else " / ".join(x for x, _ in Counter(ttl.get(ids[j]) or rows[j]["item"].get("title") or "" for j in np.where(m)[0]).most_common(3))
        out.append(r)
        for q in ps:
            z = m & (per == q)
            ser[c, q] = {"cluster": c, "period": q, "taken": int(z.sum()), "tagged_any": int(y[z].sum()), "tagged_medium": int(ys["medium"][z].sum()),
                         "share_any": share(z, y), "share_medium": share(z, ys["medium"])}
    real = [r for r in out if r["cluster"] != "ALL" and r["cluster"] >= 0]
    for k in ys:
        for r, q in zip(real, bh([r[f"p_{k}"] for r in real])):
            s = r[f"slope_{k}"]
            r[f"q_{k}"] = q
            r[f"status_{k}"] = ("no tagged posting" if r[f"tagged_{k}"] == 0 else "too few weeks" if s != s else "not rising" if s <= 0
                                else "clear" if q <= 0.10 else "suggestive" if r[f"p_{k}"] < 0.05 else "up")
    tag = f"{a.board}_{a.input}" + ("" if a.weight_mode == "page" else f"_w{a.weight_mode}") + ("" if a.period == "quarter" else "_month") + ("" if a.d_from == "0000-00-00" and a.d_to == "9999-99-99" else f"_{a.d_from}_{a.d_to}")
    Path(a.docs).mkdir(parents=True, exist_ok=True)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    for fn, data, keys in ((f"{a.out}/tagtrend_{tag}.csv", out, list(real[0])), (f"{a.out}/tagtrend_series_{tag}.csv", list(ser.values()), list(ser["ALL", ps[0]]))):
        with open(fn, "w", newline="", encoding="utf-8") as f:
            wr = csv.DictWriter(f, fieldnames=keys, restval="")
            wr.writeheader()
            wr.writerows(data)

    pc = lambda v: "-" if v != v else f"{v:.1%}"
    pv = lambda v: "-" if v != v else f"{v:.4f}"
    ns = sum(r["p_any"] == r["p_any"] for r in real)
    md = [f"# Tagged share inside each cluster over time: {a.board}, input {a.input}", "",
          f"{len(rows):,} postings after {dup:,} duplicates; {len(real)} clusters; {unl} postings without a label. Early = {ps[0]} to {ps[n - 1]}, late = {ps[-n]} to {ps[-1]}, pooled. No minimum number of postings.", "",
          "## How many clusters rise", "", "| status | any intensity | medium or high only |", "|---|---|---|"]
    md += [f"| {s} | {sum(r['status_any'] == s for r in real)} | {sum(r['status_medium'] == s for r in real)} |"
           for s in ("clear", "suggestive", "up", "not rising", "too few weeks", "no tagged posting")]
    md += ["", "Clear = q at most 0.10. Suggestive = p below 0.05 but q above 0.10. Up = positive slope, not distinguishable from chance. "
           f"{ns} clusters are tested, so about {0.05 * ns:.0f} would have p below 0.05 by chance; {sum(r['p_any'] < 0.05 for r in real)} do.", "",
           "## Whole board and noise, for comparison", "", "| | tagged / taken | early | late | points per year | p |", "|---|---|---|---|---|---|"]
    md += [f"| {'whole board' if r['cluster'] == 'ALL' else 'noise'} | {r['tagged_any']}/{r['taken']} | {pc(r['early_any'])} | {pc(r['late_any'])} | {r['slope_any']:+.1f} | {pv(r['p_any'])} |"
           for r in out if r["cluster"] in ("ALL", -1)]
    up = sorted((r for r in real if r["slope_any"] > 0), key=lambda r: (r["p_any"], -r["tagged_any"]))
    md += ["", "## Clusters with a rising tagged share (any intensity), smallest p first", "",
           "| cluster | top titles | tagged / taken | top channel | early | late | points per year | p | q | status | medium or high: p, status | without top ad: p (its share of tagged) | without employer: p (its share of tagged) |",
           "|" + "---|" * 13]
    md += [f"| {r['cluster']} | {r['titles'].replace('|', '/')[:90]} | {r['tagged_any']}/{r['taken']} | {r['top_channel']} | {pc(r['early_any'])} ({r['tagged_early']}/{r['taken_early']}) | "
           f"{pc(r['late_any'])} ({r['tagged_late']}/{r['taken_late']}) | {r['slope_any']:+.1f} | {pv(r['p_any'])} | {pv(r['q_any'])} | {r['status_any']} | {pv(r['p_medium'])}, {r['status_medium']} | "
           f"{pv(r['p_without_top_ad'])} ({pc(r['top_ad_share_of_tagged'])}) | {pv(r['p_without_employer'])} ({pc(r['employer_share_of_tagged'])}) |" for r in up]
    md += ["", "## Series of the clear and suggestive clusters: tagged / taken (weighted share)", "",
           "| cluster | " + " | ".join(ps) + " |", "|" + "---|" * (len(ps) + 1)]
    for c in ["ALL"] + [r["cluster"] for r in up if r["status_any"] in ("clear", "suggestive")]:
        md.append(f"| {'whole board' if c == 'ALL' else c} | " + " | ".join(f"{ser[c, q]['tagged_any']}/{ser[c, q]['taken']} ({pc(ser[c, q]['share_any'])})" for q in ps) + " |")
    md += ["", "## Reading notes", "",
           "- Counts are postings taken and shares are weighted, so a share can differ from the ratio of the counts.",
           "- A rise here does not say that the cluster gains share of the board; that is the growth section of docs/emergence_*.md.",
           "- If the tagged share of the whole board rises as much, the rise is not specific to the cluster.",
           "- A rise that disappears without the top ad or without the employer is a posting wave of one source.",
           "- A cluster with few tagged postings can only show a very large rise: 'up' or 'not rising' there means not detectable, not absent."]
    Path(f"{a.docs}/tagtrend_{tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{a.docs}/tagtrend_{tag}.md written: {sum(r['status_any'] == 'clear' for r in real)} clear, {sum(r['status_any'] == 'suggestive' for r in real)} suggestive, of {len(real)} clusters")


def list_ads(a, rows, ids, cl, ttl):
    """Every ad of the clusters in --list-ads, tagged ones first (see the module text)."""
    tagged = {}
    for p in a.tags or []:
        for l in open(p, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                if r.get("ok") and r.get("channel") in CH:
                    tagged[str(r["posting_id"])] = r
    one = lambda t: re.sub(r"\s+", " ", str(t or "")).strip()
    Path(a.docs).mkdir(parents=True, exist_ok=True)
    Path(a.out).mkdir(parents=True, exist_ok=True)
    name = f"ads_{a.board}_{a.input}_" + "_".join(map(str, a.list_ads))
    md, out = [f"# Job ads per cluster: {a.board}, input {a.input}", "", "Tagged ads first, then by date. Title used = the cleaned and translated title that was clustered."], []
    for c in a.list_ads:
        js = sorted(np.where(cl == c)[0], key=lambda j: (ids[j] not in tagged, rows[j]["day"], ids[j]))
        if not js:
            print(f"WARNING: cluster {c} has no ads. Check the number and the labels file.")
        n = sum(ids[j] in tagged for j in js)
        md += ["", f"## Cluster {c}: {len(js)} ads, {n} tagged", "", "| date | title in the ad | title used | tag | intensity | evidence | id |", "|" + "---|" * 7]
        for j in js:
            it, t = rows[j]["item"], tagged.get(ids[j], {})
            ch, lv = t.get("channel") or "", (t.get("intensity") or "low") if t else ""
            row = [rows[j]["day"], one(it.get("title")), one(ttl.get(ids[j])), ch, lv, one(t.get("evidence")), ids[j]]
            md.append("| " + " | ".join(x.replace("|", "/")[:200] for x in row) + " |")
            out.append({"cluster": c, "date": row[0], "title": row[1], "title_used": row[2], "tag": ch, "intensity": lv, "evidence": row[5],
                        "terms": "; ".join(t.get("terms") or []), "id": ids[j], "description": one(it.get("description"))[:1500]})
        print(f"cluster {c}: {len(js)} ads, {n} tagged")
    Path(f"{a.docs}/{name}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    with open(f"{a.out}/{name}.csv", "w", newline="", encoding="utf-8-sig") as f:
        wr = csv.DictWriter(f, fieldnames=["cluster", "date", "title", "title_used", "tag", "intensity", "evidence", "terms", "id", "description"])
        wr.writeheader()
        wr.writerows(out)
    print(f"written: {a.docs}/{name}.md and {a.out}/{name}.csv")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True)
    ap.add_argument("--country", required=True, choices=list(REGIONS))
    ap.add_argument("--input", default="A", help="clustering input of script 92: A, D, Dv2 ...")
    ap.add_argument("--corpus", nargs="+", required=True)
    ap.add_argument("--labels", help="default data/cluster/labels_<board>_<input>.jsonl")
    ap.add_argument("--out", default="data/cluster", help="folder for the csv files; use another one for a new clustering, so that earlier results stay as they are")
    ap.add_argument("--docs", default="docs", help="folder for the reports (emergence_*.md, tagtrend_*.md)")
    ap.add_argument("--tags", nargs="+")
    ap.add_argument("--min-intensity", choices=["low", "medium", "high"], default="low",
                    help="count a posting as flagged only at this intensity or higher (low = every tag, the default; medium = duties in or supporting the sector, company text alone excluded)")
    ap.add_argument("--weight-mode", choices=["ht", "log", "cap", "page"], default="page",
                    help="page = design weights (default, main estimator): every posting of a day weighs ceil(day total / page size), the inverse of its inclusion probability; ht = day-calibrated weights (day total / postings taken), the lower-variance alternative, files get the suffix _wht; log = log(1+w) scaled to (0,1] and cap = weights cut at --cap-pct; both are sensitivity checks of the shares (the weighted-postings counts and the count threshold lose their meaning); page = every posting of a day weighs ceil(day total / --page-size), the inverse of its chance of being on the randomly drawn page (a short last page then no longer counts as more postings than it holds); the denominator stays the day total")
    ap.add_argument("--page-size", type=int, default=100, help="--weight-mode page: postings per page of script 52 (default 100; use the --per-day / --pages-per-day setting of the download)")
    ap.add_argument("--cap-pct", type=float, default=95.0, help="percentile at which --weight-mode cap cuts the weights")
    ap.add_argument("--nuts")
    ap.add_argument("--titles")
    ap.add_argument("--event")
    ap.add_argument("--period", choices=["quarter", "month"], default="quarter")
    ap.add_argument("--from", dest="d_from", default="0000-00-00", help="first day used (YYYY-MM-DD): restrict to one coverage regime")
    ap.add_argument("--to", dest="d_to", default="9999-99-99", help="last day used")
    ap.add_argument("--window-days", type=int, default=90, help="days before and from the event used for the baseline (0 = whole board)")
    ap.add_argument("--threshold", type=float, default=None, help="weighted postings per period; default 100 a quarter, 33.3 a month")
    ap.add_argument("--share-threshold", type=float, default=0.001)
    ap.add_argument("--min-days", type=int, default=None, help="sampled days a period needs to be used; default 1 (any period with data). The days are reported in the coverage table instead of a cut-off")
    ap.add_argument("--new-rule", choices=["all", "previous"], default="all",
                    help="all = clearly new only if wholly below the threshold in every earlier usable quarter (default); previous = only the previous quarter (old rule, counts returns after a dip as new)")
    ap.add_argument("--boot", type=int, default=1000, help="bootstrap draws (1,000 or more for percentile intervals)")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--min-history", type=int, default=None,
                    help="usable periods that must precede a period before a crossing in it counts as new; the first periods are a baseline "
                         "(crossings there are not new, clusters above the line are present from the start). Default 4 quarters (one year, so every "
                         "season is seen once) or 12 months. 1 gives the old rule (only the first usable period is baseline)")
    ap.add_argument("--growth-window", type=int, default=None,
                    help="growth of clusters present from the start: share in the first N usable periods against the last N, pooled, each with interval A and C "
                         "(weeks redrawn). Default = --min-history, reduced to half the usable periods when there are fewer than 2N. No minimum count of postings; "
                         "a change is clear only when both intervals separate. Separate from the emergence and event analyses")
    ap.add_argument("--growth-weight", choices=["quarters", "pooled"], default="quarters",
                    help="growth windows: 'quarters' (default) = the share of each quarter, then the plain average of those shares, so every quarter weighs the same and "
                         "a window of consecutive quarters holds all seasons equally; 'pooled' = all postings of the window together (busy quarters dominate)")
    ap.add_argument("--tag-trend", action="store_true", help="only follow the tagged share inside each cluster over time, write docs/tagtrend_* and data/cluster/tagtrend_*, and stop; no other file is written")
    ap.add_argument("--tag-employer", default="", help="--tag-trend: regular expression of an employer (first 1,500 description characters, case ignored); each rise is repeated without its postings")
    ap.add_argument("--tag-perm", type=int, default=5000, help="--tag-trend: shuffles of the weeks per cluster")
    ap.add_argument("--list-ads", nargs="+", type=int, metavar="CLUSTER", help="only list every ad of these clusters (title, date, tag, evidence, description), write docs/ads_* and data/cluster/ads_*, and stop; no other file is written")
    a = ap.parse_args()
    if a.tag_trend and not a.tags:
        ap.error("--tag-trend needs --tags")
    PERIOD[0] = a.period
    if a.threshold is None:
        a.threshold = 100 if a.period == "quarter" else 100 / 3
    if a.min_days is None:
        a.min_days = 1
    if a.min_history is None:
        a.min_history = 4 if a.period == "quarter" else 12
    a.min_history = max(a.min_history, 1)
    rng = np.random.default_rng(a.seed)
    labels_p = a.labels or f"data/cluster/labels_{a.board}_{a.input}.jsonl"
    nuts_p = a.nuts or f"data/tagged/nuts2_{a.board}.jsonl"
    titles_p = a.titles or f"data/tagged/titles_{a.board}.jsonl"

    rows, dup = load_all(a.corpus)
    rows = [r for r in rows if a.d_from <= r["day"] <= a.d_to]
    lab = {}
    for l in open(labels_p, encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            lab[str(r["id"])] = int(r["cluster"])
    flag = {}
    if a.tags:
        for p in a.tags:
            for l in open(p, encoding="utf-8"):
                if l.strip():
                    r = json.loads(l)
                    if r.get("ok") and r.get("channel") in CH and INT_RANK.get(r.get("intensity") or "low", 0) >= INT_RANK[a.min_intensity]:
                        flag[str(r["posting_id"])] = r["channel"]
    reg = {}
    if not Path(nuts_p).exists():
        print(f"NOTE: {nuts_p} not found, so every posting counts as unplaced and HHI stays empty. Run script 96 for this board first.")
    if Path(nuts_p).exists():
        for l in open(nuts_p, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                reg[str(r["id"])] = r["nuts2"]
    ttl, notitle = {}, set()
    if Path(titles_p).exists():
        for l in open(titles_p, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                ttl[str(r["id"])] = r.get("title_clean") or r.get("title") or ""
                if not r.get("has_title", True):
                    notitle.add(str(r["id"]))

    ids = [str(r["item"]["id"]) for r in rows]
    unl = sum(i not in lab for i in ids)
    if unl > 0.01 * len(ids):
        print(f"WARNING: {unl:,} of {len(ids):,} postings have no cluster label. The labels file may belong to another run.")
    cl = np.array([lab.get(i, -2) for i in ids])
    days = sorted({r["day"] for r in rows})
    di = {d: i for i, d in enumerate(days)}
    D = len(days)
    dix = np.array([di[r["day"]] for r in rows])
    w = np.array([r["w"] for r in rows])
    if a.weight_mode == "log":
        w0 = w.sum()
        w = np.log1p(w)
        w = w * w0 / w.sum()
    elif a.weight_mode == "cap":
        w0 = w.sum()
        w = np.minimum(w, np.percentile(w, a.cap_pct))
        w = w * w0 / w.sum()
    n_d = np.bincount(dix, minlength=D).astype(float)
    W_d = np.bincount(dix, weights=w, minlength=D)
    if a.weight_mode == "page":
        unit_d = np.maximum(1.0, np.ceil(W_d / a.page_size - 1e-9))
        w = unit_d[dix]
    else:
        unit_d = W_d / n_d
    if a.list_ads:
        list_ads(a, rows, ids, cl, ttl)
        return
    if a.tag_trend:
        tag_trend(a, rows, ids, cl, w, ttl, dup, unl)
        return
    qs = sorted({quarter(d) for d in days})
    qix_day = np.array([qs.index(quarter(d)) for d in days])
    clusters = sorted(set(cl.tolist()))
    K = len(clusters)
    kmap = {c: i for i, c in enumerate(clusters)}
    kix = np.array([kmap[c] for c in cl])
    C = np.zeros((K, D))
    np.add.at(C, (kix, dix), 1)
    first_day, last_day = date.fromisoformat(days[0]), date.fromisoformat(days[-1])

    # ---- series per cluster and quarter
    series, qinfo = [], {}
    for qi, q in enumerate(qs):
        idx = np.where(qix_day == qi)[0]
        a0, b0 = qbounds(q)
        cal = (min(b0, last_day) - max(a0, first_day)).days + 1
        pop = W_d[idx].sum()
        adj = cal / len(idx)
        full = len(idx) >= a.min_days
        qinfo[q] = {"days": len(idx), "cal": cal, "pop": pop, "adj": adj, "full": full}
        wk = np.array([week(days[i]) for i in idx])
        uw = sorted(set(wk))
        wmask = np.array([wk == u for u in uw])
        Wq, nq, uq = W_d[idx], n_d[idx], unit_d[idx]
        for k, c in enumerate(clusters):
            cc = C[k, idx]
            p = cc / nq
            num_d = uq * cc
            share = num_d.sum() / pop
            dr = rng.binomial(nq[None, :].astype(int), p[None, :], size=(a.boot, len(idx)))
            sA = (dr * uq).sum(1) / pop
            numw = np.array([num_d[m].sum() for m in wmask])
            denw = np.array([Wq[m].sum() for m in wmask])
            ii = rng.integers(0, len(uw), size=(a.boot, len(uw)))
            sC = numw[ii].sum(1) / denw[ii].sum(1)
            loA, hiA = q95(sA)
            loC, hiC = q95(sC)
            series.append({"cluster": c, "quarter": q, "days": len(idx), "calendar_days": cal, "taken": int(cc.sum()),
                           "share": share, "share_lo_A": loA, "share_hi_A": hiA, "share_lo_C": loC, "share_hi_C": hiC,
                           "weighted_sampled": share * pop, "weighted_adjusted": share * pop * adj,
                           "adjusted_lo_C": loC * pop * adj, "adjusted_hi_C": hiC * pop * adj, "full_quarter": int(full)})
    Path(a.out).mkdir(parents=True, exist_ok=True)
    Path(a.docs).mkdir(parents=True, exist_ok=True)
    tag = f"{a.board}_{a.input}" + ("" if a.min_intensity == "low" else f"_int{a.min_intensity}") + ("" if a.weight_mode == "page" else f"_w{a.weight_mode}") + ("" if a.period == "quarter" else "_month") + ("" if a.d_from == "0000-00-00" and a.d_to == "9999-99-99" else f"_{a.d_from}_{a.d_to}")
    with open(f"{a.out}/series_{tag}.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(series[0].keys()))
        wr.writeheader()
        wr.writerows(series)

    # ---- weekly population (coverage regimes)
    wkl = sorted({week(d) for d in days})
    with open(f"{a.out}/population_{a.board}.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["week", "sampled_days", "taken", "weighted_postings"])
        for u in wkl:
            m = np.array([week(d) == u for d in days])
            wr.writerow([u, int(m.sum()), int(n_d[m].sum()), round(float(W_d[m].sum()), 1)])

    # ---- emergence
    by = defaultdict(dict)
    for r in series:
        by[r["cluster"]][r["quarter"]] = r
    fullq = [q for q in qs if qinfo[q]["full"]]
    first_cross, first_cross_s = {}, {}
    for c in clusters:
        if c < 0:
            continue
        for q in fullq:
            r = by[c][q]
            if c not in first_cross_s and r["share"] >= a.share_threshold:
                first_cross_s[c] = q
                first_cross[c] = q          # the share line is the only line used for assessment
    emerg = []
    newlist = []     # (cluster, period index, period): first time at or above the line, after the baseline
    retlist = []     # at or above the line now, below it in the previous quarter, at or above it in an earlier one
    diplist = {}     # period -> clusters that were at or above the line earlier and are below it now
    real = [c for c in clusters if c >= 0]
    sh = lambda c, e: by[c][e]["share"]
    for qn, q in enumerate(fullq):
        act_s = sum(sh(c, q) >= a.share_threshold for c in real)
        new_s = sum(v == q and qn >= a.min_history for v in first_cross_s.values())
        n_ret = 0
        for c in real:
            if qn == 0:
                continue
            if first_cross_s.get(c) == q and qn >= a.min_history:
                newlist.append((c, qn, q))
            elif sh(c, q) >= a.share_threshold and sh(c, fullq[qn - 1]) < a.share_threshold \
                    and any(sh(c, e) >= a.share_threshold for e in fullq[:qn - 1]):
                n_ret += 1
                retlist.append((c, qn, q))
        was = [c for c in real if any(sh(c, e) >= a.share_threshold for e in fullq[:qn])]
        dips = [c for c in was if sh(c, q) < a.share_threshold] if qn > 0 else []
        diplist[q] = (dips, len(was))
        emerg.append((q, act_s, new_s, n_ret, len(dips)))

    # ---- growth of clusters present from the start (pooled windows; no minimum count)
    growth, gmeta = {}, {}
    nG = min(a.growth_window or a.min_history, len(fullq) // 2)
    if nG >= 1 and len(fullq) >= 2:
        bq, lq = fullq[:nG], fullq[-nG:]
        gap = len(fullq) - nG
        def raw(qlist):
            # share and bootstrap draws (A: postings redrawn inside each day, C: whole weeks redrawn) of every cluster over the days of qlist
            idx = np.where(np.isin(qix_day, [qs.index(q) for q in qlist]))[0]
            pop = W_d[idx].sum()
            nq, uq, Wq = n_d[idx], unit_d[idx], W_d[idx]
            wk = np.array([week(days[i]) for i in idx])
            uw = sorted(set(wk))
            wmask = np.array([wk == u for u in uw])
            denw = np.array([Wq[m].sum() for m in wmask])
            res = {}
            for k, c in enumerate(clusters):
                cc = C[k, idx]
                num_d = uq * cc
                dr = rng.binomial(nq[None, :].astype(int), (cc / nq)[None, :], size=(a.boot, len(idx)))
                sA = (dr * uq).sum(1) / pop
                numw = np.array([num_d[m].sum() for m in wmask])
                ii = rng.integers(0, len(uw), size=(a.boot, len(uw)))
                sC = numw[ii].sum(1) / denw[ii].sum(1)
                res[c] = (num_d.sum() / pop, sA, sC, int(cc.sum()))
            return res

        def win(qlist):
            # pooled: all days of the window together (busy quarters weigh more). quarters: the share of each quarter, then their plain average
            # (every quarter weighs the same, so a window of consecutive quarters holds every season equally); the quarters are redrawn independently
            parts = [raw(qlist)] if a.growth_weight == "pooled" else [raw([q]) for q in qlist]
            res = {}
            for c in parts[0]:
                sh = float(np.mean([p[c][0] for p in parts]))
                sA = np.mean([p[c][1] for p in parts], axis=0)
                sC = np.mean([p[c][2] for p in parts], axis=0)
                loA, hiA = q95(sA)
                loC, hiC = q95(sC)
                res[c] = {"share": sh, "loA": loA, "hiA": hiA, "loC": loC, "hiC": hiC, "taken": int(sum(p[c][3] for p in parts))}
            return res
        wb, wl = win(bq), win(lq)
        present = set(c for c, q in first_cross_s.items() if q in fullq[:a.min_history])
        for c in clusters:
            if c < 0:
                continue
            x, y = wb[c], wl[c]
            rate = ((y["share"] / x["share"]) ** (1.0 / gap) - 1) if x["share"] > 0 and gap > 0 else None
            up = y["loC"] > x["hiC"] and y["loA"] > x["hiA"]
            dn = y["hiC"] < x["loC"] and y["hiA"] < x["loA"]
            growth[c] = {"growth_in_scope": int(c in present), "share_base": x["share"], "base_lo_C": x["loC"], "base_hi_C": x["hiC"],
                         "taken_base": x["taken"], "share_last": y["share"], "last_lo_C": y["loC"], "last_hi_C": y["hiC"], "taken_last": y["taken"],
                         "growth_rate": rate, "growth_dir": ("up_from_zero" if x["taken"] == 0 else "up") if up else (("down_to_zero" if y["taken"] == 0 else "down") if dn else "")}
        gmeta = {"n": nG, "bq": bq, "lq": lq, "gap": gap, "present": len(present)}
        with open(f"{a.out}/growth_{tag}.csv", "w", newline="", encoding="utf-8") as f:
            wr = csv.DictWriter(f, fieldnames=["cluster"] + list(next(iter(growth.values())).keys()))
            wr.writeheader()
            for c, g in growth.items():
                wr.writerow({"cluster": c, **g})

    # ---- baseline
    base = {}
    if a.event:
        ev_name, ev_day = a.event.split("=")
        pre_d = np.array([d < ev_day for d in days])
        ev = date.fromisoformat(ev_day)

        def inwin(d):
            if a.window_days <= 0:
                return True
            k_ = (date.fromisoformat(d) - ev).days
            return -a.window_days <= k_ <= a.window_days - 1

        keys = sorted({(week(d), d < ev_day) for d in days if inwin(d)})
        uix = {k: i for i, k in enumerate(keys)}
        U = np.zeros((D, len(keys)))
        for i, d in enumerate(days):
            if inwin(d):
                U[i, uix[(week(d), d < ev_day)]] = 1
        P = C * unit_d[None, :]
        NUM, DEN = P @ U, W_d @ U
        upre = np.array([i for i, k in enumerate(keys) if k[1]])
        upost = np.array([i for i, k in enumerate(keys) if not k[1]])
        if len(upre) and len(upost):
            ip = rng.choice(upre, size=(a.boot, len(upre)))
            iq = rng.choice(upost, size=(a.boot, len(upost)))
            sp = NUM[:, ip].sum(2) / DEN[ip].sum(1)[None, :]
            sq = NUM[:, iq].sum(2) / DEN[iq].sum(1)[None, :]
            lo, hi = q95(sq - sp, axis=1)
            pre_s = NUM[:, upre].sum(1) / DEN[upre].sum()
            post_s = NUM[:, upost].sum(1) / DEN[upost].sum()
            for k, c in enumerate(clusters):
                base[c] = (pre_s[k], post_s[k], post_s[k] - pre_s[k], post_s[k] / pre_s[k] if pre_s[k] > 0 else float("nan"), lo[k], hi[k])

    # ---- flags, templates, titles
    fl_w, ch_w = np.zeros(K), defaultdict(Counter)
    fl_n = np.zeros(K)
    tg = [Counter() for _ in range(K)]
    nt = np.zeros(K)
    tt = [Counter() for _ in range(K)]
    for j, r in enumerate(rows):
        k = kix[j]
        ch = flag.get(ids[j])
        if ch:
            fl_w[k] += w[j]
            fl_n[k] += 1
            ch_w[k][ch] += w[j]
        key = re.sub(r"\W+", " ", (r["item"].get("description") or "")[:80].lower()).strip() or f"__none_{j}"
        tg[k][key] += 1
        nt[k] += ids[j] in notitle
        if ids[j] in ttl:
            tt[k][ttl[ids[j]]] += 1
    cl_w = np.bincount(kix, weights=w, minlength=K)

    # ---- HHI
    codes = sorted({v for v in reg.values() if v})
    ri = {c: i for i, c in enumerate(codes)}
    R = max(len(codes), 1)
    qix_post = qix_day[dix]
    placed = np.array([bool(reg.get(i)) for i in ids])
    rix = np.array([ri[reg[i]] if reg.get(i) else 0 for i in ids])
    Q = len(qs)
    Wreg = np.zeros((K + 1, Q, R))
    Wall = np.zeros((K + 1, Q))
    Npl = np.zeros((K + 1, Q))
    for j in range(len(rows)):
        for kk in (kix[j], K):
            Wall[kk, qix_post[j]] += w[j]
            if placed[j]:
                Wreg[kk, qix_post[j], rix[j]] += w[j]
                Npl[kk, qix_post[j]] += 1
    Rn = REGIONS[a.country]

    def hhi_of(vec):
        t = vec.sum()
        return float((vec / t) ** 2 @ np.ones(len(vec))) if t > 0 else float("nan")

    hrows = []
    for kk in range(K + 1):
        name = "ALL" if kk == K else clusters[kk]
        for qi, q in enumerate(qs + ["all"]):
            if q == "all":
                vec, wa, npl = Wreg[kk].sum(0), Wall[kk].sum(), Npl[kk].sum()
            else:
                vec, wa, npl = Wreg[kk, qi], Wall[kk, qi], Npl[kk, qi]
            h = hhi_of(vec)
            hrows.append({"cluster": name, "quarter": q, "placed_taken": int(npl), "hhi": h,
                          "hhi_norm": (h - 1 / Rn) / (1 - 1 / Rn) if h == h else float("nan"),
                          "unplaced_share": 1 - vec.sum() / wa if wa > 0 else float("nan")})
    with open(f"{a.out}/hhi_{tag}.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(hrows[0].keys()))
        wr.writeheader()
        wr.writerows(hrows)
    hall = {r["cluster"]: r for r in hrows if r["quarter"] == "all"}

    # ---- summary
    summ = []
    for k, c in enumerate(clusters):
        rs = [by[c][q] for q in fullq]
        pk = max(rs, key=lambda r: r["weighted_adjusted"]) if rs else None
        topg = tg[k].most_common(1)[0][1] / max(sum(tg[k].values()), 1)
        topch = ch_w[k].most_common(1)[0] if ch_w[k] else ("", 0.0)
        tl_share = nt[k] / max(C[k].sum(), 1)
        summ.append({"cluster": c, "taken": int(C[k].sum()), "weighted_total": cl_w[k],
                     "peak_quarter": pk["quarter"] if pk else "", "peak_adjusted": pk["weighted_adjusted"] if pk else 0,
                     "peak_share": pk["share"] if pk else 0, "first_cross": first_cross.get(c, ""),
                     "first_cross_share": first_cross_s.get(c, ""),
                     "new_share": int(first_cross_s.get(c, "") in fullq[a.min_history:]),
                     "flagged_taken": int(fl_n[k]), "flagged_share": fl_w[k] / cl_w[k] if cl_w[k] else 0, "top_channel": topch[0],
                     "top_channel_share_of_flagged": topch[1] / fl_w[k] if fl_w[k] else 0,
                     "top_template_share": topg, "template_groups": len(tg[k]), "titleless_share": tl_share,
                     "hhi_norm": hall[c]["hhi_norm"], "unplaced_share": hall[c]["unplaced_share"],
                     "placed_taken": int(hall[c]["placed_taken"]),
                     "pre": base.get(c, [None] * 6)[0], "post": base.get(c, [None] * 6)[1],
                     "diff": base.get(c, [None] * 6)[2], "ratio": base.get(c, [None] * 6)[3],
                     "diff_lo": base.get(c, [None] * 6)[4], "diff_hi": base.get(c, [None] * 6)[5],
                     "top_titles": " | ".join(t for t, _ in tt[k].most_common(3)),
                     **{kk: growth.get(c, {}).get(kk, "") for kk in ("growth_in_scope", "growth_dir", "growth_rate", "share_base", "share_last")}})
    with open(f"{a.out}/summary_{tag}.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(summ[0].keys()))
        wr.writeheader()
        wr.writerows(summ)

    # ---- report
    nclu = sum(c >= 0 for c in clusters)
    el = sorted((s for s in summ if s["cluster"] in first_cross and s["cluster"] >= 0), key=lambda s: -s["peak_adjusted"])
    md = [f"# Cluster series: {a.board}, input {a.input}", "",
          f"{len(rows):,} postings after {dup:,} duplicates; {nclu} clusters plus noise; {unl} postings without a label. "
          f"Noise holds {summ[clusters.index(-1)]['taken'] / len(rows):.1%} of the postings." if -1 in clusters else
          f"{len(rows):,} postings after {dup:,} duplicates; {nclu} clusters.", "",
          f"Line: {a.share_threshold:.2%} of the quarter's weighted postings (the only line used to assess emergence). "
          f"No cluster is excluded. 'Same-text ads' is the share of a cluster's postings whose descriptions begin with the same 80 characters (largest group); "
          f"'inferred title' is the share of its postings whose title was inferred from the description.", "",
          "## Coverage per quarter", "", "| quarter | sampled days | calendar days | weighted postings (sampled days) | usable |", "|---|---|---|---|---|"]
    md += [f"| {q} | {v['days']} | {v['cal']} | {v['pop']:,.0f} | {'yes' if v['full'] else 'no'} |" for q, v in qinfo.items()]
    md += ["", "## Occupation Emergence Rate", "",
           "| quarter | at or above the share line | newly crossing (share) | returning after a dip | below the line now, at or above it earlier |",
           "|---|---|---|---|---|"]
    md += [f"| {q} | {xs} | {ns} | {rt} | {dp} |" for q, xs, ns, rt, dp in emerg]
    md += ["", "Every test uses the point estimate of the share against the line (no interval is used to assess emergence). Newly crossing = at or above the line for the first time, in a quarter after the baseline. "
           "Returning after a dip = at or above the line now, below it in the previous quarter, at or above it in an earlier one: not an emerging occupation. "
           "The count of weighted postings is not used to assess emergence, because it moves with the weighted population of the board (see the coverage table)."]
    if len(fullq) > a.min_history:
        base_txt = (f"The first {a.min_history} usable periods ({', '.join(fullq[:a.min_history])}) are the baseline: crossings in them are not counted as new, "
                    f"and clusters above the line then count as present from the start. A crossing counts as new from {fullq[a.min_history]} on, "
                    "and only for a cluster that was not at or above the line in any earlier period.")
    else:
        base_txt = (f"The board has {len(fullq)} usable periods, not more than the {a.min_history} that serve as baseline, so no crossing can be called new; "
                    "the counts above describe how many clusters are at the line, not how many appear.")
    md += ["", base_txt, "",
           "## Clusters that reach the share line (largest peak first)", "",
           "| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in el[:40]:
        ch = f"{s['diff']:+.2%} ({s['diff_lo']:+.2%} to {s['diff_hi']:+.2%})" if s["diff"] is not None else "-"
        md.append(f"| {s['cluster']} | {s['taken']} | {s['peak_quarter']} | {s['peak_adjusted']:,.0f} | {s['peak_share']:.2%} | {s['first_cross']} | "
                  f"{s['flagged_share']:.0%} | {s['top_channel']} {s['top_channel_share_of_flagged']:.0%} | {s['top_template_share']:.0%} | "
                  f"{s['hhi_norm']:.2f} | {s['placed_taken']} | {s['unplaced_share']:.0%} | {ch} | {s['top_titles'][:90]} |")
    sm = {x["cluster"]: x for x in summ}

    def srow(c, extra):
        x = sm[c]
        return (f"| {c} | {x['taken']} | {extra} | {x['flagged_share']:.0%} | {x['top_template_share']:.0%} | {x['titleless_share']:.0%} | "
                f"{x['top_titles'][:90]} |")

    md += ["", "## Newly crossing clusters (at or above the share line for the first time, after the baseline)", "",
           "Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.", "",
           "| cluster | taken | first crossing | flagged | same-text ads | inferred title | top titles |", "|---|---|---|---|---|---|---|"]
    seen = set()
    for c, qn, q in sorted(newlist, key=lambda t: (t[1], -sm[t[0]]["peak_adjusted"])):
        if c in seen:
            continue
        seen.add(c)
        later = [r_ for r_ in fullq[qn:] if sh(c, r_) >= a.share_threshold]
        md.append(srow(c, f"{q}; at or above the line in {len(later)} of {len(fullq) - qn} periods from then on"))
    if not seen:
        md.append("| - | | none | | | | |")
    seen_r = set()
    ret_rows = []
    for c, qn, q in sorted(retlist, key=lambda t: (t[1], -sm[t[0]]["peak_adjusted"])):
        if c in seen_r:
            continue
        seen_r.add(c)
        earlier = [e for e in fullq[:qn - 1] if sh(c, e) >= a.share_threshold]
        ret_rows.append(srow(c, f"returns {q}; at or above the line earlier in {', '.join(earlier)}"))
    if ret_rows:
        md += ["", "## Returning after a dip (not counted as new)", "",
               "At or above the line now, below it in the previous quarter, and at or above it in an earlier quarter: a gap in the series, not a new occupation.", "",
               "| cluster | taken | returns | flagged | same-text ads | inferred title | top titles |", "|---|---|---|---|---|---|---|"] + ret_rows
    if len(fullq) >= 2:
        f0, f1 = fullq[0], fullq[-1]
        rise = []
        for c in clusters:
            if c < 0:
                continue
            r0, r1 = by[c][f0], by[c][f1]
            rise.append((r1["share"] - r0["share"], c, r0, r1))
        rise.sort(key=lambda t: -t[0])
        md += ["", f"## Largest rise in share, first usable period ({f0}) to last ({f1})", "",
               "Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.", "",
               "| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | same-text ads | inferred title | top titles |", "|---|---|---|---|---|---|---|---|---|"]
        for d_, c, r0, r1 in rise[:15]:
            x = sm[c]
            md.append(f"| {c} | {x['taken']} | {r0['share']:.2%} ({r0['share_lo_C']:.2%} to {r0['share_hi_C']:.2%}) | {r1['share']:.2%} ({r1['share_lo_C']:.2%} to {r1['share_hi_C']:.2%}) | "
                      f"{'yes' if r1['share_lo_C'] > r0['share_hi_C'] else 'no'} | {x['flagged_share']:.0%} | {x['top_template_share']:.0%} | {x['titleless_share']:.0%} | "
                      f"{x['top_titles'][:80]} |")
    board_fl = float(sum(fl_w)) / float(sum(cl_w)) if sum(cl_w) else 0.0
    fl_rank = sorted((s for s in summ if s["cluster"] >= 0 and s["flagged_share"] > board_fl), key=lambda s: -s["flagged_share"])
    md += ["", f"## Clusters with a flagged share above the board's overall flagged share ({board_fl:.1%}), largest first", "",
           "| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    md += [f"| {s['cluster']} | {s['taken']} | {s['flagged_taken']} | {s['flagged_share']:.0%} | {s['top_channel']} {s['top_channel_share_of_flagged']:.0%} | "
           f"{s['peak_share']:.2%} | {s['first_cross']} | {s['top_template_share']:.0%} | {s['hhi_norm']:.2f} | {s['placed_taken']} | {s['unplaced_share']:.0%} | "
           + (f"{s['diff']:+.2%} ({s['diff_lo']:+.2%} to {s['diff_hi']:+.2%})" if s["diff"] is not None else "-") + f" | {s['top_titles'][:90]} |"
           for s in fl_rank[:25]]
    if growth:
        g_in = {c: g for c, g in growth.items() if g["growth_in_scope"]}
        ups = sorted((c for c, g in g_in.items() if g["growth_dir"] == "up"), key=lambda c: -(g_in[c]["growth_rate"] if g_in[c]["growth_rate"] is not None else 9))
        dns = sorted((c for c, g in g_in.items() if g["growth_dir"] == "down"), key=lambda c: (g_in[c]["growth_rate"] if g_in[c]["growth_rate"] is not None else -1))
        md += ["", "## Growth of clusters present from the start", "",
               f"Clusters at or above the share line in the baseline ({', '.join(fullq[:a.min_history])}): {gmeta['present']}. Share in the first {gmeta['n']} usable period(s) "
               f"({', '.join(gmeta['bq'])}) against the last {gmeta['n']} ({', '.join(gmeta['lq'])}), each {'averaged over its periods (the share of each period, then their plain average, so every period weighs the same)' if a.growth_weight == 'quarters' else 'pooled over its periods'}; the rate is the compound growth per period between the "
               f"two windows ({gmeta['gap']} period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C "
               f"(weeks redrawn) both separate. The rate is undefined when the first window has no posting. "
               f"This is separate from the emergence rate and from the event analysis.", "",
               f"Clearly up: {len(ups)}. Clearly down: {len(dns)}. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): "
               f"up from zero {sum(g['growth_dir'] == 'up_from_zero' for g in g_in.values())}, down to zero {sum(g['growth_dir'] == 'down_to_zero' for g in g_in.values())}. "
               f"Not clear: {len(g_in) - len(ups) - len(dns) - sum(g['growth_dir'] in ('up_from_zero', 'down_to_zero') for g in g_in.values())}.", ""]
        for title, lst in (("Clearly up", ups), ("Clearly down", dns)):
            if not lst:
                continue
            md += [f"### {title}", "", "| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | same-text ads | top titles |", "|---|---|---|---|---|---|---|---|---|"]
            for c in lst:
                g, x = g_in[c], sm[c]
                rt = f"{g['growth_rate']:+.0%}" if g["growth_rate"] is not None else "n/a"
                md.append(f"| {c} | {g['taken_base']} | {g['taken_last']} | {g['share_base']:.2%} ({g['base_lo_C']:.2%} to {g['base_hi_C']:.2%}) | {g['share_last']:.2%} ({g['last_lo_C']:.2%} to {g['last_hi_C']:.2%}) | "
                          f"{rt} | {x['flagged_share']:.0%} | {x['top_template_share']:.0%} | {x['top_titles'][:80]} |")
            md.append("")
    md += ["", "## Reading notes", "",
           "- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.",
           "- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.",
           "- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).",
           "- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference."]
    if a.weight_mode == "page":
        md.insert(2, f"**Design weights (main estimator).** Every posting of a day weighs ceil(day total / {a.page_size}), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.\n")
    elif a.weight_mode == "ht":
        md.insert(2, "**Day-calibrated weights (alternative).** Every posting of a day weighs day total / postings taken, so the day's weight is exactly its total. Lower variance than the design weights, but biased when the drawn page differs from the day. Read this run as the stable alternative to the design weights.\n")
    elif a.weight_mode != "ht":
        md.insert(2, f"**Weights transformed ({a.weight_mode}{'' if a.weight_mode == 'log' else f', cut at percentile {a.cap_pct:g}'}).** Read the shares and their intervals as a sensitivity check of the inverse-probability weights. The transformed weights are rescaled to the same board total as the inverse-probability weights, so counts and the threshold are in comparable units overall; but the per-day totals change, so read counts as approximate and compare shares and verdicts.\n")
    Path(f"{a.docs}/emergence_{tag}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:40]))


if __name__ == "__main__":
    main()
