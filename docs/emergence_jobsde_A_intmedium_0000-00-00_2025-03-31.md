# Cluster series: jobsde, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

11,894 postings after 2,041 duplicates; 79 clusters plus noise; 0 postings without a label. Noise holds 29.1% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 36 of 79.

## Coverage per quarter

| quarter | sampled days | calendar days | weighted postings (sampled days) | usable |
|---|---|---|---|---|
| 2024-Q3 | 47 | 51 | 9,059 | yes |
| 2024-Q4 | 91 | 92 | 18,520 | yes |
| 2025-Q1 | 76 | 76 | 5,953 | yes |

## Occupation Emergence Rate

| quarter | at or above threshold | newly crossing | at or above share threshold | newly crossing (share) | clearly above (interval C) | clearly new (below the line in every earlier quarter) | returning after a dip | clearly below now, clearly above earlier |
|---|---|---|---|---|---|---|---|---|
| 2024-Q3 | 18 | 0 | 73 | 0 | 8 | 0 | 0 | 0 |
| 2024-Q4 | 36 | 0 | 76 | 0 | 21 | 0 | 0 | 0 |
| 2025-Q1 | 7 | 0 | 66 | 0 | 3 | 0 | 0 | 13 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q1.** 13 of the 21 clusters that were clearly above the line earlier are wholly below it in 2025-Q1 (76 of 76 days sampled; clusters 20, 30, 31, 40, 44, 45, 55, 58, 62, 63, 71, 76, 77). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The board has 3 usable periods, not more than the 4 that serve as baseline, so no crossing can be called new; the counts above describe how many clusters are at the line, not how many appear.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 49 | 823 | 2024-Q4 | 1,193 | 6.37% | 2024-Q3 | 0% | trade compliance 100% | 3% | 0.02 | 1% | - | Commercial employee | Financial accountant | Tax clerk |
| 78 | 395 | 2024-Q4 | 576 | 3.08% | 2024-Q3 | 1% | energy security 100% | 1% | 0.02 | 1% | - | Electricians | Electrician | Electronics technician for operating technology |
| 68 | 501 | 2024-Q4 | 560 | 2.99% | 2024-Q3 | 1% | energy security 88% | 3% | 0.03 | 1% | - | Construction manager | Construction manager for track construction | Project Manager Elect |
| 38 | 291 | 2024-Q4 | 555 | 2.96% | 2024-Q3 | 0% |  0% | 1% | 0.02 | 2% | - | Warehouse logistics specialist | Warehouse employee | Shipping employee |
| 16 | 335 | 2024-Q4 | 545 | 2.91% | 2024-Q3 | 0% |  0% | 3% | 0.04 | 0% | - | Child care provider for day care for children | Social worker | Social worker/social pedag |
| 63 | 203 | 2024-Q4 | 319 | 1.71% | 2024-Q3 | 0% |  0% | 2% | 0.03 | 2% | - | Field sales representative | Sales representative | Sales representative in the field |
| 33 | 239 | 2024-Q4 | 315 | 1.68% | 2024-Q3 | 0% |  0% | 2% | 0.03 | 1% | - | Truck driver | Professional driver | Driver |
| 53 | 190 | 2024-Q4 | 310 | 1.66% | 2024-Q4 | 0% |  0% | 2% | 0.06 | 0% | - | Administrative staff | Office Manager | Administrative employee |
| 77 | 204 | 2024-Q4 | 285 | 1.52% | 2024-Q3 | 2% | reshoring 45% | 4% | 0.02 | 1% | - | Electronics engineer / mechatronics engineer | Industrial mechanic / mechatronics engineer |
| 20 | 142 | 2024-Q4 | 262 | 1.40% | 2024-Q4 | 0% |  0% | 2% | 0.04 | 0% | - | Physiotherapist | Occupational therapist | Physiotherapeut |
| 60 | 209 | 2024-Q4 | 260 | 1.39% | 2024-Q3 | 0% | defense 100% | 2% | 0.02 | 3% | - | IT-Administrator | IT-Systemadministrator | Training as an IT specialist for system integr |
| 44 | 137 | 2024-Q4 | 256 | 1.37% | 2024-Q3 | 0% |  0% | 4% | 0.04 | 0% | - | Employees in the Internal Sales Service | Internal Sales Employee | Employee in internal s |
| 45 | 160 | 2024-Q4 | 252 | 1.34% | 2024-Q3 | 0% |  0% | 2% | 0.04 | 0% | - | House technician | Kitchen helper | Head chef |
| 58 | 175 | 2024-Q4 | 243 | 1.30% | 2024-Q3 | 0% |  0% | 2% | 0.05 | 5% | - | Sales Manager | Manager Sales | Key Account Manager |
| 30 | 177 | 2024-Q4 | 239 | 1.27% | 2024-Q3 | 0% |  0% | 3% | 0.02 | 0% | - | Production employee | Production staff | Productionshelfer |
| 76 | 129 | 2024-Q4 | 212 | 1.13% | 2024-Q4 | 0% |  0% | 3% | 0.03 | 2% | - | Automotive mechatronics engineer | Vehicle journeyman/journeyman for vehicle valuations |  |
| 40 | 140 | 2024-Q4 | 200 | 1.07% | 2024-Q3 | 0% |  0% | 2% | 0.02 | 0% | - | Machine and plant operator | Machine operator | Machine operator / plant operator |
| 31 | 115 | 2024-Q4 | 186 | 0.99% | 2024-Q4 | 1% | trade compliance 100% | 3% | 0.08 | 0% | - | Team assistance | Operations manager | Team leader |
| 55 | 97 | 2024-Q4 | 175 | 0.93% | 2024-Q3 | 0% |  0% | 4% | 0.06 | 0% | - | Salesperson / career changer bakery | Sales driver / grill master - grill mobile | Butcher |
| 14 | 104 | 2024-Q4 | 164 | 0.87% | 2024-Q4 | 0% |  0% | 14% | 0.03 | 3% | - | Salesperson - also career changers | Employee customer service / career changer | Career C |
| 5 | 66 | 2024-Q4 | 160 | 0.85% | 2024-Q4 | 0% |  0% | 23% | 0.11 | 0% | - | Salesperson | Salesperson delicatessen | Saleswoman |
| 25 | 113 | 2024-Q4 | 160 | 0.85% | 2024-Q3 | 0% |  0% | 5% | 0.03 | 1% | - | Cleaner | Cleaning power | Team leader cleaning |
| 71 | 90 | 2024-Q4 | 160 | 0.85% | 2024-Q4 | 4% | energy security 100% | 3% | 0.04 | 1% | - | Service technicians | Service technician | Customer service technician |
| 35 | 94 | 2024-Q4 | 149 | 0.79% | 2024-Q4 | 0% | energy security 100% | 3% | 0.14 | 2% | - | Plant mechanic | Plant mechanic for sanitary, heating and air conditioning technology | Pl |
| 48 | 99 | 2024-Q4 | 146 | 0.78% | 2024-Q4 | 0% |  0% | 5% | 0.05 | 0% | - | Real estate clerk | Real estate manager | Real estate agents Investments |
| 75 | 82 | 2024-Q4 | 146 | 0.78% | 2024-Q4 | 0% |  0% | 5% | 0.04 | 2% | - | Company fitter | Traffic safety fitter | Tyre fitter / mechanic |
| 62 | 117 | 2024-Q4 | 144 | 0.77% | 2024-Q4 | 0% |  0% | 5% | 0.04 | 1% | - | Deputy daycare manager | Deputy nursing management | Deputy branch management |
| 17 | 62 | 2024-Q4 | 137 | 0.73% | 2024-Q4 | 0% |  0% | 2% | 0.16 | 0% | - | Dental assistant | Professional dental workers | Training of medical professionals |
| 27 | 87 | 2024-Q4 | 137 | 0.73% | 2024-Q4 | 0% |  0% | 2% | 0.05 | 6% | - | MFA | MFA / Medical Assistant | Medical staff (MFA, ) for the MVZ Sylt, primarily in the f |
| 46 | 84 | 2024-Q4 | 122 | 0.65% | 2024-Q4 | 0% |  0% | 5% | 0.06 | 1% | - | Service employee | Service worker | Customer Service Employee |
| 42 | 106 | 2024-Q3 | 116 | 1.18% | 2024-Q3 | 0% |  0% | 6% | 0.03 | 6% | - | Machining mechanic | Tool mechanic | Process mechanic for plastics/rubber technology |
| 61 | 75 | 2024-Q4 | 113 | 0.60% | 2024-Q4 | 0% |  0% | 7% | 0.04 | 2% | - | Head of Division Meat Division | Head of Department | Head of Division |
| 32 | 65 | 2024-Q4 | 110 | 0.59% | 2024-Q4 | 0% |  0% | 5% | 0.06 | 0% | - | Quality Assurance Specialist | Quality agent in the field of can manufacturing | Quality i |
| 54 | 61 | 2024-Q4 | 106 | 0.57% | 2024-Q4 | 0% |  0% | 7% | 0.04 | 0% | - | HR Manager | HR Generalist / Personnel Officer | Human Resources Manager |
| 47 | 133 | 2025-Q1 | 102 | 1.71% | 2025-Q1 | 0% |  0% | 11% | 0.05 | 1% | - | Insurance clerk / insurance broker | Insurance merchant / insurance broker sought | Sales  |
| 23 | 63 | 2024-Q4 | 100 | 0.53% | 2024-Q4 | 0% |  0% | 5% | 0.06 | 2% | - | Gardener | Gardeners | Helping Garden |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| - | | none | | | | | |

