"""
Month 4, step 2b: translate the titles that are not in English, so that input A of the clustering is in one language.

Why. The API translates descriptions into English in every quarter, but the TITLE is translated only in some quarters: in 2024-Q4 and
2025-Q1 the titles of all three boards come in the original language (French on lesjeudis, German on jobs.de, Swedish on jobbland;
30 to 90% of the titles of those two quarters, 2 to 10% elsewhere). Input A clusters on the title alone, so one occupation then sits in two
clusters, one per language, and a cluster can 'appear' or 'disappear' only because its title language changed (see docs/title_language_<board>.md).

What it does. Reads data/tagged/titles_<board>.jsonl (script 90), finds the titles written in the board's local language and translates
only those, with a local machine-translation model (Helsinki-NLP opus-mt, <language> -> English; no API, no cost). All other titles are
left exactly as they are. A title is translated when a two-language detector (lingua, English against the board's language only) gives the
local language a probability of at least 0.5 (--p-local): with two languages, 0.5 is the detector's own majority decision (the local language is
more likely than English), so the rule has no free parameter. Earlier versions used 0.7, a value set by hand that a check of 100 titles per 0.1 band
between 0.5 and 0.9 (docs/translation_model_check.csv, script 131) did not support. The detector reads the title in two ways and takes the larger probability: without its capitalised names after the first word (so that "Dentist at Lövånger Dentistry" is not read as Swedish) and the whole title in lower case (so that Title Case French such as "Chef de Projet IT" is still read as French). The second reading was added after the first pass left about 430 French titles of 2024-Q4 and 2025-Q1 untranslated on Lesjeudis (--core-only gives the first rule). Two candidates make short titles reliable ("Taxi driver" 0.46 and "Controller" stay, "Sjuksköterska"
1.0 is translated); a title that is English with a local place name ("Dentist at Lövånger Dentistry") can still be translated. This is NOT harmless: the
translation model sometimes alters English titles, above all on jobbland, where English and Swedish share words ("Store employee" -> "Great employer");
see docs/translation_model_check.csv and the check in Appendix F. Titles shorter than 4 characters and postings without a title are
never translated. The report lists 30 borderline titles (probability 0.3 to the limit) that were left alone.
Needs: pip install lingua-language-detector sentencepiece transformers sacremoses

Output.
  data/tagged/titles_<board>_orig.jsonl   copy of the input (made once; later runs read from it, so the step can be repeated)
  data/tagged/titles_<board>.jsonl        same records; title_clean is the translated title where one was made, and the record gains
                                          title_clean_orig (the title before translation) and translated (true / false)
  docs/title_translation_<board>.md       share translated by quarter, local-language share by quarter before and after (the same
                                          detector on the translated text), 40 random before / after pairs, the 30 most frequent
                                          translated titles, titles left alone although another language was detected
After this step delete the board's embedding cache (data/cluster/emb_<board>.npy): script 92 reuses a cache only if its length equals the
number of texts, and the texts have changed. Then run script 92 again (input A), then script 93.

Run (project root, GPU recommended; the colab notebook does all of this):
    python -m diagnostics.90b_translate_titles --board jobbland
    python -m diagnostics.90b_translate_titles --board lesjeudis --lang fr
    python -m diagnostics.90b_translate_titles --board jobsde --mock          # no model: tags titles with [T] to test the plumbing
"""
import argparse
import json
import random
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path

LOCAL = {"lesjeudis": "fr", "jobsde": "de", "jobbland": "sv"}

