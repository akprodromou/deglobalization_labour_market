# Cluster series: jobbland_inf, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

53,959 postings after 3,578 duplicates; 348 clusters plus noise; 0 postings without a label. Noise holds 34.7% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 327 of 348.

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
| 2024-Q1 | 0 | 0 | 154 | 0 | 0 | 0 | 0 | 0 |
| 2024-Q2 | 0 | 0 | 168 | 0 | 0 | 0 | 0 | 0 |
| 2024-Q3 | 10 | 0 | 204 | 0 | 4 | 0 | 0 | 0 |
| 2024-Q4 | 280 | 0 | 223 | 0 | 140 | 0 | 0 | 0 |
| 2025-Q1 | 187 | 13 | 200 | 13 | 68 | 1 | 0 | 6 |
| 2025-Q2 | 13 | 0 | 148 | 6 | 2 | 0 | 0 | 119 |
| 2025-Q3 | 2 | 0 | 186 | 5 | 0 | 0 | 0 | 143 |
| 2025-Q4 | 54 | 3 | 190 | 6 | 10 | 0 | 8 | 61 |
| 2026-Q1 | 287 | 31 | 209 | 3 | 155 | 1 | 62 | 3 |
| 2026-Q2 | 255 | 6 | 206 | 1 | 137 | 0 | 0 | 9 |
| 2026-Q3 | 164 | 2 | 216 | 2 | 42 | 0 | 0 | 35 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q2.** 119 of the 149 clusters that were clearly above the line earlier are wholly below it in 2025-Q2 (81 of 91 days sampled; clusters 10, 14, 23, 25, 26, 30, 31, 47, 48, 49, 52, 54, 56, 57, 63). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q3.** 143 of the 149 clusters that were clearly above the line earlier are wholly below it in 2025-Q3 (90 of 92 days sampled; clusters 10, 14, 23, 25, 26, 30, 31, 43, 48, 49, 52, 54, 56, 57, 63). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q4.** 61 of the 149 clusters that were clearly above the line earlier are wholly below it in 2025-Q4 (92 of 92 days sampled; clusters 10, 23, 25, 26, 31, 47, 48, 49, 52, 54, 65, 66, 77, 81, 87). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q1 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 188 | 1043 | 2026-Q1 | 3,677 | 2.21% | 2024-Q3 | 0% |  0% | 2% | 0.04 | 12% | +0.42% (-0.34% to +1.18%) | Personal assistant for woman | Personal assistant to a woman | Female personal assistant |
| 201 | 373 | 2026-Q1 | 2,790 | 1.68% | 2024-Q4 | 0% |  0% | 3% | 0.03 | 22% | -1.21% (-1.70% to -0.69%) | Summer substitute | Summer substitutes | Summer substitute nurse |
| 235 | 868 | 2026-Q1 | 2,752 | 1.65% | 2024-Q3 | 0% | defense 100% | 3% | 0.03 | 18% | -0.24% (-0.75% to +0.28%) | Specialist nurse - Experience of intensive care | Operations nurse | surgical nurse |
| 210 | 391 | 2026-Q2 | 1,930 | 1.31% | 2024-Q3 | 0% |  0% | 2% | 0.07 | 10% | +0.26% (-0.14% to +0.59%) | CE Driver | CE driver | CE-Drivers |
| 299 | 524 | 2024-Q4 | 1,904 | 1.31% | 2024-Q3 | 2% | defense 82% | 1% | 0.06 | 18% | -0.12% (-0.42% to +0.20%) | Maintenance technician | Truck mechanic | Maintenance Technician |
| 64 | 233 | 2026-Q2 | 1,639 | 1.11% | 2024-Q4 | 0% |  0% | 5% | 0.03 | 13% | +0.31% (-0.07% to +0.66%) | Teacher in leisure center | teachers in leisure centers | Teacher in leisure homes |
| 192 | 336 | 2026-Q2 | 1,543 | 1.05% | 2024-Q4 | 0% | defense 100% | 11% | 0.06 | 18% | +0.10% (-0.24% to +0.47%) | Social Secretary | Social secretary | Socialsekreterare |
| 202 | 274 | 2026-Q1 | 1,511 | 0.91% | 2024-Q4 | 1% | defense 50% | 4% | 0.02 | 19% | -0.51% (-0.85% to -0.19%) | Summer job Shop assistant | Summer job as road drum inventor | Do you want a summer job as |
| 270 | 265 | 2026-Q2 | 1,406 | 0.95% | 2024-Q4 | 29% | defense 78% | 4% | 0.05 | 19% | -0.19% (-0.50% to +0.12%) | Country IT Manager - Sweden & Oversight Countries | Technical Manager at 1621.Flygbaskompa |
| 158 | 345 | 2026-Q1 | 1,395 | 0.84% | 2024-Q4 | 0% |  0% | 5% | 0.06 | 18% | -0.18% (-0.48% to +0.13%) | Boendestödjare | Housing supporter | Housing assistant |
| 88 | 192 | 2026-Q2 | 1,355 | 0.92% | 2024-Q4 | 0% | defense 100% | 7% | 0.04 | 10% | +0.33% (-0.01% to +0.65%) | Mathematics teacher grades 7-9 | MA/NO teacher | Teacher in Spanish grades 6-9 |
| 77 | 205 | 2026-Q2 | 1,319 | 0.89% | 2024-Q4 | 0% |  0% | 14% | 0.05 | 12% | +0.49% (+0.19% to +0.79%) | workers with nursing experience for Adapted primary school | Student/support assistants fo |
| 81 | 150 | 2026-Q2 | 1,107 | 0.75% | 2024-Q4 | 0% |  0% | 5% | 0.05 | 10% | +0.48% (+0.23% to +0.69%) | Cook for Norlandia Preschool's neck band | resource teacher for Norlandia preschools, Syno |
| 282 | 312 | 2024-Q4 | 1,084 | 0.75% | 2024-Q4 | 3% | energy security 59% | 2% | 0.05 | 12% | -0.15% (-0.39% to +0.08%) | Do you want to inspire the next generation | Spontaneous application - Do you want to grow |
| 154 | 215 | 2026-Q1 | 983 | 0.59% | 2024-Q4 | 6% | defense 85% | 4% | 0.11 | 25% | -0.30% (-0.51% to -0.02%) | HR consultant | Recruiter | HR administrator |
| 118 | 181 | 2026-Q1 | 947 | 0.57% | 2024-Q4 | 0% |  0% | 5% | 0.02 | 26% | -0.18% (-0.38% to +0.03%) | Work extra with snow shoveling this winter | Seasonal employee - salesperson | Seasonal st |
| 171 | 417 | 2026-Q2 | 939 | 0.64% | 2024-Q4 | 0% |  0% | 25% | 0.05 | 19% | +0.07% (-0.29% to +0.47%) | Store assistant, Hemköp Jönköping Munksjöstaden | Store employee (extra job), Willys Malmö |
| 229 | 220 | 2024-Q4 | 939 | 0.65% | 2024-Q4 | 4% | energy security 72% | 2% | 0.08 | 22% | +0.05% (-0.14% to +0.23%) | Environmental and health protection inspector | work environment coordinator/work environm |
| 328 | 372 | 2024-Q4 | 918 | 0.63% | 2024-Q4 | 11% | defense 91% | 2% | 0.23 | 25% | +0.08% (-0.13% to +0.30%) | Solution Consultant | IT consultant | Network consultant |
| 307 | 348 | 2024-Q4 | 900 | 0.62% | 2024-Q4 | 1% | trade compliance 51% | 1% | 0.15 | 26% | +0.05% (-0.20% to +0.25%) | Digital Marketing Specialist | Content Manager | Marketing Manager |
| 329 | 223 | 2024-Q4 | 896 | 0.62% | 2024-Q4 | 8% | defense 84% | 1% | 0.09 | 16% | -0.14% (-0.41% to +0.06%) | Construction project manager | Construction manager | Project manager in construction and  |
| 70 | 133 | 2026-Q2 | 893 | 0.60% | 2024-Q4 | 0% |  0% | 6% | 0.04 | 9% | -0.10% (-0.33% to +0.21%) | Teacher in wood and metalwork | Woodwork teacher | Textile crafts teacher |
| 121 | 335 | 2026-Q1 | 883 | 0.53% | 2024-Q4 | 1% | energy security 100% | 1% | 0.14 | 17% | +0.08% (-0.21% to +0.39%) | Home cleaners | Home cleaner | House cleaner |
| 87 | 115 | 2026-Q2 | 838 | 0.57% | 2024-Q4 | 1% | defense 100% | 5% | 0.03 | 7% | +0.39% (+0.12% to +0.69%) | Teacher grades 4-6 | Lärare åk 4-6 | Teachers go 4-6 |
| 83 | 117 | 2026-Q1 | 831 | 0.50% | 2024-Q4 | 0% |  0% | 4% | 0.04 | 13% | -0.18% (-0.53% to +0.18%) | Mathematics teacher | High school mathematics teacher | High school science teacher |
| 97 | 184 | 2026-Q1 | 809 | 0.49% | 2024-Q4 | 9% | energy security 64% | 5% | 0.12 | 24% | -0.04% (-0.36% to +0.22%) | Student LTH | Doktorand i maskininlärning | Doctoral student in AI and future teacher educ |
| 252 | 203 | 2026-Q1 | 799 | 0.48% | 2024-Q4 | 3% | defense 77% | 2% | 0.10 | 24% | -0.08% (-0.29% to +0.15%) | Coordinator | Project Coordinator | Samordnare |
| 332 | 248 | 2024-Q4 | 791 | 0.54% | 2024-Q3 | 9% | defense 77% | 2% | 0.53 | 23% | +0.08% (-0.06% to +0.23%) | Business Analyst | Data Analyst | IT Business Analyst |
| 98 | 148 | 2024-Q4 | 742 | 0.51% | 2024-Q4 | 4% | energy security 39% | 8% | 0.12 | 29% | -0.04% (-0.24% to +0.16%) | Postdoctoral fellow in Distributed machine learning and optimization | Postdoc position |  |
| 180 | 210 | 2024-Q4 | 692 | 0.48% | 2024-Q4 | 16% | defense 87% | 2% | 0.03 | 19% | +0.05% (-0.15% to +0.28%) | Production planner | Planerare | Traffic planner |
| 264 | 338 | 2024-Q4 | 663 | 0.46% | 2024-Q3 | 0% | energy security 100% | 1% | 0.18 | 41% | -0.16% (-0.31% to -0.02%) | Norwegian-speaking customer service employee | Sales Development Representative | Danish-s |
| 221 | 392 | 2025-Q1 | 662 | 0.71% | 2024-Q3 | 0% |  0% | 1% | 0.06 | 13% | +0.08% (-0.11% to +0.27%) | Head chef | SushiCock | Sous Chef |
| 209 | 209 | 2026-Q2 | 660 | 0.45% | 2024-Q4 | 2% | reshoring 54% | 1% | 0.06 | 14% | +0.10% (-0.10% to +0.31%) | Truck Driver | Truck drivers | truck drivers |
| 71 | 94 | 2026-Q2 | 649 | 0.44% | 2024-Q4 | 2% | defense 100% | 7% | 0.05 | 17% | +0.22% (-0.06% to +0.53%) | Special teacher | Special education teacher | Special Education Teacher |
| 187 | 79 | 2026-Q1 | 625 | 0.38% | 2025-Q1 | 0% |  0% | 9% | 0.02 | 22% | -0.11% (-0.25% to +0.05%) | Summer job as a personal assistant | Personal assistants for summer temporary work | ARE Y |
| 253 | 147 | 2024-Q4 | 614 | 0.42% | 2024-Q4 | 0% |  0% | 2% | 0.14 | 22% | +0.06% (-0.07% to +0.17%) | Service advisor | Customer advisor | Servicerådgivare |
| 303 | 126 | 2026-Q1 | 614 | 0.37% | 2024-Q4 | 1% | defense 100% | 3% | 0.06 | 27% | -0.15% (-0.37% to +0.06%) | Concrete workers | Concrete worker | Construction worker |
| 257 | 240 | 2024-Q4 | 606 | 0.42% | 2024-Q3 | 1% | trade compliance 100% | 4% | 0.13 | 24% | -0.15% (-0.33% to +0.05%) | Accounting consultant | Junior Audit Consultants | Senior Accountant |
| 133 | 173 | 2024-Q4 | 589 | 0.41% | 2024-Q4 | 5% | defense 99% | 2% | 0.09 | 19% | +0.12% (-0.09% to +0.31%) | CNC Operator | CNC operator | CNC operators |
| 334 | 189 | 2026-Q1 | 586 | 0.35% | 2024-Q4 | 36% | defense 96% | 2% | 0.14 | 27% | -0.11% (-0.25% to +0.04%) | System Engineer | Systems engineer | Security Engineer |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 187 | 79 | 2025-Q1; stays clearly above in 3 of 7 periods from then on | 0% | 9% | 0% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary work | ARE Y |
| 16 | 45 | 2026-Q1; stays clearly above in 1 of 3 periods from then on | 0% | 49% | 0% | not eligible | nurse | nurse for ward | Undersköterska eller vårdbiträde |

