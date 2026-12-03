"""
Month 4 (open item 20, title route): how close is each posting title to an ESCO occupation label?

Every posting title (title_clean of titles_<board>.jsonl, postings with a title only) is compared with all ESCO occupation labels (preferred and
alternative labels, in the languages you give). The title embedding is the one already computed by script 92 (multilingual-e5-large, "query: " prefix,
normalised, cached as emb_<board>.npy); the ESCO labels are embedded with the same model and prefix. For each posting the best label and its cosine are kept.
A cluster whose titles are far from every label (low median cosine, few exact matches) is a candidate for an occupation that ESCO does not name;
a cluster whose titles sit on one ESCO label is an existing occupation. A low score also arises from noisy or long titles, so the report lists the titles.

Cosines of e5 embeddings are compressed (most pairs 0.7 to 1.0), so a cut-off is not meaningful by itself. The report therefore gives, for each cluster,
the median cosine, the share of postings with an exact label match and the share at or above two cut-offs (--high, --mid), and the percentile of the cluster
median among all clusters of the board.

Needs a GPU for the embedding of the ESCO labels (about 100,000 labels with four languages); run it in Colab (notebook colab_esco_titles.ipynb).

ESCO files: <esco-dir>/occupations_<lang>.csv (columns conceptUri, iscoGroup, preferredLabel, altLabels; labels in altLabels separated by new lines).
Languages missing in the folder are skipped and listed in the report.

Options
    --board lesjeudis|jobsde|jobbland
    --langs en fr de sv         ESCO languages to use
    --clusters 33 68 ...        clusters shown in the first table (the selected clusters)
    --tags <files>              Month 3 tag files, to compare flagged and other postings (optional)
    --min-intensity medium
    --high 0.92 --mid 0.88      cut-offs
    --bottom 15                 clusters (with at least --min-postings postings) with the lowest median shown in a second table
    --mock                      pipeline test without the model (character n-grams)

Run (Colab, working directory with data/tagged/titles_<board>.jsonl, data/cluster/emb_<board>.npy, data/cluster/labels_<board>_A.jsonl, esco_dataset/):
    !python 118_esco_titles.py --board lesjeudis --langs en fr de sv --clusters 33 68 137 130 139

Writes: docs/esco_titles_<board>.md, data/cluster/esco_titles_<board>.csv (one row per posting with a title: id, cluster, title, best_cosine, best_label, best_uri, exact)
"""
import argparse
import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

CH = ["reshoring", "defense", "critical materials", "energy security", "trade compliance", "diversification"]
INT_RANK = {"low": 0, "medium": 1, "high": 2}


def norm(s):
    s = unicodedata.normalize("NFKC", s or "").lower()
    s = re.sub(r"\b[hfm]\s*/\s*[hfm]\b|\([hfm]\s*/\s*[hfm](\s*/\s*[dx])?\)|\(m/w/d\)|\(w/m/d\)", " ", s)
    return re.sub(r"[^\w]+", " ", s).strip()


def read_esco(esco_dir, langs):
    labels, seen, found, missing = [], set(), [], []
    for lg in langs:
        p = Path(esco_dir) / f"occupations_{lg}.csv"
        if not p.exists():
            missing.append(lg)
            continue
        found.append(lg)
        with open(p, encoding="utf-8-sig") as f:
            for r in csv.DictReader(f):
                uri = r.get("conceptUri", "")
                isco = r.get("iscoGroup", "")
                pref = (r.get("preferredLabel") or "").strip()
                alts = [x.strip() for x in re.split(r"[\n\r]+", r.get("altLabels") or "") if x.strip()]
                for lab in [pref] + alts:
                    k = (uri, norm(lab))
                    if lab and k not in seen and norm(lab):
                        seen.add(k)
                        labels.append((uri, isco, pref if lg == "en" else lab, lab, lg))
    return labels, found, missing


def embed(texts, model_name, mock, batch=256):
    if mock:
        from sklearn.decomposition import TruncatedSVD
        from sklearn.feature_extraction.text import TfidfVectorizer
        X = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)).fit_transform(texts)
        e = TruncatedSVD(min(32, X.shape[1] - 1), random_state=0).fit_transform(X)
        return (e / (np.linalg.norm(e, axis=1, keepdims=True) + 1e-9)).astype("float32")
    from sentence_transformers import SentenceTransformer
    m = SentenceTransformer(model_name, device="cuda")
    return m.encode(["query: " + t for t in texts], batch_size=batch, normalize_embeddings=True, show_progress_bar=True).astype("float32")


