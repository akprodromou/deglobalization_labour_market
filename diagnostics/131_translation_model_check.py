"""Does the translation model leave English titles alone? (check of the 0.7 threshold of script 90b)

Takes, per board, random distinct titles from the bands 0.5-0.6, 0.6-0.7, 0.7-0.8 and 0.8-0.9 of the local-language probability (the same
detector and the same two readings as script 90b), runs the board's Helsinki-NLP opus-mt model on them with the settings of script 90b
(4 beams, max length 96) and writes input, output and whether the text changed. Titles that really are in the local language should change; the
point is the ones that are English and change anyway. Read the changed rows by hand (column verdict: ok = a correct translation,
damage = an English title that was altered, unclear).

Run (project root; CPU is enough for 4 bands x 100 titles x 3 boards, a few minutes; first run downloads three models):
    python -m diagnostics.131_translation_model_check
    python -m diagnostics.131_translation_model_check --n 100 --boards jobbland lesjeudis jobsde
Writes docs/translation_model_check.csv (and prints the share changed per band).
Needs: pip install lingua-language-detector sentencepiece transformers sacremoses torch
"""
import argparse, csv, json, random
from collections import Counter, defaultdict
from pathlib import Path

LOCAL = {"lesjeudis": "fr", "jobsde": "de", "jobbland": "sv"}
BANDS = [(0.5, 0.6), (0.6, 0.7), (0.7, 0.8), (0.8, 0.9)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--boards", nargs="+", default=["lesjeudis", "jobsde", "jobbland"])
    ap.add_argument("--n", type=int, default=100, help="titles per band and board")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--data", default="data/tagged")
    ap.add_argument("--out", default="docs/translation_model_check.csv")
    ap.add_argument("--mock", action="store_true", help="no model: output = '[T] ' + title (tests the plumbing)")
    a = ap.parse_args()
    from lingua import Language, LanguageDetectorBuilder
    LGS = {"fr": Language.FRENCH, "de": Language.GERMAN, "sv": Language.SWEDISH}
    random.seed(a.seed)
    rows = []
    for b in a.boards:
        lang = LOCAL[b]
        LG = LGS[lang]
        det = LanguageDetectorBuilder.from_languages(Language.ENGLISH, LG).build()

        def pl(x):
            return {y.language: y.value for y in det.compute_language_confidence_values(x)}.get(LG, 0.0)

        def core(t):
            w = t.split()
            keep = [w[0]] + [x for x in w[1:] if not x[:1].isupper()] if w else []
            return " ".join(keep)

        def p_local(t):   # identical to script 90b
            if len(t) < 4:
                return 0.0
            c = core(t)
            v = pl(c) if len(c) >= 3 else 0.0
            return max(v, pl(t.lower()))

        d = Path(a.data)
        path = d / f"titles_{b}_orig.jsonl"
        if not path.exists():
            path = d / f"titles_{b}.jsonl"
        cnt = Counter()
        for l in open(path, encoding="utf-8"):
            if not l.strip():
                continue
            r = json.loads(l)
            t = (r.get("title_clean_orig") or r.get("title_clean") or "").strip()
            if r.get("has_title") and t:
                cnt[t] += 1
        P = {t: p_local(t) for t in cnt}
        sample = []
        for lo, hi in BANDS:
            ts = sorted(t for t in cnt if lo <= P[t] < hi)
            for t in random.sample(ts, min(a.n, len(ts))):
                sample.append((f"{lo:.1f}-{hi:.1f}", t))
        print(f"{b}: {len(cnt):,} distinct titles, {len(sample)} sampled", flush=True)
        if a.mock:
            out = {t: "[T] " + t for _, t in sample}
        else:
            import torch
            from transformers import MarianMTModel, MarianTokenizer
            name = f"Helsinki-NLP/opus-mt-{lang}-en"
            tok = MarianTokenizer.from_pretrained(name)
            mdl = MarianMTModel.from_pretrained(name).to("cuda" if torch.cuda.is_available() else "cpu").eval()
            order = sorted({t for _, t in sample}, key=len)
            out = {}
            for i in range(0, len(order), 64):
                bt = order[i:i + 64]
                enc = tok(bt, return_tensors="pt", padding=True, truncation=True, max_length=96).to(mdl.device)
                with torch.no_grad():
                    g = mdl.generate(**enc, num_beams=4, max_length=96)
                for s, o in zip(bt, tok.batch_decode(g, skip_special_tokens=True)):
                    out[s] = o.strip() or s
        for band, t in sample:
            rows.append(dict(board=b, band=band, p_local=round(P[t], 3), postings=cnt[t], title=t, output=out[t],
                             changed=int(out[t] != t), verdict=""))
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    c = defaultdict(lambda: [0, 0])
    for r in rows:
        c[(r["board"], r["band"])][0] += 1
        c[(r["board"], r["band"])][1] += r["changed"]
    print("\nshare of the sampled titles that the model changed")
    for k in sorted(c):
        print(f"  {k[0]:10s} {k[1]}  {c[k][1]:3d} / {c[k][0]}")
    print(f"\nwritten {a.out}: fill in the column verdict for the changed rows (ok / damage / unclear) and send the file back")


if __name__ == "__main__":
    main()
