# Cluster series: jobbland, input Ainf

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

53,959 postings after 3,578 duplicates; 331 clusters plus noise; 0 postings without a label. Noise holds 36.4% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 311 of 331.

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
| 2024-Q1 | 0 | 0 | 151 | 0 | 0 | 0 | 0 | 0 |
| 2024-Q2 | 0 | 0 | 151 | 0 | 0 | 0 | 0 | 0 |
| 2024-Q3 | 8 | 0 | 203 | 0 | 4 | 0 | 0 | 0 |
| 2024-Q4 | 271 | 0 | 219 | 0 | 133 | 0 | 0 | 0 |
| 2025-Q1 | 189 | 15 | 195 | 14 | 67 | 2 | 0 | 4 |
| 2025-Q2 | 12 | 0 | 148 | 4 | 3 | 0 | 0 | 112 |
| 2025-Q3 | 2 | 0 | 186 | 3 | 0 | 0 | 0 | 137 |
| 2025-Q4 | 56 | 1 | 177 | 3 | 13 | 0 | 11 | 62 |
| 2026-Q1 | 283 | 29 | 205 | 5 | 151 | 1 | 66 | 2 |
| 2026-Q2 | 259 | 4 | 205 | 1 | 137 | 0 | 0 | 4 |
| 2026-Q3 | 158 | 1 | 214 | 4 | 55 | 0 | 0 | 30 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q2.** 112 of the 143 clusters that were clearly above the line earlier are wholly below it in 2025-Q2 (81 of 91 days sampled; clusters 12, 17, 20, 25, 29, 36, 39, 46, 49, 53, 57, 59, 60, 61, 62). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q3.** 137 of the 143 clusters that were clearly above the line earlier are wholly below it in 2025-Q3 (90 of 92 days sampled; clusters 12, 17, 20, 25, 29, 36, 39, 41, 46, 49, 53, 57, 59, 60, 61). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q4.** 62 of the 143 clusters that were clearly above the line earlier are wholly below it in 2025-Q4 (92 of 92 days sampled; clusters 17, 20, 25, 29, 39, 46, 49, 53, 57, 59, 60, 61, 62, 64, 67). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q1 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 146 | 414 | 2026-Q1 | 3,015 | 1.81% | 2024-Q4 | 0% |  0% | 3% | 0.02 | 21% | -1.24% (-1.75% to -0.81%) | Summer substitute | Summer substitutes | Summer substitute nurse |
| 222 | 399 | 2026-Q2 | 1,969 | 1.33% | 2024-Q3 | 0% |  0% | 2% | 0.06 | 10% | +0.28% (-0.16% to +0.62%) | CE Driver | CE driver | CE-Drivers |
| 166 | 652 | 2026-Q1 | 1,954 | 1.17% | 2024-Q3 | 0% |  0% | 4% | 0.03 | 19% | -0.04% (-0.48% to +0.41%) |  | Specialist nurse - Experience of intensive care | Nurse for the emergency department |
| 285 | 725 | 2024-Q4 | 1,930 | 1.33% | 2024-Q3 | 10% | defense 65% | 2% | 0.06 | 18% | -0.16% (-0.55% to +0.18%) | Technical project manager |  | IT Project Manager |
| 150 | 301 | 2026-Q1 | 1,823 | 1.10% | 2024-Q4 | 1% | defense 50% | 3% | 0.02 | 19% | -0.56% (-0.87% to -0.28%) | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 132 | 333 | 2026-Q1 | 1,604 | 0.96% | 2024-Q4 | 0% |  0% | 11% | 0.06 | 19% | +0.02% (-0.33% to +0.38%) |  | Social secretary | Social Secretary |
| 68 | 221 | 2026-Q2 | 1,523 | 1.03% | 2024-Q4 | 0% |  0% | 5% | 0.03 | 12% | +0.24% (-0.18% to +0.55%) | Teacher in leisure center |  | Teacher in leisure homes |
| 154 | 442 | 2024-Q4 | 1,514 | 1.04% | 2024-Q3 | 0% |  0% | 3% | 0.03 | 9% | +0.23% (-0.15% to +0.58%) | Personal assistants sought | Personal assistant is sought | Personal assistant to a young  |
| 268 | 240 | 2026-Q1 | 1,463 | 0.88% | 2024-Q4 | 33% | defense 80% | 5% | 0.06 | 19% | -0.16% (-0.48% to +0.14%) | Project manager IT for our Stockholm office | Ombudsman training - Trade Employees' Associ |
| 120 | 328 | 2026-Q1 | 1,221 | 0.73% | 2024-Q4 | 0% |  0% | 5% | 0.07 | 14% | -0.11% (-0.43% to +0.20%) | Housing supporter |  | Housing assistant |
| 152 | 300 | 2026-Q1 | 1,212 | 0.73% | 2024-Q4 | 0% |  0% | 4% | 0.08 | 15% | +0.06% (-0.27% to +0.39%) | Staff Assistants For Man in Hässelby Strand | Staff Assistant in Höllviken | Engaged perso |
| 137 | 435 | 2026-Q1 | 1,185 | 0.71% | 2024-Q4 | 1% | energy security 100% | 1% | 0.12 | 18% | -0.01% (-0.27% to +0.28%) |  | Home cleaners | Cleaner |
| 92 | 168 | 2026-Q2 | 1,172 | 0.79% | 2024-Q4 | 0% |  0% | 9% | 0.04 | 11% | +0.28% (-0.02% to +0.51%) | Mathematics teacher grades 7-9 | Teacher in Spanish grades 6-9 | teachers in MA/NO/TK, gra |
| 224 | 213 | 2026-Q1 | 1,145 | 0.69% | 2024-Q4 | 0% |  0% | 4% | 0.02 | 23% | -0.30% (-0.58% to -0.03%) | Tire technician for high season | Seasonal staff | Work extra with snow shoveling this win |
| 254 | 295 | 2024-Q4 | 1,071 | 0.74% | 2024-Q4 | 4% | defense 55% | 2% | 0.04 | 10% | -0.18% (-0.42% to +0.05%) | Do you want to inspire the next generation | Spontaneous application - Do you want to grow |
| 89 | 149 | 2026-Q2 | 993 | 0.67% | 2024-Q4 | 0% |  0% | 5% | 0.06 | 12% | +0.39% (+0.19% to +0.58%) | Preschool teacher to Sjupundsgatan 33 | Timvikarier till preschool i Flens | Cook for Norl |
| 194 | 223 | 2026-Q1 | 957 | 0.58% | 2024-Q4 | 8% | defense 89% | 4% | 0.10 | 23% | -0.32% (-0.56% to -0.05%) |  | HR consultant | HR administrator |
| 294 | 266 | 2024-Q4 | 925 | 0.64% | 2024-Q4 | 2% | defense 76% | 2% | 0.04 | 20% | -0.08% (-0.31% to +0.10%) | Truck mechanic | Maintenance mechanic | Vehicle technicians |
| 143 | 248 | 2026-Q1 | 913 | 0.55% | 2024-Q4 | 0% |  0% | 5% | 0.04 | 15% | +0.09% (-0.18% to +0.32%) | Physiotherapist | Physiotherapist/Physical therapist | Physiotherapists |
| 221 | 257 | 2026-Q2 | 845 | 0.57% | 2024-Q4 | 2% | reshoring 54% | 1% | 0.06 | 13% | +0.10% (-0.13% to +0.34%) | Truck driver |  | Truck drivers |
| 83 | 126 | 2026-Q1 | 837 | 0.50% | 2024-Q4 | 0% |  0% | 4% | 0.04 | 14% | -0.15% (-0.55% to +0.24%) |  | Mathematics teacher | High school mathematics teacher |
| 278 | 319 | 2024-Q4 | 826 | 0.57% | 2024-Q3 | 2% | trade compliance 97% | 5% | 0.10 | 26% | -0.14% (-0.36% to +0.06%) | Accounting consultant | Junior Audit Consultants | Junior accountant |
| 245 | 405 | 2025-Q1 | 810 | 0.87% | 2024-Q3 | 0% |  0% | 0% | 0.05 | 15% | +0.02% (-0.19% to +0.25%) | Head chef | Sushi chef | SushiCock |
| 318 | 237 | 2024-Q4 | 793 | 0.55% | 2024-Q4 | 9% | defense 77% | 2% | 0.49 | 21% | +0.09% (-0.06% to +0.24%) | Business Analyst | Data Analyst |  |
| 96 | 185 | 2026-Q1 | 791 | 0.48% | 2024-Q4 | 5% | energy security 53% | 2% | 0.15 | 26% | -0.12% (-0.35% to +0.09%) | Business developer |  | Business Development Manager |
| 283 | 307 | 2024-Q4 | 759 | 0.52% | 2024-Q4 | 0% | trade compliance 75% | 1% | 0.16 | 24% | +0.05% (-0.17% to +0.29%) | Digital Marketing Specialist | Content Manager | Marketing Manager |
| 70 | 161 | 2026-Q1 | 757 | 0.46% | 2024-Q4 | 9% | energy security 77% | 6% | 0.10 | 26% | -0.13% (-0.45% to +0.14%) |  | PhD student in Machine Learning | Doctoral position in scenic design |
| 77 | 108 | 2026-Q2 | 757 | 0.51% | 2024-Q4 | 0% |  0% | 5% | 0.05 | 12% | -0.06% (-0.27% to +0.18%) | Teacher in wood and metalwork |  | Woodwork teacher |
| 232 | 228 | 2026-Q2 | 756 | 0.51% | 2024-Q4 | 0% | defense 100% | 2% | 0.07 | 21% | +0.02% (-0.22% to +0.23%) | Receptionist |  | Hotellreceptionist |
| 272 | 208 | 2026-Q1 | 747 | 0.45% | 2024-Q4 | 2% | trade compliance 50% | 1% | 0.06 | 18% | -0.08% (-0.25% to +0.12%) | Accounting economist |  | Senior accounting economist |
| 85 | 103 | 2026-Q2 | 745 | 0.50% | 2024-Q4 | 0% |  0% | 17% | 0.08 | 8% | +0.32% (+0.10% to +0.51%) | Special teacher for adapted elementary school | Special Teacher Noblaskolan | Teacher in a |
| 159 | 196 | 2026-Q1 | 734 | 0.44% | 2024-Q4 | 1% | defense 100% | 5% | 0.02 | 16% | -0.13% (-0.45% to +0.16%) | PTP psychologist | Specialist doctor in psychiatry | Psychologist, legitimate, child and a |
| 93 | 98 | 2026-Q2 | 731 | 0.50% | 2024-Q4 | 1% | defense 100% | 5% | 0.03 | 5% | +0.30% (-0.05% to +0.58%) | Teachers go 4-6 | Teacher grades 4-6 | Teacher 4-6 |
| 41 | 258 | 2026-Q1 | 715 | 0.43% | 2024-Q4 | 0% |  0% | 8% | 0.06 | 15% | +0.04% (-0.20% to +0.28%) | Dentists | Dental Nurse | Dentist - Smile |
| 253 | 189 | 2026-Q1 | 714 | 0.43% | 2024-Q4 | 4% | defense 85% | 3% | 0.09 | 25% | -0.08% (-0.28% to +0.11%) |  | Coordinator | Office Coordinator |
| 69 | 139 | 2024-Q4 | 699 | 0.48% | 2024-Q4 | 4% | energy security 39% | 8% | 0.12 | 26% | -0.05% (-0.27% to +0.12%) | Postdoctoral fellow in Distributed machine learning and optimization | Postgraduate positi |
| 131 | 128 | 2026-Q2 | 694 | 0.47% | 2024-Q4 | 1% | energy security 80% | 10% | 0.09 | 24% | +0.16% (-0.08% to +0.39%) |  | Unit manager | Assistance officer elderly care |
| 172 | 214 | 2024-Q4 | 673 | 0.46% | 2024-Q4 | 14% | defense 94% | 2% | 0.03 | 20% | +0.05% (-0.16% to +0.29%) | Production planner | Planner | Traffic planner |
| 297 | 143 | 2026-Q1 | 669 | 0.40% | 2024-Q4 | 1% | defense 100% | 3% | 0.05 | 17% | -0.18% (-0.34% to +0.01%) | Concrete workers | Concrete worker | Construction worker |
| 130 | 131 | 2024-Q4 | 652 | 0.45% | 2024-Q4 | 2% | defense 100% | 2% | 0.03 | 18% | -0.12% (-0.24% to -0.00%) | Care administrator | Head of Nursing | Head of Care Unit |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 144 | 76 | 2025-Q1; stays clearly above in 3 of 7 periods from then on | 0% | 9% | 0% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary work | ARE Y |
| 211 | 60 | 2025-Q1; stays clearly above in 1 of 7 periods from then on | 0% | 38% | 0% | not eligible | Store employee (summer job), Willys | Store assistant (summer job), Willys Huddinge Heron  |
| 201 | 105 | 2026-Q1; stays clearly above in 2 of 3 periods from then on | 0% | 14% | 1% | eligible | Shop assistant, cashier/front shop, City Gross | Shop assistant, bakery/patisserie, City G |

