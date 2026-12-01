# Cluster series: jobbland, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

53,959 postings after 3,578 duplicates; 331 clusters plus noise; 0 postings without a label. Noise holds 36.2% of the postings.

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
| 2025-Q4 | 19 | 2 | 106 | 4 | 7 | 0 | 6 | 81 |
| 2026-Q1 | 276 | 29 | 199 | 5 | 148 | 1 | 85 | 2 |
| 2026-Q2 | 259 | 4 | 205 | 1 | 138 | 0 | 0 | 3 |
| 2026-Q3 | 158 | 1 | 214 | 4 | 54 | 0 | 0 | 29 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q2.** 112 of the 143 clusters that were clearly above the line earlier are wholly below it in 2025-Q2 (81 of 91 days sampled; clusters 12, 17, 20, 25, 29, 36, 39, 46, 49, 53, 57, 59, 60, 61, 62). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q3.** 137 of the 143 clusters that were clearly above the line earlier are wholly below it in 2025-Q3 (90 of 92 days sampled; clusters 12, 17, 20, 25, 29, 36, 39, 41, 46, 49, 53, 57, 59, 60, 61). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q4.** 81 of the 143 clusters that were clearly above the line earlier are wholly below it in 2025-Q4 (92 of 92 days sampled; clusters 25, 29, 39, 46, 49, 53, 57, 59, 60, 61, 62, 64, 67, 68, 69). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q1 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 146 | 415 | 2026-Q1 | 3,015 | 1.81% | 2024-Q4 | 0% |  0% | 3% | 0.02 | 22% | -1.24% (-1.77% to -0.78%) | Summer substitute | Summer substitutes | Summer substitute nurse |
| 222 | 397 | 2026-Q2 | 1,969 | 1.33% | 2024-Q3 | 0% |  0% | 2% | 0.06 | 10% | +0.28% (-0.06% to +0.64%) | CE Driver | CE driver | CE-Drivers |
| 285 | 715 | 2024-Q4 | 1,930 | 1.33% | 2024-Q3 | 10% | defense 63% | 2% | 0.06 | 16% | -0.16% (-0.53% to +0.19%) | Technical project manager | IT Project Manager | Construction project manager |
| 166 | 647 | 2026-Q1 | 1,914 | 1.15% | 2024-Q3 | 0% |  0% | 4% | 0.03 | 18% | -0.04% (-0.47% to +0.39%) | Specialist nurse - Experience of intensive care | Nurse for the emergency department | Sur |
| 150 | 302 | 2026-Q1 | 1,846 | 1.11% | 2024-Q4 | 1% | defense 50% | 3% | 0.02 | 20% | -0.56% (-0.87% to -0.25%) | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 132 | 319 | 2026-Q2 | 1,556 | 1.05% | 2024-Q4 | 0% |  0% | 10% | 0.06 | 14% | +0.02% (-0.34% to +0.41%) | Social secretary | Social Secretary | Social secretary financial assistance |
| 68 | 212 | 2026-Q2 | 1,523 | 1.03% | 2024-Q4 | 0% |  0% | 4% | 0.03 | 9% | +0.24% (-0.15% to +0.56%) | Teacher in leisure center | Teacher in leisure homes | Teachers in recreation centres |
| 154 | 449 | 2024-Q4 | 1,514 | 1.04% | 2024-Q3 | 0% |  0% | 3% | 0.03 | 10% | +0.23% (-0.12% to +0.57%) |  | Personal assistants sought | Personal assistant is sought |
| 268 | 242 | 2026-Q1 | 1,463 | 0.88% | 2024-Q4 | 34% | defense 80% | 5% | 0.06 | 20% | -0.16% (-0.46% to +0.16%) | Project manager IT for our Stockholm office |  | Ombudsman training - Trade Employees' Ass |
| 152 | 304 | 2026-Q1 | 1,228 | 0.74% | 2024-Q4 | 0% |  0% | 4% | 0.08 | 16% | +0.06% (-0.26% to +0.36%) |  | Staff Assistants For Man in Hässelby Strand | Staff Assistant in Höllviken |
| 120 | 324 | 2026-Q1 | 1,182 | 0.71% | 2024-Q4 | 0% |  0% | 5% | 0.07 | 14% | -0.11% (-0.41% to +0.21%) | Housing supporter | Housing assistant | Housing support |
| 92 | 168 | 2026-Q2 | 1,172 | 0.79% | 2024-Q4 | 0% |  0% | 9% | 0.04 | 11% | +0.28% (+0.02% to +0.51%) | Mathematics teacher grades 7-9 | Teacher in Spanish grades 6-9 | teachers in MA/NO/TK, gra |
| 224 | 214 | 2026-Q1 | 1,168 | 0.70% | 2024-Q4 | 0% |  0% | 4% | 0.02 | 24% | -0.30% (-0.58% to -0.04%) | Tire technician for high season | Seasonal staff | Work extra with snow shoveling this win |
| 137 | 414 | 2026-Q2 | 1,093 | 0.74% | 2024-Q4 | 1% | energy security 100% | 1% | 0.12 | 14% | -0.01% (-0.29% to +0.24%) | Home cleaners | Cleaner | Cleaners |
| 254 | 295 | 2024-Q4 | 1,071 | 0.74% | 2024-Q4 | 4% | defense 55% | 2% | 0.04 | 10% | -0.18% (-0.39% to +0.07%) | Do you want to inspire the next generation | Spontaneous application - Do you want to grow |
| 89 | 153 | 2026-Q2 | 993 | 0.67% | 2024-Q4 | 0% |  0% | 5% | 0.06 | 14% | +0.39% (+0.18% to +0.59%) |  | Preschool teacher to Sjupundsgatan 33 | Timvikarier till preschool i Flens |
| 194 | 211 | 2026-Q1 | 955 | 0.57% | 2024-Q4 | 8% | defense 87% | 3% | 0.10 | 19% | -0.32% (-0.58% to -0.02%) | HR consultant | HR administrator | Recruitment consultant |
| 143 | 246 | 2026-Q1 | 925 | 0.56% | 2024-Q4 | 0% |  0% | 5% | 0.04 | 14% | +0.09% (-0.16% to +0.34%) | Physiotherapist | Physiotherapist/Physical therapist | Physiotherapists |
| 294 | 263 | 2024-Q4 | 925 | 0.64% | 2024-Q4 | 2% | defense 75% | 2% | 0.04 | 19% | -0.08% (-0.29% to +0.12%) | Truck mechanic | Maintenance mechanic | Vehicle technicians |
| 221 | 252 | 2026-Q2 | 845 | 0.57% | 2024-Q4 | 1% | reshoring 90% | 1% | 0.06 | 10% | +0.10% (-0.13% to +0.33%) | Truck driver | Truck drivers | truck drivers |
| 278 | 315 | 2024-Q4 | 826 | 0.57% | 2024-Q3 | 2% | trade compliance 97% | 5% | 0.10 | 25% | -0.14% (-0.36% to +0.07%) | Accounting consultant | Junior Audit Consultants | Junior accountant |
| 83 | 118 | 2026-Q1 | 825 | 0.50% | 2024-Q4 | 0% |  0% | 4% | 0.04 | 7% | -0.15% (-0.52% to +0.22%) | Mathematics teacher | High school mathematics teacher | High school science teacher |
| 245 | 409 | 2025-Q1 | 810 | 0.87% | 2024-Q3 | 0% |  0% | 0% | 0.05 | 17% | +0.02% (-0.19% to +0.27%) | Head chef |  | Sushi chef |
| 318 | 230 | 2024-Q4 | 793 | 0.55% | 2024-Q4 | 8% | defense 72% | 2% | 0.49 | 16% | +0.09% (-0.08% to +0.25%) | Business Analyst | Data Analyst | IT Business Analyst |
| 96 | 173 | 2026-Q1 | 765 | 0.46% | 2024-Q4 | 6% | energy security 53% | 2% | 0.15 | 18% | -0.12% (-0.33% to +0.10%) | Business developer | Business Development Manager | Business Developer |
| 283 | 303 | 2024-Q4 | 759 | 0.52% | 2024-Q4 | 0% | trade compliance 75% | 1% | 0.16 | 23% | +0.05% (-0.17% to +0.28%) | Digital Marketing Specialist | Content Manager | Marketing Manager |
| 77 | 105 | 2026-Q2 | 757 | 0.51% | 2024-Q4 | 0% |  0% | 5% | 0.05 | 9% | -0.06% (-0.27% to +0.20%) | Teacher in wood and metalwork | Woodwork teacher | Textile crafts teacher |
| 232 | 221 | 2026-Q2 | 756 | 0.51% | 2024-Q4 | 0% | defense 100% | 2% | 0.07 | 18% | +0.02% (-0.21% to +0.22%) | Receptionist | Hotellreceptionist | Hotel receptionist |
| 159 | 199 | 2026-Q1 | 754 | 0.45% | 2024-Q4 | 1% | defense 100% | 5% | 0.02 | 18% | -0.13% (-0.42% to +0.15%) | PTP psychologist | Specialist doctor in psychiatry | Psychologist, legitimate, child and a |
| 85 | 103 | 2026-Q2 | 745 | 0.50% | 2024-Q4 | 0% |  0% | 17% | 0.08 | 8% | +0.32% (+0.10% to +0.53%) | Special teacher for adapted elementary school | Special Teacher Noblaskolan | Teacher in a |
| 41 | 262 | 2026-Q1 | 739 | 0.44% | 2024-Q4 | 0% |  0% | 8% | 0.06 | 17% | +0.04% (-0.20% to +0.26%) | Dentists | Dental Nurse | Dentist - Smile |
| 70 | 159 | 2026-Q1 | 734 | 0.44% | 2024-Q4 | 9% | energy security 77% | 6% | 0.10 | 25% | -0.13% (-0.46% to +0.14%) | PhD student in Machine Learning | Doctoral position in scenic design | Doctoral student in |
| 93 | 98 | 2026-Q2 | 731 | 0.50% | 2024-Q4 | 1% | defense 100% | 5% | 0.03 | 5% | +0.30% (-0.07% to +0.62%) | Teachers go 4-6 | Teacher grades 4-6 | Teacher 4-6 |
| 272 | 205 | 2026-Q1 | 722 | 0.43% | 2024-Q4 | 2% | trade compliance 50% | 1% | 0.06 | 16% | -0.08% (-0.26% to +0.12%) | Accounting economist | Senior accounting economist |  |
| 69 | 138 | 2024-Q4 | 699 | 0.48% | 2024-Q4 | 4% | energy security 39% | 8% | 0.12 | 26% | -0.05% (-0.27% to +0.13%) | Postdoctoral fellow in Distributed machine learning and optimization | Postgraduate positi |
| 131 | 119 | 2026-Q2 | 694 | 0.47% | 2024-Q4 | 0% | defense 100% | 11% | 0.09 | 20% | +0.16% (-0.05% to +0.40%) |  | Unit manager | Assistance officer elderly care |
| 253 | 163 | 2024-Q4 | 694 | 0.48% | 2024-Q4 | 4% | defense 78% | 2% | 0.09 | 10% | -0.08% (-0.26% to +0.13%) | Coordinator | Office Coordinator | Project Coordinator |
| 172 | 210 | 2024-Q4 | 673 | 0.46% | 2024-Q4 | 14% | defense 94% | 2% | 0.03 | 17% | +0.05% (-0.17% to +0.31%) | Production planner | Planner | Traffic planner |
| 130 | 129 | 2024-Q4 | 652 | 0.45% | 2024-Q4 | 2% | defense 100% | 2% | 0.03 | 16% | -0.12% (-0.24% to +0.00%) | Care administrator | Head of Nursing | Head of Care Unit |
| 279 | 172 | 2024-Q4 | 652 | 0.45% | 2024-Q4 | 0% | trade compliance 100% | 1% | 0.17 | 13% | +0.01% (-0.12% to +0.19%) | Financial Assistant | Financial assistant | Finance Assistant |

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
| 203 | 907 | returns 2025-Q4; interval C reaches the line in 2024-Q4, 2025-Q1 | 8% | 1% | 97% | not eligible |  | Do you want to see your salary increase in line with your performance Become part of Ef |
| 146 | 415 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 0% | 3% | 0% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 150 | 302 | returns 2025-Q4; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4, 2025-Q2 | 1% | 3% | 0% | eligible | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 294 | 263 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3, 2025-Q2 | 2% | 2% | 0% | eligible | Truck mechanic | Maintenance mechanic | Vehicle technicians |
| 245 | 409 | returns 2025-Q4; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3, 2025-Q2 | 0% | 0% | 2% | eligible | Head chef |  | Sushi chef |
| 7 | 67 | returns 2025-Q4; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 21% | 16% | eligible | Group training instructor |  | Group training instructor - Actic |
| 68 | 212 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 0% | 4% | 1% | eligible | Teacher in leisure center | Teacher in leisure homes | Teachers in recreation centres |
| 92 | 168 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 0% | 9% | 0% | eligible | Mathematics teacher grades 7-9 | Teacher in Spanish grades 6-9 | teachers in MA/NO/TK, gra |
| 194 | 211 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 8% | 3% | 0% | eligible | HR consultant | HR administrator | Recruitment consultant |
| 83 | 118 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 4% | 0% | eligible | Mathematics teacher | High school mathematics teacher | High school science teacher |
| 77 | 105 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 5% | 1% | eligible | Teacher in wood and metalwork | Woodwork teacher | Textile crafts teacher |
| 85 | 103 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 17% | 0% | eligible | Special teacher for adapted elementary school | Special Teacher Noblaskolan | Teacher in a |
| 272 | 205 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 2% | 1% | 1% | eligible | Accounting economist | Senior accounting economist |  |
| 69 | 138 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 4% | 8% | 0% | eligible | Postdoctoral fellow in Distributed machine learning and optimization | Postgraduate positi |
| 253 | 163 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 4% | 2% | 0% | eligible | Coordinator | Office Coordinator | Project Coordinator |
| 172 | 210 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 14% | 2% | 0% | eligible | Production planner | Planner | Traffic planner |
| 130 | 129 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 2% | 2% | 0% | eligible | Care administrator | Head of Nursing | Head of Care Unit |
| 297 | 139 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 1% | 3% | 0% | eligible | Concrete workers | Concrete worker | Construction worker |
| 218 | 153 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 3% | 0% | eligible | Service advisor | Service Advisor | Customer advisor |
| 258 | 87 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 49% | 0% | not eligible | Preliminary investigation manager for the Emergency Department, Stockholm City | Head (pro |
| 144 | 76 | returns 2026-Q1; clearly above earlier in 2025-Q1 | 0% | 9% | 0% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary work | ARE Y |
| 49 | 147 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 52% | 1% | not eligible | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for babysitter in |
| 79 | 125 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 0% | 4% | 0% | eligible | Spanish teacher | German teacher | Native Latvian teacher |
| 26 | 49 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 47% | 0% | not eligible | nurse | Eye nurse | nurse for ward |
| 209 | 229 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 29% | 1% | eligible |  | Store employee, team fresh, Willys Malmö Emporia | Store employee, cashier/checkout, Wi |
| 50 | 41 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 98% | 0% | not eligible | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | Babysitting Nanny Östervåla 1 em |
| 192 | 112 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 4% | 2% | 0% | eligible | Administrator | Executive Assistant | Administrator is sought |
| 46 | 85 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 2% | 0% | eligible | School nurse | School psychologist | School Nurse |
| 230 | 68 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 4% | 0% | eligible | Work extra | Extra job | Extra work |
| 57 | 128 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 6% | 4% | 0% | eligible | Production manager | Production Manager | Lead Producer |
| 108 | 97 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 6% | 0% | eligible | Shop assistant | Optician assistant/shop assistant | Shop Assistant |
| 142 | 125 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 3% | 0% | eligible | Occupational therapist | occupational therapists | Occupational Therapist |
| 301 | 151 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 1% | 1% | 1% | eligible | Carpenters | Roofer | Self-propelled carpenter |
| 247 | 111 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 4% | 5% | 1% | eligible | Investigator | Prosecutor's aspirant | Prosecutor's aspirants |
| 165 | 121 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3 | 0% | 3% | 0% | eligible | Psychiatric nurse | Nurse for the Psychiatric Clinic | Nurse to psychiatry |
| 300 | 101 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 5% | 2% | 0% | eligible | Welders | Experienced Welder | welders |
| 147 | 146 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 7% | 5% | 0% | eligible | Security technician | Safety technologies | Signal technician |
| 180 | 162 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2025-Q2 | 2% | 1% | 0% | eligible | Customer Success Manager | Team Manager | Business support |
| 176 | 124 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 0% | 2% | 0% | eligible | Nurses for the home service | Nurses for home health care | Nurse for home care |
| 90 | 109 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 2% | 7% | 0% | eligible | Customer receiver | Customer receivers | Spare parts employee |
| 197 | 102 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 2% | 0% | eligible | Warehouse worker | warehouse worker | Technical warehouse worker |
| 64 | 67 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 0% | eligible | Researcher | Scientist | Video Coding Researcher |
| 196 | 141 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q3 | 14% | 7% | 0% | eligible | Senior Project Manager | Senior project manager | Scrum Master |
| 263 | 66 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4 | 5% | 3% | 0% | eligible | Assemblers | Vehicle assembler | Assembly manager |
| 214 | 110 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 5% | 2% | 0% | eligible | Counsel, Business & Legal Affairs - Nordics - Netflix | Product Manager/Senior Product Man |
| 207 | 78 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Assistant Store Manager - New Yorker Sweden KB | Shop assist - Coop Markaryd Kronobergsgat |
| 271 | 140 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 3% | 4% | 0% | eligible | Installation electrician for Sweden's leading solar company - Svea Solar | Carpenters / Cr |
| 303 | 133 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1; interval C reaches the line in 2024-Q3 | 2% | 2% | 0% | eligible | IT support technician | Support technician | First Line Support |
| 265 | 115 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 3% | 3% | 0% | eligible | Work as a salesperson | Work as a B2B salesman | Seller B2C |
| 66 | 74 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 9% | 0% | eligible | Research assistant | Assistant researcher in dementia diseases | Project assistant in Cell |
| 0 | 62 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Nurse |
| 53 | 77 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 5% | 0% | eligible | Personal Trainer | Personal trainer | Job coach |
| 82 | 74 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 0% | eligible | Preschool teacher | Preschool Teacher | Preschool teachers and teachers for different scho |
| 99 | 81 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 2% | 0% | eligible | Property manager | Real estate manager | House Manager |
| 231 | 64 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Extra job in warehouse | Warehouse workers for extra jobs | Warehouse worker - Extra job |
| 148 | 42 | returns 2026-Q1; interval C reaches the line in 2025-Q1 | 3% | 12% | 0% | eligible | Summer workers to Old Road, Fredrik Bondes väg and Backagårdsvägen | Come and work as a su |
| 71 | 53 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 8% | 0% | eligible | Teacher | Teacher in picture | Teacher students |
| 317 | 150 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 16% | 3% | 0% | eligible | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 72 | 69 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 9% | 0% | eligible | District nurse | district nurse | District Nurse |
| 110 | 94 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 12% | 0% | eligible | Store manager | Store Manager | STORE MANAGER |
| 42 | 75 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 7% | 11% | 0% | eligible | security guards | Security guard | trained security guards |
| 242 | 120 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 1% | 4% | 0% | eligible | Meeting booker | Meeting Booker - Vasastan | Customer booker |
| 206 | 54 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 0% | 7% | 0% | eligible | Sales manager Delicatessen - Stora Coop Sundby park - Coop | Salesperson - Stora Coop Hägg |
| 259 | 82 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 21% | 16% | 4% | eligible | Security officer | Correctional officer | Qualified officers |
| 215 | 135 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4, 2025-Q2 | 0% | 32% | 2% | not eligible | DHL Freight is looking for: Terminal worker | Terminal worker | DHL Freight is looking |
| 18 | 89 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 25% | 0% | eligible | Pharmacist | Pharmacy | Ambulatory pharmacist |
| 11 | 89 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 3% | 0% | eligible | Personal assistant | Personal | Personal assistant with supervisor responsibility |
| 162 | 61 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 10% | 3% | 0% | eligible | Service manager | Service Manager | Service Delivery Manager |
| 269 | 52 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 6% | 0% | eligible | Store salesperson | Store seller | Shop Seller Tim Vikary |
| 302 | 75 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 11% | 4% | 0% | eligible | IT technician | Network technicians | Network technician |
| 86 | 64 | returns 2026-Q1; clearly above earlier in 2024-Q4, 2025-Q1 | 1% | 6% | 2% | eligible | Teacher, Swedish, Swedish as Second Language, Ages 13 - 16 | teachers in Swedish and SO fo |
| 229 | 42 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 5% | 0% | eligible | Commissioner for Skänninge Parish | Organist for Lund's Cathedral congregation | Administr |
| 5 | 94 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Dentist | Dentist's box | Dentist Dental Center |
| 30 | 83 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 1% | 2% | 0% | eligible | HR Business Partner | People Business Partner | HR-Partner |
| 119 | 48 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 4% | 0% | eligible | Support assistant | Support Assistant | Assistance officer |
| 65 | 65 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 5% | 9% | 0% | eligible | Traffic instructor (training leader) | Swimming teacher | Traffic instructor |
| 39 | 62 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1 | 3% | 3% | 2% | eligible | Real estate technicians | Property technician | Real Estate Technician |
| 118 | 59 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 6% | 5% | 0% | eligible | Operator | Operators | Organist |
| 139 | 51 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 6% | 0% | eligible | Temporary workers | temporary workers | dedicated temporary workers |
| 4 | 55 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 4% | 0% | eligible | Nurse |
| 149 | 48 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 4% | 0% | eligible | Summer job | summer jobs | Summer job on |
| 164 | 82 | returns 2026-Q1; clearly above earlier in 2024-Q4; interval C reaches the line in 2025-Q1, 2025-Q2 | 0% | 5% | 0% | eligible | Night nurse | Nurse Night | nurses for night service |
| 267 | 76 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 5% | 0% | eligible | Commercial manager - Fastighets AB Balder | Project manager - Fastighets AB Balder | Proje |
| 282 | 81 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 4% | 6% | 0% | eligible | Installation electrician | Installation technician | Installer |
| 2 | 59 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 5% | 0% | eligible | Nurse |
| 61 | 81 | returns 2026-Q1; clearly above earlier in 2024-Q4 | 2% | 5% | 0% | eligible | employees | Employees | Employee |
| 94 | 50 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 0% | 14% | 0% | eligible | X-ray nurse | X -ray nurse | Nurse for pediatric X -ray |
| 52 | 77 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 3% | 3% | 0% | eligible | Purchaser | Buyer | Project buyer |
| 95 | 63 | returns 2026-Q1; clearly above earlier in 2025-Q1; interval C reaches the line in 2024-Q4 | 0% | 3% | 0% | eligible | Midwife to the hospital and childbirth, Sunderby Hospital | Nurse to the Orthopedic Depart |
| 320 | 89 | returns 2026-Q1; interval C reaches the line in 2024-Q4, 2025-Q1 | 3% | 2% | 1% | eligible | Machine Learning Engineer | AI Engineer | Software developer with an interest in AI |
| 44 | 46 | returns 2026-Q1; interval C reaches the line in 2024-Q4 | 0% | 9% | 0% | eligible | Student assistant | Elevassistent | Student Assistant |

## Largest rise in share, first usable period (2024-Q1) to last (2026-Q3)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 166 | 647 | 0.14% (0.00% to 0.44%) | 1.24% (0.83% to 1.72%) | yes | 0% | 4% | 1% | eligible | Specialist nurse - Experience of intensive care | Nurse for the emergency depart |
| 152 | 304 | 0.28% (0.00% to 0.62%) | 1.30% (1.03% to 1.54%) | yes | 0% | 4% | 1% | eligible |  | Staff Assistants For Man in Hässelby Strand | Staff Assistant in Höllviken |
| 154 | 449 | 0.00% (0.00% to 0.00%) | 1.02% (0.83% to 1.21%) | yes | 0% | 3% | 2% | eligible |  | Personal assistants sought | Personal assistant is sought |
| 137 | 414 | 0.00% (0.00% to 0.00%) | 1.01% (0.59% to 1.52%) | yes | 1% | 1% | 0% | eligible | Home cleaners | Cleaner | Cleaners |
| 132 | 319 | 0.14% (0.00% to 0.42%) | 1.00% (0.68% to 1.26%) | yes | 0% | 10% | 1% | eligible | Social secretary | Social Secretary | Social secretary financial assistance |
| 268 | 242 | 0.14% (0.00% to 0.46%) | 0.87% (0.43% to 1.53%) | no | 34% | 5% | 1% | eligible | Project manager IT for our Stockholm office |  | Ombudsman training - Trade Empl |
| 209 | 229 | 0.00% (0.00% to 0.00%) | 0.67% (0.17% to 1.20%) | yes | 0% | 29% | 1% | eligible |  | Store employee, team fresh, Willys Malmö Emporia | Store employee, cashier/ch |
| 254 | 295 | 0.00% (0.00% to 0.00%) | 0.58% (0.42% to 0.74%) | yes | 4% | 2% | 0% | eligible | Do you want to inspire the next generation | Spontaneous application - Do you wa |
| 143 | 246 | 0.00% (0.00% to 0.00%) | 0.55% (0.37% to 0.72%) | yes | 0% | 5% | 0% | eligible | Physiotherapist | Physiotherapist/Physical therapist | Physiotherapists |
| 49 | 147 | 0.14% (0.00% to 0.43%) | 0.67% (0.41% to 1.01%) | no | 0% | 52% | 1% | not eligible | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for bab |
| 222 | 397 | 0.28% (0.00% to 0.62%) | 0.77% (0.57% to 1.04%) | no | 0% | 2% | 0% | eligible | CE Driver | CE driver | CE-Drivers |
| 177 | 169 | 0.00% (0.00% to 0.00%) | 0.49% (0.35% to 0.68%) | yes | 5% | 1% | 0% | eligible | Operations manager | Operations Manager | Head of Operations |
| 245 | 409 | 0.28% (0.00% to 0.67%) | 0.75% (0.58% to 0.96%) | no | 0% | 0% | 2% | eligible | Head chef |  | Sushi chef |
| 96 | 173 | 0.00% (0.00% to 0.00%) | 0.47% (0.20% to 0.73%) | yes | 6% | 2% | 0% | eligible | Business developer | Business Development Manager | Business Developer |
| 68 | 212 | 0.00% (0.00% to 0.00%) | 0.47% (0.27% to 0.71%) | yes | 0% | 4% | 1% | eligible | Teacher in leisure center | Teacher in leisure homes | Teachers in recreation ce |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 321 | 191 | 63 | 41% | defense 95% | 0.38% | 2024-Q4 | 2% | 0.13 | 21% | -0.05% (-0.24% to +0.12%) | System Engineer | System engineer | Systems engineer |
| 268 | 242 | 91 | 34% | defense 80% | 0.88% | 2024-Q4 | 5% | 0.06 | 20% | -0.16% (-0.46% to +0.16%) | Project manager IT for our Stockholm office |  | Ombudsman training - Trade Employees' Ass |
| 323 | 62 | 20 | 29% | defense 83% | 0.10% | 2024-Q4 | 3% | 0.15 | 18% | +0.08% (+0.00% to +0.16%) | Electronics engineer | Electronics Engineer | Electronics developer |
| 186 | 115 | 28 | 24% | defense 67% | 0.25% | 2024-Q4 | 5% | 0.10 | 16% | -0.10% (-0.20% to +0.00%) | Mechanical Engineer | Mechanical engineer | Mechanic/Mechanical engineer |
| 315 | 185 | 32 | 23% | defense 77% | 0.34% | 2024-Q4 | 3% | 0.07 | 14% | +0.06% (-0.07% to +0.20%) | Electrical designer | Design Engineer | Electrical designer & automation engineer |
| 97 | 62 | 13 | 22% | energy security 100% | 0.21% | 2025-Q4 | 13% | 0.12 | 41% | -0.14% (-0.32% to +0.05%) |  | Manager Civil Administration to Vattenfall - Sustainable Power for generations | Engine |
| 259 | 82 | 17 | 21% | defense 99% | 0.22% | 2024-Q4 | 16% | 0.04 | 12% | +0.07% (-0.13% to +0.31%) | Security officer | Correctional officer | Qualified officers |
| 327 | 102 | 11 | 21% | defense 90% | 0.20% | 2024-Q4 | 4% | 0.26 | 27% | -0.05% (-0.21% to +0.09%) | DevOps Engineer | Senior DevOps Engineer | DevOps Developer |
| 306 | 78 | 20 | 19% | energy security 79% | 0.13% | 2024-Q4 | 5% | 0.08 | 20% | +0.00% (-0.08% to +0.09%) | Process Engineer | Experienced process engineer | Process engineer |
| 292 | 113 | 19 | 18% | defense 100% | 0.27% | 2024-Q4 | 6% | 0.16 | 29% | +0.03% (-0.07% to +0.12%) | Embedded Software Developer | Embedded Developer | Senior Embedded Software Engineer |
| 314 | 61 | 13 | 18% | energy security 69% | 0.12% | 2024-Q4 | 3% | 0.06 | 15% | +0.05% (-0.03% to +0.14%) | Electrical Engineer | Electrical engineer | Electric power engineer |
| 317 | 150 | 21 | 16% | defense 98% | 0.20% | 2024-Q4 | 3% | 0.02 | 13% | -0.00% (-0.14% to +0.14%) | Mechanical designer | Mechanical Designer | Senior Mechanical Engineer |
| 103 | 149 | 22 | 15% | energy security 54% | 0.48% | 2024-Q4 | 5% | 0.08 | 15% | +0.03% (-0.11% to +0.17%) | Automation engineer | Automation Engineer | Automation engineer with experience in PLC pro |
| 196 | 141 | 11 | 14% | defense 78% | 0.24% | 2024-Q4 | 7% | 0.22 | 35% | -0.02% (-0.15% to +0.12%) | Senior Project Manager | Senior project manager | Scrum Master |
| 322 | 60 | 13 | 14% | defense 51% | 0.10% | 2024-Q4 | 3% | 0.62 | 32% | +0.07% (+0.01% to +0.12%) | System Design Engineer | Senior Electrical Engineer | R&D Senior Engineer |
| 172 | 210 | 23 | 14% | defense 94% | 0.46% | 2024-Q4 | 2% | 0.03 | 17% | +0.05% (-0.17% to +0.31%) | Production planner | Planner | Traffic planner |
| 326 | 216 | 20 | 13% | defense 100% | 0.33% | 2024-Q4 | 3% | 0.27 | 22% | +0.03% (-0.16% to +0.21%) | Network consultant | Solution Consultant | IT consultant |
| 55 | 56 | 12 | 12% | defense 68% | 0.18% | 2024-Q4 | 4% | 0.13 | 20% | +0.02% (-0.08% to +0.15%) | Operational buyer | Operational Buyer | Operational purchasers |
| 298 | 159 | 19 | 12% | defense 70% | 0.37% | 2024-Q3 | 1% | 0.04 | 17% | +0.22% (+0.08% to +0.36%) | Quality Engineer | Quality engineer | QA Engineer |
| 276 | 97 | 14 | 12% | energy security 74% | 0.21% | 2024-Q4 | 3% | 0.06 | 14% | +0.14% (+0.02% to +0.26%) | Automation technician | Automation electrician | Wind power technician |
| 284 | 110 | 11 | 10% | defense 52% | 0.20% | 2024-Q4 | 2% | 0.23 | 14% | +0.13% (-0.00% to +0.29%) | Product manager | Product Manager | Product Marketing Manager |
| 330 | 227 | 16 | 10% | defense 49% | 0.37% | 2024-Q4 | 4% | 0.15 | 23% | -0.07% (-0.22% to +0.08%) | Solution Architect | Senior IT architect | Solution architect |
| 285 | 715 | 79 | 10% | defense 63% | 1.33% | 2024-Q3 | 2% | 0.06 | 16% | -0.16% (-0.53% to +0.19%) | Technical project manager | IT Project Manager | Construction project manager |
| 121 | 69 | 12 | 9% | energy security 61% | 0.19% | 2025-Q1 | 6% | 0.11 | 23% | -0.08% (-0.19% to +0.01%) | Process operator | Process operators | process operators for our customer Fresenius Kabi |
| 70 | 159 | 10 | 9% | energy security 77% | 0.44% | 2024-Q4 | 6% | 0.10 | 25% | -0.13% (-0.46% to +0.14%) | PhD student in Machine Learning | Doctoral position in scenic design | Doctoral student in |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 203 | 907 | 10,450 | 1% | 97% | 98% |  | Do you want to see your salary increase in line with your performance Become part of Ef |
| 258 | 87 | 622 | 49% | 0% | 19% | Preliminary investigation manager for the Emergency Department, Stockholm City | Head (pro |
| 125 | 53 | 583 | 30% | 0% | 3% | Almia looking for a nurse | AnnSam is looking for nurses | Almia is looking for a nurse fo |
| 49 | 147 | 580 | 52% | 1% | 15% | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for babysitter in |
| 26 | 49 | 549 | 47% | 0% | 41% | nurse | Eye nurse | nurse for ward |
| 50 | 41 | 521 | 98% | 0% | 31% | Babysitter Nanny Bromma 1-2 times a year - 2007 Nannynu | Babysitting Nanny Östervåla 1 em |
| 215 | 135 | 317 | 32% | 2% | 12% | DHL Freight is looking for: Terminal worker | Terminal worker | DHL Freight is looking |
| 211 | 60 | 304 | 38% | 0% | 17% | Store employee (summer job), Willys | Store assistant (summer job), Willys Huddinge Heron  |
| 22 | 47 | 211 | 32% | 0% | 15% | Summer staff | summer staff | Servis staff in the summer |
| 208 | 107 | 169 | 56% | 0% | 25% | Shop assistant, temp, Stadium Outlet | Retailers, temps, Stadium Outlet | Shop assistant,  |
| 188 | 51 | 122 | 49% | 0% | 29% | shop assistants | flexible store sellers for extra | flexible shop assistants |
| 19 | 61 | 101 | 31% | 0% | 25% | Pharmacist | pharmacist | pharmacist - ApoEx |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4): 294. Share in the first 4 usable period(s) (2024-Q1, 2024-Q2, 2024-Q3, 2024-Q4) against the last 4 (2025-Q4, 2026-Q1, 2026-Q2, 2026-Q3), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (7 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 27. Clearly down: 35. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 0. Not clear: 232.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 131 | 19 | 87 | 0.07% (0.04% to 0.10%) | 0.42% (0.30% to 0.50%) | +30% | 0% | 11% | eligible |  | Unit manager | Assistance officer elderly care |
| 77 | 10 | 79 | 0.05% (0.02% to 0.08%) | 0.29% (0.22% to 0.35%) | +27% | 0% | 5% | eligible | Teacher in wood and metalwork | Woodwork teacher | Textile crafts teacher |
| 93 | 15 | 69 | 0.06% (0.03% to 0.09%) | 0.29% (0.21% to 0.40%) | +26% | 1% | 5% | eligible | Teachers go 4-6 | Teacher grades 4-6 | Teacher 4-6 |
| 117 | 8 | 29 | 0.03% (0.01% to 0.06%) | 0.15% (0.08% to 0.20%) | +23% | 0% | 4% | eligible | Active and fun extra job as a personal assistant | Do you enjoy working with chi |
| 85 | 16 | 72 | 0.07% (0.04% to 0.09%) | 0.28% (0.20% to 0.35%) | +23% | 0% | 17% | eligible | Special teacher for adapted elementary school | Special Teacher Noblaskolan | Te |
| 68 | 37 | 138 | 0.13% (0.08% to 0.17%) | 0.52% (0.43% to 0.62%) | +22% | 0% | 4% | eligible | Teacher in leisure center | Teacher in leisure homes | Teachers in recreation ce |
| 63 | 11 | 38 | 0.03% (0.01% to 0.05%) | 0.12% (0.07% to 0.18%) | +22% | 0% | 6% | eligible | Biomedical analyst | Biomedical Analyst | Legitimate biomedical analyst to me cl |
| 144 | 6 | 54 | 0.05% (0.00% to 0.12%) | 0.19% (0.13% to 0.27%) | +21% | 0% | 9% | eligible | Summer job as a personal assistant | Personal assistants for summer temporary wo |
| 119 | 9 | 34 | 0.03% (0.02% to 0.05%) | 0.13% (0.09% to 0.17%) | +21% | 0% | 4% | eligible | Support assistant | Support Assistant | Assistance officer |
| 92 | 32 | 107 | 0.11% (0.07% to 0.15%) | 0.41% (0.32% to 0.49%) | +21% | 0% | 9% | eligible | Mathematics teacher grades 7-9 | Teacher in Spanish grades 6-9 | teachers in MA/ |
| 150 | 31 | 198 | 0.17% (0.08% to 0.29%) | 0.62% (0.53% to 0.69%) | +20% | 1% | 3% | eligible | Summer worker | Summer job Shop assistant | Summer job as road drum inventor |
| 268 | 35 | 186 | 0.20% (0.12% to 0.30%) | 0.69% (0.52% to 0.88%) | +19% | 34% | 5% | eligible | Project manager IT for our Stockholm office |  | Ombudsman training - Trade Empl |
| 209 | 40 | 144 | 0.09% (0.04% to 0.14%) | 0.30% (0.17% to 0.46%) | +19% | 0% | 29% | eligible |  | Store employee, team fresh, Willys Malmö Emporia | Store employee, cashier/ch |
| 129 | 10 | 36 | 0.03% (0.01% to 0.06%) | 0.11% (0.07% to 0.17%) | +18% | 0% | 8% | eligible | Medical secretary | Medical Secretary | Medical secretary Affective reception |
| 66 | 14 | 50 | 0.05% (0.02% to 0.09%) | 0.16% (0.11% to 0.21%) | +18% | 0% | 9% | eligible | Research assistant | Assistant researcher in dementia diseases | Project assista |
| 49 | 32 | 91 | 0.10% (0.04% to 0.18%) | 0.31% (0.24% to 0.42%) | +18% | 0% | 52% | not eligible | baby sitting in täby 2-3 weeks/week 12.30-17.30 | NPF Babysitter looking for bab |
| 132 | 58 | 200 | 0.28% (0.18% to 0.39%) | 0.85% (0.72% to 0.97%) | +17% | 0% | 10% | eligible | Social secretary | Social Secretary | Social secretary financial assistance |
| 116 | 15 | 45 | 0.06% (0.03% to 0.10%) | 0.16% (0.12% to 0.22%) | +14% | 0% | 5% | eligible | Machine operator | Machine operators | Digging machine operator |
| 136 | 19 | 51 | 0.08% (0.04% to 0.11%) | 0.19% (0.13% to 0.27%) | +14% | 0% | 11% | eligible | Home cleaner - Hemfrid | Home Cleaner - Hemfrid | Home Cleaners - Hemfrid |
| 134 | 24 | 65 | 0.09% (0.06% to 0.14%) | 0.23% (0.15% to 0.34%) | +13% | 0% | 2% | eligible | Production employee | Industrial workers | Production worker |
| 86 | 14 | 36 | 0.05% (0.03% to 0.07%) | 0.12% (0.08% to 0.17%) | +13% | 1% | 6% | eligible | Teacher, Swedish, Swedish as Second Language, Ages 13 - 16 | teachers in Swedish |
| 11 | 21 | 51 | 0.07% (0.04% to 0.10%) | 0.17% (0.11% to 0.23%) | +13% | 0% | 3% | eligible | Personal assistant | Personal | Personal assistant with supervisor responsibilit |
| 224 | 44 | 129 | 0.17% (0.10% to 0.24%) | 0.38% (0.28% to 0.53%) | +13% | 0% | 4% | eligible | Tire technician for high season | Seasonal staff | Work extra with snow shovelin |
| 75 | 24 | 45 | 0.09% (0.06% to 0.13%) | 0.20% (0.13% to 0.26%) | +11% | 0% | 10% | eligible | Music teacher |  | Film about concerts on |
| 143 | 65 | 127 | 0.24% (0.18% to 0.32%) | 0.50% (0.42% to 0.58%) | +11% | 0% | 5% | eligible | Physiotherapist | Physiotherapist/Physical therapist | Physiotherapists |
| 146 | 56 | 284 | 0.59% (0.39% to 0.81%) | 1.18% (0.87% to 1.37%) | +11% | 0% | 3% | eligible | Summer substitute | Summer substitutes | Summer substitute nurse |
| 152 | 86 | 175 | 0.39% (0.27% to 0.53%) | 0.70% (0.61% to 0.82%) | +9% | 0% | 4% | eligible |  | Staff Assistants For Man in Hässelby Strand | Staff Assistant in Höllviken |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 59 | 61 | 17 | 0.31% (0.15% to 0.48%) | 0.02% (0.01% to 0.06%) | -30% | 8% | 6% | eligible | Degree project - Electromagnetic Compatibility (EMC) shielding efficiency of a h |
| 32 | 41 | 22 | 0.87% (0.59% to 1.19%) | 0.09% (0.05% to 0.12%) | -28% | 14% | 3% | not eligible | HVDC Valve site supervisor | Senior Project Lead Engineer HVDC | Project Lead En |
| 125 | 24 | 3 | 0.10% (0.04% to 0.16%) | 0.01% (0.00% to 0.03%) | -25% | 0% | 30% | not eligible | Almia looking for a nurse | AnnSam is looking for nurses | Almia is looking for  |
| 322 | 33 | 18 | 0.29% (0.15% to 0.44%) | 0.04% (0.02% to 0.07%) | -24% | 14% | 3% | eligible | System Design Engineer | Senior Electrical Engineer | R&D Senior Engineer |
| 29 | 33 | 5 | 0.08% (0.04% to 0.13%) | 0.01% (0.00% to 0.03%) | -23% | 3% | 6% | eligible | Retailers | Retailers cashiers/pre-sellers | Marketers |
| 255 | 30 | 10 | 0.15% (0.08% to 0.26%) | 0.03% (0.01% to 0.06%) | -22% | 0% | 6% | eligible | Work with customer service in sunny Cyprus | Swedish -speaking employees are sou |
| 145 | 25 | 15 | 0.19% (0.10% to 0.29%) | 0.03% (0.01% to 0.06%) | -22% | 0% | 4% | eligible | Application Engineer | Application specialist | Application Manager |
| 23 | 40 | 25 | 0.33% (0.20% to 0.48%) | 0.06% (0.03% to 0.12%) | -21% | 2% | 4% | eligible | Spontaneous application | Spontaneous application CGI Åre/Östersund | Spontaneou |
| 102 | 43 | 15 | 0.31% (0.19% to 0.47%) | 0.06% (0.03% to 0.10%) | -21% | 8% | 3% | eligible | Project Manager | PROJECT MANAGER | Project Interface Manager |
| 313 | 31 | 17 | 0.27% (0.16% to 0.38%) | 0.05% (0.03% to 0.09%) | -21% | 0% | 3% | eligible | Senior Frontend Developer | Senior Frontend Engineer | Frontend developer |
| 311 | 24 | 12 | 0.18% (0.09% to 0.30%) | 0.04% (0.02% to 0.07%) | -20% | 19% | 5% | eligible | C++ Developer | Senior C++ Developer | C/C++ developer |
| 124 | 17 | 20 | 0.24% (0.11% to 0.39%) | 0.05% (0.03% to 0.09%) | -20% | 0% | 12% | eligible | Engineering Manager | Cluster Engineering Manager | Engineering Manager - Contro |
| 239 | 45 | 33 | 0.38% (0.23% to 0.52%) | 0.09% (0.06% to 0.12%) | -19% | 4% | 2% | eligible | System developer | System Developer | System developer for growing IT consulting |
| 323 | 25 | 28 | 0.24% (0.11% to 0.41%) | 0.06% (0.04% to 0.10%) | -18% | 29% | 3% | eligible | Electronics engineer | Electronics Engineer | Electronics developer |
| 305 | 58 | 39 | 0.39% (0.25% to 0.52%) | 0.10% (0.06% to 0.17%) | -18% | 5% | 3% | eligible | Test Engineer | Test engineer | Tester |
| 257 | 44 | 28 | 0.22% (0.13% to 0.31%) | 0.06% (0.04% to 0.09%) | -17% | 0% | 3% | eligible | Norwegian-speaking customer service employee | Danish-speaking customer service  |
| 274 | 87 | 80 | 0.67% (0.48% to 0.86%) | 0.20% (0.14% to 0.31%) | -16% | 3% | 3% | eligible | Product developer | Product Developer | Product Designer |
| 183 | 23 | 12 | 0.09% (0.05% to 0.13%) | 0.03% (0.01% to 0.05%) | -16% | 0% | 4% | eligible | Account Manager | Account Managers | Advisory Public Account Manager |
| 228 | 28 | 15 | 0.14% (0.08% to 0.21%) | 0.04% (0.02% to 0.06%) | -16% | 1% | 5% | eligible | Field salesman | Field vendors | Striker (Field Salesman) - Red Bull |
| 309 | 39 | 33 | 0.25% (0.16% to 0.35%) | 0.08% (0.05% to 0.13%) | -16% | 0% | 2% | eligible | .Net Developer | Senior .NET Developer | .Net developer |
| 310 | 66 | 31 | 0.30% (0.22% to 0.38%) | 0.09% (0.07% to 0.14%) | -15% | 7% | 3% | eligible | Software Developer | Android Developer | Software developer |
| 17 | 59 | 59 | 0.53% (0.32% to 0.76%) | 0.19% (0.14% to 0.25%) | -14% | 0% | 23% | eligible | Pharmacy technician | Pharmacy Technician | Pharmacist/prescriptionist with exte |
| 312 | 47 | 36 | 0.29% (0.20% to 0.43%) | 0.10% (0.06% to 0.15%) | -14% | 5% | 4% | eligible | Senior Backend Developer | Backend Developer | Senior Backend Engineer |
| 276 | 45 | 35 | 0.37% (0.25% to 0.49%) | 0.13% (0.09% to 0.17%) | -14% | 12% | 3% | eligible | Automation technician | Automation electrician | Wind power technician |
| 186 | 50 | 33 | 0.27% (0.17% to 0.41%) | 0.10% (0.06% to 0.14%) | -13% | 24% | 5% | eligible | Mechanical Engineer | Mechanical engineer | Mechanic/Mechanical engineer |
| 326 | 91 | 85 | 0.74% (0.42% to 1.08%) | 0.28% (0.22% to 0.35%) | -13% | 13% | 3% | eligible | Network consultant | Solution Consultant | IT consultant |
| 278 | 126 | 118 | 0.79% (0.55% to 1.06%) | 0.32% (0.25% to 0.42%) | -12% | 2% | 5% | eligible | Accounting consultant | Junior Audit Consultants | Junior accountant |
| 298 | 75 | 55 | 0.44% (0.31% to 0.59%) | 0.19% (0.13% to 0.28%) | -12% | 12% | 1% | eligible | Quality Engineer | Quality engineer | QA Engineer |
| 213 | 52 | 41 | 0.37% (0.24% to 0.53%) | 0.16% (0.11% to 0.22%) | -11% | 3% | 2% | eligible | Technical salesperson | Technical Salesperson | Sales Engineer |
| 103 | 58 | 53 | 0.31% (0.22% to 0.43%) | 0.14% (0.09% to 0.20%) | -11% | 15% | 5% | eligible | Automation engineer | Automation Engineer | Automation engineer with experience  |
| 318 | 100 | 80 | 0.55% (0.39% to 0.73%) | 0.25% (0.18% to 0.35%) | -11% | 8% | 2% | eligible | Business Analyst | Data Analyst | IT Business Analyst |
| 90 | 50 | 39 | 0.30% (0.20% to 0.43%) | 0.14% (0.10% to 0.19%) | -10% | 2% | 7% | eligible | Customer receiver | Customer receivers | Spare parts employee |
| 315 | 78 | 83 | 0.47% (0.33% to 0.60%) | 0.22% (0.17% to 0.31%) | -10% | 23% | 3% | eligible | Electrical designer | Design Engineer | Electrical designer & automation enginee |
| 172 | 86 | 91 | 0.61% (0.42% to 0.83%) | 0.29% (0.23% to 0.38%) | -10% | 14% | 2% | eligible | Production planner | Planner | Traffic planner |
| 285 | 249 | 309 | 1.66% (1.42% to 1.91%) | 0.96% (0.83% to 1.10%) | -7% | 10% | 2% | eligible | Technical project manager | IT Project Manager | Construction project manager |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
