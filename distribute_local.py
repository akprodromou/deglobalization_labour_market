"""Run on your PC. Usage (from anywhere):
    python distribute_local.py "C:\\Users\\akpro\\Downloads\\transfer_for_local.zip"
Unpacks the zip and copies each file to its folder under the project root."""
import sys, zipfile, shutil, tempfile
from pathlib import Path
ROOT = Path(r"C:\Users\akpro\Desktop\deglobalization_labour")
z = Path(sys.argv[1])
tmp = Path(tempfile.mkdtemp())
zipfile.ZipFile(z).extractall(tmp)
def dest(n):
    if n.startswith("labels_"): return ROOT/"data/cluster"/n
    if n.startswith("nuts2_") or n.startswith("skills_local_full_") or n.startswith("lightcast_block_"): return ROOT/"data/tagged"/n
    if n.startswith("corpus_"): return ROOT/"data/raw"/n
    if n.startswith("titles_"): return ROOT/"data/tagged"/n
    return None
for f in sorted(tmp.iterdir()):
    d = dest(f.name)
    if d is None: print("skipped", f.name); continue
    d.parent.mkdir(parents=True, exist_ok=True)
    if d.exists(): shutil.copy2(d, d.with_suffix(d.suffix + ".bak"))
    shutil.copy2(f, d); print("->", d)
# jobbland_inf has the same postings as jobbland: reuse the skills file if no _inf copy was found
a = ROOT/"data/tagged/skills_local_full_jobbland_inf_t0.60.jsonl"
b = ROOT/"data/tagged/skills_local_full_jobbland_t0.60.jsonl"
if not a.exists() and b.exists(): shutil.copy2(b, a); print("copied jobbland skills as jobbland_inf")
shutil.rmtree(tmp)
