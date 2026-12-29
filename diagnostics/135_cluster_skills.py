"""
Month 4: ESCO skills and Lightcast terms of the final clusters (reclustering on the corrected titles), for the report.

Nothing is clustered again: the saved cluster of every posting is joined with the skills of script 69b and the terms of script 91.
The figures have the same definition as in the cluster listings of script 92: the share of ALL postings of a cluster that carry the skill
(every posting counts once, no weights), and the number of its postings that contain the Lightcast term. Only the terms with selected = 1 in
lexicon/lightcast_block_terms.csv are counted, as in script 92; the files of jobs.de and jobbland still hold other terms.

Reads   labels_<board>_A.jsonl and titles_<board>_v2_en.jsonl from data/cluster_v3 (or data/recluster_v3; --dir for another folder)
        data/tagged/skills_local_full_<board>_t0.60.jsonl, data/tagged/lightcast_block_<board>.jsonl, lexicon/skills.csv,
        lexicon/lightcast_block_terms.csv
Writes  docs/cluster_v3/cluster_skills_<board>.csv   one row per cluster: size, titles, six ESCO skills, five Lightcast terms
        docs/cluster_v3/cluster_skills_<board>.md    the clusters shown in the report, and in how many of the 60 largest
                                                     clusters each skill is among the six most frequent

Run (project root, venv active, no GPU):
    python -m diagnostics.135_cluster_skills
    python -m diagnostics.135_cluster_skills --board jobbland          one board only
"""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

CLUSTERS = {"lesjeudis": 184, "jobsde": 97, "jobbland": 391}          # final clustering; any other number means wrong files
REPORT = {"lesjeudis": [38, 58, 130], "jobsde": [34, 67, 61],         # clusters of the example table and of Appendix B
          "jobbland": [306, 16, 162, 1, 2, 3, 4, 153, 237, 291, 293, 359]}
LARGEST, N_TITLES, N_SKILLS, N_TERMS = 60, 6, 6, 5


