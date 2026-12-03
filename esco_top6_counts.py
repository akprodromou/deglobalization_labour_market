import csv, json, re, sys, collections
board, tag, titles = sys.argv[1], sys.argv[2], sys.argv[3]
phr = sys.argv[4:]
lab = {}
for l in open(f"data/cluster/labels_{tag}.jsonl", encoding="utf-8"):
    r = json.loads(l); lab[r["id"]] = r["cluster"]
sk = {}
for l in open(f"data/tagged/skills_local_full_{board}_t0.60.jsonl", encoding="utf-8"):
    r = json.loads(l); sk[r["id"]] = r["skills"]
name = {}
for r in csv.DictReader(open("lexicon/skills.csv", encoding="utf-8-sig")):
    name[r["id"]] = r.get("description", "")
shown = [int(x) for x in re.findall(r"^### C(\d+):", open(f"docs/clusters_{tag}.md", encoding="utf-8").read(), re.M)]
mem = collections.defaultdict(list)
for l in open(titles, encoding="utf-8"):
    r = json.loads(l); c = lab.get(r["id"])
    if c in shown: mem[c].append(r["id"])
top6 = {}
for c in shown:
    sc = collections.Counter()
    for i in mem[c]: sc.update(sk.get(i, []))
    top6[c] = [u for u, _ in sc.most_common(6)]
print(f"{tag}: {len(shown)} listed clusters")
for p in phr:
    n = sum(any(name.get(u, u).lower().startswith(p.lower()) for u in top6[c]) for c in shown)
    print(f"  '{p}' among the six most frequent skills of {n} of {len(shown)} clusters")