## Returning after a dip (not counted as new)

Clearly above the line now and wholly below it in the previous quarter, but clearly above it in an earlier quarter, or with an interval that reaches the line there: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 146 | 414 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 0% | 3% | 0% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 150 | 301 | returns 2025-Q4; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4, 2025-Q2 | 1% | 3% | 0% | eligible | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 137 | 435 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3 | 1% | 1% | 5% | eligible |  | Home cleaners | Cleaner |
| 294 | 266 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3, 2025-Q2 | 2% | 2% | 2% | eligible | Truck mechanic | Maintenance mechanic | Vehicle technicians |
| 221 | 257 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1, 2025-Q2; interval C reaches the line in 2024-Q3 | 2% | 1% | 2% | eligible | Truck driver |  | Truck drivers |
| 318 | 237 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3 | 9% | 2% | 3% | eligible | Business Analyst | Data Analyst |  |
| 232 | 228 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 2% | 3% | eligible | Receptionist |  | Hotellreceptionist |
| 160 | 230 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3 | 0% | 4% | 5% | eligible | Specialist doctor in general medicine |  | Specialist doctor |
| 275 | 139 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1 | 2% | 1% | 6% | eligible | Finance Manager | Financial Controller | Finance manager |
| 123 | 90 | returns 2025-Q4; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 3% | 36% | eligible |  | Personal Assistant | PERSONAL ASSISTANT |
| 21 | 103 | returns 2025-Q4; interval C reaches the line in 2024-Q4 | 0% | 16% | 32% | eligible | Salesperson |  | ⭐ salesperson |
| 268 | 240 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 33% | 5% | 0% | eligible | Project manager IT for our Stockholm office | Ombudsman training - Trade Employees' Associ |
| 152 | 300 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 0% | 4% | 0% | eligible | Staff Assistants For Man in Hässelby Strand | Staff Assistant in Höllviken | Engaged perso |
| 92 | 168 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 0% | 9% | 0% | eligible | Mathematics teacher grades 7-9 | Teacher in Spanish grades 6-9 | teachers in MA/NO/TK, gra |
| 89 | 149 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 5% | 0% | eligible | Preschool teacher to Sjupundsgatan 33 | Timvikarier till preschool i Flens | Cook for Norl |
| 77 | 108 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 5% | 4% | eligible | Teacher in wood and metalwork |  | Woodwork teacher |
| 85 | 103 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 17% | 0% | eligible | Special teacher for adapted elementary school | Special Teacher Noblaskolan | Teacher in a |
| 159 | 196 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 1% | 5% | 0% | eligible | PTP psychologist | Specialist doctor in psychiatry | Psychologist, legitimate, child and a |
| 69 | 139 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 4% | 8% | 1% | eligible | Postdoctoral fellow in Distributed machine learning and optimization | Postgraduate positi |
| 297 | 143 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 1% | 3% | 3% | eligible | Concrete workers | Concrete worker | Construction worker |
| 130 | 131 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 2% | 2% | 2% | eligible | Care administrator | Head of Nursing | Head of Care Unit |
| 258 | 87 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 49% | 0% | not eligible | Preliminary investigation manager for the Emergency Department, Stockholm City | Head (pro |
| 144 | 76 | returns 2026-Q1; clearly above earlier in 2025-Q1 | 0% | 9% | 0% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary work | ARE Y |
| 49 | 146 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 52% | 0% | not eligible | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for babysitter in |
| 26 | 50 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 46% | 2% | not eligible | nurse | Eye nurse | nurse for ward |
| 209 | 227 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 30% | 0% | eligible | Store employee, team fresh, Willys Malmö Emporia | Store employee, cashier/checkout, Willy |
| 175 | 104 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 9% | 0% | eligible | Nurses for home care Norra Fäladen | Nurses for the Old Lasarettsgatan home service | Nurs |
| 50 | 41 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 98% | 0% | not eligible | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | Babysitting Nanny Östervåla 1 em |
| 46 | 85 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 2% | 0% | eligible | School nurse | School psychologist | School Nurse |
| 230 | 69 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 4% | 1% | eligible | Work extra | Extra job | Extra work |
| 57 | 132 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 6% | 4% | 3% | eligible | Production manager | Production Manager |  |
| 301 | 149 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 1% | 1% | 0% | eligible | Carpenters | Roofer | Self-propelled carpenter |
| 247 | 116 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 5% | 4% | 5% | eligible | Investigator |  | Prosecutor's aspirant |
| 300 | 103 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 8% | 2% | 2% | eligible | Welders | Experienced Welder | welders |
| 17 | 152 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 23% | 0% | eligible | Pharmacy technician | Pharmacy Technician | Pharmacist/prescriptionist with extempore auth |
| 64 | 72 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 7% | eligible | Researcher |  | Scientist |
| 196 | 142 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q3 | 14% | 7% | 1% | eligible | Senior Project Manager | Senior project manager | Scrum Master |
| 263 | 67 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4 | 5% | 3% | 1% | eligible | Assemblers | Vehicle assembler | Assembly manager |
| 207 | 78 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Assistant Store Manager - New Yorker Sweden KB | Shop assist - Coop Markaryd Kronobergsgat |
| 271 | 140 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 3% | 4% | 0% | eligible | Installation electrician for Sweden's leading solar company - Svea Solar | Carpenters / Cr |
| 60 | 71 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 6% | eligible | School counselor | School librarian | Social pedagogue |
| 265 | 116 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 3% | 3% | 1% | eligible | Work as a salesperson | Work as a B2B salesman | Seller B2C |
| 66 | 74 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 9% | 0% | eligible | Research assistant | Assistant researcher in dementia diseases | Project assistant in Cell |
| 0 | 62 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Nurse |
| 53 | 78 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 5% | 1% | eligible | Personal Trainer | Personal trainer | Job coach |
| 99 | 85 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 2% | 5% | eligible | Property manager | Real estate manager |  |
| 231 | 64 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Extra job in warehouse | Warehouse workers for extra jobs | Warehouse worker - Extra job |
| 148 | 42 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 3% | 12% | 0% | eligible | Summer workers to Old Road, Fredrik Bondes väg and Backagårdsvägen | Come and work as a su |
| 110 | 103 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 11% | 9% | eligible | Store manager | Store Manager |  |
| 317 | 151 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 16% | 3% | 1% | eligible | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 72 | 71 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 8% | 3% | eligible | District nurse | district nurse | District Nurse |
| 139 | 53 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 6% | 4% | eligible | Temporary workers | temporary workers | dedicated temporary workers |
| 242 | 121 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 1% | 5% | 1% | eligible | Meeting booker | Meeting Booker - Vasastan | Customer booker |
| 206 | 54 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 0% | eligible | Sales manager Delicatessen - Stora Coop Sundby park - Coop | Salesperson - Stora Coop Hägg |
| 30 | 85 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 2% | 2% | 2% | eligible | HR Business Partner | People Business Partner | HR-Partner |
| 11 | 89 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 3% | 0% | eligible | Personal assistant | Personal | Personal assistant with supervisor responsibility |
| 119 | 55 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 4% | 13% | eligible | Support assistant | Support Assistant |  |
| 118 | 62 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 6% | 5% | 5% | eligible | Operator | Operators | Organist |
| 302 | 77 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 10% | 4% | 3% | eligible | IT technician | Network technicians | Network technician |
| 86 | 63 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 1% | 6% | 0% | eligible | Teacher, Swedish, Swedish as Second Language, Ages 13 - 16 | teachers in Swedish and SO fo |
| 229 | 42 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 5% | 0% | eligible | Commissioner for Skänninge Parish | Organist for Lund's Cathedral congregation | Administr |
| 282 | 82 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 6% | 6% | 1% | eligible | Installation electrician | Installation technician | Installer |
| 65 | 66 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 5% | 9% | 2% | eligible | Traffic instructor (training leader) | Swimming teacher | Traffic instructor |
| 39 | 64 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 7% | 3% | 5% | eligible | Real estate technicians | Property technician | Real Estate Technician |
| 25 | 61 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 5% | 0% | eligible | Nurses | Nurse eyes | Nurses to the pine height |
| 4 | 55 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 4% | 0% | eligible | Nurse |
| 149 | 48 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 4% | 0% | eligible | Summer job | summer jobs | Summer job on |
| 164 | 83 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 0% | 5% | 1% | eligible | Night nurse | Nurse Night | nurses for night service |
| 267 | 76 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 5% | 0% | eligible | Commercial manager - Fastighets AB Balder | Project manager - Fastighets AB Balder | Proje |
| 94 | 52 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 15% | 4% | eligible | X-ray nurse | X -ray nurse | Nurse for pediatric X -ray |
| 115 | 41 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 2% | 7% | 2% | eligible | School administrator | Education administrator | IT technician against school IT, Danderyd |
| 2 | 59 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Nurse |
| 61 | 81 | returns 2026-Q1; clearly above earlier in 2024-Q4 | 2% | 5% | 0% | eligible | employees | Employees | Employee |
| 117 | 44 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Active and fun extra job as a personal assistant | Do you enjoy working with children Seek |
| 95 | 63 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 0% | 3% | 0% | eligible | Midwife to the hospital and childbirth, Sunderby Hospital | Nurse to the Orthopedic Depart |
| 320 | 92 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 3% | 2% | 4% | eligible | Machine Learning Engineer | AI Engineer |  |
| 44 | 49 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 8% | 6% | eligible | Student assistant | Elevassistent | Student Assistant |

## Largest rise in share, first usable period (2024-Q1) to last (2026-Q3)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 166 | 652 | 0.14% (0.00% to 0.44%) | 1.24% (0.89% to 1.72%) | yes | 0% | 4% | 1% | eligible |  | Specialist nurse - Experience of intensive care | Nurse for the emergency dep |
| 152 | 300 | 0.28% (0.00% to 0.62%) | 1.30% (1.02% to 1.56%) | yes | 0% | 4% | 0% | eligible | Staff Assistants For Man in Hässelby Strand | Staff Assistant in Höllviken | Eng |
| 154 | 442 | 0.00% (0.00% to 0.00%) | 1.02% (0.83% to 1.20%) | yes | 0% | 3% | 0% | eligible | Personal assistants sought | Personal assistant is sought | Personal assistant t |
| 137 | 435 | 0.00% (0.00% to 0.00%) | 1.01% (0.58% to 1.59%) | yes | 1% | 1% | 5% | eligible |  | Home cleaners | Cleaner |
| 132 | 333 | 0.14% (0.00% to 0.42%) | 1.00% (0.70% to 1.28%) | yes | 0% | 11% | 5% | eligible |  | Social secretary | Social Secretary |
| 268 | 240 | 0.14% (0.00% to 0.46%) | 0.87% (0.44% to 1.54%) | no | 33% | 5% | 0% | eligible | Project manager IT for our Stockholm office | Ombudsman training - Trade Employe |
| 209 | 227 | 0.00% (0.00% to 0.00%) | 0.67% (0.21% to 1.31%) | yes | 0% | 30% | 0% | eligible | Store employee, team fresh, Willys Malmö Emporia | Store employee, cashier/check |
| 254 | 295 | 0.00% (0.00% to 0.00%) | 0.58% (0.43% to 0.74%) | yes | 4% | 2% | 0% | eligible | Do you want to inspire the next generation | Spontaneous application - Do you wa |
| 143 | 248 | 0.00% (0.00% to 0.00%) | 0.55% (0.38% to 0.73%) | yes | 0% | 5% | 1% | eligible | Physiotherapist | Physiotherapist/Physical therapist | Physiotherapists |
| 49 | 146 | 0.14% (0.00% to 0.43%) | 0.67% (0.40% to 1.03%) | no | 0% | 52% | 0% | not eligible | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for bab |
| 222 | 399 | 0.28% (0.00% to 0.62%) | 0.77% (0.54% to 1.06%) | no | 0% | 2% | 1% | eligible | CE Driver | CE driver | CE-Drivers |
| 177 | 175 | 0.00% (0.00% to 0.00%) | 0.49% (0.33% to 0.67%) | yes | 4% | 1% | 3% | eligible | Operations manager | Operations Manager |  |
| 245 | 405 | 0.28% (0.00% to 0.67%) | 0.75% (0.59% to 0.97%) | no | 0% | 0% | 1% | eligible | Head chef | Sushi chef | SushiCock |
| 96 | 185 | 0.00% (0.00% to 0.00%) | 0.47% (0.21% to 0.78%) | yes | 5% | 2% | 6% | eligible | Business developer |  | Business Development Manager |
| 68 | 221 | 0.00% (0.00% to 0.00%) | 0.47% (0.26% to 0.72%) | yes | 0% | 5% | 5% | eligible | Teacher in leisure center |  | Teacher in leisure homes |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 321 | 200 | 69 | 44% | defense 95% | 0.39% | 2024-Q4 | 2% | 0.13 | 27% | -0.05% (-0.21% to +0.12%) | System Engineer |  | System engineer |
| 268 | 240 | 89 | 33% | defense 80% | 0.88% | 2024-Q4 | 5% | 0.06 | 19% | -0.16% (-0.48% to +0.14%) | Project manager IT for our Stockholm office | Ombudsman training - Trade Employees' Associ |
| 323 | 63 | 20 | 29% | defense 83% | 0.10% | 2024-Q4 | 3% | 0.15 | 19% | +0.08% (+0.00% to +0.16%) | Electronics engineer | Electronics Engineer | Electronics developer |
| 186 | 117 | 29 | 26% | defense 71% | 0.25% | 2024-Q4 | 5% | 0.10 | 18% | -0.10% (-0.20% to +0.00%) | Mechanical Engineer | Mechanical engineer | Mechanic/Mechanical engineer |
| 97 | 58 | 13 | 25% | energy security 100% | 0.21% | 2026-Q1 | 14% | 0.12 | 33% | -0.14% (-0.34% to +0.05%) | Manager Civil Administration to Vattenfall - Sustainable Power for generations | Engineer  |
| 315 | 187 | 32 | 23% | defense 77% | 0.34% | 2024-Q4 | 3% | 0.07 | 16% | +0.06% (-0.07% to +0.21%) | Electrical designer | Design Engineer | Electrical designer & automation engineer |
| 306 | 79 | 21 | 21% | energy security 71% | 0.13% | 2024-Q4 | 5% | 0.08 | 21% | +0.00% (-0.08% to +0.08%) | Process Engineer | Experienced process engineer | Process engineer |
| 314 | 62 | 14 | 21% | energy security 56% | 0.12% | 2024-Q4 | 3% | 0.06 | 18% | +0.05% (-0.03% to +0.14%) | Electrical Engineer | Electrical engineer | Electric power engineer |
| 327 | 104 | 11 | 21% | defense 90% | 0.20% | 2024-Q4 | 4% | 0.26 | 27% | -0.05% (-0.20% to +0.10%) | DevOps Engineer | Senior DevOps Engineer | DevOps Developer |
| 259 | 87 | 16 | 19% | defense 99% | 0.22% | 2024-Q4 | 16% | 0.04 | 14% | +0.07% (-0.13% to +0.32%) |  | Security officer | Correctional officer |
| 292 | 113 | 19 | 18% | defense 100% | 0.27% | 2024-Q4 | 6% | 0.16 | 29% | +0.03% (-0.07% to +0.12%) | Embedded Software Developer | Embedded Developer | Senior Embedded Software Engineer |
| 317 | 151 | 21 | 16% | defense 98% | 0.20% | 2024-Q4 | 3% | 0.02 | 13% | -0.00% (-0.13% to +0.14%) | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 212 | 56 | 10 | 15% | defense 73% | 0.15% | 2024-Q4 | 5% | 0.09 | 26% | -0.03% (-0.17% to +0.08%) | Production technician |  | Summer jobs: Production technicians |
| 55 | 57 | 13 | 15% | defense 74% | 0.18% | 2024-Q4 | 4% | 0.13 | 22% | +0.02% (-0.08% to +0.17%) | Operational buyer | Operational Buyer | Operational purchasers |
| 103 | 152 | 22 | 14% | energy security 54% | 0.48% | 2024-Q4 | 7% | 0.08 | 17% | +0.03% (-0.13% to +0.16%) | Automation engineer | Automation Engineer | Automation engineer with experience in PLC pro |
| 322 | 60 | 13 | 14% | defense 51% | 0.10% | 2024-Q4 | 3% | 0.62 | 32% | +0.07% (-0.00% to +0.13%) | System Design Engineer | Senior Electrical Engineer | R&D Senior Engineer |
| 326 | 222 | 22 | 14% | defense 100% | 0.31% | 2024-Q4 | 3% | 0.27 | 26% | +0.03% (-0.14% to +0.24%) | Network consultant |  | Solution Consultant |
| 196 | 142 | 11 | 14% | defense 78% | 0.24% | 2024-Q4 | 7% | 0.22 | 37% | -0.02% (-0.15% to +0.13%) | Senior Project Manager | Senior project manager | Scrum Master |
| 172 | 214 | 23 | 14% | defense 94% | 0.46% | 2024-Q4 | 2% | 0.03 | 20% | +0.05% (-0.16% to +0.29%) | Production planner | Planner | Traffic planner |
| 298 | 165 | 20 | 12% | defense 73% | 0.37% | 2024-Q3 | 1% | 0.04 | 22% | +0.22% (+0.07% to +0.36%) | Quality Engineer | Quality engineer |  |
| 276 | 102 | 14 | 11% | energy security 74% | 0.21% | 2024-Q4 | 3% | 0.06 | 19% | +0.14% (+0.02% to +0.26%) | Automation technician | Automation electrician |  |
| 330 | 232 | 17 | 11% | defense 53% | 0.37% | 2024-Q4 | 3% | 0.15 | 27% | -0.07% (-0.23% to +0.10%) | Solution Architect | Senior IT architect | Solution architect |
| 285 | 725 | 81 | 10% | defense 65% | 1.33% | 2024-Q3 | 2% | 0.06 | 18% | -0.16% (-0.55% to +0.18%) | Technical project manager |  | IT Project Manager |
| 284 | 113 | 11 | 10% | defense 52% | 0.20% | 2024-Q4 | 2% | 0.23 | 16% | +0.13% (+0.00% to +0.28%) | Product manager | Product Manager | Product Marketing Manager |
| 227 | 109 | 10 | 10% | defense 92% | 0.36% | 2024-Q4 | 2% | 0.25 | 10% | +0.10% (-0.01% to +0.23%) | Compliance Officer | Compliance Manager | Compliance Officer for Group Technology |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 258 | 87 | 622 | 49% | 0% | 19% | Preliminary investigation manager for the Emergency Department, Stockholm City | Head (pro |
| 125 | 53 | 583 | 30% | 0% | 3% | Almia looking for a nurse | AnnSam is looking for nurses | Almia is looking for a nurse fo |
| 49 | 146 | 580 | 52% | 0% | 15% | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for babysitter in |
| 26 | 50 | 552 | 46% | 2% | 41% | nurse | Eye nurse | nurse for ward |
| 50 | 41 | 521 | 98% | 0% | 31% | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | Babysitting Nanny Östervåla 1 em |
| 215 | 132 | 317 | 32% | 0% | 12% | DHL Freight is looking for: Terminal worker | Terminal worker | DHL Freight is looking |
| 211 | 60 | 304 | 38% | 0% | 17% | Store employee (summer job), Willys | Store assistant (summer job), Willys Huddinge Heron  |
| 22 | 47 | 211 | 32% | 0% | 15% | Summer staff | summer staff | Servis staff in the summer |
| 208 | 107 | 169 | 56% | 0% | 25% | Shop assistant, temp, Stadium Outlet | Retailers, temps, Stadium Outlet | Shop assistant,  |
| 188 | 51 | 122 | 49% | 0% | 29% | shop assistants | flexible store sellers for extra | flexible shop assistants |
| 19 | 67 | 119 | 33% | 9% | 33% | Pharmacist |  | pharmacist |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4): 294. Share in the first 4 usable period(s) (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) against the last 4 (2025-Q4, 2026-Q1, 2026-Q2, 2026-Q3), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (7 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 40. Clearly down: 22. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 0. Not clear: 232.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 131 | 19 | 96 | 0.07% (0.03% to 0.10%) | 0.50% (0.36% to 0.58%) | +34% | 1% | 10% | eligible |  | Unit manager | Assistance officer elderly care |
| 77 | 10 | 82 | 0.05% (0.02% to 0.08%) | 0.32% (0.25% to 0.38%) | +29% | 0% | 5% | eligible | Teacher in wood and metalwork |  | Woodwork teacher |
| 93 | 15 | 69 | 0.06% (0.03% to 0.09%) | 0.29% (0.19% to 0.40%) | +26% | 1% | 5% | eligible | Teachers go 4-6 | Teacher grades 4-6 | Teacher 4-6 |
| 63 | 11 | 39 | 0.03% (0.01% to 0.05%) | 0.15% (0.09% to 0.19%) | +26% | 0% | 6% | eligible | Biomedical analyst | Biomedical Analyst |  |
| 68 | 37 | 147 | 0.13% (0.08% to 0.19%) | 0.62% (0.48% to 0.74%) | +25% | 0% | 5% | eligible | Teacher in leisure center |  | Teacher in leisure homes |
| 119 | 9 | 41 | 0.03% (0.02% to 0.05%) | 0.16% (0.11% to 0.21%) | +25% | 0% | 4% | eligible | Support assistant | Support Assistant |  |
| 85 | 16 | 72 | 0.07% (0.03% to 0.09%) | 0.28% (0.21% to 0.35%) | +23% | 0% | 17% | eligible | Special teacher for adapted elementary school | Special Teacher Noblaskolan | Te |
| 129 | 10 | 39 | 0.03% (0.01% to 0.06%) | 0.14% (0.08% to 0.22%) | +22% | 0% | 7% | eligible | Medical secretary | Medical Secretary |  |
| 132 | 58 | 214 | 0.28% (0.18% to 0.37%) | 1.06% (0.78% to 1.21%) | +21% | 0% | 11% | eligible |  | Social secretary | Social Secretary |
| 117 | 8 | 28 | 0.03% (0.01% to 0.06%) | 0.13% (0.08% to 0.17%) | +21% | 0% | 5% | eligible | Active and fun extra job as a personal assistant | Do you enjoy working with chi |
| 144 | 6 | 54 | 0.05% (0.01% to 0.12%) | 0.19% (0.13% to 0.26%) | +21% | 0% | 9% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary wo |
| 92 | 32 | 107 | 0.11% (0.07% to 0.15%) | 0.41% (0.33% to 0.51%) | +21% | 0% | 9% | eligible | Mathematics teacher grades 7-9 | Teacher in Spanish grades 6-9 | teachers in MA/ |
| 150 | 31 | 197 | 0.17% (0.08% to 0.27%) | 0.61% (0.53% to 0.69%) | +20% | 1% | 3% | eligible | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 126 | 15 | 48 | 0.05% (0.03% to 0.08%) | 0.19% (0.12% to 0.25%) | +20% | 0% | 7% | eligible | Supervisor |  | Supervisor Land facility |
| 71 | 13 | 44 | 0.06% (0.03% to 0.11%) | 0.21% (0.12% to 0.31%) | +19% | 0% | 6% | eligible | Teacher |  | Teacher in picture |
| 209 | 40 | 142 | 0.09% (0.05% to 0.14%) | 0.30% (0.17% to 0.46%) | +19% | 0% | 30% | eligible | Store employee, team fresh, Willys Malmö Emporia | Store employee, cashier/check |
| 66 | 14 | 50 | 0.05% (0.01% to 0.09%) | 0.16% (0.11% to 0.21%) | +18% | 0% | 9% | eligible | Research assistant | Assistant researcher in dementia diseases | Project assista |
| 268 | 35 | 184 | 0.20% (0.11% to 0.31%) | 0.65% (0.50% to 0.86%) | +18% | 33% | 5% | eligible | Project manager IT for our Stockholm office | Ombudsman training - Trade Employe |
| 237 | 12 | 24 | 0.04% (0.02% to 0.06%) | 0.13% (0.08% to 0.17%) | +18% | 0% | 5% | eligible | Environmental and health protection inspector | Food inspector | Environment and |
| 49 | 32 | 90 | 0.10% (0.04% to 0.18%) | 0.31% (0.23% to 0.41%) | +17% | 0% | 52% | not eligible | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for bab |
| 118 | 14 | 34 | 0.06% (0.03% to 0.08%) | 0.16% (0.11% to 0.21%) | +17% | 6% | 5% | eligible | Operator | Operators | Organist |
| 116 | 15 | 49 | 0.06% (0.03% to 0.10%) | 0.18% (0.14% to 0.23%) | +16% | 0% | 5% | eligible | Machine operator | Machine operators |  |
| 21 | 24 | 79 | 0.11% (0.05% to 0.18%) | 0.32% (0.21% to 0.39%) | +16% | 0% | 16% | eligible | Salesperson |  | ⭐ salesperson |
| 65 | 14 | 43 | 0.06% (0.03% to 0.10%) | 0.16% (0.11% to 0.21%) | +15% | 5% | 9% | eligible | Traffic instructor (training leader) | Swimming teacher | Traffic instructor |
| 108 | 26 | 102 | 0.11% (0.05% to 0.19%) | 0.30% (0.22% to 0.39%) | +15% | 0% | 5% | eligible | Shop assistant |  | Optician assistant/shop assistant |
| 134 | 24 | 67 | 0.09% (0.05% to 0.14%) | 0.25% (0.17% to 0.38%) | +15% | 0% | 2% | eligible | Production employee | Industrial workers | Production worker |
| 247 | 23 | 72 | 0.10% (0.05% to 0.20%) | 0.27% (0.21% to 0.33%) | +15% | 5% | 4% | eligible | Investigator |  | Prosecutor's aspirant |
| 60 | 16 | 46 | 0.07% (0.03% to 0.10%) | 0.17% (0.12% to 0.23%) | +15% | 0% | 7% | eligible | School counselor | School librarian | Social pedagogue |
| 12 | 28 | 59 | 0.12% (0.07% to 0.18%) | 0.30% (0.20% to 0.38%) | +14% | 2% | 4% | eligible | Caretaker |  | Hole taker |
| 136 | 19 | 51 | 0.08% (0.04% to 0.12%) | 0.19% (0.13% to 0.28%) | +14% | 0% | 11% | eligible | Home cleaner - Hemfrid | Home Cleaner - Hemfrid | Home Cleaners - Hemfrid |
| 96 | 58 | 101 | 0.22% (0.15% to 0.31%) | 0.52% (0.33% to 0.62%) | +13% | 5% | 2% | eligible | Business developer |  | Business Development Manager |
| 11 | 21 | 51 | 0.07% (0.04% to 0.11%) | 0.17% (0.12% to 0.23%) | +13% | 0% | 3% | eligible | Personal assistant | Personal | Personal assistant with supervisor responsibilit |
| 224 | 44 | 128 | 0.17% (0.10% to 0.24%) | 0.38% (0.28% to 0.51%) | +12% | 0% | 4% | eligible | Tire technician for high season | Seasonal staff | Work extra with snow shovelin |
| 143 | 65 | 129 | 0.24% (0.18% to 0.32%) | 0.53% (0.43% to 0.62%) | +12% | 0% | 5% | eligible | Physiotherapist | Physiotherapist/Physical therapist | Physiotherapists |
| 146 | 56 | 283 | 0.59% (0.37% to 0.82%) | 1.17% (0.83% to 1.38%) | +10% | 0% | 3% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 232 | 53 | 130 | 0.27% (0.18% to 0.38%) | 0.53% (0.42% to 0.64%) | +10% | 0% | 2% | eligible | Receptionist |  | Hotellreceptionist |
| 297 | 43 | 77 | 0.15% (0.10% to 0.20%) | 0.28% (0.20% to 0.35%) | +10% | 1% | 3% | eligible | Concrete workers | Concrete worker | Construction worker |
| 152 | 86 | 171 | 0.39% (0.28% to 0.54%) | 0.68% (0.58% to 0.78%) | +8% | 0% | 4% | eligible | Staff Assistants For Man in Hässelby Strand | Staff Assistant in Höllviken | Eng |
| 137 | 130 | 231 | 0.44% (0.32% to 0.55%) | 0.75% (0.61% to 0.95%) | +8% | 1% | 1% | eligible |  | Home cleaners | Cleaner |
| 166 | 173 | 286 | 0.68% (0.53% to 0.83%) | 1.07% (0.87% to 1.33%) | +7% | 0% | 4% | eligible |  | Specialist nurse - Experience of intensive care | Nurse for the emergency dep |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 59 | 61 | 17 | 0.31% (0.15% to 0.46%) | 0.02% (0.01% to 0.06%) | -30% | 8% | 6% | eligible | Degree project - Electromagnetic Compatibility (EMC) shielding efficiency of a h |
| 32 | 41 | 22 | 0.87% (0.59% to 1.15%) | 0.09% (0.05% to 0.12%) | -28% | 14% | 3% | not eligible | HVDC Valve site supervisor | Senior Project Lead Engineer HVDC | Project Lead En |
| 125 | 24 | 3 | 0.10% (0.04% to 0.17%) | 0.01% (0.00% to 0.03%) | -25% | 0% | 30% | not eligible | Almia looking for a nurse | AnnSam is looking for nurses | Almia is looking for  |
| 322 | 33 | 18 | 0.29% (0.15% to 0.44%) | 0.04% (0.02% to 0.07%) | -24% | 14% | 3% | eligible | System Design Engineer | Senior Electrical Engineer | R&D Senior Engineer |
| 29 | 33 | 5 | 0.08% (0.05% to 0.13%) | 0.01% (0.00% to 0.02%) | -23% | 3% | 6% | eligible | Retailers | Retailers cashiers/pre-sellers | Marketers |
| 255 | 30 | 10 | 0.15% (0.08% to 0.25%) | 0.03% (0.01% to 0.05%) | -22% | 0% | 6% | eligible | Work with customer service in sunny Cyprus | Swedish -speaking employees are sou |
| 145 | 25 | 15 | 0.19% (0.10% to 0.27%) | 0.03% (0.01% to 0.06%) | -22% | 0% | 4% | eligible | Application Engineer | Application specialist | Application Manager |
| 23 | 40 | 25 | 0.33% (0.19% to 0.45%) | 0.06% (0.03% to 0.11%) | -21% | 2% | 4% | eligible | Spontaneous application | Spontaneous application CGI Åre/Östersund | Spontaneou |
| 313 | 31 | 17 | 0.27% (0.15% to 0.39%) | 0.05% (0.02% to 0.09%) | -21% | 0% | 3% | eligible | Senior Frontend Developer | Senior Frontend Engineer | Frontend developer |
| 311 | 24 | 12 | 0.18% (0.09% to 0.29%) | 0.04% (0.02% to 0.06%) | -20% | 19% | 5% | eligible | C++ Developer | Senior C++ Developer | C/C++ developer |
| 124 | 17 | 20 | 0.24% (0.11% to 0.40%) | 0.05% (0.03% to 0.09%) | -20% | 0% | 12% | eligible | Engineering Manager | Cluster Engineering Manager | Engineering Manager - Contro |
| 239 | 45 | 33 | 0.38% (0.23% to 0.52%) | 0.09% (0.06% to 0.13%) | -19% | 4% | 2% | eligible | System developer | System Developer | System developer for growing IT consulting |
| 305 | 58 | 39 | 0.39% (0.24% to 0.53%) | 0.10% (0.06% to 0.17%) | -18% | 5% | 3% | eligible | Test Engineer | Test engineer | Tester |
| 323 | 25 | 29 | 0.24% (0.10% to 0.42%) | 0.07% (0.04% to 0.10%) | -17% | 29% | 3% | eligible | Electronics engineer | Electronics Engineer | Electronics developer |
| 257 | 44 | 28 | 0.22% (0.13% to 0.31%) | 0.06% (0.04% to 0.09%) | -17% | 0% | 3% | eligible | Norwegian-speaking customer service employee | Danish-speaking customer service  |
| 309 | 39 | 33 | 0.25% (0.17% to 0.35%) | 0.08% (0.05% to 0.12%) | -16% | 0% | 2% | eligible | .Net Developer | Senior .NET Developer | .Net developer |
| 17 | 59 | 58 | 0.53% (0.31% to 0.78%) | 0.17% (0.13% to 0.23%) | -15% | 0% | 23% | eligible | Pharmacy technician | Pharmacy Technician | Pharmacist/prescriptionist with exte |
| 312 | 47 | 36 | 0.29% (0.18% to 0.43%) | 0.10% (0.06% to 0.15%) | -14% | 5% | 4% | eligible | Senior Backend Developer | Backend Developer | Senior Backend Engineer |
| 274 | 87 | 86 | 0.67% (0.48% to 0.84%) | 0.27% (0.18% to 0.34%) | -12% | 3% | 3% | eligible | Product developer |  | Product Developer |
| 278 | 126 | 122 | 0.79% (0.54% to 1.05%) | 0.33% (0.26% to 0.43%) | -12% | 2% | 5% | eligible | Accounting consultant | Junior Audit Consultants | Junior accountant |
| 310 | 66 | 36 | 0.30% (0.21% to 0.38%) | 0.13% (0.10% to 0.17%) | -11% | 9% | 2% | eligible | Software Developer | Android Developer | Software developer |
| 285 | 249 | 319 | 1.66% (1.40% to 1.92%) | 1.09% (0.87% to 1.25%) | -6% | 10% | 2% | eligible | Technical project manager |  | IT Project Manager |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