def quarter(day):
    return f"{day[:4]}-Q{(int(day[5:7]) - 1) // 3 + 1}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True, choices=list(LOCAL))
    ap.add_argument("--lang", default=None, help="local language of the board's titles (default: fr lesjeudis, de jobsde, sv jobbland)")
    ap.add_argument("--titles", default=None, help="default data/tagged/titles_<board>.jsonl")
    ap.add_argument("--model", default=None, help="default Helsinki-NLP/opus-mt-<lang>-en")
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--p-local", type=float, default=0.5, help="0.5 = the detector's majority decision between English and the local language")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--core-only", action="store_true", help="old rule: read the title without its capitalised names only (misses French titles written in Title Case)")
    ap.add_argument("--mock", action="store_true", help="no model: translation = '[T] ' + title (tests the plumbing)")
    a = ap.parse_args()
    from lingua import Language, LanguageDetectorBuilder
    lang = a.lang or LOCAL[a.board]
    LG = {"fr": Language.FRENCH, "de": Language.GERMAN, "sv": Language.SWEDISH}[lang]
    det = LanguageDetectorBuilder.from_languages(Language.ENGLISH, LG).build()
    path = Path(a.titles or f"data/tagged/titles_{a.board}.jsonl")
    orig = path.with_name(f"titles_{a.board}_orig.jsonl")
    if not orig.exists():
        shutil.copy(path, orig)
        print(f"copied {path} -> {orig}")
    recs = [json.loads(l) for l in open(orig, encoding="utf-8") if l.strip()]
    print(f"{len(recs):,} postings read from {orig}")

    cache = {}

    def core(t):
        # names (capitalised words after the first word: "Pressbyrån Strömstad", "Lövånger Dentistry") are the same in every language and
        # would read as local; the detector sees the title without them
        w = t.split()
        keep = [w[0]] + [x for x in w[1:] if not x[:1].isupper()] if w else []
        return " ".join(keep)

    def p_local(t):
        if len(t) < 4:
            return 0.0
        if t not in cache:
            def pl(x):
                return {y.language: y.value for y in det.compute_language_confidence_values(x)}.get(LG, 0.0)
            c = core(t)
            v = pl(c) if len(c) >= 3 else 0.0
            if not a.core_only:
                v = max(v, pl(t.lower()))    # whole title in lower case: "Chef de Projet IT" keeps its French words
            cache[t] = v
        return cache[t]

    def is_local(t):
        return p_local(t) >= a.p_local

    todo = sorted({r["title_clean"] for r in recs if r.get("has_title") and (r.get("title_clean") or "").strip() and is_local(r["title_clean"].strip())})
    print(f"{len(todo):,} distinct titles to translate ({lang} -> en)")
    tr = {}
    if a.mock:
        tr = {t: "[T] " + t for t in todo}
    else:
        import torch
        from transformers import MarianMTModel, MarianTokenizer
        name = a.model or f"Helsinki-NLP/opus-mt-{lang}-en"
        tok = MarianTokenizer.from_pretrained(name)
        mdl = MarianMTModel.from_pretrained(name).to("cuda" if torch.cuda.is_available() else "cpu").eval()
        order = sorted(todo, key=len)
        for i in range(0, len(order), a.batch):
            b = order[i:i + a.batch]
            enc = tok(b, return_tensors="pt", padding=True, truncation=True, max_length=96).to(mdl.device)
            with torch.no_grad():
                out = mdl.generate(**enc, num_beams=4, max_length=96)
            for s, o in zip(b, tok.batch_decode(out, skip_special_tokens=True)):
                tr[s] = o.strip() or s
            if (i // a.batch) % 20 == 0:
                print(f"  {i + len(b):,} / {len(order):,}", flush=True)

    n_tr = 0
    per = defaultdict(lambda: [0, 0, 0, 0])   # titled, local before, translated, local after
    border = {}
    pairs = []
    freq = Counter()
    with open(path, "w", encoding="utf-8") as f:
        for r in recs:
            t = (r.get("title_clean") or "").strip()
            q = quarter(r["day"])
            r = dict(r)
            r["title_clean_orig"] = r.get("title_clean")
            r["translated"] = False
            if r.get("has_title") and t:
                per[q][0] += 1
                loc = t in tr
                per[q][1] += loc
                if loc:
                    r["title_clean"] = tr[t]
                    r["translated"] = True
                    n_tr += 1
                    per[q][2] += 1
                    freq[(t, tr[t])] += 1
                    pairs.append((t, tr[t]))
                    per[q][3] += is_local(tr[t])
                elif 0.3 <= p_local(t) < a.p_local:
                    border[t] = p_local(t)
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{n_tr:,} postings now carry a translated title; written {path}")

    random.seed(a.seed)
    md = [f"# Title translation: {a.board} ({lang} -> en)", "",
          f"{len(recs):,} postings; {n_tr:,} titles translated ({len(todo):,} distinct). Model: {'mock' if a.mock else (a.model or f'Helsinki-NLP/opus-mt-{lang}-en')}. "
          f"Rule: two-language detector (English against {lang}) gives the local language a probability of at least {a.p_local}.", "",
          "## By quarter", "",
          "| quarter | titled postings | local before | share before | translated | local after (same rule on the translation) | share after |", "|---|---|---|---|---|---|---|"]
    for q in sorted(per):
        n, b, t_, af = per[q]
        md.append(f"| {q} | {n:,} | {b:,} | {b / n:.1%} | {t_:,} | {af:,} | {af / n:.1%} |")
    md += ["", "Local after counts titles that the detector still reads as the local language after translation (names, words that are the same in both languages); "
           "it should be small and about equal in every quarter.", "", "## 40 random before / after pairs", ""]
    md += [f"- `{x}`  ->  `{y}`" for x, y in random.sample(pairs, min(40, len(pairs)))]
    md += ["", "## The 30 most frequent translated titles", ""]
    md += [f"- {n}x `{x}`  ->  `{y}`" for (x, y), n in freq.most_common(30)]
    md += ["", "## Borderline titles left alone (probability of the local language from 0.3 to the limit)", ""]
    md += [f"- {v:.2f} `{x}`" for x, v in random.sample(sorted(border.items()), min(30, len(border)))] or ["none"]
    Path("docs").mkdir(exist_ok=True)
    Path(f"docs/title_translation_{a.board}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:30]))


if __name__ == "__main__":
    main()