## Largest rise in share, first usable period (2024-Q3) to last (2025-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 15 | 50 | 0.00% (0.00% to 0.00%) | 1.46% (0.00% to 4.42%) | no | 0% | 74% | 0% | not eligible | Further pedagogical specialist for the day care facility for children | further  |
| 53 | 190 | 0.36% (0.28% to 0.42%) | 1.75% (1.27% to 2.18%) | yes | 0% | 2% | 0% | eligible | Administrative staff | Office Manager | Administrative employee |
| 24 | 68 | 0.04% (0.00% to 0.18%) | 1.18% (0.46% to 1.78%) | yes | 0% | 4% | 0% | not eligible | Training Kaufmann for office management | Training as a businessman for office m |
| 47 | 133 | 0.65% (0.27% to 0.99%) | 1.71% (0.60% to 2.81%) | no | 0% | 11% | 0% | eligible | Insurance clerk / insurance broker | Insurance merchant / insurance broker sough |
| 17 | 62 | 0.12% (0.02% to 0.27%) | 0.81% (0.30% to 1.26%) | yes | 0% | 2% | 0% | eligible | Dental assistant | Professional dental workers | Training of medical professiona |
| 16 | 335 | 1.38% (0.91% to 2.11%) | 2.05% (1.50% to 3.05%) | no | 0% | 3% | 0% | eligible | Child care provider for day care for children | Social worker | Social worker/so |
| 35 | 94 | 0.49% (0.30% to 0.80%) | 0.92% (0.41% to 1.36%) | no | 0% | 3% | 0% | eligible | Plant mechanic | Plant mechanic for sanitary, heating and air conditioning techn |
| 11 | 65 | 0.35% (0.13% to 0.58%) | 0.79% (0.05% to 1.90%) | no | 0% | 5% | 0% | not eligible | German-speaking Customer Support in Athens (Greece) - incl. relocation | Digital |
| 29 | 59 | 0.28% (0.07% to 0.58%) | 0.71% (0.22% to 1.32%) | no | 0% | 7% | 0% | not eligible | Nursing specialist for intensive care and ventilation | Nursing specialist for i |
| 43 | 50 | 0.21% (0.00% to 0.52%) | 0.62% (0.32% to 1.18%) | no | 0% | 4% | 0% | not eligible | Training to become an industrial mechanic | Training Machining mechanic | Traini |
| 9 | 41 | 0.06% (0.01% to 0.12%) | 0.44% (0.21% to 0.73%) | yes | 0% | 5% | 0% | not eligible | Caretaker | Caretaker for the company | Erziether |
| 49 | 823 | 4.87% (3.84% to 6.34%) | 5.24% (4.00% to 7.34%) | no | 0% | 3% | 0% | eligible | Commercial employee | Financial accountant | Tax clerk |
| 20 | 142 | 0.73% (0.47% to 1.02%) | 1.09% (0.72% to 1.45%) | no | 0% | 2% | 0% | eligible | Physiotherapist | Occupational therapist | Physiotherapeut |
| 62 | 117 | 0.60% (0.26% to 1.09%) | 0.94% (0.55% to 1.32%) | no | 0% | 5% | 0% | eligible | Deputy daycare manager | Deputy nursing management | Deputy branch management |
| 50 | 41 | 0.03% (0.00% to 0.10%) | 0.35% (0.21% to 0.53%) | yes | 0% | 10% | 0% | not eligible | OFFICER/RAFT APPROVAL PROCEDURES | Processing for the Citizen's Office | Commerc |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 8 | 83 | 165 | 30% | 0% | 1% | Postman - mini job / temporary worker | Postman - on-call worker / temporary worker | Temp |
| 56 | 52 | 108 | 31% | 0% | 0% | Salesperson/seller | Salesperson / cashier | Salesperson (M,W,D) |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1): 79. Share in the first 1 usable period(s) (2024-Q3) against the last 1 (2025-Q1), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (2 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 5. Clearly down: 10. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 6. Not clear: 58.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 24 | 2 | 37 | 0.04% (0.00% to 0.18%) | 1.18% (0.50% to 1.78%) | +416% | 0% | 4% | not eligible | Training Kaufmann for office management | Training as a businessman for office m |
| 50 | 2 | 18 | 0.03% (0.00% to 0.09%) | 0.35% (0.22% to 0.56%) | +226% | 0% | 10% | not eligible | OFFICER/RAFT APPROVAL PROCEDURES | Processing for the Citizen's Office | Commerc |
| 9 | 3 | 17 | 0.06% (0.01% to 0.10%) | 0.44% (0.21% to 0.72%) | +181% | 0% | 5% | not eligible | Caretaker | Caretaker for the company | Erziether |
| 17 | 5 | 25 | 0.12% (0.02% to 0.27%) | 0.81% (0.29% to 1.24%) | +158% | 0% | 2% | eligible | Dental assistant | Professional dental workers | Training of medical professiona |
| 53 | 21 | 71 | 0.36% (0.29% to 0.43%) | 1.75% (1.31% to 2.16%) | +119% | 0% | 2% | eligible | Administrative staff | Office Manager | Administrative employee |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 8 | 72 | 2 | 1.68% (0.39% to 4.20%) | 0.03% (0.00% to 0.10%) | -86% | 0% | 30% | not eligible | Postman - mini job / temporary worker | Postman - on-call worker / temporary wor |
| 52 | 15 | 2 | 0.49% (0.21% to 0.68%) | 0.03% (0.00% to 0.10%) | -74% | 0% | 7% | not eligible | Branch Manager | Branch manager | Manager in the branch |
| 7 | 39 | 4 | 0.88% (0.29% to 1.94%) | 0.07% (0.00% to 0.27%) | -72% | 0% | 28% | not eligible | Postman / delivery person for parcels and letters | Job as a driver/deliverer fo |
| 66 | 22 | 3 | 0.59% (0.42% to 0.74%) | 0.05% (0.01% to 0.13%) | -71% | 0% | 7% | not eligible | Customer advisor | Salesperson / customer advisor | Customer advisor services/se |
| 55 | 36 | 8 | 1.31% (0.93% to 1.60%) | 0.13% (0.05% to 0.26%) | -68% | 0% | 4% | eligible | Salesperson / career changer bakery | Sales driver / grill master - grill mobile |
| 51 | 19 | 4 | 0.60% (0.44% to 0.78%) | 0.08% (0.02% to 0.17%) | -62% | 0% | 7% | not eligible | Assistant to the management | Responsible cinema management / assistant | Employ |
| 18 | 14 | 3 | 0.41% (0.20% to 0.66%) | 0.07% (0.01% to 0.17%) | -59% | 0% | 2% | not eligible | Educator/pedagogical specialist | Pedagogical specialist / educator | Pedagogy s |
| 40 | 51 | 24 | 1.29% (0.73% to 1.92%) | 0.47% (0.28% to 0.73%) | -40% | 0% | 2% | eligible | Machine and plant operator | Machine operator | Machine operator / plant operato |
| 63 | 70 | 34 | 2.21% (1.67% to 2.63%) | 0.84% (0.59% to 1.08%) | -38% | 0% | 2% | eligible | Field sales representative | Sales representative | Sales representative in the  |
| 77 | 63 | 43 | 1.63% (1.36% to 1.98%) | 0.77% (0.37% to 1.34%) | -31% | 2% | 4% | eligible | Electronics engineer / mechatronics engineer | Industrial mechanic / mechatronic |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
