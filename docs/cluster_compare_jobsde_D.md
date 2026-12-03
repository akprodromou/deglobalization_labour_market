# Clustering algorithms compared by silhouette: jobsde, input D

12,243 postings, silhouette on a random sample of 10,000. UMAP space of 10 dimensions, seed 1. Silhouette: 1 = well inside its cluster, 0 = on a boundary, negative = closer to another cluster; only clustered postings are scored. k-means and Ward place every posting, HDBSCAN leaves noise out, so read the noise share with the silhouette.

| algorithm | clusters | noise | largest cluster | median size | silhouette (UMAP) | silhouette (input, cosine) | same postings for all: UMAP | same postings for all: input |
|---|---|---|---|---|---|---|---|---|
| hdbscan_eom | 102 | 25.2% | 3.7% | 68 | 0.711 | 0.163 | 0.711 | 0.163 |
| hdbscan_leaf | 109 | 28.9% | 2.4% | 67 | 0.706 | 0.167 | 0.706 | 0.167 |
| kmeans_k102 | 102 | 0.0% | 3.2% | 104 | 0.539 | 0.088 | 0.638 | 0.117 |
| ward_k102 | 102 | 0.0% | 2.7% | 103 | 0.537 | 0.081 | 0.646 | 0.108 |

## k-means: silhouette against the number of clusters

| k | silhouette (UMAP) | silhouette (input, cosine) |
|---|---|---|
| 25 | 0.440 | 0.002 |
| 50 | 0.469 | 0.024 |
| 100 | 0.536 | 0.088 |
| 200 | 0.618 | 0.146 |
| 400 | 0.615 | 0.138 |

Reading notes

- Silhouette usually falls as k grows and is higher in the UMAP space (the clustering space) than in the input space; compare algorithms within one column.
- The silhouette does not say which clusters are occupations. It says how separated the groups are. Check the named occupations and the cluster samples (script 98) next to it.
- Columns "same postings for all" score the same postings (those hdbscan_eom placed) for every algorithm, which removes the advantage of dropping noise.
