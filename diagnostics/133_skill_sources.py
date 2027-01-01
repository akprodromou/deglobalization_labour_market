"""
Month 4, check: the Tracker's own skills field against the ESCOX skills, side by side, for the tagged postings.

Question: which of the two gives a sensible list of the skills behind the tagged postings (the list a job seeker would use)?
The two sources are compared and never combined: every number belongs to one source.

    Tracker = the `skills` field of the posting as delivered by the Skillab API (in the corpus files of script 52)
    ESCOX   = the output of script 69b (extracted locally from title and description, similarity 0.60)

Postings: those up to --to that have at least one skill in BOTH sources, so both columns describe the same postings.
Clusters: the --top clusters with the highest tagged share (whole period, design weights, 5 or more tagged postings), as on
the skill map (script 132). Only their tagged postings are listed; counts are postings, not weighted.
A skill ranks high when it is more common in the cluster's tagged postings than on the whole board (difference of the two
shares, times the inverse document frequency on the board). It must occur in at least 3 of those postings. Nothing is
filtered out by name here, so that wrong matches of either source stay visible.

Report (docs/skill_sources_<board>_v3.md; without _v3 for --clustering month4)
    1. how many skills each source gives and how far they agree on the same posting
    2. skills that the skill map showed as suspicious: how often each source assigns them
    3. sets of skills that nearly always come together: a sign of one repeated paragraph, not of the job
    4. top skills per cluster, side by side
    5. one tagged posting per cluster, drawn at random, with its text and both skill lists, to judge by reading
Table (data/cluster/skill_sources_<board>_v3.csv): one row per cluster, source and skill.

Run (project root, venv active):
    python -m diagnostics.133_skill_sources --board lesjeudis
"""

import argparse
import csv
import importlib
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

try:
    m = importlib.import_module("diagnostics.132_skill_map")
except ImportError:
    m = importlib.import_module("132_skill_map")

SOURCES = ("Tracker", "ESCOX")
LAST_DAY = {"lesjeudis": "2025-11-30", "jobbland": "2025-05-31", "jobsde": "2025-03-31"}     # Tracker skills well filled until here (Month 2 heatmap)
SUSPECTS = ["quantum mechanics", "defense system", "cloud technologies", "develop new products", "feed concrete mixer", "patient autonomy", "play the piano",
            "arrange tables", "childbirth", "sports competition information", "support employability of people with disabilities"]
MIN_IN_CLUSTER, FEW_TAGGED, TOGETHER, MIN_BLOCK = 3, 5, 0.8, 10


def one_line(t, n):
    t = re.sub(r"\s+", " ", t or "").replace("|", "/").strip()
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"


