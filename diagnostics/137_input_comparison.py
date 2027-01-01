"""
Month 4 follow-up: the comparisons behind the choice of the clustering, on the final titles (recluster_v3) and the complete skills files.
Runs on Colab. The functions for the graph, the Laplacian Score, the Tukey fence and the embedding are those of script 92.

Parts (each finished clustering is kept in --out, so an interrupted run continues where it stopped)
  check       only to find out which run made the table of the report: Month 4 titles as written, once with the settings of the report and the
              skills up to 2025-09-30, once with the settings of the files in dv_p05 (limit 1.0, fixed 5% cut, skills in 20 and terms in 10 postings)
  inputs      lesjeudis: A, D v2 and D v3, D for the Laplacian thresholds 0.7, 0.8, 0.9 and 1.0; seeds 1, 2 and 3 (the report uses seed 1)
  algorithms  the three boards, input A: HDBSCAN eom and leaf, k-means and Ward; k-means with k = 25, 50, 100, 200, 400
  grid        lesjeudis, input A: min_cluster_size and min_samples
  neighbours  jobbland, input A: UMAP n_neighbors 15, 30, 45
  scores      how many ESCO skills and Lightcast terms each board keeps (boards whose skills files are given)

Rules, as in the report and in the "nomin08" files of 25 November: only Lightcast terms with selected = 1; every item with at least one posting is scored; the Tukey fence is computed over all ESCO skills of the board; blocks have
unit length x weight, are joined to the title embedding and normalised again. D v2 = weights 0.5 / 0.5; D v3 = 0.25 / 0.25 and the Tukey cut.
The labels of the seed 1 runs are also written as labels_lesjeudis_<input>.jsonl for script 122 (C_NPMI).
Silhouette: random sample of 10,000 postings of the board (seed 1), noise left out, Euclidean distance in the 10-dimensional UMAP space.
"""
import argparse
import csv
import importlib
import json
from collections import Counter
from pathlib import Path

import numpy as np

c92 = importlib.import_module("diagnostics.92_cluster_postings")
CUT = "2025-09-30"
FINAL = {"lesjeudis": 184, "jobsde": 97, "jobbland": 391}
VERSIONS = {"Dv2": (0.5, 0.5, False), "Dv3": (0.25, 0.25, True)}


def by_id(path, field):
    return {str(r["id"]): (str(r.get("day", ""))[:10], r[field]) for r in c92.load_jsonl(path)}


def docs_for(ids, table, upto=None, allowed=None):
    out = []
    for i in ids:
        day, items = table.get(i, ("", []))
        if upto and day > upto:
            items = []
        out.append(sorted({t for t in items if allowed is None or t in allowed}))
    return out


def block(docs, dim, min_df, w):
    """tf-idf, TruncatedSVD, unit length x weight; None when fewer than 3 items are left (the rule of script 92)."""
    from sklearn.decomposition import TruncatedSVD
    from sklearn.feature_extraction.text import TfidfVectorizer
    try:
        x = TfidfVectorizer(analyzer=lambda d: d, min_df=min_df, sublinear_tf=True).fit_transform(docs)
    except ValueError:
        return None, 0
    if x.shape[1] < 3:
        return None, x.shape[1]
    z = TruncatedSVD(min(dim, x.shape[1] - 1), random_state=0).fit_transform(x)
    n = np.linalg.norm(z, axis=1, keepdims=True)
    return (np.where(n > 1e-9, z / np.maximum(n, 1e-9), 0.0) * w).astype("float32"), x.shape[1]


