import csv, os, re
from pathlib import Path

os.chdir(Path(__file__).resolve().parents[3])  # the deglobalization_labour folder

def read(name):
    with open(f"lexicon/{name}", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def norm(s):
    return re.sub(r"[\s\-]+", " ", (s or "").lower()).strip()

# The final file is read too, so that terms removed later still count as kept at review
kept = {}
for name in ["../lexicon/lexicon.csv", "../lexicon/deglobalization_lexicon_final.csv"]:
    for r in read(name):
        for t in [r.get("term")] + (r.get("variants") or "").split("|"):
            if norm(t):
                kept.setdefault(norm(t), r.get("channel") or "")

out, summary, top = [], [], []
for label, name, score in [
    ("N-grams (script 55)", "candidates_tfidf_proposed.csv", "z"),
    ("Phrases similar to a seed term (script 56)", "candidates_embedding_proposed.csv", "sim"),
]:
    rows = sorted(read(name), key=lambda r: -float(r[score]))
    n_kept = 0
    for i, r in enumerate(rows, 1):
        k = norm(r["term"]) in kept
        n_kept += k
        reason = kept[norm(r["term"])] if k else (r.get("note") or r.get("category") or "")
        out.append([label, i, r["term"], r.get("df_flagged") or r.get("df"), score, r[score], "yes" if k else "no", reason])
        if score == "z" and i <= 15:
            top.append(f"| {i} | {r['term']} | {r['df_flagged']} | {r['z']} | {'Yes' if k else 'No'} | {reason} |")
    summary.append(f"| {label} | {len(rows):,} | {n_kept} | {100 * n_kept / len(rows):.1f}% |")

with open("lexicon/candidates_reviewed.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["source", "rank", "term", "postings", "score_type", "score", "kept", "channel_or_reason"])
    w.writerows(out)

print("\n".join(summary), "\n")
print("\n".join(top))