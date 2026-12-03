# Clustering algorithms compared by silhouette: jobbland, input D

53,959 postings, silhouette on a random sample of 10,000. UMAP space of 10 dimensions, seed 1. Silhouette: 1 = well inside its cluster, 0 = on a boundary, negative = closer to another cluster; only clustered postings are scored. k-means and Ward place every posting, HDBSCAN leaves noise out, so read the noise share with the silhouette.

| algorithm | clusters | noise | largest cluster | median size | silhouette (UMAP) | silhouette (input, cosine) | same postings for all: UMAP | same postings for all: input |
|---|---|---|---|---|---|---|---|---|
| hdbscan_eom | 263 | 20.2% | 1.7% | 113 | 0.707 | 0.122 | 0.707 | 0.122 |
| hdbscan_leaf | 290 | 29.1% | 1.2% | 93 | 0.708 | 0.123 | 0.708 | 0.123 |
| kmeans_k263 | 263 | 0.0% | 1.4% | 171 | 0.608 | 0.089 | 0.704 | 0.124 |
| ward_k263 | 263 | 0.0% | 1.3% | 177 | 0.603 | 0.090 | 0.703 | 0.132 |

## k-means: silhouette against the number of clusters

| k | silhouette (UMAP) | silhouette (input, cosine) |
|---|---|---|
| 25 | 0.362 | -0.047 |
| 50 | 0.413 | -0.024 |
| 100 | 0.527 | 0.055 |
| 200 | 0.610 | 0.087 |
| 400 | 0.560 | 0.077 |

Reading notes

- Silhouette usually falls as k grows and is higher in the UMAP space (the clustering space) than in the input space; compare algorithms within one column.
- The silhouette does not say which clusters are occupations. It says how separated the groups are. Check the named occupations and the cluster samples (script 98) next to it.
- Columns "same postings for all" score the same postings (those hdbscan_eom placed) for every algorithm, which removes the advantage of dropping noise.