class InputD:
    """The skill blocks of one board; the graph and the scores are computed once."""

    def __init__(self, e, esco, lc):
        self.e, self.esco, self.lc = e, esco, lc
        self.graph = c92.knn_graph(e, 5)
        n = Counter(t for d in esco for t in d)
        self.fence = c92.tukey_cut(esco, 1)
        self.common = {t for t, c in n.items() if self.fence and c / len(esco) > self.fence}
        self.scores = {"esco": c92.laplacian_filter(esco, self.graph, 1, 9)[1], "lightcast": c92.laplacian_filter(lc, self.graph, 1, 9)[1]}

    def kept(self, version, ls_max):
        drop = self.common if VERSIONS[version][2] else set()
        return ({t for t, (_, s) in self.scores["esco"].items() if s < ls_max and t not in drop},
                {t for t, (_, s) in self.scores["lightcast"].items() if s < ls_max})

    def p05(self, version):
        """The settings that the files in dv_p05 show."""
        def keep(docs, scores, n_min):
            n = Counter(t for d in docs for t in d)
            drop = {t for t, c in n.items() if VERSIONS[version][2] and c / len(docs) > 0.05}
            ok = {t for t, (c, x) in scores.items() if c >= n_min and x < 1.0 and t not in drop}
            return [[t for t in d if t in ok] for d in docs], len(ok)
        de, ne = keep(self.esco, self.scores["esco"], 20)
        dl, nl = keep(self.lc, self.scores["lightcast"], 10)
        w_e, w_l, _ = VERSIONS[version]
        x = np.hstack([self.e] + [b for b in (block(de, 100, 5, w_e)[0], block(dl, 20, 3, w_l)[0]) if b is not None])
        return x / np.linalg.norm(x, axis=1, keepdims=True), {"esco_kept": ne, "lightcast_kept": nl}

    def counts(self, version, ls_max):
        ke, kl = self.kept(version, ls_max)
        scored = len(self.scores["esco"]) - (len(self.common) if VERSIONS[version][2] else 0)
        return {"esco_scored": scored, "esco_kept": len(ke), "lightcast_scored": len(self.scores["lightcast"]), "lightcast_kept": len(kl),
                "postings_with_esco": sum(any(t in ke for t in d) for d in self.esco),
                "postings_with_lightcast": sum(any(t in kl for t in d) for d in self.lc)}

    def matrix(self, version, ls_max):
        ke, kl = self.kept(version, ls_max)
        w_e, w_l, _ = VERSIONS[version]
        be, ne = block([[t for t in d if t in ke] for d in self.esco], 100, 1, w_e)
        bl, nl = block([[t for t in d if t in kl] for d in self.lc], 20, 1, w_l)
        x = np.hstack([self.e] + [b for b in (be, bl) if b is not None])
        return x / np.linalg.norm(x, axis=1, keepdims=True), {**self.counts(version, ls_max), "esco_columns": ne, "lightcast_columns": nl}


def umap10(x, seed=1, nn=30):
    import umap
    return umap.UMAP(n_neighbors=nn, n_components=10, min_dist=0.0, metric="cosine", random_state=seed).fit_transform(x)


def hdb(u, size=40, samples=10, how="eom"):
    import hdbscan
    h = hdbscan.HDBSCAN(min_cluster_size=size, min_samples=samples, metric="euclidean", cluster_selection_method=how, gen_min_span_tree=True).fit(u)
    return h.labels_, float(h.relative_validity_)


def silhouette(u, lab, only=None, size=10000):
    """only: score the same sampled postings, restricted to this mask."""
    from sklearn.metrics import silhouette_score
    s = np.arange(len(lab)) if len(lab) <= size else np.random.default_rng(1).choice(len(lab), size, replace=False)
    ok = s[(lab[s] >= 0) & (True if only is None else only[s])]
    return round(float(silhouette_score(u[ok], lab[ok])), 4) if len(set(lab[ok])) > 1 else None


def shape(lab):
    size = np.bincount(lab[lab >= 0]) if (lab >= 0).any() else np.array([0])
    return {"clusters": int(lab.max()) + 1, "noise": round(float((lab < 0).mean()), 4), "median_size": float(np.median(size)), "under_60": int((size < 60).sum())}


def ward(u, k):
    import fastcluster                      # exact Ward without a distance matrix (54,000 postings would need 12 GB)
    from scipy.cluster.hierarchy import fcluster
    return fcluster(fastcluster.linkage_vector(u.astype("float64"), method="ward"), k, criterion="maxclust") - 1


def write_csv(path, rows):
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, keys)
        w.writeheader()
        w.writerows(rows)


class Runs:
    def __init__(self, out):
        self.out = Path(out)
        self.out.mkdir(parents=True, exist_ok=True)

    def get(self, name, make, seed=1, nn=30):
        """UMAP + HDBSCAN 40 / 10 of one input; make() returns (matrix, information) and is only called when the run isn't there yet."""
        p = self.out / f"run_{name}.npz"
        if not p.exists():
            x, info = make()
            u = umap10(x, seed, nn).astype("float32")
            lab, rv = hdb(u)
            tmp = p.with_name("part_" + p.name)
            np.savez_compressed(tmp, u=u, lab=lab.astype("int32"), rv=rv, info=json.dumps(info))
            tmp.replace(p)
        z = np.load(p)
        u, lab = z["u"], z["lab"]
        row = {"run": name, **shape(lab), "silhouette": silhouette(u, lab), "relative_validity": round(float(z["rv"]), 4), **json.loads(str(z["info"]))}
        print("  " + ", ".join(f"{k} {v}" for k, v in row.items()), flush=True)
        return u, lab, row