def best_match(Q, L, chunk=2048):
    """for each row of Q the index and cosine of the best row of L"""
    try:
        import torch
        dev = "cuda" if torch.cuda.is_available() else "cpu"
        Lt = torch.tensor(L, device=dev, dtype=torch.float16 if dev == "cuda" else torch.float32)
        idx, val = [], []
        for i in range(0, len(Q), chunk):
            q = torch.tensor(Q[i:i + chunk], device=dev, dtype=Lt.dtype)
            s = q @ Lt.T
            v, j = s.max(dim=1)
            idx.append(j.cpu().numpy()); val.append(v.float().cpu().numpy())
        return np.concatenate(idx), np.concatenate(val)
    except ImportError:
        idx, val = [], []
        for i in range(0, len(Q), 512):
            s = Q[i:i + 512] @ L.T
            idx.append(s.argmax(1)); val.append(s.max(1))
        return np.concatenate(idx), np.concatenate(val)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True)
    ap.add_argument("--input", default="A")
    ap.add_argument("--esco-dir", default="esco_dataset")
    ap.add_argument("--langs", nargs="+", default=["en", "fr", "de", "sv"])
    ap.add_argument("--clusters", nargs="*", type=int, default=[])
    ap.add_argument("--tags", nargs="*")
    ap.add_argument("--min-intensity", choices=["low", "medium", "high"], default="medium")
    ap.add_argument("--high", type=float, default=0.92)
    ap.add_argument("--mid", type=float, default=0.88)
    ap.add_argument("--bottom", type=int, default=15)
    ap.add_argument("--min-postings", type=int, default=40)
    ap.add_argument("--model", default="intfloat/multilingual-e5-large")
    ap.add_argument("--mock", action="store_true")
    a = ap.parse_args()

    labels, found, missing = read_esco(a.esco_dir, a.langs)
    if not labels:
        raise SystemExit(f"no ESCO occupation files found in {a.esco_dir} for {a.langs}")
    print(f"ESCO labels: {len(labels):,} (languages {found}; missing {missing})")

    recs = [json.loads(l) for l in open(f"data/tagged/titles_{a.board}.jsonl", encoding="utf-8") if l.strip()]
    emb = np.load(f"data/cluster/emb_{a.board}.npy")
    if len(emb) != len(recs):
        raise SystemExit(f"embeddings ({len(emb)}) and titles ({len(recs)}) differ in length")
    lab = {}
    for l in open(f"data/cluster/labels_{a.board}_{a.input}.jsonl", encoding="utf-8"):
        if l.strip():
            r = json.loads(l); lab[str(r["id"])] = int(r["cluster"])
    flag = {}
    for p in a.tags or []:
        for l in open(p, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                if r.get("ok") and r.get("channel") in CH and INT_RANK.get(r.get("intensity") or "", -1) >= INT_RANK[a.min_intensity]:
                    flag[str(r["posting_id"])] = r["channel"]

    rows = [i for i, r in enumerate(recs) if r.get("has_title") and (r.get("title_clean") or "").strip()]
    print(f"postings with a title: {len(rows):,} of {len(recs):,}")

    # unique titles keep the matrix small
    key = [norm(recs[i]["title_clean"]) for i in rows]
    first = {}
    for i, k in zip(rows, key):
        first.setdefault(k, i)
    uk = list(first)
    Q = emb[[first[k] for k in uk]].astype("float32")

    # ESCO label embeddings, cached
    cache = Path(f"data/cluster/esco_label_emb_{'_'.join(found)}.npy")
    texts = [x[3] for x in labels]
    if a.mock:
        both = embed([recs[first[k]]["title_clean"] for k in uk] + texts, a.model, True)
        Q, L = both[:len(uk)], both[len(uk):]
    elif cache.exists() and len(np.load(cache, mmap_mode="r")) == len(texts):
        L = np.load(cache)
        print("ESCO label embeddings loaded from", cache)
    else:
        L = embed(texts, a.model, False)
        np.save(cache, L)
    j, v = best_match(Q, L)
    exact_set = defaultdict(list)
    for t, x in zip(texts, labels):
        exact_set[norm(t)].append(x)
    best = {k: (float(v[n]), labels[j[n]], k in exact_set) for n, k in enumerate(uk)}

    out_rows = []
    for i, k in zip(rows, key):
        c, x, ex = best[k]
        out_rows.append({"id": recs[i]["id"], "cluster": lab.get(str(recs[i]["id"]), -1), "title": recs[i]["title_clean"], "best_cosine": round(c, 4),
                         "best_label": x[3], "best_uri": x[0], "best_lang": x[4], "exact": int(ex)})
    Path("data/cluster").mkdir(parents=True, exist_ok=True)
    with open(f"data/cluster/esco_titles_{a.board}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0])); w.writeheader(); w.writerows(out_rows)

    by = defaultdict(list)
    for r in out_rows:
        by[r["cluster"]].append(r)
    allc = np.array([r["best_cosine"] for r in out_rows])
    cl_med = {c: float(np.median([r["best_cosine"] for r in rs])) for c, rs in by.items() if c >= 0}
    meds = np.array(sorted(cl_med.values()))

    def line(c):
        rs = by[c]
        cs = np.array([r["best_cosine"] for r in rs])
        pct = 100 * (meds < cl_med[c]).mean()
        top_t = Counter(r["title"].strip() for r in rs).most_common(3)
        top_l = Counter(r["best_label"] for r in rs).most_common(2)
        return (f"| {c} | {len(rs):,} | {np.median(cs):.3f} | {100 * np.mean([r['exact'] for r in rs]):.0f}% | {100 * (cs >= a.high).mean():.0f}% | {100 * (cs >= a.mid).mean():.0f}% | {pct:.0f} | "
                + "; ".join(f"{t[:45]} ({n})" for t, n in top_t) + " | " + "; ".join(f"{t[:40]} ({n})" for t, n in top_l) + " |")

    head = ["| cluster | titles | median cosine | exact label match | cosine ≥ high | cosine ≥ mid | percentile of median among clusters | most frequent titles | most frequent best ESCO labels |", "|---|---|---|---|---|---|---|---|---|"]
    md = [f"# Posting titles against ESCO occupation labels: {a.board}, input {a.input}", "",
          f"ESCO labels used: {len(labels):,} (preferred and alternative labels; languages {', '.join(found)}" + (f"; missing {', '.join(missing)}" if missing else "") + "). "
          f"Postings with a title: {len(rows):,} ({len(uk):,} distinct normalised titles). Board: median best cosine {np.median(allc):.3f}, exact label match {100 * np.mean([r['exact'] for r in out_rows]):.0f}% of postings; "
          f"cut-offs high {a.high}, mid {a.mid}. The cosines come from multilingual-e5-large and are compressed, so compare clusters with each other and with the board, not with a fixed cut-off. "
          "A low value can come from a new occupation, from titles that are long or noisy, or from a language ESCO does not cover in the file set.", ""]
    if flag:
        fl = np.array([r["best_cosine"] for r in out_rows if str(r["id"]) in flag])
        nf = np.array([r["best_cosine"] for r in out_rows if str(r["id"]) not in flag])
        if len(fl):
            md += [f"Flagged postings (tag intensity {a.min_intensity} or higher, with a title): {len(fl):,}, median cosine {np.median(fl):.3f}, share ≥ high {100 * (fl >= a.high).mean():.0f}%. "
                   f"Other postings: {len(nf):,}, median {np.median(nf):.3f}, share ≥ high {100 * (nf >= a.high).mean():.0f}%.", ""]
    if a.clusters:
        md += ["## Selected clusters", ""] + head + [line(c) for c in a.clusters if c in by]
        md += [""]
    cand = [c for c, rs in by.items() if c >= 0 and len(rs) >= a.min_postings]
    cand.sort(key=lambda c: cl_med[c])
    md += [f"## The {a.bottom} clusters with the lowest median cosine (at least {a.min_postings} titles)", ""] + head + [line(c) for c in cand[:a.bottom]]
    md += ["", f"## The {a.bottom} clusters with the highest median cosine", ""] + head + [line(c) for c in cand[::-1][:a.bottom]]
    Path("docs").mkdir(exist_ok=True)
    Path(f"docs/esco_titles_{a.board}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"docs/esco_titles_{a.board}.md written")


if __name__ == "__main__":
    main()
