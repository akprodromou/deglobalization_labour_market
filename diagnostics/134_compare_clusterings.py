"""
Month 4 follow-up: compare a new clustering of a board with the Month 4 clustering, and look for clusters that are held together by something
other than the occupation (an employer name, a sector). Nothing is changed; the numbers say where to look, the judgement is made by reading.

Per new cluster (compare_clusters_<board>.csv)
    size, translated_share   postings, and the share with a title translated by script 90b
    titles                   the most frequent titles
    old_cluster, old_share   the Month 4 cluster that most of its postings come from (-1 = noise), and their share
    jaccard                  overlap with that cluster: postings in both / postings in either
    name_word, name_share    the word that looks like a name (written with a capital in at least 90% of its uses after the first word, in titles that
                             also have words in lower case) and is in most titles of the cluster; name_focus = share of all its uses that lie in this cluster
    check                    "name" when at least half of the titles carry such a word and at least half of its uses are in this cluster
Per board (compare_<board>.md): number of clusters, noise, agreement on the postings clustered in both (adjusted Rand index), titles that differ only in
capitals and still lie in different clusters, clusters marked "name", Month 4 clusters without a clear successor (best jaccard below 0.3), new clusters
without a clear predecessor.

Run (project root):
    python -m diagnostics.134_compare_clusterings --board lesjeudis --titles data/tagged/titles_lesjeudis_v2_en.jsonl --labels data/cluster_v2/labels_lesjeudis_A.jsonl
        --old-titles data/tagged/titles_lesjeudis.jsonl --old-labels data/cluster/labels_lesjeudis_A.jsonl --out data/cluster_v2 --docs docs/cluster_v2
"""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