## Returning after a dip (not counted as new)

Clearly above the line now and wholly below it in the previous quarter, but clearly above it in an earlier quarter, or with an interval that reaches the line there: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 201 | 373 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 0% | 3% | 0% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 192 | 336 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 0% | 11% | 0% | eligible | Social Secretary | Social secretary | Socialsekreterare |
| 202 | 274 | returns 2025-Q4; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4, 2025-Q2 | 1% | 4% | 0% | eligible | Summer job Shop assistant | Summer job as road drum inventor | Do you want a summer job as |
| 328 | 372 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3, 2025-Q2 | 11% | 2% | 0% | eligible | Solution Consultant | IT consultant | Network consultant |
| 332 | 248 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3 | 9% | 2% | 0% | eligible | Business Analyst | Data Analyst | IT Business Analyst |
| 209 | 209 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 2% | 1% | 0% | eligible | Truck Driver | Truck drivers | truck drivers |
| 34 | 61 | returns 2025-Q4; interval C reaches the line in 2024-Q4 | 0% | 5% | 0% | eligible | Personal Assistant | Personlig Assistent | Personal Assistant Extra |
| 11 | 103 | returns 2025-Q4; interval C reaches the line in 2024-Q4 | 0% | 16% | 0% | eligible | Salesperson | ⭐ salesperson | ⭐ Salesperson |
| 270 | 265 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 29% | 4% | 0% | eligible | Country IT Manager - Sweden & Oversight Countries | Technical Manager at 1621.Flygbaskompa |
| 88 | 192 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 0% | 7% | 0% | eligible | Mathematics teacher grades 7-9 | MA/NO teacher | Teacher in Spanish grades 6-9 |
| 77 | 205 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 0% | 14% | 0% | eligible | workers with nursing experience for Adapted primary school | Student/support assistants fo |
| 47 | 215 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q3 | 0% | 36% | 0% | not eligible | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | babysitter in täby 2-3 weeks/wee |
| 81 | 150 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 5% | 0% | eligible | Cook for Norlandia Preschool's neck band | resource teacher for Norlandia preschools, Syno |
| 171 | 417 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 25% | 0% | eligible | Store assistant, Hemköp Jönköping Munksjöstaden | Store employee (extra job), Willys Malmö |
| 70 | 133 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 6% | 0% | eligible | Teacher in wood and metalwork | Woodwork teacher | Textile crafts teacher |
| 87 | 115 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 1% | 5% | 0% | eligible | Teacher grades 4-6 | Lärare åk 4-6 | Teachers go 4-6 |
| 187 | 79 | returns 2026-Q1; clearly above earlier in 2025-Q1 | 0% | 9% | 0% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary work | ARE Y |
| 261 | 80 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 54% | 0% | not eligible | Head (probation inspector) for the probation service in northern Norrland | Forensics to t |
| 303 | 126 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 1% | 3% | 0% | eligible | Concrete workers | Concrete worker | Construction worker |
| 239 | 158 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 6% | 0% | eligible | PTP psychologist | Specialist doctor in psychiatry | Psychologist, legitimate, child and a |
| 231 | 78 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 17% | 0% | eligible | Distriktsläkare, Primärvårdsområde Väst, Vindelns Hälsocentral | Medical Secretary to Strö |
| 48 | 86 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 2% | 0% | eligible | School nurse | School psychologist | School Nurse |
| 272 | 104 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 0% | eligible | Nurses for home care Norra Fäladen | Nurses for the Gamla Lasarettsgatan home service | Vi |
| 305 | 157 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 1% | 1% | 0% | eligible | Snickare | Carpenters | Self-propelled carpenter |
| 66 | 80 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 10% | 0% | eligible | Music teacher | Music Teacher | Film about concerts on |
| 177 | 76 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 5% | 0% | eligible | Sales manager Delicatessen - Stora Coop Sundby park - Coop | Salesperson - Stora Coop Hägg |
| 49 | 84 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 2% | 5% | 0% | eligible | Personal Trainer | Personal trainer | Job coach |
| 51 | 79 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 8% | 0% | eligible | Shop assistant | Shop assistant with a visual focus | Shop assistant kitchen/white goods E |
| 287 | 72 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4 | 6% | 3% | 0% | eligible | Assemblers | Vehicle assembler | Assembly manager |
| 82 | 75 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 1% | 4% | 1% | eligible | Teacher, Swedish, Swedish as Second Language | teachers in Swedish and SO for junior high  |
| 23 | 153 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 23% | 0% | eligible | Pharmacy technician | Pharmacy Technician | Pharmacist/prescriptionist with extempore auth |
| 255 | 111 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 4% | 5% | 0% | eligible | Investigator | Prosecutor's aspirant | Utredare |
| 165 | 130 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 0% | 12% | 0% | eligible | Semestervikariat till våra färskvaruavdelningar- City Gross | Shop assistant, cashier/fron |
| 114 | 48 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 12% | 0% | eligible | Deputy Sales Manager | Deputy Store Manager | Sales manager/Deputy store manager |
| 265 | 94 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q3 | 0% | 9% | 0% | eligible | Nurses for the best Attendo Skäggetorp | nurse for Östersund | Sjuksköterska till medicina |
| 200 | 132 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 0% | 33% | 0% | not eligible | DHL Freight is looking for: Terminal worker | Terminal worker | DHL Freight is looking |
| 284 | 110 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 8% | 0% | eligible | Store seller | Företagssäljare | More hungry sellers |
| 302 | 99 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 6% | 2% | 0% | eligible | Electronics fitter | Plumbing fitter | Ventilation fitter |
| 117 | 97 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 2% | 0% | eligible | Property manager | Property Manager | Fastighetschef till Hargs Bruk för vårt unika fastig |
| 224 | 60 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Extra job in warehouse | Warehouse workers for extra jobs | Warehouse worker - Extra job |
| 203 | 78 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 7% | 3% | 0% | eligible | Communicator | Kommunikatör | Communicator, temp |
| 207 | 128 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Meeting booker | Customer booker | Meeting Booker - Vasastan |
| 190 | 55 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 0% | 4% | 0% | eligible | Summer job | Sommarjobb | summer jobs |
| 95 | 76 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 11% | 0% | eligible | Research assistant | Forskningsassistent | Assistant professor in Physics with specialisat |
| 186 | 75 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 3% | 0% | eligible | Warehouse worker | Technical warehouse worker | WAREHOUSEMAN |
| 193 | 56 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 18% | 0% | eligible | Unit manager for elderly care | Unit managers for special housing | unit manager for home  |
| 32 | 86 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 2% | 2% | 0% | eligible | HR Business Partner | People Business Partner | HR-Partner |
| 322 | 151 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 16% | 3% | 0% | eligible | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 127 | 68 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 9% | 4% | 0% | eligible | Service manager | Service Manager | Service Delivery Manager |
| 143 | 71 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 42% | 0% | not eligible | Behandlingspedagog | Treatment pedagogue | Treatment assistant who wants to contribute to  |
| 198 | 44 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 7% | 0% | eligible | Physiotherapist for MåBra hälsa - A growing primary care with new owners | Occupational th |
| 242 | 67 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 5% | 3% | 0% | eligible | Accounting economist | Redovisningsekonom | accounting economist |
| 67 | 66 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 9% | 0% | eligible | District nurse | Distriktssköterska | district nurse |
| 250 | 78 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 4% | 0% | eligible | Night nurse | Nurse Night | nurses for night service |
| 112 | 65 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 0% | 3% | 0% | eligible | Dental hygienist to the unit for jaw surgery, Sunderby hospital | Barnmorska till BB och f |
| 61 | 66 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 2% | 9% | 0% | eligible | Traffic instructor (training leader) | Swimming teacher | Traffic instructor |
| 309 | 80 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 9% | 4% | 0% | eligible | IT technician | Network technicians | IT Technician |
| 54 | 68 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 3% | 7% | 0% | eligible | Production manager | Produktionsledare | ”Up and Coming” Produktionschef till internatione |
| 111 | 80 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 15% | 0% | eligible | Store Manager | Butikschef | Department Store Manager |
| 93 | 45 | returns 2026-Q1; clearly above earlier in 2024-Q4 | 0% | 11% | 0% | eligible | Researcher | Scientist | Video Coding Researcher |
| 183 | 58 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 3% | 0% | eligible | Substitute | Substitutes | A replacement in Skanör |
| 76 | 52 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 15% | 0% | eligible | X-ray nurse | X -ray nurse | X-ray Nurse |
| 182 | 54 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 6% | 0% | eligible | occupational therapists | occupational therapist | Occupational therapist Adult Psychiatry |
| 7 | 61 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Personal assistant | Personlig assistent |
| 135 | 59 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 5% | 5% | 0% | eligible | Operator | Operators | Organist |
| 157 | 40 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Support assistant | Support Assistant | Stödassistent |
| 339 | 87 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 4% | 2% | 0% | eligible | Machine Learning Engineer | AI Engineer | Software developer with an interest in AI |
| 52 | 81 | returns 2026-Q1; clearly above earlier in 2024-Q4 | 2% | 5% | 0% | eligible | employees | Employees | Employee |
| 110 | 49 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 6% | 0% | eligible | Store manager | Store Manager for a company | Butikschef med fotbollsintresse |
| 36 | 42 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 10% | 0% | eligible | Student assistant | Elevassistent | student assistant |

