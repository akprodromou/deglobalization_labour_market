# Skill Surge Index, lesjeudis.com (script 65b)

Corpus: `corpus_lesjeudis.com_2024-08_2025-04.jsonl`, `corpus_lesjeudis.com_2025-05_2025-09.jsonl`, `corpus_lesjeudis.com_2025-10_2026-03.jsonl`.
Tags: `tags_v12_lesjeudis.com_2024-08_2025-04.r71.post.jsonl`, `tags_v12_lesjeudis.com_2025-05_2025-09.r71.post.jsonl`, `tags_v12_lesjeudis.com_2025-10_2026-03.post.jsonl`.

Model-tagged series only. SSI = weighted share of all postings tagged to the channel in the quarter, divided by the same share in the event's baseline. 95% intervals from 1000 week-level bootstrap draws (weeks resampled within quarter and baseline strata). 1 invalid answers counted as none. Shares in the index are Laplace (add-one) smoothed, (n p + 1) / (n + 2) with n the postings taken, so the index is defined when the baseline has no tagged posting. Quarter marks: B = contains baseline days, < = before the event's quarter, E = contains the event.

## InvestAI (event 2025-02-11); baseline 2024-08-01 to 2025-01-31

Baseline: 171 days with postings, 11,049 postings taken, 28,931 weighted postings.

| Series | Tagged postings taken (any) | Baseline share, any (%) | Tagged taken (medium/high) | Baseline share, medium/high (%) |
|---|---:|---:|---:|---:|
| reshoring | 38 | 0.41 | 26 | 0.28 |
| defense | 1280 | 10.47 | 1000 | 7.96 |
| critical materials | 1 | 0.02 | 0 | 0.00 |
| energy security | 70 | 0.50 | 35 | 0.19 |
| trade compliance | 26 | 0.18 | 15 | 0.11 |
| diversification | 25 | 0.26 | 10 | 0.14 |
| any channel | 1440 | 11.83 | 1086 | 8.69 |

### SSI, any intensity

| Quarter | Mark | Days | Taken | reshoring | defense | critical materials | energy security | trade compliance | diversification | any channel |
|---|---|---:|---:|---|---|---|---|---|---|---|
| 2024Q3 | B< | 49 | 3,566 | 1.10 (0.46 to 1.47) | 1.28 (1.09 to 1.66) | 2.59 (2.07 to 4.04) | 1.03 (0.74 to 1.45) | 1.35 (1.03 to 1.84) | 1.25 (0.47 to 1.75) | 1.26 (1.09 to 1.59) |
| 2024Q4 | B< | 92 | 5,691 | 0.88 (0.47 to 1.37) | 0.79 (0.64 to 0.94) | 0.63 (0.26 to 2.12) | 0.96 (0.64 to 1.30) | 0.84 (0.54 to 1.17) | 0.72 (0.25 to 1.31) | 0.79 (0.66 to 0.94) |
| 2025Q1 | BE | 49 | 2,985 | 1.15 (0.62 to 1.94) | 0.78 (0.56 to 1.09) | 1.21 (0.47 to 4.85) | 0.85 (0.34 to 1.57) | 0.85 (0.41 to 1.67) | 1.52 (0.89 to 2.93) | 0.80 (0.60 to 1.11) |
| 2025Q2 |  | 44 | 3,213 | 2.20 (1.22 to 4.44) | 1.38 (1.08 to 1.87) | 1.12 (0.43 to 4.68) | 0.80 (0.37 to 1.48) | 0.65 (0.22 to 1.36) | 1.35 (0.46 to 2.88) | 1.37 (1.09 to 1.82) |
| 2025Q3 |  | 52 | 3,170 | 1.36 (0.69 to 2.64) | 1.30 (0.86 to 1.70) | 1.14 (0.43 to 4.56) | 0.70 (0.34 to 1.27) | 2.52 (1.06 to 4.10) | 4.02 (1.74 to 8.04) | 1.35 (0.95 to 1.71) |
| 2025Q4 |  | 57 | 1,536 | 1.25 (0.37 to 2.85) | 0.29 (0.18 to 0.41) | 2.35 (0.91 to 10.42) | 0.80 (0.36 to 1.35) | 1.03 (0.43 to 1.87) | 2.63 (1.46 to 5.46) | 0.39 (0.26 to 0.52) |
| 2026Q1 |  | 55 | 2,307 | 1.01 (0.59 to 1.97) | 1.53 (1.13 to 2.21) | 1.56 (0.52 to 9.21) | 0.52 (0.15 to 1.61) | 4.02 (1.24 to 7.64) | 3.86 (1.75 to 7.99) | 1.55 (1.21 to 2.15) |

### SSI, medium or high intensity only

