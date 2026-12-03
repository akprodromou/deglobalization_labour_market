# Clustering algorithms compared by silhouette: jobbland, input A

53,959 postings, silhouette on a random sample of 10,000. UMAP space of 10 dimensions, seed 1. Silhouette: 1 = well inside its cluster, 0 = on a boundary, negative = closer to another cluster; only clustered postings are scored. k-means and Ward place every posting, HDBSCAN leaves noise out, so read the noise share with the silhouette.

| algorithm | clusters | noise | largest cluster | median size | silhouette (UMAP) | silhouette (input, cosine) | same postings for all: UMAP | same postings for all: input |
|---|---|---|---|---|---|---|---|---|
| hdbscan_eom | 357 | 34.3% | 1.3% | 70 | 0.618 | 0.071 | 0.618 | 0.071 |
| hdbscan_leaf | 391 | 40.3% | 0.7% | 65 | 0.639 | 0.100 | 0.639 | 0.100 |
| kmeans_k357 | 357 | 0.0% | 1.1% | 123 | 0.438 | -0.014 | 0.577 | 0.064 |
| ward_k357 | 357 | 0.0% | 1.4% | 114 | 0.433 | -0.022 | 0.587 | 0.057 |

## k-means: silhouette against the number of clusters

| k | silhouette (UMAP) | silhouette (input, cosine) |
|---|---|---|
| 25 | 0.384 | -0.064 |
| 50 | 0.400 | -0.068 |
| 100 | 0.384 | -0.061 |
| 200 | 0.420 | -0.031 |
| 400 | 0.441 | -0.010 |

Reading notes

- Silhouette usually falls as k grows and is higher in the UMAP space (the clustering space) than in the input space; compare algorithms within one column.
- The silhouette does not say which clusters are occupations. It says how separated the groups are. Check the named occupations and the cluster samples (script 98) next to it.
- Columns "same postings for all" score the same postings (those hdbscan_eom placed) for every algorithm, which removes the advantage of dropping noise.
