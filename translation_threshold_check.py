"""Check of the 0.7 translation threshold (script 90b) against hand labels.

Sheet: translation_check_sheet.csv (50 titles per board, 10 from each 0.1-wide band of the local-language probability from 0.3 to 0.8; the
bands are drawn at random among the distinct titles of the board). Label each title in column your_label:
  L  the title is (mainly) in the board's language and would be translated by hand      M  mixed: English with local words
  E  English, or understandable as it stands                                           O  another language / unreadable
Thresholds 0.5, 0.6, 0.7 and 0.8 decide the same for every title below 0.3 (never) and from 0.8 up (always), so only the 0.3 to 0.8 bands matter.
For each threshold: titles translated that did not need it (E, O), and titles not translated that needed it (L, plus M in the second reading),
scaled from the sample to the size of each band (distinct titles and postings).
Run:  python translation_threshold_check.py translation_check_sheet.csv [label_column]   (default your_label; claude_label for the draft)
"""
import csv, sys
from collections import defaultdict
f = sys.argv[1]; col = sys.argv[2] if len(sys.argv) > 2 else "your_label"
rows = list(csv.DictReader(open(f, encoding="utf-8-sig")))
rows = [r for r in rows if r[col].strip()]
print(f"{len(rows)} labelled titles, label column {col}")
bands = defaultdict(list)
for r in rows: bands[(r["board"], r["band"])].append(r)
def est(board, T, m_is_local):
    fp_t = fp_p = fn_t = fn_p = 0.0
    for (b, band), rs in bands.items():
        if b != board: continue
        lo = float(band.split("-")[0]); n = len(rs)
        nt = int(rs[0]["band_titles"]); npost = int(rs[0]["band_postings"])
        loc = sum(r[col] == "L" or (m_is_local and r[col] == "M") for r in rs) / n
        non = sum(r[col] in ("E", "O", "?") or (not m_is_local and r[col] == "M") for r in rs) / n
        if lo >= T - 1e-9: fp_t += nt * non; fp_p += npost * non
        else: fn_t += nt * loc; fn_p += npost * loc
    return fp_t, fp_p, fn_t, fn_p
out = ["# Check of the translation threshold", "", f"Labels: column `{col}`. Sample: 10 distinct titles per band of 0.1 from 0.3 to 0.8, per board; estimates scaled to the band sizes (distinct titles / postings). Below 0.3 and from 0.8 up every threshold decides the same.", ""]
for m in (True, False):
    out += [f"## Mixed titles (M) counted as {'needing translation' if m else 'fine as they are'}", ""]
    out += ["| board | threshold | translated, not needed (titles / postings) | needed, left alone (titles / postings) |", "|---|---|---|---|"]
    for b in ("lesjeudis", "jobsde", "jobbland"):
        for T in (0.5, 0.6, 0.7, 0.8):
            a = est(b, T, m)
            out.append(f"| {b} | {T} | {a[0]:.0f} / {a[1]:.0f} | {a[2]:.0f} / {a[3]:.0f} |")
    out.append("")
out += ["## Local-language share of the sample by band", "", "| board | band | L | M | E | O or ? | of |", "|---|---|---|---|---|---|---|"]
for (b, band), rs in sorted(bands.items()):
    c = lambda k: sum(r[col] == k for r in rs)
    out.append(f"| {b} | {band} | {c('L')} | {c('M')} | {c('E')} | {c('O')+c('?')} | {len(rs)} |")
open("translation_threshold_check.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