def jsonl(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                yield json.loads(line)


def find_folder(board, given):
    names = (f"labels_{board}_A.jsonl", f"titles_{board}_v2_en.jsonl")
    folders = [given] if given else ["data/cluster_v3", "data/recluster_v3"]
    for d in folders:
        if all((Path(d) / n).exists() for n in names):
            return Path(d)
    sys.exit(f"{' and '.join(names)} not found in {' or '.join(folders)}. Run from the project root, or give the folder with --dir.")


def skill_key(s):
    return (s.get("uri") or s.get("id") or s.get("label") or "") if isinstance(s, dict) else str(s)


def read_items(path, field, key):
    """Posting id -> set of its skills or terms, so that a repeated entry counts once."""
    if not Path(path).exists():
        sys.exit(f"Not found: {path}")
    return {str(r["id"]): {key(x) for x in r[field]} - {""} for r in jsonl(path)}


def run(board, a, names, selected):
    folder = find_folder(board, a.dir)
    cluster = {str(r["id"]): int(r["cluster"]) for r in jsonl(folder / f"labels_{board}_A.jsonl")}
    title = {str(r["id"]): r.get("title_clean") or "" for r in jsonl(folder / f"titles_{board}_v2_en.jsonl")}
    found = len(set(cluster.values()) - {-1})
    if found != CLUSTERS[board] or set(cluster) != set(title):
        sys.exit(f"{board}: {found} clusters in {folder}, the final clustering has {CLUSTERS[board]}; "
                 f"labels and titles hold {'the same' if set(cluster) == set(title) else 'different'} postings. Nothing was written.")
    skills = read_items(f"data/tagged/skills_local_full_{board}_t0.60.jsonl", "skills", skill_key)
    terms = read_items(f"data/tagged/lightcast_block_{board}.jsonl", "terms", str)
    others = sorted({t for x in terms.values() for t in x} - selected)
    terms = {i: x & selected for i, x in terms.items()}
    # a posting missing from these files would silently lower every share
    gaps = {k: sum(i not in d for i in cluster) for k, d in (("skills", skills), ("Lightcast", terms))}

    members = defaultdict(list)
    for i, c in cluster.items():
        if c >= 0:
            members[c].append(i)
    order = sorted(members, key=lambda c: (-len(members[c]), c))

    rows, in_top = {}, Counter()
    for rank, c in enumerate(order, 1):
        ids = members[c]
        # sorted before counting: equal counts then come out in the same order on every run
        sk = Counter(s for i in ids for s in sorted(skills.get(i, ())))
        lc = Counter(t for i in ids for t in sorted(terms.get(i, ())))
        tt, spelling = Counter(), {}
        for i in ids:
            low = title[i].lower()
            spelling.setdefault(low, title[i])
            tt[low] += 1
        top = sorted(sk.items(), key=lambda x: (-x[1], names.get(x[0], x[0])))[:N_SKILLS]
        if rank <= LARGEST:
            in_top.update(s for s, _ in top)
        rows[c] = {"cluster": c, "rank": rank, "postings": len(ids),
                   "titles": "; ".join(f"{spelling[t]} ({n})" for t, n in tt.most_common(N_TITLES)),
                   "esco_skills": "; ".join(f"{names.get(s, s.rsplit('/', 1)[-1])} ({n / len(ids):.0%})" for s, n in top) or "none",
                   "lightcast_terms": "; ".join(f"{t} ({n})" for t, n in sorted(lc.items(), key=lambda x: (-x[1], x[0]))[:N_TERMS]) or "none"}

    out = Path(a.docs)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / f"cluster_skills_{board}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[order[0]]))
        w.writeheader()
        w.writerows(rows[c] for c in order)

    def table(cs):
        return ["| Cluster (postings) | Titles | ESCO skills | Lightcast terms |", "|---|---|---|---|"] + [
            "| " + " | ".join([f"C{c} ({rows[c]['postings']:,})"] + [rows[c][k].replace("|", "/") for k in ("titles", "esco_skills", "lightcast_terms")]) + " |" for c in cs]

    n_large = min(LARGEST, len(order))
    md = [f"# ESCO skills and Lightcast terms per cluster: {board}", "",
          f"{len(cluster):,} postings, {len(order)} clusters. Not in the skills file: {gaps['skills']:,} postings; not in the Lightcast file: {gaps['Lightcast']:,}.",
          "", "## Clusters shown in the report", "", *table(REPORT[board]),
          "", f"## Skills among the six most frequent of the {n_large} largest clusters", "", f"| ESCO skill | Clusters (of {n_large}) |", "|---|---:|",
          *(f"| {names.get(s, s)} | {n} |" for s, n in sorted(in_top.items(), key=lambda x: (-x[1], names.get(x[0], x[0])))[:25]),
          "", f"## The {n_large} largest clusters", "", *table(order[:n_large])]
    (out / f"cluster_skills_{board}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{board}: {len(order)} clusters from {folder}; postings missing from the skills file {gaps['skills']:,}, from the Lightcast file {gaps['Lightcast']:,}")
    print(f"  {len({t for i in cluster for t in terms.get(i, ())})} selected Lightcast terms occur; left out, not selected: {', '.join(others) or 'none'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", choices=list(CLUSTERS), help="default: all three")
    ap.add_argument("--dir", help="folder with the labels and titles")
    ap.add_argument("--docs", default="docs/cluster_v3")
    a = ap.parse_args()
    if not Path("lexicon/skills.csv").exists():
        sys.exit("lexicon/skills.csv not found. Run from the project root.")
    with open("lexicon/skills.csv", encoding="utf-8-sig", newline="") as f:
        names = {r["id"]: r.get("description") or r["id"] for r in csv.DictReader(f)}
    if not Path("lexicon/lightcast_block_terms.csv").exists():
        sys.exit("lexicon/lightcast_block_terms.csv not found. Run from the project root.")
    with open("lexicon/lightcast_block_terms.csv", encoding="utf-8-sig", newline="") as f:
        selected = {r["term"] for r in csv.DictReader(f) if str(r.get("selected", "")).strip() == "1"}
    for board in [a.board] if a.board else CLUSTERS:
        run(board, a, names, selected)
    print(f"Written to {a.docs}: cluster_skills_<board>.csv and .md")


if __name__ == "__main__":
    main()
