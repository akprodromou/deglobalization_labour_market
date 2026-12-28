#!/bin/bash
# Quarterly series, emergence rate and regional HHI (script 93) on the clusters of recluster_v3, three boards.
# Run from the project root with the environment active:  bash diagnostics/93_run_v3.sh
#
# Reads   data/cluster_v3/labels_<board>_A.jsonl and titles_<board>_v2_en.jsonl (downloaded from Drive, deglobalization_results/recluster_v3)
# Writes  data/cluster_v3/ and docs/cluster_v3/ only; the Month 4 files in data/cluster and docs are not touched
# Each board runs twice: ht = day-calibrated weights (the numbers of the Month 4 report, files with _wht) and page = design weights.
set -euo pipefail
IN=data/cluster_v3
DOCS=docs/cluster_v3
LJ1=lesjeudis.com_2024-08_2025-04
LJ2=lesjeudis.com_2025-05_2025-09
LJ3=lesjeudis.com_2025-10_2026-03
JD=jobs.de_2024-08_2025-04
JB=data/raw/corpus_jobbland.se
LJ_CORPUS=(data/raw/corpus_$LJ1.jsonl data/raw/corpus_$LJ2.jsonl data/raw/corpus_$LJ3.jsonl)
LJ_TAGS=(data/tagged/tags_v12_$LJ1.r71.post.jsonl data/tagged/tags_v12_$LJ2.r71.post.jsonl data/tagged/tags_v12_$LJ3.post.jsonl)
JB_CORPUS=(${JB}_2024-01_2024-12.jsonl ${JB}_2025-01_2025-12.jsonl ${JB}_2026-01_2026-08.jsonl ${JB}_2026-09_2026-09.jsonl)
JB_TAGS=(data/tagged/tags_v12_jobbland.final.post.jsonl)
JD_CORPUS=(data/raw/corpus_$JD.jsonl)
JD_TAGS=(data/tagged/tags_v12_$JD.r71.post.jsonl)

# every file must be there before anything runs
missing=0
need() { for f in "$@"; do [ -s "$f" ] || { echo "MISSING  $f"; missing=1; }; done; }
need "${LJ_CORPUS[@]}" "${LJ_TAGS[@]}" "${JB_CORPUS[@]}" "${JB_TAGS[@]}" "${JD_CORPUS[@]}" "${JD_TAGS[@]}"
for b in lesjeudis jobbland jobsde; do need $IN/labels_${b}_A.jsonl $IN/titles_${b}_v2_en.jsonl data/tagged/nuts2_$b.jsonl; done
[ $missing = 0 ] || { echo "Nothing was run."; exit 1; }
grep -q -e '"--docs"' diagnostics/93_cluster_series.py || { echo "diagnostics/93_cluster_series.py is the old version (no --docs). Nothing was run."; exit 1; }

# the labels must be those of recluster_v3
python - <<'PY'
import json
for b, n in (("lesjeudis", 184), ("jobbland", 391), ("jobsde", 97)):
    lab = [json.loads(l) for l in open(f"data/cluster_v3/labels_{b}_A.jsonl", encoding="utf-8") if l.strip()]
    ids = {str(json.loads(l)["id"]) for l in open(f"data/cluster_v3/titles_{b}_v2_en.jsonl", encoding="utf-8") if l.strip()}
    k = len({r["cluster"] for r in lab} - {-1})
    if k != n:
        raise SystemExit(f"{b}: {k} clusters in the labels file, recluster_v3 has {n}. Nothing was run.")
    if ids != {str(r["id"]) for r in lab}:
        raise SystemExit(f"{b}: labels and titles hold different postings. Nothing was run.")
    print(f"{b}: {k} clusters, {len(lab):,} postings")
PY

run() {   # board, country, then the other options
  local b=$1 c=$2; shift 2
  for m in ht page; do
    echo; echo "===== $b, weights $m ====="
    python -m diagnostics.93_cluster_series --board $b --country $c --input A --weight-mode $m \
      --labels $IN/labels_${b}_A.jsonl --titles $IN/titles_${b}_v2_en.jsonl --out $IN --docs $DOCS "$@"
  done
}
run lesjeudis FR --event InvestAI=2025-02-11 --corpus "${LJ_CORPUS[@]}" --tags "${LJ_TAGS[@]}"
run jobbland SE --event AccelerateEU=2026-04-22 --corpus "${JB_CORPUS[@]}" --tags "${JB_TAGS[@]}"
run jobsde DE --to 2025-03-31 --corpus "${JD_CORPUS[@]}" --tags "${JD_TAGS[@]}"

# one file to send back (results only, no labels, titles or postings)
python - <<'PY'
import zipfile
from pathlib import Path
z = Path("docs/cluster_v3/series_v3_review.zip")
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
    for p in sorted(Path("docs/cluster_v3").glob("emergence_*.md")) + sorted(p for k in ("series", "population", "growth", "hhi", "summary") for p in Path("data/cluster_v3").glob(f"{k}_*.csv")):
        f.write(p, p.name)
print("\nSend this file:", z)
PY