def write_labels(path, recs, lab):
    with open(path, "w", encoding="utf-8") as f:
        for r, c in zip(recs, lab):
            f.write(json.dumps({"id": r["id"], "day": r.get("day"), "cluster": int(c)}) + "\n")


def titles(path):
    recs = c92.load_jsonl(path)
    return [str(r["id"]) for r in recs], [c92.text_a(r) for r in recs]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--data", default="data/input_comparison", help="folder with the files that the notebook collects")
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--model", default="intfloat/multilingual-e5-large")
    ap.add_argument("--mock", action="store_true", help="test on made-up data, without the embedding model")
    a = ap.parse_args()
    from sklearn.cluster import KMeans
    from sklearn.metrics import adjusted_rand_score
    S, runs = Path(a.data), Runs(a.out)
    out = runs.out
    with open(S / "lightcast_block_terms.csv", encoding="utf-8-sig") as f:
        allowed = {r["term"] for r in csv.DictReader(f) if str(r.get("selected", "")).strip() == "1"}
    esco, lc = by_id(S / "skills_lesjeudis.jsonl", "skills"), by_id(S / "lightcast_lesjeudis.jsonl", "terms")

    # ---------------------------------------------------------------- check
    if (S / "month4_titles.jsonl").exists():
        print("\n== check: which run made the table of the report (A 182, D v2 106, D v3 131 clusters)", flush=True)
        recs = c92.load_jsonl(S / "month4_titles.jsonl")
        ids, txt = [str(r["id"]) for r in recs], [c92.text_a(r) for r in recs]
        e = c92.embed_titles(txt, a.model, str(out / "emb_month4.npy"), a.mock)
        old = {str(r["id"]): int(r["cluster"]) for r in c92.load_jsonl(S / "month4_labels.jsonl")}
        old = np.array([old[i] for i in ids])
        u, lab, row = runs.get("check_A", lambda: (e, {}))
        rows = [{**row, "ari_with_month4": round(float(adjusted_rand_score(old, lab)), 4), "silhouette_month4_labels": silhouette(u, old)}]
        write_labels(out / "labels_lesjeudis_checkA.jsonl", recs, lab)
        write_labels(out / "labels_lesjeudis_month4.jsonl", recs, old)
        short = docs_for(ids, lc, CUT, allowed)
        for name, d in (("report", InputD(e, docs_for(ids, esco, CUT), short)), ("p05", InputD(e, docs_for(ids, esco), short))):
            print(f"  {name}: {len(d.scores['esco']):,} ESCO skills, kernel constant {d.graph['t']:.4f} (0.1098 in the files of dv_p05)", flush=True)
            for v in VERSIONS:
                _, lab, row = runs.get(f"check_{name}_{v}", (lambda: d.p05(v)) if name == "p05" else (lambda: d.matrix(v, 0.8)))
                rows.append(row)
                write_labels(out / f"labels_lesjeudis_check{name}{v}.jsonl", recs, lab)
        write_csv(out / "check.csv", rows)
        del d, e

    # ---------------------------------------------------------------- final titles
    emb, idx = {}, {}
    for b in FINAL:
        ids, txt = titles(S / f"titles_{b}.jsonl")
        emb[b], idx[b] = np.load(S / f"emb_{b}.npy"), ids
        if len(emb[b]) != len(ids):
            raise SystemExit(f"{b}: {len(emb[b]):,} embeddings for {len(ids):,} titles")
    A = {}
    alg, scan = [], []
    print("\n== input A on the final titles, the three boards", flush=True)
    for b, n in FINAL.items():
        u, lab, row = runs.get(f"{b}_A_seed1", lambda: (emb[b], {}))
        saved = {str(r["id"]): int(r["cluster"]) for r in c92.load_jsonl(S / f"labels_{b}.jsonl")}
        saved = np.array([saved[i] for i in idx[b]])
        same = float(adjusted_rand_score(saved, lab))
        print(f"  {b}: {row['clusters']} clusters now, {n} in the final clustering, ARI {same:.4f}", flush=True)
        A[b] = (u, lab, row)
        leaf, rv = hdb(u, how="leaf")
        km = KMeans(row["clusters"], n_init=10, random_state=1).fit(u).labels_
        wa = ward(u, row["clusters"])
        kept = lab >= 0
        alg.append({"board": b, "ari_with_final": round(same, 4), "silhouette_final_labels": silhouette(u, saved), "eom_clusters": row["clusters"], "eom_noise": row["noise"],
                    "eom_silhouette": row["silhouette"], "leaf_clusters": shape(leaf)["clusters"], "leaf_noise": shape(leaf)["noise"],
                    "leaf_silhouette": silhouette(u, leaf), "kmeans": silhouette(u, km), "ward": silhouette(u, wa),
                    "kmeans_eom_subset": silhouette(u, km, kept), "ward_eom_subset": silhouette(u, wa, kept)})
        for k in (25, 50, 100, 200, 400):
            x = KMeans(k, n_init=10, random_state=1).fit(u).labels_
            scan.append({"board": b, "k": k, "silhouette": silhouette(u, x), "silhouette_eom_subset": silhouette(u, x, kept)})
        print("  " + ", ".join(f"{k} {v}" for k, v in alg[-1].items()), flush=True)
        write_csv(out / "algorithms.csv", alg)
        write_csv(out / "kmeans_k.csv", scan)

    print("\n== hyperparameters, lesjeudis, input A", flush=True)
    u = A["lesjeudis"][0]
    rows = []
    for size, samples in ((10, 10), (20, 10), (20, 20), (40, 10), (40, 40), (80, 20), (80, 40)):
        lab, rv = hdb(u, size, samples)
        rows.append({"min_cluster_size": size, "min_samples": samples, **shape(lab), "relative_validity": round(rv, 4), "silhouette": silhouette(u, lab)})
        print("  " + ", ".join(f"{k} {v}" for k, v in rows[-1].items()), flush=True)
    write_csv(out / "grid.csv", rows)

    print("\n== inputs, lesjeudis", flush=True)
    b, ids = "lesjeudis", idx["lesjeudis"]
    d = InputD(emb[b], docs_for(ids, esco), docs_for(ids, lc, None, allowed))
    print(f"  {len(d.scores['esco']):,} ESCO skills, {len(d.scores['lightcast'])} Lightcast terms, fence {d.fence:.2%}, {len(d.common)} skills above it (expected: 4,239; 23; 3.18%; 41)", flush=True)
    rows = []
    for s in a.seeds:
        first = {}
        for name, make in [("A", lambda: (emb[b], {}))] + [(f"{v}_{t}", lambda v=v, t=t: d.matrix(v, t)) for v in VERSIONS for t in (0.7, 0.8, 0.9, 1.0)]:
            _, lab, row = runs.get(f"{b}_{name}_seed{s}", make, seed=s)
            first[name] = lab
            if s == a.seeds[0]:
                write_labels(out / f"labels_lesjeudis_{name.replace('_', '')}.jsonl", [{"id": i} for i in ids], lab)
            rows.append({"input": name.split("_")[0], "threshold": name.split("_")[1] if "_" in name else "", "seed": s, **row,
                         "ari_with_A": round(float(adjusted_rand_score(first["A"], lab)), 4)})
            write_csv(out / "inputs.csv", rows)

    print("\n== UMAP neighbours, jobbland, input A", flush=True)
    rows = []
    for nn in (15, 30, 45):
        _, _, row = A["jobbland"] if nn == 30 else runs.get(f"jobbland_A_nn{nn}", lambda: (emb["jobbland"], {}), nn=nn)
        rows.append({"n_neighbors": nn, **row})
    write_csv(out / "neighbours.csv", rows)

    print("\n== items kept by the Laplacian Score", flush=True)
    rows, items = [], []
    for b in FINAL:
        if b != "lesjeudis":
            f1, f2 = S / f"skills_{b}.jsonl", S / f"lightcast_{b}.jsonl"
            if not f1.exists():
                print(f"  {b}: no complete skills file on Drive, left out", flush=True)
                continue
            t2 = by_id(f2, "terms") if f2.exists() else {}
            d = InputD(emb[b], docs_for(idx[b], by_id(f1, "skills")), docs_for(idx[b], t2, None, allowed))
            if not t2:
                print(f"  {b}: no complete Lightcast file on Drive, only ESCO skills", flush=True)
        for v in VERSIONS:
            for t in (0.7, 0.8, 0.9, 1.0):
                rows.append({"board": b, "input": v, "threshold": t, "fence": round(d.fence, 5) if d.fence else None, "above_fence": len(d.common), **d.counts(v, t)})
                if t == 0.8:
                    print("  " + ", ".join(f"{k} {x}" for k, x in rows[-1].items()), flush=True)
        items += [{"board": b, "block": k, "item": t, "postings": n, "score": round(s, 5), "above_fence": int(t in d.common)}
                  for k in d.scores for t, (n, s) in d.scores[k].items()]
    write_csv(out / "kept.csv", rows)
    write_csv(out / "item_scores.csv", items)
    (out / "finished.txt").write_text("all parts finished\n")


if __name__ == "__main__":
    main()
