# Clustering algorithms compared by silhouette: lesjeudis, input A

18,625 postings, silhouette on a random sample of 10,000. UMAP space of 10 dimensions, seed 1. Silhouette: 1 = well inside its cluster, 0 = on a boundary, negative = closer to another cluster; only clustered postings are scored. k-means and Ward place every posting, HDBSCAN leaves noise out, so read the noise share with the silhouette.

| algorithm | clusters | noise | largest cluster | median size | silhouette (UMAP) | silhouette (input, cosine) | same postings for all: UMAP | same postings for all: input |
|---|---|---|---|---|---|---|---|---|
| hdbscan_eom | 144 | 30.9% | 2.3% | 72 | 0.618 | 0.087 | 0.618 | 0.087 |
| hdbscan_leaf | 151 | 32.5% | 1.5% | 70 | 0.633 | 0.089 | 0.633 | 0.089 |
| kmeans_k144 | 144 | 0.0% | 2.1% | 122 | 0.467 | 0.030 | 0.576 | 0.082 |
| ward_k144 | 144 | 0.0% | 2.1% | 114 | 0.461 | 0.026 | 0.593 | 0.091 |

## k-means: silhouette against the number of clusters

| k | silhouette (UMAP) | silhouette (input, cosine) |
|---|---|---|
| 25 | 0.358 | 0.021 |
| 50 | 0.389 | -0.007 |
| 100 | 0.426 | 0.006 |
| 200 | 0.495 | 0.036 |
| 400 | 0.526 | 0.060 |

Reading notes

- Silhouette usually falls as k grows and is higher in the UMAP space (the clustering space) than in the input space; compare algorithms within one column.
- The silhouette does not say which clusters are occupations. It says how separated the groups are. Check the named occupations and the cluster samples (script 98) next to it.
- Columns "same postings for all" score the same postings (those hdbscan_eom placed) for every algorithm, which removes the advantage of dropping noise.
