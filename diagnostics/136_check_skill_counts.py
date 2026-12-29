"""
Month 4: check the skill and term counts quoted in the report (Tukey fence, five most frequent skills, Lightcast terms that occur).

Prints only, nothing is written. For each board, over the postings of the final clustering:
    - the postings missing from the skills file and from the Lightcast file (must be 0)
    - the upper Tukey fence of the log shares (Q3 + 1.5 x IQR) and how many skills lie above it
    - the five most frequent ESCO skills, and how many Lightcast terms occur in at least one posting

Reads   data/cluster_v3/labels_<board>_A.jsonl, data/tagged/skills_local_full_<board>_t0.60.jsonl,
        data/tagged/lightcast_block_<board>.jsonl, lexicon/skills.csv

Run (project root, venv active):
    python -m diagnostics.136_check_skill_counts
"""
import csv
import json
from collections import Counter

import numpy as np


def read(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def key(s):
    return (s.get("uri") or s.get("id") or s.get("label") or "") if isinstance(s, dict) else str(s)


def count(path, field, ids):
    """Postings per skill or term (a repeated entry counts once), and the postings that the file lacks."""
    items = {str(r["id"]): {key(x) for x in r[field]} - {""} for r in read(path)}
    return Counter(x for i in ids for x in items.get(i, ())), sum(i not in items for i in ids)


def main():
    with open("lexicon/skills.csv", encoding="utf-8-sig", newline="") as f:
        names = {r["id"]: r.get("description") or r["id"] for r in csv.DictReader(f)}
    for board in ("lesjeudis", "jobsde", "jobbland"):
        ids = {str(r["id"]) for r in read(f"data/cluster_v3/labels_{board}_A.jsonl")}
        skills, gap = count(f"data/tagged/skills_local_full_{board}_t0.60.jsonl", "skills", ids)
        terms, gap_terms = count(f"data/tagged/lightcast_block_{board}.jsonl", "terms", ids)
        share = np.array(list(skills.values())) / len(ids)
        q1, q3 = np.percentile(np.log(share), [25, 75])
        fence = float(np.exp(q3 + 1.5 * (q3 - q1)))
        print(f"\n{board}: {len(ids):,} postings; missing from the skills file {gap:,}, from the Lightcast file {gap_terms:,}")
        print(f"  {len(skills):,} skills, fence {fence:.2%}, skills above it: {(share > fence).sum()}")
        for s, n in skills.most_common(5):
            print(f"    {n:,} ({n / len(ids):.2%})  {names.get(s, s)[:60]}")
        print(f"  Lightcast terms that occur: {len(terms)}")


if __name__ == "__main__":
    main()
