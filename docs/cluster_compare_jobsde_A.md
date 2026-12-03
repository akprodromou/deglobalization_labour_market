# Clustering algorithms compared by silhouette: jobsde, input A

12,243 postings, silhouette on a random sample of 10,000. UMAP space of 10 dimensions, seed 1. Silhouette: 1 = well inside its cluster, 0 = on a boundary, negative = closer to another cluster; only clustered postings are scored. k-means and Ward place every posting, HDBSCAN leaves noise out, so read the noise share with the silhouette.

| algorithm | clusters | noise | largest cluster | median size | silhouette (UMAP) | silhouette (input, cosine) | same postings for all: UMAP | same postings for all: input |
|---|---|---|---|---|---|---|---|---|
| hdbscan_eom | 71 | 27.6% | 7.2% | 85 | 0.542 | 0.086 | 0.542 | 0.086 |
| hdbscan_leaf | 84 | 38.8% | 1.7% | 78 | 0.590 | 0.117 | 0.590 | 0.117 |
| kmeans_k71 | 71 | 0.0% | 4.4% | 172 | 0.431 | 0.023 | 0.519 | 0.075 |
| ward_k71 | 71 | 0.0% | 4.5% | 154 | 0.417 | 0.052 | 0.528 | 0.111 |

## k-means: silhouette against the number of clusters

| k | silhouette (UMAP) | silhouette (input, cosine) |
|---|---|---|
| 25 | 0.404 | 0.014 |
| 50 | 0.404 | 0.034 |
| 100 | 0.434 | 0.039 |
| 200 | 0.473 | 0.061 |
| 400 | 0.497 | 0.085 |

Reading notes

- Silhouette usually falls as k grows and is higher in the UMAP space (the clustering space) than in the input space; compare algorithms within one column.
- The silhouette does not say which clusters are occupations. It says how separated the groups are. Check the named occupations and the cluster samples (script 98) next to it.
- Columns "same postings for all" score the same postings (those hdbscan_eom placed) for every algorithm, which removes the advantage of dropping noise.
