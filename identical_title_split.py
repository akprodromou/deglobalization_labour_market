import json, sys, collections
labels = {json.loads(l)["id"]: json.loads(l)["cluster"] for l in open(sys.argv[1], encoding="utf-8")}
recs = [json.loads(l) for l in open(sys.argv[2], encoding="utf-8")]
print("keys:", list(recs[0].keys()))
key = next(k for k in ("title", "title_en", "title_clean", "text") if k in recs[0])
want = sys.argv[3].strip().lower()
c = collections.Counter(labels.get(r["id"]) for r in recs if (r.get(key) or "").strip().lower() == want)
print(f"{want!r}: {sum(c.values())} postings; clusters: {dict(c.most_common())}")
