"""
Script 65b: Skill Surge Index of the model-tagged channels, against one baseline per event.

Replaces script 65 for the thesis. Differences from 65:
  - only the model-tagged series (the lexicon series is left out);
  - one baseline per policy event, ending the month before the event:
        jobbland.se    CRMA          (23 May 2024)  baseline 2024-01-01 .. 2024-04-30  (thin, read with caution)
        jobbland.se    AccelerateEU  (22 Apr 2026)  baseline 2024-09-01 .. 2024-12-31
        lesjeudis.com  InvestAI      (11 Feb 2025)  baseline 2024-08-01 .. 2025-01-31
        lesjeudis.com  AIAct         ( 2 Aug 2025)  baseline 2024-08-01 .. 2025-07-31
  - week-level bootstrap intervals (Month 4, Appendix D, interval C).

Definition (brief):  SSI_q = p_q / p_baseline, where p is the weighted share of ALL postings
(flagged or not) that the tagger assigned to the channel. Both shares are Laplace (add-one)
smoothed so that the index is defined when the baseline has no tagged posting:
    p~ = (n p + 1) / (n + 2),  n = postings taken in the period.
With equal weights this is (k + 1) / (n + 2), k = tagged postings; with day weights it adds one
tagged and one untagged pseudo-posting at the period's mean weight. The smoothing is applied in
every bootstrap draw as well (n = postings taken in the draw). Weights as in scripts 64/64b:
a posting of day d weighs (day total / postings taken that day), after the duplicate rule
of corpus_io.load_corpus. Unflagged and invalid-answer postings count as "none".
"Any channel" = tagged to any of the six channels.

Intervals. 95% percentile intervals from B week-level bootstrap draws. The timeline is cut
into strata at every quarter boundary and at every baseline start/end, so each baseline and
each quarter is a union of whole strata. Inside a stratum, the units are the Monday-to-Sunday
weeks (the days of a week that fall in the stratum); in each draw the weeks of every stratum
are drawn with replacement and all their days and postings come along, day weights unchanged.
The quarter share and the baseline share are computed from the same draw, so quarters that
overlap a baseline are handled consistently. The SSI interval is the 2.5th and 97.5th
percentile of the ratio over the draws (draws where the baseline share is 0 give an infinite
ratio and are kept; draws where both are 0 are dropped).

Two readings: any intensity, and medium or high intensity only (on Lesjeudis, defense is
read at medium or high intensity, Month 3 report).

Run from the project root (venv active), one board at a time:
    python -m diagnostics.65b_ssi_event_baselines --board jobbland.se
    python -m diagnostics.65b_ssi_event_baselines --board lesjeudis.com

By default the corpus is every data/raw/corpus_<board>_*.jsonl and the tags are every
data/tagged/tags_v12_<board>_<period>.r71.post.jsonl, falling back to
tags_v12_<board>_<period>.post.jsonl where no r71 file exists for that period. Override with
--corpus / --tags. The files used are printed and written at the top of the report.

Options: --boot (default 1000), --seed (default 2026).
Writes docs/ssi_<board>.md and data/tagged/ssi_<board>.csv.
"""

import argparse
import csv
import glob
import json
import re
import tempfile
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

import numpy as np

try:
    from diagnostics.corpus_io import load_corpus
except ImportError:
    from corpus_io import load_corpus

CHANNELS = ["reshoring", "defense", "critical materials", "energy security",
            "trade compliance", "diversification"]
SERIES = CHANNELS + ["any channel"]
INTENS = ["low", "medium", "high"]
READINGS = {"any": "Any intensity", "mh": "Medium or high intensity only"}

# event name -> (event date, baseline first day, baseline last day, caution note or "")
BOARDS = {
    "jobbland.se": {
        "CRMA": ("2024-05-23", "2024-01-01", "2024-04-30",
                 "Thin baseline: 190 to 410 postings a month, before the volume rise of May 2024. Read with caution."),
        "AccelerateEU": ("2026-04-22", "2024-09-01", "2024-12-31", ""),
    },
    "lesjeudis.com": {
        "InvestAI": ("2025-02-11", "2024-08-01", "2025-01-31", ""),
        "AIAct": ("2025-08-02", "2024-08-01", "2025-07-31",
                  "The baseline spans the February to April 2025 collection gap, after which the mix of the board changes."),
    },
}


