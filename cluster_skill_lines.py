import csv, json, sys, collections
from pathlib import Path
board, tag, titles = sys.argv[1], sys.argv[2], sys.argv[3]
want = [int(x) for x in sys.argv[4:]]
lab = {}
for l in open(f"data/cluster/labels_{tag}.jsonl", encoding="utf-8"):
    r = json.loads(l); lab[r["id"]] = r["cluster"]
sk = {}; p = Path(f"data/tagged/skills_local_full_{board}_t0.60.jsonl")
if p.exists():
    for l in open(p, encoding="utf-8"):
        r = json.loads(l); sk[r["id"]] = r["skills"]
else:
    print("MISSING", p)
lc = {}; p = Path(f"data/tagged/lightcast_block_{board}.jsonl")
if p.exists():
    for l in open(p, encoding="utf-8"):
        r = json.loads(l); lc[r["id"]] = r["terms"]
else:
    print("MISSING", p)
name = {}
if Path("lexicon/skills.csv").exists():
    for r in csv.DictReader(open("lexicon/skills.csv", encoding="utf-8-sig")):
        name[r["id"]] = r.get("description", "")[:40]
members = collections.defaultdict(list)
for l in open(titles, encoding="utf-8"):
    r = json.loads(l)
    c = lab.get(r["id"])
    if c in want: members[c].append(r["id"])
for c in want:
    ids = members[c]; sc, lcc = collections.Counter(), collections.Counter()
    for i in ids: sc.update(sk.get(i, [])); lcc.update(lc.get(i, []))
    print(f"C{c} ({len(ids)})")
    print("  ESCO: " + "; ".join(f"{name.get(u, u.rsplit('/', 1)[-1])} ({v/len(ids):.0%})" for u, v in sc.most_common(6)))
    print("  Lightcast: " + "; ".join(f"{t} ({v})" for t, v in lcc.most_common(5)))