def blocks(sets):
    """Groups of skills linked by pairs that occur together: shared postings / postings with either >= TOGETHER."""
    n = Counter(s for x in sets for s in x)
    keep = {s for s, c in n.items() if c >= MIN_BLOCK}
    both = Counter()
    for x in sets:
        z = sorted(x & keep)
        both.update((a, b) for i, a in enumerate(z) for b in z[i + 1:])
    near = defaultdict(set)
    for (a, b), c in both.items():
        if c / (n[a] + n[b] - c) >= TOGETHER:
            near[a].add(b)
            near[b].add(a)
    out, seen = [], set()
    for s in near:
        if s not in seen:
            group, todo = set(), [s]
            while todo:
                x = todo.pop()
                if x not in group:
                    group.add(x)
                    todo += near[x]
            seen |= group
            out.append((sorted(group, key=lambda x: -n[x]), min(n[x] for x in group), max(n[x] for x in group)))
    return sorted(out, key=lambda g: -g[2])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", default="lesjeudis", choices=list(m.BOARDS))
    ap.add_argument("--clustering", choices=["v3", "month4"], default="v3", help="as in script 132")
    ap.add_argument("--to", help="last day used; default: the end of the period in which the Tracker's skills are well filled")
    ap.add_argument("--top", type=int, default=15, help="clusters compared")
    ap.add_argument("--n-skills", type=int, default=12, help="skills listed per cluster and source")
    ap.add_argument("--skills", help="output of script 69b, if it has another name")
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    b = m.preset(a.board, a.clustering)
    last = min(a.to or LAST_DAY[a.board], b["to"])
    corpus, tags = [m.RAW + p for p in b["corpus"]], [m.TAGGED + p for p in b["tags"]]
    labels_p, titles_p = b["labels_p"], b["titles_p"]
    m.need(corpus + tags + [labels_p, titles_p])
    skills_p = m.skills_file(a.board, a.skills)

    # ---- clusters with the highest tagged share, whole period
    rows, _ = m.s93.load_all(corpus)
    rows = [r for r in rows if r["day"] <= b["to"]]
    ids = [str(r["item"]["id"]) for r in rows]
    lab = {str(r["id"]): int(r["cluster"]) for r in m.jsonl(labels_p)}
    cl = np.array([lab.get(i, -2) for i in ids])
    notes = m.check_counts(b, lab, len(rows))
    w = m.design_weights(rows)
    chan = {str(r["posting_id"]): r["channel"] for p in tags for r in m.jsonl(p) if r.get("ok") and r.get("channel") in m.s93.CH}
    y = np.array([i in chan for i in ids])
    ttl = {str(r["id"]): r.get("title_clean") or r.get("title") or "" for r in m.jsonl(titles_p)}
    title = lambda j: (ttl.get(ids[j]) or rows[j]["item"].get("title") or "").strip()
    share = {}
    for c in set(cl.tolist()) - {-1, -2}:
        k = cl == c
        if y[k].sum() >= FEW_TAGGED:
            share[c] = float((w[k] * y[k]).sum() / w[k].sum())
    top = sorted(share, key=lambda c: -share[c])[:a.top]

    # ---- the two skill lists of every posting, as ESCO URIs where a label is known
    name = m.skill_labels()
    uri_of = {}
    for u, l in name.items():
        uri_of.setdefault(l.lower(), u)
    label = lambda s: name.get(s, s if not s.startswith("http") else "unlabelled " + s.rsplit("/", 1)[-1][:8])

    def as_set(v):
        v = v if isinstance(v, list) else re.split(r"\s*[;|]\s*", v) if isinstance(v, str) else []
        z = {m.skill_id(s).strip() for s in v if s} - {""}
        return {s if s.startswith("http") else uri_of.get(s.lower(), s) for s in z}

    if not any("skills" in r["item"] for r in rows):
        fields = sorted({f for r in rows[:500] for f in r["item"]})
        sys.exit("The corpus files have no `skills` field, so the Tracker's skills would have to be downloaded again.\nFields of a posting: " + ", ".join(fields))
    want = set(ids)
    escox = {str(r["id"]): as_set(r.get("skills")) for r in m.jsonl(skills_p) if str(r["id"]) in want}
    tracker = {i: as_set(r["item"].get("skills")) for i, r in zip(ids, rows)}
    of = {"Tracker": tracker, "ESCOX": escox}
    period = np.array([r["day"] <= last for r in rows])
    filled = {s: np.array([bool(of[s].get(i)) for i in ids]) for s in SOURCES}
    pair = period & filled["Tracker"] & filled["ESCOX"]
    if not pair.any():
        sys.exit(f"No posting up to {last} has skills in both sources. Postings with skills: " + ", ".join(f"{s} {int((period & filled[s]).sum()):,}" for s in SOURCES))
    P = np.where(pair)[0]
    T = P[np.isin(cl[P], top) & y[P]]                       # tagged postings of the compared clusters
    base = {s: Counter(x for j in P for x in of[s][ids[j]]) for s in SOURCES}

    def ranked(s, members):
        n = Counter(x for j in members for x in of[s][ids[j]])
        score = {x: (c / len(members) - base[s][x] / len(P)) * np.log(len(P) / base[s][x]) for x, c in n.items() if c >= MIN_IN_CLUSTER}
        return [(x, n[x]) for x in sorted(score, key=lambda x: (-score[x], x)) if score[x] > 0]

    # ---- report
    pct = lambda n, d: f"{n / d:.0%}" if d else "-"
    md = [f"# Tracker skills against ESCOX skills: {b['name']}, tagged postings", "", *[n + "\n" for n in notes],
          f"Clusters of the {b['source']}. Postings up to {last}. ESCOX file: {skills_p}. The two sources are compared, not combined.", "", "## 1. Coverage and agreement", "",
          "| | Tracker | ESCOX |", "|---|---|---|"]
    row = lambda text, f: f"| {text} | " + " | ".join(f(s) for s in SOURCES) + " |"
    allp, tagp = np.where(period)[0], np.where(period & y)[0]
    mean = lambda s, J: f"{np.mean([len(of[s][ids[j]]) for j in J]):.1f}" if len(J) else "-"
    md += [row(f"postings with at least one skill ({len(allp):,} postings)", lambda s: pct(filled[s][allp].sum(), len(allp))),
           row(f"the same, tagged postings ({len(tagp):,})", lambda s: pct(filled[s][tagp].sum(), len(tagp))),
           row(f"skills per posting (the {len(P):,} postings with both)", lambda s: mean(s, P)),
           row(f"skills per posting (the {len(T):,} tagged postings compared below)", lambda s: mean(s, T)),
           row("different skills in those tagged postings", lambda s: f"{len({x for j in T for x in of[s][ids[j]]}):,}"),
           row("entries that are not a known ESCO skill (all postings with both)", lambda s: pct(sum(c for x, c in base[s].items() if x not in name), sum(base[s].values())))]
    shared = [len(tracker[ids[j]] & escox[ids[j]]) for j in T]
    md += ["", f"Agreement on the same tagged posting: {pct(sum(shared), sum(len(tracker[ids[j]]) for j in T))} of the Tracker's skills are also found by ESCOX, and "
           f"{pct(sum(shared), sum(len(escox[ids[j]]) for j in T))} of the ESCOX skills are also in the Tracker's list. Agreement does not show that a skill is right: both may misread the same sentence.", "",
           "## 2. Suspicious skills", "", f"Share of the {len(T):,} tagged postings, and of all {len(P):,} postings with both sources, that carry the skill. These skills were picked because they looked wrong in the ESCOX results, so this table can only show whether the Tracker repeats them, not which source is better overall; sections 3 and 5 treat both alike.", "",
           "| skill | Tracker, tagged | Tracker, all | ESCOX, tagged | ESCOX, all |", "|---|---|---|---|---|"]
    for sk in SUSPECTS:
        u = {x for x, l in name.items() if l.lower() == sk} | {sk}
        cells = [pct(sum(bool(of[s][ids[j]] & u) for j in J), len(J)) for s in SOURCES for J in (T, P)]
        md.append(f"| {sk} | " + " | ".join(cells) + " |")
    md += ["", "## 3. Skills that nearly always come together", "",
           f"Sets found in at least {MIN_BLOCK} of the tagged postings, in which skills are linked when they share {TOGETHER:.0%} of their postings. Unrelated skills in one set point to a repeated paragraph; related ones can be genuine.", ""]
    for s in SOURCES:
        found = blocks([of[s][ids[j]] for j in T])
        md += [f"**{s}:** " + ("none" if not found else ""), ""] + [f"- {'; '.join(label(x) for x in g[:12])}{f' and {len(g) - 12} more' if len(g) > 12 else ''} ({lo if lo == hi else f'{lo}-{hi}'} postings)" for g, lo, hi in found[:12]] + ([""] if found else [])

    table = []
    md += ["## 4. Top skills of the tagged postings, per cluster", "", "In brackets: share of the cluster's tagged postings, then share of all postings on the board.", ""]
    for c in [None] + top:
        J = T if c is None else T[cl[T] == c]
        if c is None:
            md += [f"### All {len(top)} clusters together ({len(J)} tagged postings)", ""]
        else:
            names = Counter(t for t in (title(j) for j in np.where(cl == c)[0]) if t).most_common(3)
            md += [f"### {c}: {one_line(' / '.join(t for t, _ in names), 110)}", "",
                   f"{len(J)} tagged postings compared. Tagged share {share[c]:.0%}, mostly {Counter(chan[ids[j]] for j in np.where((cl == c) & y)[0]).most_common(1)[0][0]}.", ""]
        if len(J) < MIN_IN_CLUSTER:
            md += ["Too few tagged postings with both sources in this period.", ""]
            continue
        lists = {s: ranked(s, J) for s in SOURCES}
        for s in SOURCES:
            table += [{"cluster": "ALL" if c is None else c, "source": s, "rank": r + 1, "skill": label(x), "uri": x, "tagged_postings_with_skill": n, "tagged_postings": len(J),
                       "share_tagged": round(n / len(J), 4), "share_board": round(base[s][x] / len(P), 4)} for r, (x, n) in enumerate(lists[s])]
        show = lambda s, r: "" if r >= len(lists[s]) else f"{one_line(label(lists[s][r][0]), 70)} ({pct(lists[s][r][1], len(J))}, {base[s][lists[s][r][0]] / len(P):.1%})"
        md += ["| | Tracker | ESCOX |", "|---|---|---|"]
        md += [f"| {r + 1} | {show('Tracker', r)} | {show('ESCOX', r)} |" for r in range(min(a.n_skills, max(map(len, lists.values()))))] + [""]

    rng = np.random.default_rng(a.seed)
    md += ["## 5. One tagged posting per cluster, to judge by reading", "", "Drawn at random. For each skill, ask: does the text ask the applicant for it? **Bold** = in both lists.", ""]
    for c in top:
        J = T[cl[T] == c]
        if len(J):
            j = int(rng.choice(J))
            i = ids[j]
            both = tracker[i] & escox[i]
            write = lambda z: "; ".join(f"**{label(x)}**" if x in both else label(x) for x in sorted(z, key=lambda x: (x not in both, label(x).lower())))
            md += [f"### Cluster {c}: {one_line(title(j), 100)} (posting {i}, {rows[j]['day']})", "", f"> {one_line(rows[j]['item'].get('description'), 3000)}", "",
                   f"- **Tracker ({len(tracker[i])}):** {write(tracker[i])}", f"- **ESCOX ({len(escox[i])}):** {write(escox[i])}", ""]

    report, out = f"docs/skill_sources_{a.board}{b['end']}.md", f"data/cluster/skill_sources_{a.board}{b['end']}.csv"
    for p in (report, out):
        Path(p).parent.mkdir(parents=True, exist_ok=True)
    Path(report).write_text("\n".join(md) + "\n", encoding="utf-8")
    with open(out, "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=["cluster", "source", "rank", "skill", "uri", "tagged_postings_with_skill", "tagged_postings", "share_tagged", "share_board"])
        wr.writeheader()
        wr.writerows(table)
    print("".join(n + "\n" for n in notes) + f"{len(T)} tagged postings in {len(top)} clusters compared, up to {last}\n  {report}\n  {out}")


if __name__ == "__main__":
    main()
