# Cluster series: jobbland, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

53,959 postings after 3,578 duplicates; 357 clusters plus noise; 0 postings without a label. Noise holds 34.3% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 331 of 357.

## Coverage per quarter

| quarter | sampled days | calendar days | weighted postings (sampled days) | usable |
|---|---|---|---|---|
| 2024-Q1 | 84 | 91 | 727 | yes |
| 2024-Q2 | 90 | 91 | 5,389 | yes |
| 2024-Q3 | 92 | 92 | 16,278 | yes |
| 2024-Q4 | 92 | 92 | 145,266 | yes |
| 2025-Q1 | 84 | 90 | 87,115 | yes |
| 2025-Q2 | 81 | 91 | 10,481 | yes |
| 2025-Q3 | 90 | 92 | 7,493 | yes |
| 2025-Q4 | 92 | 92 | 33,777 | yes |
| 2026-Q1 | 90 | 90 | 166,360 | yes |
| 2026-Q2 | 91 | 91 | 147,642 | yes |
| 2026-Q3 | 64 | 64 | 72,636 | yes |

## Occupation Emergence Rate

| quarter | at or above threshold | newly crossing | at or above share threshold | newly crossing (share) | clearly above (interval C) | clearly new (below the line in every earlier quarter) | returning after a dip | clearly below now, clearly above earlier |
|---|---|---|---|---|---|---|---|---|
| 2024-Q1 | 0 | 0 | 155 | 0 | 0 | 0 | 0 | 0 |
| 2024-Q2 | 0 | 0 | 164 | 0 | 0 | 0 | 0 | 0 |
| 2024-Q3 | 11 | 0 | 218 | 0 | 3 | 0 | 0 | 0 |
| 2024-Q4 | 227 | 0 | 163 | 0 | 99 | 0 | 0 | 0 |
| 2025-Q1 | 141 | 20 | 151 | 9 | 47 | 2 | 0 | 4 |
| 2025-Q2 | 9 | 0 | 154 | 11 | 1 | 0 | 0 | 83 |
| 2025-Q3 | 1 | 0 | 178 | 13 | 1 | 0 | 0 | 94 |
| 2025-Q4 | 59 | 11 | 186 | 9 | 11 | 0 | 8 | 49 |
| 2026-Q1 | 273 | 69 | 190 | 7 | 141 | 5 | 44 | 23 |
| 2026-Q2 | 273 | 15 | 202 | 2 | 128 | 0 | 0 | 27 |
| 2026-Q3 | 156 | 1 | 215 | 3 | 50 | 0 | 0 | 38 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q2.** 83 of the 103 clusters that were clearly above the line earlier are wholly below it in 2025-Q2 (81 of 91 days sampled; clusters 26, 27, 28, 29, 30, 47, 48, 52, 57, 66, 68, 70, 71, 74, 83). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q3.** 94 of the 103 clusters that were clearly above the line earlier are wholly below it in 2025-Q3 (90 of 92 days sampled; clusters 26, 27, 28, 29, 30, 34, 47, 48, 52, 66, 68, 70, 71, 74, 83). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q4.** 49 of the 103 clusters that were clearly above the line earlier are wholly below it in 2025-Q4 (92 of 92 days sampled; clusters 26, 28, 48, 52, 68, 74, 83, 90, 99, 125, 131, 132, 133, 134, 150). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q1 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 99 | 461 | 2024-Q4 | 3,924 | 2.70% | 2024-Q4 | 3% | energy security 62% | 5% | 0.09 | 8% | +0.08% (-0.03% to +0.18%) | Innesäljare | Försäljare | Butikschef |
| 124 | 382 | 2026-Q1 | 3,101 | 1.86% | 2024-Q4 | 0% |  0% | 4% | 0.04 | 23% | -1.37% (-1.86% to -0.92%) | Summer substitute | Summer substitutes | Summer substitute nurse |
| 166 | 389 | 2026-Q2 | 3,046 | 2.06% | 2024-Q4 | 0% | defense 100% | 7% | 0.03 | 11% | +0.80% (+0.08% to +1.45%) | Teacher grades 4-6 | Music teacher grades 1-6 | Primary teacher F-3 |
| 197 | 703 | 2026-Q1 | 2,700 | 1.62% | 2024-Q3 | 0% |  0% | 4% | 0.03 | 24% | -0.21% (-0.74% to +0.29%) |  | Specialist nurse - Experience of intensive care | Operations nurse |
| 180 | 236 | 2024-Q4 | 2,500 | 1.72% | 2024-Q4 | 2% | defense 100% | 6% | 0.03 | 4% | +0.03% (-0.02% to +0.09%) | Operationssjuksköterska | Sjuksköterska till medicinavdelning | Sjuksköterska till GAVA In |
| 192 | 239 | 2024-Q4 | 2,460 | 1.69% | 2024-Q4 | 0% |  0% | 3% | 0.03 | 5% | -0.01% (-0.19% to +0.15%) | Specialpedagog | Lärare i fritidshem | Lärare åk 4-6 |
| 48 | 200 | 2024-Q4 | 2,249 | 1.55% | 2024-Q4 | 0% |  0% | 2% | 0.05 | 3% | +0.03% (+0.00% to +0.08%) | Personlig assistent | Personliga assistenter sökes | Personlig assistent till man |
| 118 | 343 | 2026-Q2 | 1,877 | 1.27% | 2024-Q4 | 0% |  0% | 11% | 0.06 | 21% | +0.14% (-0.31% to +0.62%) |  | Social secretary | Social secretary financial assistance |
| 159 | 356 | 2026-Q2 | 1,840 | 1.25% | 2024-Q3 | 1% | reshoring 100% | 2% | 0.07 | 12% | +0.14% (-0.19% to +0.48%) | CE Driver | CE driver | CE-Drivers |
| 123 | 287 | 2026-Q1 | 1,829 | 1.10% | 2025-Q1 | 1% | defense 78% | 3% | 0.01 | 20% | -0.51% (-0.93% to -0.13%) | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 183 | 158 | 2024-Q4 | 1,767 | 1.22% | 2024-Q4 | 4% | defense 73% | 3% | 0.05 | 5% | -0.00% (-0.06% to +0.03%) | Projektledare | Projektledare via AFRY Partner Network | Byggprojektledare |
| 115 | 347 | 2026-Q1 | 1,760 | 1.06% | 2024-Q4 | 0% |  0% | 6% | 0.06 | 20% | -0.21% (-0.57% to +0.16%) |  | Support assistant | Housing supporter |
| 137 | 358 | 2026-Q1 | 1,627 | 0.98% | 2024-Q4 | 0% |  0% | 3% | 0.04 | 18% | +0.27% (-0.22% to +0.69%) | Personal Assistants For Man in Hässelby Strand | Personal Assistant in Höllviken | Woman a |
| 204 | 182 | 2024-Q4 | 1,590 | 1.09% | 2024-Q4 | 15% | defense 78% | 3% | 0.05 | 7% | +0.02% (-0.07% to +0.10%) | Automationsingenjör | Projektingenjör | Systemingenjör |
| 136 | 390 | 2026-Q1 | 1,568 | 0.94% | 2024-Q3 | 0% |  0% | 4% | 0.03 | 13% | +0.15% (-0.27% to +0.54%) | Personal assistant for woman | Personal assistant to a woman | Female personal assistant |
| 117 | 208 | 2026-Q2 | 1,567 | 1.06% | 2024-Q4 | 0% |  0% | 5% | 0.04 | 14% | +0.22% (-0.15% to +0.60%) | Teacher in leisure center |  | Teacher in leisure homes |
| 184 | 141 | 2024-Q4 | 1,530 | 1.05% | 2024-Q4 | 6% | defense 83% | 2% | 0.02 | 2% | -0.04% (-0.10% to +0.00%) | Enhetschef | Avdelningschef | Verksamhetschef |
| 283 | 262 | 2026-Q1 | 1,487 | 0.89% | 2026-Q1 | 28% | defense 82% | 4% | 0.05 | 20% | -0.25% (-0.55% to +0.04%) | Commercial manager - Fastighets AB Balder | Project manager IT for our Stockholm office |  |
| 268 | 341 | 2026-Q1 | 1,429 | 0.86% | 2024-Q4 | 7% | defense 98% | 2% | 0.08 | 23% | -0.07% (-0.42% to +0.28%) |  | Marketing coordinator | Coordinator |
| 190 | 152 | 2024-Q4 | 1,353 | 0.93% | 2024-Q4 | 0% |  0% | 5% | 0.01 | 5% | +0.00% (+0.00% to +0.00%) | Timvikarier till man i Tvärålund | Timvikarier sökes | Undersköterskor, psykiatri, till Re |
| 132 | 247 | 2024-Q4 | 1,351 | 0.93% | 2024-Q4 | 0% |  0% | 1% | 0.06 | 8% | -0.03% (-0.11% to +0.05%) | Restaurangbiträde | Köksbiträde | Restaurangmedarbetare |
| 88 | 377 | 2026-Q1 | 1,270 | 0.76% | 2024-Q4 | 1% | energy security 100% | 1% | 0.10 | 20% | -0.08% (-0.33% to +0.17%) |  | Home cleaners | Cleaner |
| 185 | 117 | 2024-Q4 | 1,161 | 0.80% | 2024-Q4 | 0% |  0% | 5% | 0.05 | 1% | -0.02% (-0.05% to +0.00%) | Boendestödjare | Socialsekreterare | Socialsekreterare för konsultuppdrag inom Barn och un |
| 34 | 435 | 2026-Q1 | 1,099 | 0.66% | 2024-Q3 | 0% |  0% | 7% | 0.05 | 17% | +0.02% (-0.29% to +0.33%) | Dental hygienist | Dental nurse | Tandhygienist |
| 154 | 199 | 2026-Q1 | 1,069 | 0.64% | 2024-Q4 | 0% |  0% | 4% | 0.04 | 22% | -0.22% (-0.43% to -0.02%) | Physiotherapist/Physical therapist |  | Physiotherapists |
| 321 | 339 | 2026-Q1 | 1,064 | 0.64% | 2024-Q3 | 2% | defense 73% | 1% | 0.06 | 24% | -0.03% (-0.32% to +0.24%) |  | Maintenance technician | Truck mechanic |
| 261 | 194 | 2026-Q1 | 1,042 | 0.63% | 2024-Q4 | 6% | defense 98% | 4% | 0.07 | 28% | -0.38% (-0.61% to -0.14%) |  | HR consultant | HR administrator |
| 174 | 123 | 2024-Q4 | 1,023 | 0.70% | 2024-Q4 | 1% | trade compliance 100% | 2% | 0.10 | 8% | +0.02% (+0.00% to +0.05%) | Kundservicemedarbetare | Kundtjänstmedarbetare | Servicerådgivare |
| 178 | 99 | 2024-Q4 | 1,015 | 0.70% | 2024-Q4 | 0% |  0% | 3% | 0.04 | 6% | +0.00% (+0.00% to +0.00%) | Undersköterskor | Undersköterskor för timanställning | Sjuksköterska för timanställning |
| 74 | 72 | 2024-Q4 | 1,012 | 0.70% | 2024-Q4 | 0% |  0% | 10% | 0.10 | 3% | +0.01% (-0.04% to +0.06%) | Forskningsassistent | Doktorand i maskininlärning | Doktorandplatser inom cancerepidemiolo |
| 156 | 145 | 2026-Q2 | 993 | 0.67% | 2024-Q4 | 0% |  0% | 13% | 0.04 | 16% | +0.33% (+0.07% to +0.57%) | Student/support assistants for primary school | Special teacher for adapted elementary sch |
| 211 | 81 | 2024-Q4 | 990 | 0.68% | 2024-Q4 | 0% |  0% | 4% | 0.06 | 6% | +0.01% (-0.04% to +0.06%) | Redovisningsekonom | Redovisningskonsult | Ekonomichef |
| 150 | 120 | 2026-Q2 | 965 | 0.65% | 2024-Q4 | 0% |  0% | 6% | 0.07 | 16% | +0.37% (+0.11% to +0.61%) | Preschool teacher to Sjupundsgatan 33 | workers for preschools in Flens | Cook for Norland |
| 167 | 127 | 2026-Q1 | 963 | 0.58% | 2024-Q4 | 0% |  0% | 3% | 0.03 | 13% | -0.19% (-0.54% to +0.18%) | Mathematics teacher |  | High school mathematics teacher |
| 208 | 115 | 2024-Q4 | 949 | 0.65% | 2024-Q4 | 3% | defense 53% | 2% | 0.05 | 9% | +0.07% (-0.00% to +0.17%) | Servicetekniker | Montör | Ventilationsmontör |
| 209 | 90 | 2025-Q1 | 899 | 0.96% | 2024-Q4 | 0% | defense 100% | 2% | 0.07 | 4% | +0.02% (+0.00% to +0.06%) | Fordonstekniker | Skadetekniker Sandströms Center | Skadetekniker |
| 203 | 105 | 2024-Q4 | 897 | 0.62% | 2024-Q4 | 4% | defense 100% | 4% | 0.05 | 9% | +0.03% (-0.06% to +0.13%) | Systemutvecklare | Javautvecklare | Senior Systemutvecklare |
| 303 | 180 | 2026-Q1 | 838 | 0.50% | 2024-Q4 | 4% | defense 63% | 2% | 0.05 | 14% | -0.26% (-0.58% to -0.01%) | Tire fitter | Electronics fitter | Plumbing fitter |
| 276 | 179 | 2026-Q1 | 774 | 0.47% | 2024-Q4 | 6% | trade compliance 50% | 12% | 0.09 | 21% | +0.06% (-0.24% to +0.38%) |  | Investigator | Security officer |
| 212 | 71 | 2024-Q4 | 771 | 0.53% | 2024-Q4 | 3% | defense 96% | 3% | 0.11 | 0% | +0.00% (+0.00% to +0.00%) | Administratör | Ekonomiassistent | Ekonomiansvarig för anställning hos kund |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 123 | 287 | 2025-Q1; stays clearly above in 4 of 7 periods from then on | 1% | 3% | 0% | eligible | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 240 | 104 | 2025-Q1; stays clearly above in 2 of 7 periods from then on | 0% | 26% | 0% | eligible | Store employees (summer jobs), Willys Home Ulricehamn C | Store assistant (summer job), Wi |
| 10 | 44 | 2026-Q1; stays clearly above in 1 of 3 periods from then on | 0% | 50% | 2% | not eligible | nurse | nurse for ward | Under nurse |
| 277 | 53 | 2026-Q1; stays clearly above in 2 of 3 periods from then on | 0% | 47% | 0% | not eligible | Head (probation inspector) for the probation service in northern Norrland | Head (Prison S |
| 282 | 55 | 2026-Q1; stays clearly above in 2 of 3 periods from then on | 0% | 25% | 0% | eligible | Department Manager Workplace Development and Service to Uppsala | For those who work as he |
| 116 | 51 | 2026-Q1; stays clearly above in 1 of 3 periods from then on | 0% | 4% | 0% | eligible | Do you want to work as a personal assistant | Active and fun extra job as a personal assis |
| 234 | 50 | 2026-Q1; stays clearly above in 1 of 3 periods from then on | 8% | 4% | 2% | eligible | Service manager | Service Manager | Service Delivery Manager |

## Returning after a dip (not counted as new)

Clearly above the line now and wholly below it in the previous quarter, but clearly above it in an earlier quarter, or with an interval that reaches the line there: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 124 | 382 | returns 2025-Q4; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 4% | 0% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 123 | 287 | returns 2025-Q4; clearly above earlier in 2025-Q1; interval C reaches the line in 2025-Q2 | 1% | 3% | 0% | eligible | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 88 | 377 | returns 2025-Q4; clearly above earlier in 2024-Q4; interval C reaches the line in 2024-Q3, 2025-Q1 | 1% | 1% | 5% | eligible |  | Home cleaners | Cleaner |
| 34 | 435 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3, 2025-Q2 | 0% | 7% | 2% | eligible | Dental hygienist | Dental nurse | Tandhygienist |
| 351 | 331 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3, 2025-Q2 | 10% | 2% | 4% | eligible |  | Solution Consultant | IT consultant |
| 296 | 226 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3 | 7% | 2% | 4% | eligible | Business Analyst |  | Data Analyst |
| 14 | 60 | returns 2025-Q4; interval C reaches the line in 2024-Q4 | 0% | 5% | 52% | not eligible |  | Personal Assistant | Personal Assistant - Tiohundra |
| 29 | 126 | returns 2025-Q4; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 3% | 2% | 2% | eligible | Service technician | Service Technician | Personal Service Technician |
| 283 | 262 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 28% | 4% | 0% | eligible | Commercial manager - Fastighets AB Balder | Project manager IT for our Stockholm office |  |
| 156 | 145 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 13% | 0% | eligible | Student/support assistants for primary school | Special teacher for adapted elementary sch |
| 150 | 120 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 6% | 0% | eligible | Preschool teacher to Sjupundsgatan 33 | workers for preschools in Flens | Cook for Norland |
| 141 | 103 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 4% | 4% | eligible | Teacher in wood and metalwork |  | Woodwork teacher |
| 196 | 148 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | PTP psychologist | Specialist doctor in psychiatry | Psychologist, legitimate, child and a |
| 334 | 140 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 1% | 4% | 3% | eligible | Concrete workers | Concrete worker | Construction worker |
| 216 | 135 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 9% | 0% | eligible | Nurses for home care Norra Fäladen | Nurses for the Gamla Lasarettsgatan home service | Nu |
| 129 | 72 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 0% | 10% | 0% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary work | ARE Y |
| 240 | 104 | returns 2026-Q1; clearly above earlier in 2025-Q1 | 0% | 26% | 0% | eligible | Store employees (summer jobs), Willys Home Ulricehamn C | Store assistant (summer job), Wi |
| 39 | 82 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 9% | 0% | eligible | Shop assistant | Shop assistant with a visual focus | Shop assistant kitchen/white goods E |
| 52 | 121 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 5% | 2% | 4% | eligible | Production manager | Production Manager |  |
| 67 | 80 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 11% | 1% | eligible | Research assistant | Researcher in Electromagnetic Theory | Assistant researcher in dement |
| 108 | 75 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 33% | 3% | not eligible | Social pedagogue | Treatment assistant who wants to contribute to vital change | Treatment |
| 340 | 115 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 2% | 0% | eligible | Self-propelled carpenter | Experienced carpenter | Carpenter / Craftsman |
| 176 | 71 | returns 2026-Q1; interval C reaches the line in 2024-Q3 | 7% | 3% | 1% | eligible | Assemblers | Vehicle assembler | Assembly manager |
| 352 | 170 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2024-Q3, 2025-Q1, 2025-Q2 | 17% | 3% | 1% | eligible | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 163 | 65 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 1% | 6% | 2% | eligible | Teacher, Swedish, Swedish as Second Language | Teacher, Swedish, Swedish as Second Languag |
| 149 | 67 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 7% | 1% | eligible | Substitutes for preschool | substitutes for Östervångsskolan, Lund - Special Education Sch |
| 58 | 78 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 0% | 1% | 5% | eligible | Property manager |  | House Manager |
| 7 | 60 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 0% | 5% | 0% | eligible | Personal assistant |
| 139 | 55 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4 | 0% | 5% | 0% | eligible | Extra job in warehouse | Warehouse workers for extra jobs | Warehouse worker - Extra job |
| 242 | 61 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 7% | 0% | eligible | shop assistants for our store in Kalmar - 5 hours a week - Hunkemöller | Stars for Aim'n P |
| 17 | 144 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 2% | 6% | 0% | eligible | Seller | sellers | Sell |
| 26 | 85 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 2% | 2% | 2% | eligible | HR Business Partner | People Business Partner | HR-Partner |
| 165 | 89 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 2% | 8% | eligible | Warehouse worker |  | Night job in a warehouse |
| 22 | 60 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 8% | 7% | 2% | eligible | Electrician | more electricians |  |
| 236 | 56 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 0% | eligible | salesperson/driver for Online Stora Coop Ersboda in Umeå. What are you looking | Sales man |
| 213 | 65 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 5% | 2% | eligible | Night nurse | Nurse Night | nurses for night service |
| 104 | 46 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 1% | 4% | 0% | eligible | Summer job | summer jobs | Summer job camp leader |
| 158 | 52 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 4% | 6% | eligible | Sports teacher |  | Swimming teacher |
| 31 | 51 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 6% | 0% | eligible | Nurses | Nurse eyes | Nurse, temp |
| 95 | 50 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 4% | 0% | eligible | School nurse | School Nurse | School doctor |
| 64 | 52 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 10% | 4% | eligible | Researcher | Chemist | Scientist |
| 223 | 59 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 8% | 5% | 5% | eligible | Operator | Operators | Organist |
| 264 | 97 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 2% | 5% | 1% | eligible | Meeting booker | Customer booker | Meeting Booker - Vasastan |
| 75 | 50 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 16% | 4% | eligible | X-ray nurse | X -ray nurse | Nurse for pediatric X -ray |
| 81 | 49 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 12% | 0% | eligible | District nurse | district nurse | district nurse - Achima Care |
| 325 | 74 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 12% | 4% | 3% | eligible | IT technician | Network technicians | Network technician |
| 314 | 87 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 8% | 2% | 3% | eligible | Machine Learning Engineer | AI Engineer | Software developer with an interest in AI |
| 86 | 57 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 0% | 4% | 0% | eligible | Dental hygienist to the unit for jaw surgery, Sunderby hospital | Nurse to the Orthopedic  |
| 130 | 83 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 4% | 1% | eligible | Serving staff | Service staff | Staff |
| 54 | 44 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 0% | 7% | 0% | eligible | Store manager | Store controller | Store Manager for a company |
| 214 | 48 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q3 | 0% | 21% | 0% | eligible | nurse for Östersund | Nurse Malmö Health Center | Ambulance Paramedic for the Ambulance in |
| 207 | 60 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 20% | 13% | eligible | Store Manager |  | Department Store Manager |

## Largest rise in share, first usable period (2024-Q1) to last (2026-Q3)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 137 | 358 | 0.28% (0.00% to 0.67%) | 1.64% (1.24% to 2.02%) | yes | 0% | 3% | 0% | eligible | Personal Assistants For Man in Hässelby Strand | Personal Assistant in Höllviken |
| 197 | 703 | 0.14% (0.00% to 0.45%) | 1.41% (1.01% to 1.85%) | yes | 0% | 4% | 1% | eligible |  | Specialist nurse - Experience of intensive care | Operations nurse |
| 136 | 390 | 0.00% (0.00% to 0.00%) | 1.14% (0.89% to 1.44%) | yes | 0% | 4% | 0% | eligible | Personal assistant for woman | Personal assistant to a woman | Female personal a |
| 115 | 347 | 0.41% (0.00% to 1.08%) | 1.41% (1.05% to 1.76%) | no | 0% | 6% | 5% | eligible |  | Support assistant | Housing supporter |
| 118 | 343 | 0.14% (0.00% to 0.42%) | 1.12% (0.65% to 1.61%) | yes | 0% | 11% | 6% | eligible |  | Social secretary | Social secretary financial assistance |
| 166 | 389 | 0.14% (0.00% to 0.42%) | 0.93% (0.61% to 1.18%) | yes | 0% | 7% | 0% | eligible | Teacher grades 4-6 | Music teacher grades 1-6 | Primary teacher F-3 |
| 283 | 262 | 0.28% (0.00% to 0.62%) | 0.95% (0.69% to 1.37%) | yes | 28% | 4% | 0% | eligible | Commercial manager - Fastighets AB Balder | Project manager IT for our Stockholm |
| 88 | 377 | 0.14% (0.00% to 0.42%) | 0.80% (0.45% to 1.18%) | yes | 1% | 1% | 5% | eligible |  | Home cleaners | Cleaner |
| 156 | 145 | 0.00% (0.00% to 0.00%) | 0.59% (0.40% to 0.76%) | yes | 0% | 13% | 0% | eligible | Student/support assistants for primary school | Special teacher for adapted elem |
| 172 | 277 | 0.14% (0.00% to 0.45%) | 0.65% (0.46% to 0.87%) | yes | 1% | 1% | 1% | eligible | Head chef | Sous Chef |  |
| 121 | 95 | 0.00% (0.00% to 0.00%) | 0.51% (0.30% to 0.69%) | yes | 0% | 8% | 0% | eligible | Home cleaner - Hemfrid | Home Cleaner - Hemfrid | Home Cleaners - Hemfrid |
| 57 | 264 | 0.28% (0.00% to 0.65%) | 0.78% (0.50% to 1.14%) | no | 0% | 31% | 4% | not eligible |  | Babysitter | Nanny |
| 117 | 208 | 0.00% (0.00% to 0.00%) | 0.49% (0.32% to 0.74%) | yes | 0% | 5% | 5% | eligible | Teacher in leisure center |  | Teacher in leisure homes |
| 154 | 199 | 0.00% (0.00% to 0.00%) | 0.48% (0.31% to 0.65%) | yes | 0% | 4% | 3% | eligible | Physiotherapist/Physical therapist |  | Physiotherapists |
| 119 | 119 | 0.00% (0.00% to 0.00%) | 0.48% (0.17% to 0.77%) | yes | 3% | 12% | 6% | eligible |  | Health care unit manager | Unit manager for elderly care |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 350 | 193 | 61 | 41% | defense 95% | 0.34% | 2024-Q4 | 2% | 0.14 | 27% | -0.01% (-0.22% to +0.16%) | System Engineer |  | Systems engineer |
| 266 | 82 | 27 | 37% | defense 43% | 0.11% | 2025-Q1 | 5% | 0.10 | 35% | -0.06% (-0.20% to +0.03%) | Process Engineer | Experienced process engineer | Process engineer |
| 283 | 262 | 81 | 28% | defense 82% | 0.89% | 2026-Q1 | 4% | 0.05 | 20% | -0.25% (-0.55% to +0.04%) | Commercial manager - Fastighets AB Balder | Project manager IT for our Stockholm office |  |
| 61 | 42 | 14 | 27% | defense 92% | 0.10% | 2026-Q1 | 7% | 0.09 | 32% | +0.02% (-0.05% to +0.08%) | Technical Project Manager | Technical Project Manager in Construction & Product Developmen |
| 37 | 45 | 13 | 24% | defense 74% | 0.08% | 2026-Q1 | 4% | 0.13 | 36% | +0.02% (-0.06% to +0.13%) | Operational buyer | Operational Buyer | Operational Buyer for E-commerce company |
| 262 | 60 | 13 | 24% | energy security 100% | 0.21% | 2026-Q1 | 13% | 0.11 | 33% | -0.13% (-0.31% to +0.06%) | Manager Civil Administration to Vattenfall - Sustainable Power for generations | Technical |
| 344 | 124 | 14 | 23% | defense 54% | 0.17% | 2024-Q4 | 3% | 0.22 | 21% | -0.00% (-0.08% to +0.09%) | Senior IT architect | Enterprise Architect | SAP Solution Architect |
| 356 | 60 | 19 | 22% | defense 75% | 0.09% | 2026-Q2 | 3% | 0.19 | 27% | +0.08% (-0.01% to +0.17%) | Electronics engineer | Electronics Engineer | Electronics developer |
| 253 | 76 | 20 | 20% | defense 68% | 0.18% | 2024-Q4 | 4% | 0.10 | 12% | -0.06% (-0.17% to +0.05%) | Mechanical Engineer | Mechanical engineer | Mechanic/Mechanical engineer |
| 138 | 41 | 10 | 19% | defense 54% | 0.12% | 2026-Q1 | 10% | 0.17 | 29% | -0.07% (-0.17% to +0.03%) | Calculator | Calculation engineer | Calculator facility |
| 355 | 58 | 10 | 18% | defense 62% | 0.08% | 2024-Q4 | 3% | 0.51 | 26% | +0.05% (-0.02% to +0.12%) | System Design Engineer | Senior Electrical Engineer | R&D Senior Engineer |
| 232 | 70 | 16 | 17% | defense 80% | 0.18% | 2024-Q4 | 4% | 0.10 | 27% | -0.06% (-0.22% to +0.08%) | Production technician | Production techniques |  |
| 342 | 109 | 22 | 17% | energy security 66% | 0.22% | 2024-Q4 | 6% | 0.03 | 22% | -0.05% (-0.21% to +0.09%) | Project manager Elkraft | Project manager in electricity / telecommunications | Hello Proj |
| 352 | 170 | 22 | 17% | defense 92% | 0.28% | 2024-Q4 | 3% | 0.02 | 14% | -0.06% (-0.20% to +0.08%) | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 285 | 120 | 18 | 15% | defense 100% | 0.20% | 2024-Q4 | 6% | 0.17 | 35% | +0.03% (-0.08% to +0.14%) | Embedded developer | Embedded Software Developer | Embedded Developer |
| 204 | 182 | 30 | 15% | defense 78% | 1.09% | 2024-Q4 | 3% | 0.05 | 7% | +0.02% (-0.07% to +0.10%) | Automationsingenjör | Projektingenjör | Systemingenjör |
| 294 | 223 | 33 | 14% | energy security 59% | 0.45% | 2024-Q3 | 2% | 0.06 | 19% | -0.03% (-0.25% to +0.16%) | Service electrician | Installation electrician |  |
| 291 | 108 | 15 | 14% | defense 69% | 0.22% | 2024-Q4 | 2% | 0.07 | 27% | +0.19% (+0.08% to +0.29%) | Quality Engineer | Quality engineer |  |
| 109 | 125 | 18 | 13% | defense 51% | 0.15% | 2024-Q4 | 6% | 0.08 | 22% | +0.02% (-0.12% to +0.16%) | Automation engineer | Automation Engineer | Automation engineer with experience in PLC pro |
| 202 | 180 | 18 | 12% | defense 91% | 0.40% | 2024-Q4 | 1% | 0.05 | 24% | +0.01% (-0.16% to +0.21%) | Production planner | Traffic planner | Project Planner |
| 301 | 145 | 13 | 12% | defense 69% | 0.27% | 2024-Q4 | 2% | 0.15 | 21% | +0.22% (+0.08% to +0.35%) | Product manager |  | Product Manager |
| 114 | 123 | 13 | 11% | defense 75% | 0.23% | 2024-Q4 | 2% | 0.03 | 16% | +0.14% (-0.03% to +0.31%) | Head of Unit | Head of department |  |
| 343 | 232 | 24 | 11% | defense 84% | 0.45% | 2024-Q4 | 1% | 0.13 | 22% | -0.10% (-0.33% to +0.12%) |  | Construction project manager | Construction manager |
| 351 | 331 | 25 | 10% | defense 89% | 0.46% | 2024-Q4 | 2% | 0.27 | 30% | +0.07% (-0.14% to +0.33%) |  | Solution Consultant | IT consultant |
| 42 | 98 | 12 | 10% | defense 100% | 0.24% | 2024-Q4 | 9% | 0.09 | 42% | -0.05% (-0.15% to +0.06%) | security guards |  | Security guard |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 57 | 264 | 1,345 | 31% | 4% | 26% |  | Babysitter | Nanny |
| 10 | 44 | 552 | 50% | 2% | 41% | nurse | nurse for ward | Under nurse |
| 14 | 60 | 429 | 5% | 52% | 65% |  | Personal Assistant | Personal Assistant - Tiohundra |
| 108 | 75 | 420 | 33% | 3% | 14% | Social pedagogue | Treatment assistant who wants to contribute to vital change | Treatment |
| 277 | 53 | 417 | 47% | 0% | 23% | Head (probation inspector) for the probation service in northern Norrland | Head (Prison S |
| 241 | 144 | 281 | 44% | 1% | 18% | Shop assistant, temp, Stadium Outlet | Visual Merchandiser | Butikssäljare, vikariat, Stad |
| 77 | 67 | 226 | 43% | 0% | 25% | shop assistants | shop assistant | flexible store sellers for extra |
| 85 | 54 | 186 | 33% | 7% | 28% | Licensed Optician | Leg. Optician | Licensed optician |
| 243 | 60 | 177 | 32% | 0% | 16% | Store employee, cashier/checkout, Willys Södertälje Vasa | Store employees, cash/checkout, |
| 147 | 55 | 164 | 58% | 0% | 21% | DHL Freight is looking for: Terminal worker | DHL Freight is looking | DHL Freight is look |
| 53 | 79 | 160 | 46% | 0% | 21% | Car mechanic | Bicycle mechanic | CAR MECHANIC |
| 106 | 50 | 137 | 30% | 6% | 20% | Leg. Nurse | Leg. nurse | Leg. Nurse - Autumn |
| 239 | 44 | 118 | 39% | 0% | 14% | Store employee, team fresh, Willys Malmö Emporia | Store employee, team fresh, Willys Habo |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4): 301. Share in the first 4 usable period(s) (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) against the last 4 (2025-Q4, 2026-Q1, 2026-Q2, 2026-Q3), each pooled over its periods; the rate is the compound growth per period between the two windows (7 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 38. Clearly down: 34. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 1. Not clear: 228.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 129 | 7 | 50 | 0.01% (0.00% to 0.03%) | 0.23% (0.15% to 0.33%) | +59% | 0% | 10% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary wo |
| 123 | 24 | 204 | 0.03% (0.02% to 0.07%) | 0.78% (0.61% to 0.97%) | +57% | 1% | 3% | eligible | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 283 | 19 | 219 | 0.06% (0.02% to 0.11%) | 0.84% (0.70% to 0.98%) | +47% | 28% | 4% | eligible | Commercial manager - Fastighets AB Balder | Project manager IT for our Stockholm |
| 124 | 34 | 283 | 0.12% (0.02% to 0.30%) | 1.14% (0.84% to 1.45%) | +37% | 0% | 4% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 10 | 5 | 29 | 0.02% (0.00% to 0.05%) | 0.17% (0.10% to 0.25%) | +36% | 0% | 50% | not eligible | nurse | nurse for ward | Under nurse |
| 37 | 9 | 23 | 0.01% (0.00% to 0.02%) | 0.08% (0.05% to 0.12%) | +36% | 24% | 4% | eligible | Operational buyer | Operational Buyer | Operational Buyer for E-commerce company |
| 201 | 9 | 29 | 0.02% (0.00% to 0.04%) | 0.11% (0.06% to 0.17%) | +31% | 0% | 5% | eligible | Nurse/district nurse | District nurse/nurse | Nurse/District nurse |
| 54 | 7 | 31 | 0.01% (0.00% to 0.04%) | 0.09% (0.06% to 0.13%) | +30% | 0% | 7% | eligible | Store manager | Store controller | Store Manager for a company |
| 9 | 8 | 28 | 0.02% (0.00% to 0.04%) | 0.10% (0.05% to 0.18%) | +30% | 0% | 2% | eligible | Chef |  | Chefs |
| 167 | 15 | 96 | 0.08% (0.03% to 0.15%) | 0.46% (0.30% to 0.62%) | +27% | 0% | 3% | eligible | Mathematics teacher |  | High school mathematics teacher |
| 1 | 8 | 42 | 0.03% (0.01% to 0.08%) | 0.17% (0.10% to 0.25%) | +26% | 0% | 3% | eligible | Nurse |  |
| 196 | 18 | 103 | 0.08% (0.02% to 0.15%) | 0.37% (0.26% to 0.52%) | +25% | 0% | 5% | eligible | PTP psychologist | Specialist doctor in psychiatry | Psychologist, legitimate, c |
| 56 | 15 | 36 | 0.02% (0.01% to 0.04%) | 0.08% (0.05% to 0.13%) | +25% | 10% | 8% | eligible | Shift Leader | Barista & Shift Leader | Skiftledare |
| 58 | 16 | 49 | 0.04% (0.01% to 0.09%) | 0.20% (0.13% to 0.27%) | +25% | 0% | 1% | eligible | Property manager |  | House Manager |
| 128 | 19 | 63 | 0.04% (0.01% to 0.08%) | 0.20% (0.15% to 0.25%) | +25% | 0% | 2% | eligible | Night receptionists with experience from Opera, MEWS & HMS | Cleaning staff for  |
| 156 | 15 | 113 | 0.12% (0.03% to 0.22%) | 0.52% (0.41% to 0.64%) | +24% | 0% | 13% | eligible | Student/support assistants for primary school | Special teacher for adapted elem |
| 94 | 15 | 98 | 0.06% (0.01% to 0.14%) | 0.27% (0.19% to 0.35%) | +23% | 0% | 6% | eligible | Work extra with snow shoveling this winter | Seasonal employee - salesperson | S |
| 81 | 6 | 35 | 0.04% (0.00% to 0.08%) | 0.15% (0.11% to 0.20%) | +23% | 0% | 12% | eligible | District nurse | district nurse | district nurse - Achima Care |
| 119 | 12 | 94 | 0.11% (0.00% to 0.25%) | 0.45% (0.34% to 0.56%) | +22% | 3% | 12% | eligible |  | Health care unit manager | Unit manager for elderly care |
| 108 | 12 | 52 | 0.06% (0.01% to 0.14%) | 0.24% (0.18% to 0.31%) | +22% | 0% | 33% | not eligible | Social pedagogue | Treatment assistant who wants to contribute to vital change | |
| 100 | 25 | 66 | 0.06% (0.02% to 0.14%) | 0.25% (0.16% to 0.33%) | +21% | 0% | 5% | eligible | Summer temps | temps for functional support operations | Summer temps for home c |
| 7 | 10 | 38 | 0.04% (0.01% to 0.08%) | 0.15% (0.08% to 0.22%) | +21% | 0% | 5% | eligible | Personal assistant |
| 234 | 14 | 32 | 0.03% (0.01% to 0.07%) | 0.12% (0.07% to 0.17%) | +21% | 8% | 4% | eligible | Service manager | Service Manager | Service Delivery Manager |
| 39 | 18 | 63 | 0.07% (0.02% to 0.14%) | 0.27% (0.19% to 0.35%) | +21% | 0% | 9% | eligible | Shop assistant | Shop assistant with a visual focus | Shop assistant kitchen/whi |
| 117 | 22 | 154 | 0.19% (0.06% to 0.32%) | 0.69% (0.54% to 0.85%) | +21% | 0% | 5% | eligible | Teacher in leisure center |  | Teacher in leisure homes |
| 166 | 50 | 281 | 0.37% (0.16% to 0.59%) | 1.35% (1.04% to 1.66%) | +21% | 0% | 7% | eligible | Teacher grades 4-6 | Music teacher grades 1-6 | Primary teacher F-3 |
| 176 | 18 | 47 | 0.05% (0.02% to 0.11%) | 0.19% (0.14% to 0.24%) | +20% | 7% | 3% | eligible | Assemblers | Vehicle assembler | Assembly manager |
| 118 | 43 | 255 | 0.34% (0.13% to 0.55%) | 1.17% (0.96% to 1.35%) | +19% | 0% | 11% | eligible |  | Social secretary | Social secretary financial assistance |
| 219 | 24 | 84 | 0.09% (0.04% to 0.16%) | 0.30% (0.24% to 0.37%) | +19% | 0% | 2% | eligible | Production staff | Production employee | Production worker |
| 261 | 29 | 129 | 0.17% (0.09% to 0.25%) | 0.53% (0.42% to 0.65%) | +18% | 6% | 4% | eligible |  | HR consultant | HR administrator |
| 137 | 77 | 240 | 0.34% (0.14% to 0.56%) | 1.00% (0.80% to 1.20%) | +17% | 0% | 3% | eligible | Personal Assistants For Man in Hässelby Strand | Personal Assistant in Höllviken |
| 159 | 103 | 202 | 0.31% (0.16% to 0.51%) | 0.89% (0.72% to 1.03%) | +16% | 1% | 2% | eligible | CE Driver | CE driver | CE-Drivers |
| 88 | 94 | 226 | 0.28% (0.13% to 0.48%) | 0.75% (0.64% to 0.89%) | +15% | 1% | 1% | eligible |  | Home cleaners | Cleaner |
| 115 | 61 | 226 | 0.37% (0.14% to 0.61%) | 0.96% (0.81% to 1.14%) | +15% | 0% | 6% | eligible |  | Support assistant | Housing supporter |
| 154 | 37 | 124 | 0.22% (0.09% to 0.36%) | 0.54% (0.45% to 0.61%) | +14% | 0% | 4% | eligible | Physiotherapist/Physical therapist |  | Physiotherapists |
| 334 | 35 | 79 | 0.14% (0.08% to 0.22%) | 0.32% (0.24% to 0.40%) | +13% | 1% | 4% | eligible | Concrete workers | Concrete worker | Construction worker |
| 57 | 54 | 164 | 0.33% (0.18% to 0.49%) | 0.66% (0.51% to 0.83%) | +11% | 0% | 31% | not eligible |  | Babysitter | Nanny |
| 197 | 119 | 362 | 0.69% (0.33% to 1.12%) | 1.35% (1.14% to 1.58%) | +10% | 0% | 4% | eligible |  | Specialist nurse - Experience of intensive care | Operations nurse |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 125 | 33 | 2 | 0.32% (0.13% to 0.51%) | 0.00% (0.00% to 0.00%) | -53% | 0% | 11% | eligible | Butiksmedarbetare | Butiksmedarbetare, extra- och sommarjobb | Butiksmedarbetare |
| 170 | 34 | 1 | 0.32% (0.15% to 0.50%) | 0.00% (0.00% to 0.01%) | -47% | 0% | 12% | eligible | Arbetsterapeut | Fysioterapeut/Sjukgymnast | Flens nya, fantastiska fysioterapeu |
| 190 | 89 | 3 | 0.82% (0.27% to 1.31%) | 0.01% (0.00% to 0.04%) | -45% | 0% | 5% | eligible | Timvikarier till man i Tvärålund | Timvikarier sökes | Undersköterskor, psykiatr |
| 178 | 64 | 2 | 0.62% (0.35% to 0.89%) | 0.01% (0.00% to 0.03%) | -45% | 0% | 3% | eligible | Undersköterskor | Undersköterskor för timanställning | Sjuksköterska för timanst |
| 212 | 40 | 3 | 0.46% (0.20% to 0.69%) | 0.01% (0.00% to 0.02%) | -42% | 3% | 3% | eligible | Administratör | Ekonomiassistent | Ekonomiansvarig för anställning hos kund |
| 199 | 25 | 2 | 0.33% (0.09% to 0.57%) | 0.01% (0.00% to 0.03%) | -41% | 3% | 5% | eligible | Maskinoperatör | CNC-operatör | Maskinoperatör -Ettiketto Arlöv |
| 180 | 151 | 10 | 1.52% (0.81% to 2.18%) | 0.04% (0.02% to 0.06%) | -41% | 2% | 6% | eligible | Operationssjuksköterska | Sjuksköterska till medicinavdelning | Sjuksköterska ti |
| 177 | 27 | 2 | 0.33% (0.12% to 0.53%) | 0.01% (0.00% to 0.02%) | -41% | 0% | 5% | eligible | Distriktssköterska | Distriktssköterska/Sjuksköterska | Distriktsläkare, Primärv |
| 48 | 121 | 13 | 1.35% (0.53% to 2.29%) | 0.04% (0.01% to 0.08%) | -40% | 0% | 2% | eligible | Personlig assistent | Personliga assistenter sökes | Personlig assistent till ma |
| 211 | 52 | 4 | 0.60% (0.21% to 0.95%) | 0.02% (0.00% to 0.04%) | -40% | 0% | 4% | eligible | Redovisningsekonom | Redovisningskonsult | Ekonomichef |
| 174 | 81 | 6 | 0.62% (0.29% to 0.95%) | 0.02% (0.00% to 0.04%) | -39% | 1% | 2% | eligible | Kundservicemedarbetare | Kundtjänstmedarbetare | Servicerådgivare |
| 183 | 101 | 12 | 1.07% (0.44% to 1.66%) | 0.04% (0.01% to 0.07%) | -38% | 4% | 3% | eligible | Projektledare | Projektledare via AFRY Partner Network | Byggprojektledare |
| 209 | 43 | 4 | 0.49% (0.18% to 0.81%) | 0.02% (0.00% to 0.04%) | -38% | 0% | 2% | eligible | Fordonstekniker | Skadetekniker Sandströms Center | Skadetekniker |
| 179 | 33 | 5 | 0.35% (0.15% to 0.57%) | 0.01% (0.00% to 0.03%) | -37% | 0% | 6% | eligible | Specialistläkare | ST-läkare i allmänmedicin | Capio Ögonklinik söker specialist |
| 185 | 64 | 7 | 0.70% (0.31% to 1.10%) | 0.03% (0.01% to 0.06%) | -36% | 0% | 5% | eligible | Boendestödjare | Socialsekreterare | Socialsekreterare för konsultuppdrag inom B |
| 175 | 35 | 5 | 0.40% (0.18% to 0.63%) | 0.02% (0.00% to 0.04%) | -36% | 0% | 3% | eligible | Fastighetsskötare | Trädgårdsarbetare | Bistromedarbetare |
| 184 | 89 | 12 | 0.92% (0.34% to 1.38%) | 0.04% (0.02% to 0.07%) | -36% | 6% | 2% | eligible | Enhetschef | Avdelningschef | Verksamhetschef |
| 133 | 39 | 5 | 0.42% (0.13% to 0.75%) | 0.02% (0.00% to 0.05%) | -35% | 4% | 6% | eligible | Lagermedarbetare | Lagermedarbetare - Deltid | Lagerarbetare |
| 99 | 273 | 33 | 2.35% (1.09% to 3.50%) | 0.11% (0.06% to 0.17%) | -35% | 3% | 5% | eligible | Innesäljare | Försäljare | Butikschef |
| 74 | 43 | 11 | 0.60% (0.24% to 0.96%) | 0.03% (0.01% to 0.05%) | -35% | 0% | 10% | eligible | Forskningsassistent | Doktorand i maskininlärning | Doktorandplatser inom cancer |
| 191 | 31 | 5 | 0.42% (0.12% to 0.67%) | 0.03% (0.01% to 0.05%) | -33% | 0% | 4% | eligible | Förskollärare | Vi söker en förskollärare/rektor till två förskolor i Saltsjö-Bo |
| 134 | 43 | 5 | 0.33% (0.15% to 0.52%) | 0.02% (0.01% to 0.05%) | -31% | 0% | 14% | eligible | Servitör/servitris | Servitris | Extraarbetare sökes till livsmedelsproduktion |
| 210 | 36 | 5 | 0.38% (0.16% to 0.66%) | 0.03% (0.01% to 0.06%) | -31% | 0% | 5% | eligible | Vi söker erfaren lackerare till kund i tenhult | Takläggare | Betongarbetare |
| 68 | 56 | 15 | 0.27% (0.14% to 0.45%) | 0.02% (0.01% to 0.04%) | -31% | 8% | 6% | eligible | Master Thesis - OD | Master Thesis project in Supply Chain | Master thesis: Incr |
| 83 | 31 | 10 | 0.15% (0.05% to 0.27%) | 0.02% (0.00% to 0.03%) | -27% | 0% | 12% | eligible | Sommarpersonal | Pizzabagare | Servispersonal |
| 204 | 92 | 33 | 0.97% (0.44% to 1.55%) | 0.10% (0.06% to 0.14%) | -27% | 15% | 3% | eligible | Automationsingenjör | Projektingenjör | Systemingenjör |
| 203 | 52 | 20 | 0.55% (0.18% to 0.89%) | 0.06% (0.03% to 0.10%) | -27% | 4% | 4% | eligible | Systemutvecklare | Javautvecklare | Senior Systemutvecklare |
| 206 | 20 | 8 | 0.15% (0.06% to 0.25%) | 0.02% (0.00% to 0.04%) | -26% | 0% | 6% | eligible | IT-konsult | Konsult inom IAM med fokus One Identity, MIM och Entra | Nätverksko |
| 192 | 134 | 43 | 1.47% (0.63% to 2.20%) | 0.18% (0.11% to 0.25%) | -26% | 0% | 3% | eligible | Specialpedagog | Lärare i fritidshem | Lärare åk 4-6 |
| 132 | 115 | 41 | 0.81% (0.40% to 1.17%) | 0.12% (0.07% to 0.19%) | -24% | 0% | 1% | eligible | Restaurangbiträde | Köksbiträde | Restaurangmedarbetare |
| 208 | 49 | 27 | 0.57% (0.26% to 0.86%) | 0.09% (0.04% to 0.15%) | -24% | 3% | 2% | eligible | Servicetekniker | Montör | Ventilationsmontör |
| 131 | 61 | 28 | 0.43% (0.16% to 0.70%) | 0.07% (0.03% to 0.12%) | -23% | 2% | 5% | eligible | Städare - Deltid | Städare | Vaktmästare |
| 312 | 49 | 17 | 0.15% (0.09% to 0.23%) | 0.04% (0.01% to 0.07%) | -17% | 21% | 3% | eligible | Software Developer | Software developer | Unity Developer |
| 278 | 39 | 33 | 0.22% (0.13% to 0.32%) | 0.06% (0.03% to 0.09%) | -17% | 0% | 5% | eligible | Senior UX/UI Designer | UX-Designer | UX Designer |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
