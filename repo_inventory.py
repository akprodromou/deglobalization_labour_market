"""Inventory of the git-tracked files: size, last commit date, whether another tracked text file mentions the file name, and a category.
Writes repo_inventory.csv (send it to Claude) and prints a summary. Run from the project root:  python repo_inventory.py
Nothing is changed or deleted."""
import csv, subprocess, re, os, collections
files = subprocess.check_output(["git", "ls-files"], text=True).splitlines()
TEXT = (".py", ".qmd", ".md", ".sh", ".ipynb", ".yml", ".yaml", ".txt", ".toml", ".cff")
texts = {}
for f in files:
    if f.lower().endswith(TEXT) and os.path.exists(f) and os.path.getsize(f) < 3_000_000:
        try: texts[f] = open(f, encoding="utf-8", errors="ignore").read()
        except Exception: pass
blob = "\n".join(texts.values())
def last_commit(f):
    return subprocess.run(["git", "log", "-1", "--format=%as", "--", f], capture_output=True, text=True).stdout.strip()
def category(f):
    p = f.replace("\\", "/")
    if re.search(r"(^|/)(archive|backup|old|before_|pass1|double_translated)", p): return "archive/backup"
    if re.search(r"_wpage|_wcap|_wlog|_month\.|_pass1|_orig|_before", p): return "old variant"
    if p.endswith((".html",)) or "_files/" in p: return "rendered output"
    if p.startswith("data/raw") or p.startswith("data/tagged"): return "data"
    if p.startswith("data/cluster"): return "cluster data"
    if p.startswith("docs/fig"): return "figure"
    if p.startswith("docs"): return "report"
    if p.startswith("diagnostics"): return "script"
    if p.startswith("deliverables"): return "deliverable"
    return "other"
rows = []
for f in files:
    name = os.path.basename(f)
    refs = sum(1 for g, t in texts.items() if g != f and name in t)
    size = os.path.getsize(f) if os.path.exists(f) else 0
    rows.append([f, round(size / 1e6, 3), last_commit(f), refs, category(f)])
with open("repo_inventory.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh); w.writerow(["path", "MB", "last_commit", "mentioned_in_n_files", "category"]); w.writerows(rows)
c = collections.Counter(r[4] for r in rows); s = collections.defaultdict(float)
for r in rows: s[r[4]] += r[1]
print(f"{len(rows)} tracked files")
for k, v in c.most_common(): print(f"  {k:18s} {v:5d} files {s[k]:8.1f} MB")
print("written repo_inventory.csv")
