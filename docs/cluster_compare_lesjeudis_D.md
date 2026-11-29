# Clustering algorithms compared by silhouette: lesjeudis, input D

18,625 postings, silhouette on a random sample of 10,000. UMAP space of 10 dimensions, seed 1. Silhouette: 1 = well inside its cluster, 0 = on a boundary, negative = closer to another cluster; only clustered postings are scored. k-means and Ward place every posting, HDBSCAN leaves noise out, so read the noise share with the silhouette.

| algorithm | clusters | noise | largest cluster | median size | silhouette (UMAP) | silhouette (input, cosine) | same postings for all: UMAP | same postings for all: input |
|---|---|---|---|---|---|---|---|---|
| hdbscan_eom | 136 | 21.1% | 2.5% | 92 | 0.735 | 0.170 | 0.735 | 0.170 |
| hdbscan_leaf | 148 | 26.5% | 1.3% | 82 | 0.743 | 0.158 | 0.743 | 0.158 |
| kmeans_k136 | 136 | 0.0% | 2.9% | 114 | 0.615 | 0.118 | 0.720 | 0.154 |
| ward_k136 | 136 | 0.0% | 2.9% | 116 | 0.609 | 0.115 | 0.716 | 0.149 |

## k-means: silhouette against the number of clusters

| k | silhouette (UMAP) | silhouette (input, cosine) |
|---|---|---|
| 25 | 0.512 | 0.018 |
| 50 | 0.497 | 0.035 |
| 100 | 0.575 | 0.099 |
| 200 | 0.622 | 0.121 |
| 400 | 0.570 | 0.106 |

Reading notes

- Silhouette usually falls as k grows and is higher in the UMAP space (the clustering space) than in the input space; compare algorithms within one column.
- The silhouette does not say which clusters are occupations. It says how separated the groups are. Check the named occupations and the cluster samples (script 98) next to it.
- Columns "same postings for all" score the same postings (those hdbscan_eom placed) for every algorithm, which removes the advantage of dropping noise.