## Largest rise in share, first usable period (2024-Q1) to last (2026-Q3)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 188 | 1043 | 0.41% (0.00% to 0.85%) | 3.38% (2.72% to 3.94%) | yes | 0% | 2% | 0% | eligible | Personal assistant for woman | Personal assistant to a woman | Female personal a |
| 235 | 868 | 0.14% (0.00% to 0.44%) | 1.59% (1.16% to 2.10%) | yes | 0% | 3% | 0% | eligible | Specialist nurse - Experience of intensive care | Operations nurse | surgical nu |
| 171 | 417 | 0.00% (0.00% to 0.00%) | 0.93% (0.36% to 1.78%) | yes | 0% | 25% | 0% | eligible | Store assistant, Hemköp Jönköping Munksjöstaden | Store employee (extra job), Wi |
| 192 | 336 | 0.14% (0.00% to 0.43%) | 1.03% (0.69% to 1.36%) | yes | 0% | 11% | 0% | eligible | Social Secretary | Social secretary | Socialsekreterare |
| 121 | 335 | 0.00% (0.00% to 0.00%) | 0.88% (0.49% to 1.37%) | yes | 1% | 1% | 0% | eligible | Home cleaners | Home cleaner | House cleaner |
| 270 | 265 | 0.14% (0.00% to 0.43%) | 0.95% (0.49% to 1.43%) | yes | 29% | 4% | 0% | eligible | Country IT Manager - Sweden & Oversight Countries | Technical Manager at 1621.Fl |
| 77 | 205 | 0.00% (0.00% to 0.00%) | 0.70% (0.53% to 0.85%) | yes | 0% | 14% | 0% | eligible | workers with nursing experience for Adapted primary school | Student/support ass |
| 282 | 312 | 0.00% (0.00% to 0.00%) | 0.57% (0.43% to 0.71%) | yes | 3% | 2% | 0% | eligible | Do you want to inspire the next generation | Spontaneous application - Do you wa |
| 221 | 392 | 0.28% (0.00% to 0.69%) | 0.78% (0.60% to 1.02%) | no | 0% | 1% | 0% | eligible | Head chef | SushiCock | Sous Chef |
| 64 | 233 | 0.00% (0.00% to 0.00%) | 0.49% (0.31% to 0.74%) | yes | 0% | 5% | 0% | eligible | Teacher in leisure center | teachers in leisure centers | Teacher in leisure hom |
| 47 | 215 | 0.28% (0.00% to 0.68%) | 0.76% (0.51% to 1.07%) | no | 0% | 36% | 0% | not eligible | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | babysitter in täby 2-3 |
| 210 | 391 | 0.28% (0.00% to 0.68%) | 0.73% (0.51% to 1.02%) | no | 0% | 2% | 0% | eligible | CE Driver | CE driver | CE-Drivers |
| 88 | 192 | 0.00% (0.00% to 0.00%) | 0.42% (0.23% to 0.63%) | yes | 0% | 7% | 0% | eligible | Mathematics teacher grades 7-9 | MA/NO teacher | Teacher in Spanish grades 6-9 |
| 87 | 115 | 0.00% (0.00% to 0.00%) | 0.37% (0.22% to 0.52%) | yes | 1% | 5% | 0% | eligible | Teacher grades 4-6 | Lärare åk 4-6 | Teachers go 4-6 |
| 229 | 220 | 0.00% (0.00% to 0.00%) | 0.37% (0.22% to 0.53%) | yes | 4% | 2% | 0% | eligible | Environmental and health protection inspector | work environment coordinator/wor |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 334 | 189 | 52 | 36% | defense 96% | 0.35% | 2024-Q4 | 2% | 0.14 | 27% | -0.11% (-0.25% to +0.04%) | System Engineer | Systems engineer | Security Engineer |
| 109 | 64 | 10 | 29% | defense 100% | 0.26% | 2026-Q1 | 11% | 0.08 | 13% | +0.00% (-0.14% to +0.14%) | Project manager | Project manager VVS | Project SCM Specialist |
| 343 | 72 | 10 | 29% | defense 90% | 0.10% | 2024-Q4 | 3% | 0.26 | 18% | +0.07% (-0.02% to +0.17%) | DevOps Engineer | DevOps Developer | Software Engineer - DevOps |
| 270 | 265 | 84 | 29% | defense 78% | 0.95% | 2024-Q4 | 4% | 0.05 | 19% | -0.19% (-0.50% to +0.12%) | Country IT Manager - Sweden & Oversight Countries | Technical Manager at 1621.Flygbaskompa |
| 333 | 190 | 53 | 27% | defense 79% | 0.25% | 2024-Q4 | 2% | 0.13 | 28% | +0.13% (+0.00% to +0.25%) | Electronics engineer | Electronics designer | Electronics Engineer |
| 318 | 64 | 11 | 25% | defense 96% | 0.15% | 2026-Q3 | 5% | 0.10 | 32% | +0.06% (+0.00% to +0.12%) | Electrical designer & automation engineer | Electrical Valve and Digital Optical Instrumen |
| 129 | 59 | 13 | 24% | energy security 100% | 0.21% | 2026-Q1 | 14% | 0.12 | 32% | -0.14% (-0.34% to +0.02%) | Manager Civil Administration to Vattenfall - Sustainable Power for generations | Technical |
| 313 | 75 | 20 | 24% | energy security 72% | 0.12% | 2024-Q4 | 5% | 0.06 | 16% | +0.01% (-0.05% to +0.09%) | Process Engineer | Experienced process engineer | Process engineer |
| 346 | 127 | 14 | 19% | defense 50% | 0.21% | 2024-Q4 | 3% | 0.17 | 20% | -0.03% (-0.14% to +0.07%) | Senior IT architect | Enterprise Architect | IT Architect |
| 330 | 108 | 21 | 19% | energy security 71% | 0.19% | 2024-Q4 | 6% | 0.03 | 20% | -0.03% (-0.17% to +0.08%) | Project manager Elkraft | Project manager in electricity / telecommunications | Hello Proj |
| 326 | 111 | 17 | 18% | defense 100% | 0.29% | 2024-Q4 | 6% | 0.15 | 28% | +0.01% (-0.09% to +0.09%) | Embedded Software Developer | Embedded Developer | Senior Embedded Software Engineer |
| 130 | 110 | 24 | 18% | defense 65% | 0.23% | 2024-Q4 | 5% | 0.09 | 17% | -0.08% (-0.18% to +0.03%) | Mechanical Engineer | Mechanical engineer | Mechanic/Mechanical engineer |
| 180 | 210 | 26 | 16% | defense 87% | 0.48% | 2024-Q4 | 2% | 0.03 | 19% | +0.05% (-0.15% to +0.28%) | Production planner | Planerare | Traffic planner |
| 259 | 57 | 11 | 16% | defense 73% | 0.16% | 2024-Q4 | 5% | 0.12 | 29% | -0.06% (-0.19% to +0.05%) | Production technician | Production Technician | Sommarjobb: Produktionstekniker |
| 312 | 67 | 14 | 16% | energy security 69% | 0.18% | 2024-Q4 | 3% | 0.06 | 17% | +0.05% (-0.03% to +0.14%) | Electrical Engineer | Electrical engineer | Elkraftsingenjör |
| 322 | 151 | 20 | 16% | defense 99% | 0.23% | 2024-Q4 | 3% | 0.02 | 12% | -0.00% (-0.13% to +0.13%) | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 57 | 118 | 20 | 13% | defense 86% | 0.23% | 2024-Q4 | 2% | 0.07 | 27% | +0.07% (-0.07% to +0.20%) | Operational buyer | Strategic Buyer | Strategic buyer |
| 89 | 152 | 23 | 13% | defense 50% | 0.45% | 2024-Q4 | 7% | 0.08 | 18% | -0.01% (-0.14% to +0.17%) | Automation engineer | Automation Engineer | Automationsingenjör |
| 45 | 103 | 13 | 12% | defense 100% | 0.24% | 2024-Q4 | 9% | 0.08 | 38% | -0.05% (-0.14% to +0.04%) | security guards | Security guard | trained security guards |
| 328 | 372 | 33 | 11% | defense 91% | 0.63% | 2024-Q4 | 2% | 0.23 | 25% | +0.08% (-0.13% to +0.30%) | Solution Consultant | IT consultant | Network consultant |
| 315 | 169 | 19 | 11% | defense 70% | 0.39% | 2024-Q3 | 1% | 0.04 | 23% | +0.25% (+0.13% to +0.38%) | Quality Engineer | Quality engineer | Quality Assurance Specialist |
| 167 | 95 | 10 | 10% | defense 69% | 0.21% | 2024-Q4 | 2% | 0.14 | 26% | -0.04% (-0.16% to +0.10%) | Section manager | Verksamhetschef | Section Manager |
| 97 | 184 | 12 | 9% | energy security 64% | 0.49% | 2024-Q4 | 5% | 0.12 | 24% | -0.04% (-0.36% to +0.22%) | Student LTH | Doktorand i maskininlärning | Doctoral student in AI and future teacher educ |
| 332 | 248 | 13 | 9% | defense 77% | 0.54% | 2024-Q3 | 2% | 0.53 | 23% | +0.08% (-0.06% to +0.23%) | Business Analyst | Data Analyst | IT Business Analyst |
| 295 | 159 | 16 | 9% | energy security 69% | 0.31% | 2024-Q4 | 3% | 0.11 | 14% | -0.11% (-0.28% to +0.04%) | Service electrician | Installation electrician | Ventilation technician |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 47 | 215 | 1,147 | 36% | 0% | 20% | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | babysitter in täby 2-3 weeks/wee |
| 261 | 80 | 622 | 54% | 0% | 20% | Head (probation inspector) for the probation service in northern Norrland | Forensics to t |
| 16 | 45 | 552 | 49% | 0% | 43% | nurse | nurse for ward | Undersköterska eller vårdbiträde |
| 200 | 132 | 373 | 33% | 0% | 13% | DHL Freight is looking for: Terminal worker | Terminal worker | DHL Freight is looking |
| 21 | 101 | 350 | 31% | 0% | 37% | Pharmacist | Pharmacy | Ambulatory pharmacist |
| 143 | 71 | 328 | 42% | 0% | 14% | Behandlingspedagog | Treatment pedagogue | Treatment assistant who wants to contribute to  |
| 150 | 66 | 187 | 44% | 0% | 27% | shop assistants | shop assistant | flexible store sellers for extra |
| 179 | 106 | 169 | 57% | 0% | 24% | Shop assistant, temp, Stadium Outlet | Butikssäljare, vikariat, Stadium Outlet | Shop assi |
| 9 | 49 | 124 | 49% | 0% | 16% | Summer staff | Sommarpersonal | Camping staff |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4): 308. Share in the first 4 usable period(s) (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) against the last 4 (2025-Q4, 2026-Q1, 2026-Q2, 2026-Q3), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (7 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 35. Clearly down: 21. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 0. Not clear: 252.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 83 | 12 | 88 | 0.05% (0.02% to 0.08%) | 0.34% (0.24% to 0.45%) | +31% | 0% | 4% | eligible | Mathematics teacher | High school mathematics teacher | High school science teac |
| 70 | 13 | 96 | 0.06% (0.03% to 0.10%) | 0.37% (0.29% to 0.44%) | +29% | 0% | 6% | eligible | Teacher in wood and metalwork | Woodwork teacher | Textile crafts teacher |
| 71 | 17 | 67 | 0.06% (0.03% to 0.10%) | 0.37% (0.17% to 0.49%) | +28% | 2% | 7% | eligible | Special teacher | Special education teacher | Special Education Teacher |
| 50 | 14 | 53 | 0.06% (0.02% to 0.11%) | 0.31% (0.16% to 0.41%) | +27% | 0% | 5% | eligible | School counselor | Study and vocational counselor | Counselor |
| 64 | 38 | 157 | 0.13% (0.08% to 0.18%) | 0.65% (0.51% to 0.75%) | +26% | 0% | 5% | eligible | Teacher in leisure center | teachers in leisure centers | Teacher in leisure hom |
| 0 | 12 | 41 | 0.05% (0.02% to 0.07%) | 0.23% (0.14% to 0.34%) | +25% | 0% | 4% | eligible | Nurse | Sjuksköterska |
| 193 | 10 | 39 | 0.04% (0.02% to 0.06%) | 0.17% (0.11% to 0.24%) | +25% | 0% | 18% | eligible | Unit manager for elderly care | Unit managers for special housing | unit manager |
| 87 | 20 | 78 | 0.07% (0.04% to 0.10%) | 0.32% (0.23% to 0.41%) | +24% | 1% | 5% | eligible | Teacher grades 4-6 | Lärare åk 4-6 | Teachers go 4-6 |
| 90 | 11 | 33 | 0.03% (0.01% to 0.05%) | 0.13% (0.08% to 0.18%) | +24% | 0% | 7% | eligible | Biomedical analyst | Biomedical Analyst | Biomedicinsk analytiker |
| 77 | 33 | 137 | 0.12% (0.08% to 0.17%) | 0.56% (0.46% to 0.66%) | +24% | 0% | 14% | eligible | workers with nursing experience for Adapted primary school | Student/support ass |
| 171 | 55 | 260 | 0.12% (0.06% to 0.19%) | 0.54% (0.36% to 0.77%) | +24% | 0% | 25% | eligible | Store assistant, Hemköp Jönköping Munksjöstaden | Store employee (extra job), Wi |
| 82 | 12 | 52 | 0.04% (0.02% to 0.06%) | 0.18% (0.12% to 0.24%) | +23% | 1% | 4% | eligible | Teacher, Swedish, Swedish as Second Language | teachers in Swedish and SO for ju |
| 196 | 11 | 42 | 0.05% (0.02% to 0.07%) | 0.19% (0.12% to 0.24%) | +22% | 0% | 3% | eligible | Physiotherapist | Fysioterapeut | Chiropractor |
| 270 | 32 | 200 | 0.18% (0.10% to 0.27%) | 0.71% (0.57% to 0.85%) | +22% | 29% | 4% | eligible | Country IT Manager - Sweden & Oversight Countries | Technical Manager at 1621.Fl |
| 176 | 10 | 37 | 0.03% (0.01% to 0.06%) | 0.13% (0.08% to 0.22%) | +22% | 0% | 7% | eligible | Medical secretary | Medical Secretary | Medicinsk sekreterare |
| 88 | 35 | 124 | 0.14% (0.09% to 0.20%) | 0.48% (0.39% to 0.58%) | +20% | 0% | 7% | eligible | Mathematics teacher grades 7-9 | MA/NO teacher | Teacher in Spanish grades 6-9 |
| 136 | 14 | 42 | 0.05% (0.02% to 0.07%) | 0.16% (0.10% to 0.22%) | +19% | 7% | 3% | eligible | Process operator | Process Operator | Processoperatörer |
| 192 | 64 | 210 | 0.31% (0.23% to 0.41%) | 1.06% (0.74% to 1.21%) | +19% | 0% | 11% | eligible | Social Secretary | Social secretary | Socialsekreterare |
| 95 | 15 | 51 | 0.05% (0.02% to 0.09%) | 0.17% (0.13% to 0.23%) | +18% | 0% | 11% | eligible | Research assistant | Forskningsassistent | Assistant professor in Physics with s |
| 55 | 12 | 43 | 0.06% (0.03% to 0.11%) | 0.20% (0.11% to 0.31%) | +18% | 0% | 6% | eligible | Teacher | Educator | Teacher in picture |
| 187 | 7 | 53 | 0.06% (0.01% to 0.12%) | 0.18% (0.14% to 0.25%) | +18% | 0% | 9% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary wo |
| 45 | 25 | 55 | 0.07% (0.04% to 0.10%) | 0.22% (0.15% to 0.30%) | +18% | 12% | 9% | eligible | security guards | Security guard | trained security guards |
| 206 | 21 | 66 | 0.09% (0.05% to 0.14%) | 0.27% (0.21% to 0.33%) | +17% | 0% | 4% | eligible | Forklift driver | Experienced forklift drivers | forklift drivers for upcoming a |
| 47 | 44 | 136 | 0.16% (0.08% to 0.27%) | 0.47% (0.37% to 0.59%) | +17% | 0% | 36% | not eligible | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | babysitter in täby 2-3 |
| 62 | 10 | 36 | 0.04% (0.02% to 0.08%) | 0.13% (0.09% to 0.17%) | +16% | 0% | 8% | eligible | Social pedagogue | Socialpedagog | Resource educator |
| 202 | 29 | 171 | 0.19% (0.10% to 0.31%) | 0.54% (0.45% to 0.61%) | +16% | 1% | 4% | eligible | Summer job Shop assistant | Summer job as road drum inventor | Do you want a sum |
| 11 | 24 | 79 | 0.11% (0.05% to 0.18%) | 0.32% (0.21% to 0.40%) | +16% | 0% | 16% | eligible | Salesperson | ⭐ salesperson | ⭐ Salesperson |
| 51 | 18 | 60 | 0.08% (0.02% to 0.16%) | 0.22% (0.17% to 0.28%) | +15% | 0% | 8% | eligible | Shop assistant | Shop assistant with a visual focus | Shop assistant kitchen/whi |
| 201 | 44 | 260 | 0.44% (0.26% to 0.66%) | 1.07% (0.74% to 1.27%) | +14% | 0% | 3% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 142 | 28 | 70 | 0.11% (0.07% to 0.16%) | 0.26% (0.18% to 0.39%) | +13% | 0% | 2% | eligible | Production employee | Production worker | production employees |
| 197 | 30 | 49 | 0.09% (0.06% to 0.13%) | 0.22% (0.16% to 0.29%) | +13% | 0% | 11% | eligible | Physiotherapist/Physical therapist | Fysioterapeut/Sjukgymnast | Physiotherapist |
| 167 | 25 | 52 | 0.09% (0.05% to 0.13%) | 0.20% (0.15% to 0.27%) | +13% | 10% | 2% | eligible | Section manager | Verksamhetschef | Section Manager |
| 122 | 20 | 53 | 0.08% (0.05% to 0.12%) | 0.20% (0.13% to 0.28%) | +13% | 0% | 10% | eligible | Home cleaner - Hemfrid | Home Cleaner - Hemfrid | Home Cleaners - Hemfrid |
| 118 | 41 | 110 | 0.15% (0.10% to 0.21%) | 0.29% (0.22% to 0.39%) | +9% | 0% | 5% | eligible | Work extra with snow shoveling this winter | Seasonal employee - salesperson | S |
| 235 | 228 | 384 | 0.93% (0.76% to 1.11%) | 1.38% (1.20% to 1.61%) | +6% | 0% | 3% | eligible | Specialist nurse - Experience of intensive care | Operations nurse | surgical nu |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 45 | 3 | 0.37% (0.23% to 0.53%) | 0.00% (0.00% to 0.01%) | -52% | 0% | 25% | eligible | Farmaceut | Undersköterska | Sprängare |
| 94 | 61 | 16 | 0.29% (0.13% to 0.45%) | 0.02% (0.01% to 0.06%) | -30% | 8% | 6% | eligible | Master Thesis - OD | Degree project for programmers | Examensarbete - IT Sustain |
| 35 | 41 | 22 | 0.87% (0.60% to 1.17%) | 0.09% (0.05% to 0.12%) | -28% | 14% | 3% | not eligible | HVDC Valve site supervisor | Senior Project Lead Engineer HVDC | Project Lead En |
| 311 | 25 | 12 | 0.22% (0.12% to 0.33%) | 0.03% (0.01% to 0.05%) | -24% | 4% | 4% | eligible | Project leader | Senior R&D Project Manager | R&D Team Manager |
| 31 | 30 | 5 | 0.07% (0.03% to 0.12%) | 0.01% (0.00% to 0.02%) | -23% | 3% | 6% | eligible | Innesäljare | Butikssäljare | Butikssäljare Kassa/Förbutik |
| 20 | 50 | 32 | 0.47% (0.31% to 0.69%) | 0.08% (0.04% to 0.13%) | -23% | 5% | 3% | eligible | Spontaneous application | Spontanansökan | Open application |
| 125 | 25 | 14 | 0.19% (0.11% to 0.29%) | 0.03% (0.01% to 0.05%) | -23% | 0% | 5% | eligible | Application Engineer | Application specialist | Application Manager |
| 331 | 41 | 28 | 0.37% (0.24% to 0.52%) | 0.07% (0.04% to 0.11%) | -21% | 5% | 2% | eligible | System developer | System Developer | Systemutvecklare |
| 320 | 29 | 17 | 0.24% (0.13% to 0.34%) | 0.05% (0.02% to 0.09%) | -20% | 0% | 3% | eligible | Senior Frontend Engineer | Senior Frontend Developer | Frontend developer |
| 137 | 24 | 5 | 0.10% (0.04% to 0.17%) | 0.02% (0.00% to 0.04%) | -19% | 0% | 29% | eligible | Almia söker sjuksköterska | AnnSam söker 👩‍⚕️Sjuksköterskor👨🏼‍⚕️ Uppdrag | Almia |
| 333 | 82 | 67 | 0.76% (0.57% to 0.96%) | 0.21% (0.13% to 0.27%) | -17% | 27% | 2% | eligible | Electronics engineer | Electronics designer | Electronics Engineer |
| 23 | 60 | 58 | 0.57% (0.36% to 0.84%) | 0.17% (0.12% to 0.22%) | -16% | 0% | 23% | eligible | Pharmacy technician | Pharmacy Technician | Pharmacist/prescriptionist with exte |
| 340 | 73 | 53 | 0.48% (0.33% to 0.62%) | 0.15% (0.10% to 0.22%) | -16% | 5% | 3% | eligible | Senior Java developer | .Net Developer | C++ Developer |
| 264 | 157 | 103 | 0.84% (0.63% to 1.03%) | 0.28% (0.22% to 0.37%) | -15% | 0% | 1% | eligible | Norwegian-speaking customer service employee | Sales Development Representative  |
| 342 | 50 | 21 | 0.22% (0.15% to 0.27%) | 0.07% (0.05% to 0.11%) | -14% | 18% | 2% | eligible | Software Developer | Software developer | Unity Developer |
| 321 | 50 | 38 | 0.31% (0.21% to 0.43%) | 0.11% (0.07% to 0.15%) | -14% | 5% | 5% | eligible | Senior Backend Developer | Backend Developer | Senior Backend Engineer |
| 312 | 35 | 23 | 0.16% (0.09% to 0.24%) | 0.06% (0.03% to 0.09%) | -13% | 16% | 3% | eligible | Electrical Engineer | Electrical engineer | Elkraftsingenjör |
| 323 | 78 | 59 | 0.49% (0.35% to 0.64%) | 0.18% (0.13% to 0.26%) | -13% | 7% | 3% | eligible | Test Engineer | tESTING | Testing engineer |
| 227 | 51 | 38 | 0.37% (0.26% to 0.50%) | 0.16% (0.10% to 0.21%) | -12% | 3% | 2% | eligible | Technical salesperson | Technical Salesperson | Sales Engineer |
| 328 | 138 | 157 | 1.11% (0.69% to 1.59%) | 0.51% (0.42% to 0.61%) | -11% | 11% | 2% | eligible | Solution Consultant | IT consultant | Network consultant |
| 257 | 96 | 99 | 0.55% (0.38% to 0.74%) | 0.27% (0.21% to 0.34%) | -10% | 1% | 4% | eligible | Accounting consultant | Junior Audit Consultants | Senior Accountant |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
