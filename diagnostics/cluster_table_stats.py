import json, sys, collections
import numpy as np
c = collections.Counter(json.loads(l)["cluster"] for l in open(sys.argv[1], encoding="utf-8"))
n = sum(c.values()); noise = c.pop(-1, 0); sizes = np.array(sorted(c.values(), reverse=True)); cl = n - noise
q1, med, q3 = np.percentile(sizes, [25, 50, 75])
print(f"postings {n:,}; clustered {cl:,}; clusters {len(sizes)}; noise {100*noise/n:.1f}%")
print(f"size median (Q1-Q3): {med:.0f} ({q1:.0f}-{q3:.0f}); largest {sizes[0]} ({100*sizes[0]/n:.1f}% of all postings)")
print(f"clusters below 60: {(sizes<60).sum()} ({100*(sizes<60).mean():.0f}%); top 10 share of clustered: {100*sizes[:10].sum()/cl:.1f}%")