| Quarter | Mark | Days | Taken | reshoring | defense | critical materials | energy security | trade compliance | diversification | any channel |
|---|---|---:|---:|---|---|---|---|---|---|---|
| 2024Q3 | B< | 49 | 3,566 | 1.16 (0.49 to 1.63) | 1.31 (1.11 to 1.71) | 3.10 (2.48 to 4.43) | 0.99 (0.57 to 1.49) | 1.23 (0.79 to 1.82) | 1.64 (0.56 to 2.37) | 1.30 (1.11 to 1.65) |
| 2024Q4 | B< | 92 | 5,691 | 0.76 (0.39 to 1.30) | 0.77 (0.61 to 0.95) | 1.94 (1.68 to 2.25) | 0.96 (0.59 to 1.43) | 0.96 (0.55 to 1.47) | 0.32 (0.10 to 1.02) | 0.76 (0.62 to 0.93) |
| 2025Q1 | BE | 49 | 2,985 | 1.33 (0.40 to 2.35) | 0.76 (0.48 to 1.12) | 3.70 (2.74 to 5.46) | 1.17 (0.37 to 2.25) | 0.99 (0.44 to 1.88) | 2.14 (0.95 to 6.00) | 0.81 (0.55 to 1.16) |
| 2025Q2 |  | 44 | 3,213 | 2.54 (1.48 to 5.01) | 1.46 (1.13 to 1.98) | 3.44 (2.29 to 5.67) | 1.11 (0.41 to 2.40) | 0.26 (0.15 to 0.52) | 1.50 (0.29 to 5.30) | 1.46 (1.14 to 1.96) |
| 2025Q3 |  | 52 | 3,170 | 1.64 (0.86 to 3.05) | 1.35 (0.85 to 1.80) | 3.48 (2.51 to 5.31) | 0.86 (0.35 to 1.93) | 1.51 (0.31 to 3.21) | 3.96 (1.52 to 13.56) | 1.38 (0.89 to 1.83) |
| 2025Q4 |  | 57 | 1,536 | 1.44 (0.20 to 4.02) | 0.26 (0.15 to 0.41) | 7.19 (4.91 to 12.25) | 0.32 (0.19 to 0.64) | 0.54 (0.33 to 1.08) | 3.26 (1.27 to 14.16) | 0.33 (0.21 to 0.50) |
| 2026Q1 |  | 55 | 2,307 | 1.14 (0.64 to 2.51) | 1.76 (1.31 to 2.55) | 4.79 (2.68 to 12.98) | 0.84 (0.19 to 3.27) | 1.23 (0.31 to 3.94) | 3.27 (1.11 to 11.00) | 1.72 (1.28 to 2.51) |

## AIAct (event 2025-08-02); baseline 2024-08-01 to 2025-07-31

**Caution.** The baseline spans the February to April 2025 collection gap, after which the mix of the board changes.

Baseline: 242 days with postings, 16,059 postings taken, 38,533 weighted postings.

| Series | Tagged postings taken (any) | Baseline share, any (%) | Tagged taken (medium/high) | Baseline share, medium/high (%) |
|---|---:|---:|---:|---:|
| reshoring | 66 | 0.49 | 49 | 0.35 |
| defense | 1953 | 11.11 | 1548 | 8.60 |
| critical materials | 1 | 0.01 | 0 | 0.00 |
| energy security | 89 | 0.46 | 45 | 0.19 |
| trade compliance | 36 | 0.18 | 16 | 0.09 |
| diversification | 46 | 0.29 | 25 | 0.18 |
| any channel | 2191 | 12.55 | 1683 | 9.41 |

### SSI, any intensity

| Quarter | Mark | Days | Taken | reshoring | defense | critical materials | energy security | trade compliance | diversification | any channel |
|---|---|---:|---:|---|---|---|---|---|---|---|
| 2024Q3 | B< | 49 | 3,566 | 0.92 (0.33 to 1.28) | 1.20 (1.02 to 1.59) | 3.55 (2.75 to 6.16) | 1.13 (0.79 to 1.58) | 1.37 (0.97 to 1.96) | 1.13 (0.36 to 1.67) | 1.19 (1.02 to 1.52) |
| 2024Q4 | B< | 92 | 5,691 | 0.74 (0.39 to 1.16) | 0.74 (0.60 to 0.89) | 0.87 (0.34 to 3.10) | 1.05 (0.67 to 1.44) | 0.85 (0.51 to 1.26) | 0.65 (0.22 to 1.13) | 0.75 (0.61 to 0.88) |
| 2025Q1 | B< | 49 | 2,985 | 0.96 (0.54 to 1.49) | 0.73 (0.52 to 1.04) | 1.66 (0.65 to 6.85) | 0.93 (0.37 to 1.70) | 0.86 (0.40 to 1.65) | 1.38 (0.85 to 2.32) | 0.76 (0.56 to 1.05) |
| 2025Q2 | B< | 44 | 3,213 | 1.85 (1.21 to 3.02) | 1.30 (1.07 to 1.68) | 1.54 (0.58 to 6.42) | 0.87 (0.44 to 1.46) | 0.65 (0.23 to 1.30) | 1.22 (0.49 to 1.99) | 1.29 (1.08 to 1.65) |
| 2025Q3 | BE | 52 | 3,170 | 1.14 (0.57 to 2.00) | 1.23 (0.82 to 1.57) | 1.56 (0.58 to 6.46) | 0.76 (0.37 to 1.35) | 2.55 (1.16 to 3.83) | 3.65 (1.63 to 6.60) | 1.28 (0.91 to 1.58) |
| 2025Q4 |  | 57 | 1,536 | 1.05 (0.31 to 2.19) | 0.27 (0.17 to 0.38) | 3.21 (1.19 to 15.13) | 0.87 (0.39 to 1.45) | 1.04 (0.44 to 1.91) | 2.38 (1.42 to 4.39) | 0.37 (0.25 to 0.49) |
| 2026Q1 |  | 55 | 2,307 | 0.85 (0.50 to 1.42) | 1.45 (1.08 to 2.08) | 2.14 (0.68 to 12.90) | 0.57 (0.16 to 1.71) | 4.06 (1.32 to 7.76) | 3.50 (1.65 to 6.31) | 1.46 (1.15 to 2.01) |

