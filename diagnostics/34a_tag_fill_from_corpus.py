"""
Part 1 of script 34 (tag fill rates by month), computed from the local corpus files
instead of the API.

Reads data/raw/corpus_<board>_<YYYY-MM>_<YYYY-MM>.jsonl, one posting per line, and for
each board and month counts the share of postings with a non-empty `occupations`,
`sectors` and `skills` list. Unlike script 34, which samples one middle page of 100
postings per month, this uses every posting in the corpus for that month.

Results go into data/raw/tag_fill.json under the same keys script 34 uses
("<board>|month|<YYYY-MM>"), with "origin": "corpus", so script 35 draws them
unchanged. Months already stored are overwritten only with --overwrite.

A tag field that is missing from every posting in a file (the corpus was saved
without it) is reported and left blank, not counted as 0%.

Usage, from the repo root:
    python -m diagnostics.34a_tag_fill_from_corpus
    python -m diagnostics.34a_tag_fill_from_corpus --source jobs.de --from 2024-08 --to 2026-04
Then fill the months the corpus does not cover from the API (stored months are skipped):
    python -m diagnostics.34_tag_fill_by_month --part 1 --source ... --from 2024-08 --to 2026-04
"""

import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

RAW = Path("data/raw")
OUT = RAW / "tag_fill.json"
BOARDS = ["kariera.gr", "lesjeudis.com", "jobbland.se", "jobs.de"]
TAGS = [("occ", "occupations"), ("sec", "sectors"), ("sk", "skills")]
DATE_KEYS = ("upload_date", "uploadDate", "date", "posted_date", "date_posted", "created_at", "published", "publication_date")
FNAME = re.compile(r"corpus_(.+)_(\d{4}-\d{2})_(\d{4}-\d{2})\.jsonl$")


def to_month(v):
    """Parse a date value in any of the usual formats to 'YYYY-MM', or None."""
    if v is None or v == "":
        return None
    if isinstance(v, (int, float)) or (isinstance(v, str) and re.fullmatch(r"\d{9,13}(\.\d+)?", v.strip())):
        x = float(v)
        if x > 1e11:              # milliseconds
            x /= 1000
        return datetime.fromtimestamp(x, tz=timezone.utc).strftime("%Y-%m")
    s = str(v).strip()
    if m := re.match(r"(\d{4})[-/.](\d{1,2})", s):                # 2024-08-15, 2024/08, 2024.08
        return f"{m.group(1)}-{int(m.group(2)):02d}"
    if m := re.match(r"(\d{1,2})[-/.](\d{1,2})[-/.](\d{4})", s):  # 15/08/2024, 15-08-2024
        return f"{m.group(3)}-{int(m.group(2)):02d}"
    if m := re.match(r"(\d{4})(\d{2})(\d{2})", s):               # 20240815
        return f"{m.group(1)}-{m.group(2)}"
    return None


def unwrap(p):
    """Some corpora wrap each posting, e.g. {"posting": {...}} or {"item": {...}}."""
    if any(k in p for k in DATE_KEYS + ("occupations", "skills")):
        return p
    for v in p.values():
        if isinstance(v, dict) and any(k in v for k in DATE_KEYS + ("occupations", "skills")):
            return v
    return p


def month_of(p):
    for k in DATE_KEYS:
        ym = to_month(p.get(k))
        if ym:
            return ym
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", nargs="+", default=BOARDS)
    ap.add_argument("--from", dest="first", default="2024-08")
    ap.add_argument("--to", dest="last", default="2026-04")
    ap.add_argument("--overwrite", action="store_true", help="replace months already in tag_fill.json")
    args = ap.parse_args()

    store = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    for src in args.source:
        files = sorted(f for f in RAW.glob("corpus_*.jsonl") if (m := FNAME.search(f.name)) and m.group(1) == src)
        if not files:
            print(f"== {src}: no corpus file, use script 34 (API) for this board")
            continue
        print(f"== {src}: {', '.join(f.name for f in files)}")
        n = defaultdict(int)
        filled = defaultdict(lambda: defaultdict(int))
        has_field = defaultdict(set)          # month -> tag fields present in at least one posting
        no_date = 0
        seen = Counter()                      # every month found, in range or not
        shown = False
        for f in files:
            with f.open(encoding="utf-8") as fh:
                for line in fh:
                    line = line.strip()
                    if not line:
                        continue
                    obj = json.loads(line)
                    if isinstance(obj.get("items"), list):     # one saved API page per line
                        posts, day_month = obj["items"], to_month(obj.get("day"))
                    else:
                        posts, day_month = [unwrap(obj)], None
                    for p in posts:
                        if not isinstance(p, dict):
                            continue
                        if not shown:
                            dv = {k: p.get(k) for k in DATE_KEYS if k in p}
                            print(f"   first posting keys: {sorted(p)[:30]}")
                            print(f"   date fields: {dv or 'none, using the page day ' + str(obj.get('day'))}")
                            shown = True
                        ym = month_of(p) or day_month
                        if not ym:
                            no_date += 1
                            continue
                        seen[ym] += 1
                        if ym < args.first or ym > args.last:
                            continue
                        n[ym] += 1
                        for t, field in TAGS:
                            if field in p:
                                has_field[ym].add(t)
                                filled[ym][t] += bool(p[field])
        if no_date:
            print(f"   {no_date:,} postings without an upload date were skipped")
        for ym in sorted(n):
            key = f"{src}|month|{ym}"
            if key in store and not args.overwrite:
                print(f"   {ym}: already stored, skipped (use --overwrite)")
                continue
            rec = {"n": n[ym], "count": n[ym], "origin": "corpus"}
            missing = [field for t, field in TAGS if t not in has_field[ym]]
            for t, _ in TAGS:
                rec[t] = round(100 * filled[ym][t] / n[ym]) if t in has_field[ym] else None
            store[key] = rec
            note = f"  (field missing from corpus: {', '.join(missing)})" if missing else ""
            print(f"   {ym}: n={n[ym]:,} occ={rec['occ']} sec={rec['sec']} sk={rec['sk']}{note}")
        y, m = int(args.first[:4]), int(args.first[5:])
        gaps = []
        while f"{y}-{m:02d}" <= args.last:
            if f"{y}-{m:02d}" not in n:
                gaps.append(f"{y}-{m:02d}")
            y, m = (y + 1, 1) if m == 12 else (y, m + 1)
        if gaps:
            print(f"   not in corpus: {', '.join(gaps)}")
        if not n and seen:
            print(f"   months found in the files: {dict(sorted(seen.items())[:40])}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(store), encoding="utf-8")
    print(f"\nWritten: {OUT}")


if __name__ == "__main__":
    main()