# ---------------------------------------------------------------- input

def default_files(board):
    corpus = sorted(glob.glob(f"data/raw/corpus_{board}_*.jsonl"))
    by_period = {}
    for p in sorted(glob.glob(f"data/tagged/tags_v12_{board}_*.post.jsonl")):
        name = Path(p).name
        m = re.match(rf"tags_v12_{re.escape(board)}_(.+?)(\.r71)?\.post\.jsonl$", name)
        if not m:
            continue
        period, r71 = m.group(1), bool(m.group(2))
        if r71 or period not in by_period:
            by_period[period] = p
    tags = [by_period[k] for k in sorted(by_period)]
    if not tags:   # e.g. tags_v12_jobbland.final.post.jsonl (no period in the name)
        tags = sorted(glob.glob(f"data/tagged/tags_v12_{board.split('.')[0]}.final.post.jsonl"))
    return corpus, tags


def load_all(paths):
    """Read several corpus files as one corpus (same duplicate rule as the merged file)."""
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


def read_tags(paths):
    """posting_id -> (channel, intensity) or None. Later files win for the same id."""
    tags, invalid = {}, 0
    for p in paths:
        for line in open(p, encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            pid = str(r["posting_id"])
            if r.get("ok") and r.get("channel") in CHANNELS and r.get("intensity") in INTENS:
                tags[pid] = (r["channel"], r["intensity"])
            elif r.get("ok") and r.get("channel") == "none":
                tags[pid] = None
            else:
                invalid += 1
                tags[pid] = None
    return tags, invalid


def build_days(rows, tags):
    """Per day: weight per posting, postings taken, tagged counts [reading][series]."""
    days = defaultdict(lambda: [0.0, 0, np.zeros((2, len(SERIES)))])
    for r in rows:
        d = days[r["day"]]
        d[0] = r["w"]
        d[1] += 1
        t = tags.get(str(r["item"]["id"]))
        if t:
            ch, it = t
            j = CHANNELS.index(ch)
            d[2][0, j] += 1
            d[2][0, -1] += 1
            if it in ("medium", "high"):
                d[2][1, j] += 1
                d[2][1, -1] += 1
    keys = sorted(days)
    w = np.array([days[k][0] for k in keys])
    n = np.array([days[k][1] for k in keys], dtype=float)
    c = np.stack([days[k][2] for k in keys])          # days x 2 x series
    return keys, w, n, c


# ---------------------------------------------------------------- periods

def quarter(d):
    return f"{d.year}Q{(d.month - 1) // 3 + 1}"


def week_units(keys, cuts):
    """Unit id per day (Mon-Sun week inside a stratum) and stratum id per unit."""
    unit_of, units, stratum_of_unit, strata = [], {}, [], {}
    for k in keys:
        d = date.fromisoformat(k)
        s = (quarter(d), sum(1 for c in cuts if d >= c))
        sid = strata.setdefault(s, len(strata))
        iso = d.isocalendar()
        u = (s, iso[0], iso[1])
        if u not in units:
            units[u] = len(units)
            stratum_of_unit.append(sid)
        unit_of.append(units[u])
    return np.array(unit_of), np.array(stratum_of_unit), len(strata)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True, choices=sorted(BOARDS))
    ap.add_argument("--corpus", nargs="+")
    ap.add_argument("--tags", nargs="+")
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=2026)
    args = ap.parse_args()

    board = args.board
    events = BOARDS[board]
    dc, dt = default_files(board)
    corpus = args.corpus or dc
    tag_files = args.tags or dt
    if not corpus or not tag_files:
        raise SystemExit(f"No corpus or tag files found for {board}; pass --corpus and --tags.")
    print("corpus:", *corpus, sep="\n  ")
    print("tags:", *tag_files, sep="\n  ")

    rows, dup = load_all(corpus)
    tags, invalid = read_tags(tag_files)
    keys, w, n, c = build_days(rows, tags)
    print(f"{len(rows):,} postings after removing {dup:,} duplicates, {len(keys)} days; "
          f"{sum(1 for r in rows if str(r['item']['id']) in tags):,} carry a tag ({invalid} invalid answers counted as none)")

    dates = [date.fromisoformat(k) for k in keys]
    quarters = sorted({quarter(d) for d in dates})

    # groups: quarters, then one baseline per event
    labels = list(quarters)
    members = [[i for i, d in enumerate(dates) if quarter(d) == q] for q in quarters]
    cuts = set()
    for name, (ev, b0, b1, _) in events.items():
        b0, b1 = date.fromisoformat(b0), date.fromisoformat(b1)
        cuts |= {b0, b1 + timedelta(days=1)}
        labels.append(f"base:{name}")
        members.append([i for i, d in enumerate(dates) if b0 <= d <= b1])
    G = np.zeros((len(labels), len(keys)))
    for g, idx in enumerate(members):
        G[g, idx] = 1

    unit_of, stratum_of_unit, n_strata = week_units(keys, sorted(cuts))
    strata_units = [np.where(stratum_of_unit == s)[0] for s in range(n_strata)]

    wn = w * n                                           # weighted postings per day
    wc = w[:, None, None] * c                            # weighted tagged per day x reading x series

    def shares(m, smooth=False):
        """Weighted share per group; with smooth=True the Laplace (add-one) share (n*p + 1) / (n + 2),
        n = postings taken in the group (in the draw), i.e. one pseudo-posting tagged and one not,
        each carrying the group's mean weight."""
        den = G @ (m * wn)
        num = np.einsum("gd,drs->grs", G, m[:, None, None] * wc)
        with np.errstate(invalid="ignore", divide="ignore"):
            p = num / den[:, None, None]
        if not smooth:
            return p
        tk = (G @ (m * n))[:, None, None]
        return (tk * p + 1) / (tk + 2)

    obs = shares(np.ones(len(keys)))
    obs_s = shares(np.ones(len(keys)), smooth=True)
    rng = np.random.default_rng(args.seed)
    boots = np.empty((args.boot,) + obs.shape)
    for b in range(args.boot):
        mult = np.zeros(len(stratum_of_unit))
        for us in strata_units:
            mult += np.bincount(rng.choice(us, size=len(us), replace=True), minlength=len(mult))
        boots[b] = shares(mult[unit_of], smooth=True)

    taken = G @ n
    pop = G @ wn
    tagged_taken = np.einsum("gd,drs->grs", G, c)
    ndays = G.sum(axis=1)

    def ratio_ci(q, bg, r, s):
        num, den = boots[:, q, r, s], boots[:, bg, r, s]
        keep = ~np.isnan(num) & ~np.isnan(den)
        v = np.sort(num[keep] / den[keep])
        if len(v) == 0:
            return np.nan, np.nan
        lo = v[int(np.floor(0.025 * (len(v) - 1)))]
        hi = v[int(np.ceil(0.975 * (len(v) - 1)))]
        return lo, hi

    def fmt(x):
        return "inf" if np.isinf(x) else ("-" if np.isnan(x) else f"{x:.2f}")

    out_md = Path(f"docs/ssi_{board}.md")
    out_csv = Path(f"data/tagged/ssi_{board}.csv")
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_csv.parent.mkdir(parents=True, exist_ok=True)

    L = [f"# Skill Surge Index, {board} (script 65b)", "",
         f"Corpus: {', '.join('`'+Path(p).name+'`' for p in corpus)}.",
         f"Tags: {', '.join('`'+Path(p).name+'`' for p in tag_files)}.", "",
         f"Model-tagged series only. SSI = weighted share of all postings tagged to the channel in the quarter, "
         f"divided by the same share in the event's baseline. 95% intervals from {args.boot} week-level bootstrap "
         f"draws (weeks resampled within quarter and baseline strata). {invalid} invalid answers counted as none. "
         f"Shares in the index are Laplace (add-one) smoothed, (n p + 1) / (n + 2) with n the postings taken, so the index is defined when the baseline has no tagged posting. "
         f"Quarter marks: B = contains baseline days, < = before the event's quarter, E = contains the event.", ""]

    rows_csv = []
    for name, (ev, b0, b1, note) in events.items():
        bg = labels.index(f"base:{name}")
        evd = date.fromisoformat(ev)
        b0d, b1d = date.fromisoformat(b0), date.fromisoformat(b1)
        L += [f"## {name} (event {ev}); baseline {b0} to {b1}", ""]
        if note:
            L += [f"**Caution.** {note}", ""]
        L += [f"Baseline: {int(ndays[bg])} days with postings, {int(taken[bg]):,} postings taken, "
              f"{pop[bg]:,.0f} weighted postings.", "",
              "| Series | Tagged postings taken (any) | Baseline share, any (%) | Tagged taken (medium/high) | Baseline share, medium/high (%) |",
              "|---|---:|---:|---:|---:|"]
        for s, ser in enumerate(SERIES):
            L.append(f"| {ser} | {int(tagged_taken[bg, 0, s])} | {100*obs[bg, 0, s]:.2f} | "
                     f"{int(tagged_taken[bg, 1, s])} | {100*obs[bg, 1, s]:.2f} |")
        L.append("")
        for r, rname in enumerate(READINGS):
            L += [f"### SSI, {READINGS[rname].lower()}", "",
                  "| Quarter | Mark | Days | Taken | " + " | ".join(SERIES) + " |",
                  "|---|---|---:|---:|" + "---|" * len(SERIES)]
            for q, ql in enumerate(quarters):
                qd = [dates[i] for i in members[q]]
                mark = []
                if any(b0d <= d <= b1d for d in qd):
                    mark.append("B")
                if quarter(evd) == ql:
                    mark.append("E")
                elif max(qd) < evd:
                    mark.append("<")
                cells = []
                for s, ser in enumerate(SERIES):
                    base = obs[bg, r, s]
                    val = obs_s[q, r, s] / obs_s[bg, r, s]
                    lo, hi = ratio_ci(q, bg, r, s)
                    cells.append(f"{fmt(val)} ({fmt(lo)} to {fmt(hi)})")
                    rows_csv.append([board, name, ev, b0, b1, rname, ser, ql, "".join(mark), int(ndays[q]), int(taken[q]),
                                     int(tagged_taken[q, r, s]), round(obs[q, r, s], 6), int(tagged_taken[bg, r, s]),
                                     round(base, 6), round(obs_s[q, r, s], 6), round(obs_s[bg, r, s], 6),
                                     round(val, 4), round(lo, 4), round(hi, 4)])
                L.append(f"| {ql} | {''.join(mark)} | {int(ndays[q])} | {int(taken[q]):,} | " + " | ".join(cells) + " |")
            L.append("")

    L += ["## Quarterly shares behind the index (%, any intensity)", "",
          "| Quarter | Days | Taken | Weighted postings | " + " | ".join(SERIES) + " |",
          "|---|---:|---:|---:|" + "---:|" * len(SERIES)]
    for q, ql in enumerate(quarters):
        L.append(f"| {ql} | {int(ndays[q])} | {int(taken[q]):,} | {pop[q]:,.0f} | "
                 + " | ".join(f"{100*obs[q, 0, s]:.2f}" for s in range(len(SERIES))) + " |")
    out_md.write_text("\n".join(L) + "\n", encoding="utf-8")

    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["board", "event", "event_date", "baseline_from", "baseline_to", "reading", "series", "quarter",
                     "mark", "days", "taken", "tagged_taken", "share", "baseline_tagged_taken", "baseline_share",
                     "share_smoothed", "baseline_share_smoothed", "ssi", "ssi_lo", "ssi_hi"])
        wr.writerows(rows_csv)
    print(f"Wrote {out_md} and {out_csv}")


if __name__ == "__main__":
    main()
