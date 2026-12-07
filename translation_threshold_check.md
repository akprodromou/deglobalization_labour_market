# Check of the translation threshold

Labels: column `your_label`. Sample: 10 distinct titles per band of 0.1 from 0.3 to 0.8, per board; estimates scaled to the band sizes (distinct titles / postings). Below 0.3 and from 0.8 up every threshold decides the same.

## Mixed titles (M) counted as needing translation

| board | threshold | translated, not needed (titles / postings) | needed, left alone (titles / postings) |
|---|---|---|---|
| lesjeudis | 0.5 | 2135 / 2861 | 145 / 225 |
| lesjeudis | 0.6 | 1204 / 1647 | 145 / 225 |
| lesjeudis | 0.7 | 286 / 328 | 247 / 372 |
| lesjeudis | 0.8 | 0 / 0 | 247 / 372 |
| jobsde | 0.5 | 230 / 315 | 18 / 26 |
| jobsde | 0.6 | 146 / 208 | 38 / 52 |
| jobsde | 0.7 | 69 / 95 | 47 / 65 |
| jobsde | 0.8 | 0 / 0 | 93 / 128 |
| jobbland | 0.5 | 2121 / 2493 | 0 / 0 |
| jobbland | 0.6 | 1230 / 1485 | 99 / 112 |
| jobbland | 0.7 | 505 / 583 | 180 / 212 |
| jobbland | 0.8 | 0 / 0 | 306 / 358 |

## Mixed titles (M) counted as fine as they are

| board | threshold | translated, not needed (titles / postings) | needed, left alone (titles / postings) |
|---|---|---|---|
| lesjeudis | 0.5 | 2135 / 2861 | 0 / 0 |
| lesjeudis | 0.6 | 1204 / 1647 | 0 / 0 |
| lesjeudis | 0.7 | 286 / 328 | 102 / 147 |
| lesjeudis | 0.8 | 0 / 0 | 102 / 147 |
| jobsde | 0.5 | 238 / 327 | 18 / 26 |
| jobsde | 0.6 | 155 / 221 | 38 / 52 |
| jobsde | 0.7 | 69 / 95 | 38 / 52 |
| jobsde | 0.8 | 0 / 0 | 84 / 115 |
| jobbland | 0.5 | 2121 / 2493 | 0 / 0 |
| jobbland | 0.6 | 1230 / 1485 | 99 / 112 |
| jobbland | 0.7 | 505 / 583 | 180 / 212 |
| jobbland | 0.8 | 0 / 0 | 306 / 358 |

## Local-language share of the sample by band

| board | band | L | M | E | O or ? | of |
|---|---|---|---|---|---|---|
| jobbland | 0.3-0.4 | 0 | 0 | 10 | 0 | 10 |
| jobbland | 0.4-0.5 | 0 | 0 | 10 | 0 | 10 |
| jobbland | 0.5-0.6 | 1 | 0 | 9 | 0 | 10 |
| jobbland | 0.6-0.7 | 1 | 0 | 9 | 0 | 10 |
| jobbland | 0.7-0.8 | 2 | 0 | 8 | 0 | 10 |
| jobsde | 0.3-0.4 | 0 | 0 | 10 | 0 | 10 |
| jobsde | 0.4-0.5 | 1 | 0 | 9 | 0 | 10 |
| jobsde | 0.5-0.6 | 2 | 0 | 8 | 0 | 10 |
| jobsde | 0.6-0.7 | 0 | 1 | 9 | 0 | 10 |
| jobsde | 0.7-0.8 | 4 | 0 | 6 | 0 | 10 |
| lesjeudis | 0.3-0.4 | 0 | 0 | 10 | 0 | 10 |
| lesjeudis | 0.4-0.5 | 0 | 1 | 9 | 0 | 10 |
| lesjeudis | 0.5-0.6 | 0 | 0 | 10 | 0 | 10 |
| lesjeudis | 0.6-0.7 | 1 | 0 | 9 | 0 | 10 |
| lesjeudis | 0.7-0.8 | 0 | 0 | 10 | 0 | 10 |