def load(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def labels(p):
    return {str(r["id"]): int(r["cluster"]) for r in load(p)}


def title(r):
    return ((r.get("title_clean") or "").strip() if r.get("has_title") else "") or (r.get("desc_start") or "").strip()[:80]


def name_words(titles):
    """Words that look like names: at least 5 uses after the first word of a title that also has a lower-case word, 90% of them with a capital."""
    cap, tot = Counter(), Counter()
    for t in titles:
        ws = re.findall(r"[^\W\d_][\w&'’.-]*", t)
        if not any(w[0].islower() and len(w) >= 4 for w in ws):       # Title Case or capitals: says nothing about names
            continue
        for w in ws[1:]:
            tot[w.lower()] += 1
            cap[w.lower()] += w[0].isupper()
    return {w for w, n in tot.items() if n >= 5 and cap[w] >= 0.9 * n and len(w) >= 3}


def top(titles, n):
    first, c = {}, Counter()
    for t in titles:
        first.setdefault(t.lower(), t)
        c[t.lower()] += 1
    return "; ".join(f"{first[k][:60]} ({v})" for k, v in c.most_common(n))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True)
    for x in ("--titles", "--labels", "--old-titles", "--old-labels"):
        ap.add_argument(x, required=True)
    ap.add_argument("--out", default="data/cluster_v2")
    ap.add_argument("--docs", default="docs/cluster_v2")
    a = ap.parse_args()
    from sklearn.metrics import adjusted_rand_score
    recs, new, old = load(a.titles), labels(a.labels), labels(a.old_labels)
    t_new = {str(r["id"]): title(r) for r in recs}
    t_old = {str(r["id"]): title(r) for r in load(a.old_titles)}
    if set(t_new) != set(new):
        raise SystemExit(f"{a.labels} was not made from {a.titles}")
    tr = {str(r["id"]) for r in recs if r.get("translated")}
    by_new, by_old = defaultdict(set), defaultdict(set)
    for i, c in new.items():
        by_new[c].add(i)
    for i, c in old.items():
        by_old[c].add(i)
    shared = [i for i in new if i in old]
    if len(shared) < 0.9 * len(new):
        raise SystemExit(f"only {len(shared):,} of {len(new):,} postings are in {a.old_labels}: wrong file?")

    names = name_words(t_new.values())
    in_title = {i: set(w.lower() for w in re.findall(r"[^\W\d_][\w&'’.-]*", t)) & names for i, t in t_new.items()}
    uses = Counter(w for ws in in_title.values() for w in ws)
    rows, succ = [], defaultdict(float)
    for c in sorted((c for c in by_new if c >= 0), key=lambda c: -len(by_new[c])):
        ids = by_new[c]
        src = Counter(old[i] for i in ids if i in old)
        o, n = src.most_common(1)[0]
        for k, v in src.items():
            if k >= 0:
                succ[k] = max(succ[k], v / len(ids | by_old[k]))
        jac = max([v / len(ids | by_old[k]) for k, v in src.items() if k >= 0], default=0.0)
        w, k = (Counter(w for i in ids for w in in_title[i]).most_common(1) or [("", 0)])[0]
        ns, nf = k / len(ids), k / uses[w] if w else 0.0
        rows.append({"cluster": c, "size": len(ids), "translated_share": round(len(ids & tr) / len(ids), 3), "titles": top([t_new[i] for i in sorted(ids)], 6),
                     "old_cluster": o, "old_share": round(n / len(ids), 3), "jaccard": round(jac, 3), "name_word": w, "name_share": round(ns, 3),
                     "name_focus": round(nf, 3), "check": "name" if ns >= 0.5 and nf >= 0.5 else ""})
    Path(a.out).mkdir(parents=True, exist_ok=True)
    Path(a.docs).mkdir(parents=True, exist_ok=True)
    with open(f"{a.out}/compare_clusters_{a.board}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    def split(t, lab):
        g = defaultdict(lambda: defaultdict(Counter))
        for i, x in t.items():
            if x and i in lab:
                g[x.lower()][x][lab[i]] += 1
        g = {k: {s: c.most_common(1)[0][0] for s, c in v.items()} for k, v in g.items() if len(v) > 1}
        return len(g), {k: v for k, v in g.items() if len(set(v.values())) > 1}
    both = [i for i in shared if new[i] >= 0 and old[i] >= 0]
    ari = adjusted_rand_score([old[i] for i in both], [new[i] for i in both]) if both else float("nan")
    (gn, sn), (go, so) = split(t_new, new), split(t_old, old)
    noise = lambda d: sum(c < 0 for c in d.values()) / len(d)
    lost = sorted((k for k in by_old if k >= 0 and succ[k] < 0.3), key=lambda k: -len(by_old[k]))
    fresh = [r for r in rows if r["jaccard"] < 0.3]
    flag = [r for r in rows if r["check"]]
    cell = lambda x: str(x).replace("|", "/")
    md = [f"# New clustering against Month 4: {a.board}", "", "| | Month 4 | new |", "|---|---|---|",
          f"| postings | {len(old):,} | {len(new):,} |", f"| clusters | {len(by_old) - (-1 in by_old)} | {len(rows)} |", f"| noise | {noise(old):.1%} | {noise(new):.1%} |",
          f"| titles written with different capitals | {go} | {gn} |", f"| ... of them in different clusters | {len(so)} | {len(sn)} |", "",
          f"Adjusted Rand index on the {len(both):,} postings clustered in both: {ari:.3f}.", "", f"## Clusters held together by a name? ({len(flag)})", "",
          "| cluster | postings | word | titles with it | its uses in this cluster | titles |", "|---|---|---|---|---|---|"]
    md += [f"| C{r['cluster']} | {r['size']} | {r['name_word']} | {r['name_share']:.0%} | {r['name_focus']:.0%} | {cell(r['titles'])} |" for r in flag]
    md += ["", f"## Month 4 clusters without a clear successor ({len(lost)})", "", "| Month 4 cluster | postings | titles | where they are now |", "|---|---|---|---|"]
    md += [f"| C{k} | {len(by_old[k])} | {cell(top([t_old.get(i, '') for i in sorted(by_old[k])], 4))} | " +
           "; ".join(f"{'noise' if c < 0 else f'C{c}'} ({n})" for c, n in Counter(new[i] for i in by_old[k] if i in new).most_common(4)) + " |" for k in lost]
    md += ["", f"## New clusters without a clear predecessor ({len(fresh)})", "", "| cluster | postings | titles | mostly from | share |", "|---|---|---|---|---|"]
    md += [f"| C{r['cluster']} | {r['size']} | {cell(r['titles'])} | {'noise' if r['old_cluster'] < 0 else 'C%d' % r['old_cluster']} | {r['old_share']:.0%} |" for r in fresh]
    p = Path(a.docs) / f"compare_{a.board}.md"
    p.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{a.board}: {len(rows)} clusters (Month 4: {len(by_old) - (-1 in by_old)}), noise {noise(new):.1%} ({noise(old):.1%}), ARI {ari:.3f}, "
          f"{len(sn)} titles split by capitals (Month 4: {len(so)}), {len(flag)} clusters to check for a name -> {p}")


if __name__ == "__main__":
    main()