### SSI, medium or high intensity only

| Quarter | Mark | Days | Taken | reshoring | defense | critical materials | energy security | trade compliance | diversification | any channel |
|---|---|---:|---:|---|---|---|---|---|---|---|
| 2024Q3 | B< | 49 | 3,566 | 0.93 (0.36 to 1.34) | 1.21 (1.02 to 1.60) | 4.50 (3.50 to 6.74) | 1.01 (0.55 to 1.56) | 1.59 (1.03 to 2.43) | 1.37 (0.30 to 2.07) | 1.20 (1.01 to 1.55) |
| 2024Q4 | B< | 92 | 5,691 | 0.61 (0.30 to 0.96) | 0.71 (0.56 to 0.87) | 2.82 (2.44 to 3.32) | 0.98 (0.58 to 1.48) | 1.25 (0.70 to 1.95) | 0.27 (0.09 to 0.65) | 0.70 (0.56 to 0.85) |
| 2025Q1 | B< | 49 | 2,985 | 1.06 (0.30 to 1.75) | 0.71 (0.44 to 1.04) | 5.38 (4.13 to 7.68) | 1.19 (0.37 to 2.29) | 1.28 (0.58 to 2.37) | 1.79 (0.83 to 3.74) | 0.74 (0.50 to 1.07) |
| 2025Q2 | B< | 44 | 3,213 | 2.02 (1.39 to 3.27) | 1.35 (1.10 to 1.75) | 5.00 (3.67 to 7.66) | 1.13 (0.48 to 2.10) | 0.34 (0.21 to 0.64) | 1.26 (0.29 to 2.39) | 1.35 (1.11 to 1.74) |
| 2025Q3 | BE | 52 | 3,170 | 1.31 (0.70 to 2.09) | 1.24 (0.80 to 1.63) | 5.06 (3.72 to 7.40) | 0.88 (0.37 to 1.84) | 1.96 (0.42 to 4.02) | 3.32 (1.43 to 7.91) | 1.28 (0.83 to 1.65) |
| 2025Q4 |  | 57 | 1,536 | 1.15 (0.16 to 2.83) | 0.25 (0.14 to 0.38) | 10.44 (7.06 to 18.18) | 0.33 (0.20 to 0.64) | 0.71 (0.41 to 1.40) | 2.73 (1.13 to 6.93) | 0.31 (0.20 to 0.46) |
| 2026Q1 |  | 55 | 2,307 | 0.91 (0.55 to 1.70) | 1.63 (1.23 to 2.33) | 6.96 (3.85 to 19.34) | 0.86 (0.20 to 3.09) | 1.61 (0.39 to 5.14) | 2.74 (0.99 to 6.85) | 1.59 (1.20 to 2.27) |

## Quarterly shares behind the index (%, any intensity)

| Quarter | Days | Taken | Weighted postings | reshoring | defense | critical materials | energy security | trade compliance | diversification | any channel |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2024Q3 | 49 | 3,566 | 12,309 | 0.43 | 13.37 | 0.04 | 0.50 | 0.22 | 0.31 | 14.87 |
| 2024Q4 | 92 | 5,691 | 12,432 | 0.35 | 8.21 | 0.00 | 0.47 | 0.14 | 0.18 | 9.35 |
| 2025Q1 | 49 | 2,985 | 6,188 | 0.45 | 8.14 | 0.00 | 0.40 | 0.12 | 0.38 | 9.49 |
| 2025Q2 | 44 | 3,213 | 6,804 | 0.89 | 14.45 | 0.00 | 0.38 | 0.09 | 0.34 | 16.15 |
| 2025Q3 | 52 | 3,170 | 7,462 | 0.54 | 13.62 | 0.00 | 0.32 | 0.44 | 1.06 | 15.98 |
| 2025Q4 | 57 | 1,536 | 2,610 | 0.46 | 2.95 | 0.00 | 0.34 | 0.13 | 0.65 | 4.53 |
| 2026Q1 | 55 | 2,307 | 7,614 | 0.38 | 16.04 | 0.00 | 0.22 | 0.71 | 1.01 | 18.35 |
