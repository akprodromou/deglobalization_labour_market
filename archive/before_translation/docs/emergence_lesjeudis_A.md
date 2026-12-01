# Cluster series: lesjeudis, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

22,468 postings after 1,501 duplicates; 163 clusters plus noise; 0 postings without a label. Noise holds 27.0% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 53 of 163.

## Coverage per quarter

| quarter | sampled days | calendar days | weighted postings (sampled days) | usable |
|---|---|---|---|---|
| 2024-Q3 | 49 | 51 | 12,309 | yes |
| 2024-Q4 | 92 | 92 | 12,432 | yes |
| 2025-Q1 | 49 | 90 | 6,188 | yes |
| 2025-Q2 | 44 | 91 | 6,804 | yes |
| 2025-Q3 | 52 | 92 | 7,462 | yes |
| 2025-Q4 | 57 | 92 | 2,610 | yes |
| 2026-Q1 | 55 | 90 | 7,614 | yes |

## Occupation Emergence Rate

| quarter | at or above threshold | newly crossing | at or above share threshold | newly crossing (share) | clearly above (interval C) | clearly new (below the line in every earlier quarter) | returning after a dip | clearly below now, clearly above earlier |
|---|---|---|---|---|---|---|---|---|
| 2024-Q3 | 24 | 0 | 138 | 0 | 6 | 0 | 0 | 0 |
| 2024-Q4 | 13 | 0 | 153 | 0 | 4 | 0 | 0 | 1 |
| 2025-Q1 | 20 | 0 | 121 | 0 | 5 | 0 | 0 | 1 |
| 2025-Q2 | 29 | 0 | 142 | 0 | 8 | 0 | 4 | 2 |
| 2025-Q3 | 18 | 3 | 140 | 0 | 6 | 0 | 0 | 5 |
| 2025-Q4 | 1 | 0 | 131 | 0 | 0 | 0 | 0 | 10 |
| 2026-Q1 | 13 | 2 | 136 | 0 | 6 | 0 | 3 | 6 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q3.** 5 of the 14 clusters that were clearly above the line earlier are wholly below it in 2025-Q3 (52 of 92 days sampled; clusters 24, 135, 145, 148, 159). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q4.** 10 of the 14 clusters that were clearly above the line earlier are wholly below it in 2025-Q4 (57 of 92 days sampled; clusters 24, 29, 30, 73, 104, 135, 145, 148, 156, 159). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2026-Q1.** 6 of the 14 clusters that were clearly above the line earlier are wholly below it in 2026-Q1 (55 of 90 days sampled; clusters 24, 30, 135, 145, 148, 159). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 79 | 719 | 2024-Q3 | 567 | 4.43% | 2024-Q3 | 24% | defense 91% | 4% | 0.32 | 20% | -0.73% (-1.56% to +0.64%) | Architecte Cloud | Data Architect | Architecte Infrastructure Cloud |
| 75 | 771 | 2025-Q2 | 525 | 3.73% | 2024-Q3 | 13% | defense 77% | 3% | 0.15 | 19% | -1.82% (-3.22% to -0.56%) | DevOps Engineer | DevOps engineer | Ingénieur DevOps |
| 148 | 218 | 2025-Q1 | 290 | 2.55% | 2024-Q4 | 12% | defense 88% | 6% | 0.21 | 1% | -2.49% (-3.90% to -1.37%) | Chef de Projet IT | Chef de projet IT | Chef de projet technique |
| 107 | 350 | 2025-Q2 | 283 | 2.01% | 2024-Q3 | 3% | defense 100% | 2% | 0.48 | 20% | +0.96% (+0.07% to +2.38%) | Digital Project Manager | Digital project manager | Digital Marketing Manager |
| 135 | 258 | 2025-Q1 | 272 | 2.39% | 2024-Q4 | 18% | defense 97% | 6% | 0.21 | 3% | -2.03% (-3.83% to -0.62%) | Responsable informatique | Responsable Informatique | Chargé de Data RH |
| 156 | 294 | 2025-Q2 | 244 | 1.73% | 2024-Q3 | 3% | defense 80% | 3% | 0.28 | 21% | -0.12% (-0.65% to +0.47%) | Consultant SAP | Expert SAP HR TIME | Consultant/e SAP - Business Line SAP |
| 24 | 230 | 2024-Q4 | 204 | 1.64% | 2024-Q3 | 0% | defense 100% | 7% | 0.17 | 6% | +1.20% (-1.00% to +2.81%) | Support Technician Level 2* | Technicien helpdesk N2 | Support Technician Level 2 |
| 152 | 212 | 2025-Q3 | 202 | 1.53% | 2025-Q2 | 2% | defense 83% | 3% | 0.11 | 31% | +0.77% (-0.03% to +1.94%) | QA Engineer | QA Tester | Functional tester |
| 161 | 164 | 2026-Q1 | 175 | 1.41% | 2025-Q2 | 1% | defense 100% | 11% | 0.68 | 33% | -0.17% (-0.55% to +0.10%) | Consultant(e) Senior Infrastructures et Solutions Data | Consultant(e) Data Advisory | Con |
| 46 | 116 | 2024-Q3 | 175 | 1.36% | 2024-Q3 | 13% | defense 100% | 8% | 0.19 | 24% | -0.19% (-0.36% to -0.02%) | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 61 | 78 | 2025-Q1 | 174 | 1.54% | 2025-Q1 | 6% | defense 100% | 5% | 0.07 | 9% | -1.15% (-2.09% to -0.44%) | Développeur Fullstack | Developpeur Fullstack | Développeur full stack |
| 73 | 184 | 2026-Q1 | 172 | 1.38% | 2024-Q3 | 5% | defense 95% | 2% | 0.09 | 30% | +0.83% (+0.21% to +1.67%) | C# Developer | Developer C# | .NET Developer |
| 145 | 139 | 2025-Q1 | 171 | 1.50% | 2024-Q4 | 40% | defense 91% | 15% | 0.19 | 1% | -1.87% (-2.66% to -1.31%) | Ingénieur Système | Ingénieur Systèmes | Ingénieur Intégration Systèmes |
| 162 | 104 | 2026-Q1 | 170 | 1.37% | 2026-Q1 | 9% | defense 90% | 24% | 0.70 | 44% | -0.11% (-0.30% to +0.03%) | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) senior formati |
| 104 | 172 | 2025-Q2 | 168 | 1.19% | 2024-Q3 | 58% | defense 90% | 8% | 0.19 | 20% | +0.70% (+0.28% to +1.28%) | Embedded Software Engineer | Embedded software engineer | Embedded electronic systems engi |
| 29 | 178 | 2024-Q3 | 164 | 1.28% | 2024-Q3 | 13% | defense 92% | 6% | 0.08 | 14% | +0.38% (-0.06% to +1.22%) | Systems and Network Administrator | System Administrator | Systems and Networks Administra |
| 144 | 92 | 2025-Q1 | 162 | 1.42% | 2025-Q1 | 36% | defense 97% | 11% | 0.15 | 3% | -0.38% (-1.81% to +0.88%) | Développeur C++ | Stage - Développeur/se JAVA API Rest - Edition de logiciels | Stage - In |
| 39 | 222 | 2025-Q2 | 159 | 1.13% | 2024-Q3 | 9% | defense 96% | 10% | 0.31 | 14% | -0.58% (-1.06% to +0.13%) | Business Analyst IT | IT Business Analyst | Business Analyst - Services Publics |
| 105 | 145 | 2024-Q3 | 157 | 1.23% | 2024-Q3 | 18% | defense 99% | 7% | 0.15 | 25% | +1.00% (+0.36% to +1.92%) | Linux System Engineer | Embedded Linux development engineer office study | Linux Systems E |
| 77 | 136 | 2024-Q3 | 152 | 1.19% | 2024-Q3 | 13% | defense 51% | 4% | 0.30 | 24% | +0.56% (-0.04% to +1.29%) | Cloud Engineer | Cloud engineer | Data Engineer Cloud |
| 12 | 170 | 2025-Q2 | 151 | 1.07% | 2025-Q2 | 5% | defense 100% | 6% | 0.19 | 17% | +0.25% (-0.34% to +0.61%) | Data Engineer | Data Engineer DBT | Data Engineer Snowflake |
| 10 | 183 | 2025-Q3 | 145 | 1.10% | 2025-Q3 | 6% | defense 100% | 8% | 0.39 | 28% | +0.07% (-0.50% to +0.58%) | Proxy Product Owner | Product Owner IAM | Product Owner SI Infrastructures |
| 30 | 214 | 2024-Q4 | 145 | 1.17% | 2024-Q3 | 1% | defense 100% | 19% | 0.27 | 13% | +0.05% (-0.51% to +0.45%) | Product Designer | UX Designer | Product Designer Senior |
| 53 | 189 | 2024-Q3 | 142 | 1.10% | 2024-Q3 | 7% | defense 78% | 4% | 0.24 | 14% | -0.29% (-0.64% to -0.03%) | Tech Lead | Tech Lead informatique | Tech lead |
| 159 | 129 | 2025-Q2 | 141 | 1.00% | 2025-Q2 | 39% | defense 91% | 8% | 0.34 | 16% | +0.88% (+0.45% to +1.36%) | Cybersecurity engineer | Cybersecurity Engineer | Network security engineer - Cybersecurit |
| 0 | 100 | 2024-Q3 | 139 | 1.09% | 2024-Q3 | 6% | defense 100% | 7% | 0.12 | 13% | +0.13% (-0.21% to +0.45%) | Scrum Master | Scrum master | SCRUM MASTER |
| 95 | 133 | 2024-Q3 | 138 | 1.08% | 2024-Q3 | 26% | defense 75% | 4% | 0.12 | 15% | +0.50% (+0.01% to +1.34%) | C++ Developer | Developer C ++ | C ++ developer |
| 36 | 148 | 2025-Q1 | 138 | 1.21% | 2025-Q1 | 4% | defense 100% | 15% | 0.22 | 12% | +0.23% (-1.42% to +1.53%) | Technicien support de proximité en informatique | Technicien Support Utilisateur | VIP Sup |
| 87 | 211 | 2025-Q3 | 136 | 1.03% | 2024-Q3 | 3% | defense 86% | 4% | 0.39 | 19% | +0.62% (-0.08% to +1.49%) | Lead developer back-end - Java | Back-End Java Developer | Backend Developer |
| 35 | 140 | 2025-Q1 | 136 | 1.20% | 2024-Q4 | 5% | defense 85% | 3% | 0.08 | 4% | -0.43% (-1.61% to +0.56%) | Technicien support helpdesk en informatique | Technicien support IT | Technicien IT |
| 124 | 163 | 2024-Q3 | 133 | 1.04% | 2024-Q3 | 53% | defense 88% | 6% | 0.13 | 18% | +0.31% (-0.29% to +1.13%) | Electronics Engineer | Electronic Methods Engineer | Electronic Quality Engineer |
| 40 | 182 | 2025-Q3 | 127 | 0.96% | 2025-Q2 | 3% | defense 93% | 3% | 0.40 | 23% | +0.23% (-0.15% to +0.51%) | Data analyst | Business Data Analyst | Business Analyst (Data) |
| 86 | 132 | 2025-Q1 | 127 | 1.12% | 2025-Q1 | 4% | defense 75% | 4% | 0.56 | 19% | -0.34% (-1.08% to +0.27%) | Senior Backend Engineer | Front-End Engineer | Backend Engineer |
| 49 | 138 | 2026-Q1 | 121 | 0.97% | 2024-Q3 | 4% | defense 100% | 9% | 0.17 | 29% | +0.24% (-0.05% to +0.75%) | IT Technician | Systems and Networks Technician | Computer network technician |
| 102 | 122 | 2025-Q2 | 120 | 0.85% | 2025-Q2 | 54% | defense 99% | 7% | 0.28 | 21% | +0.47% (+0.12% to +1.06%) | Software validation engineer | Ingénieur validation software | Validation engineer test be |
| 122 | 112 | 2025-Q2 | 120 | 0.85% | 2025-Q2 | 26% | defense 90% | 4% | 0.21 | 12% | +0.61% (-0.10% to +1.91%) | Project manager | Project Manager | Project manager if |
| 127 | 89 | 2024-Q3 | 119 | 0.93% | 2024-Q3 | 20% | defense 96% | 6% | 0.33 | 9% | -0.04% (-0.27% to +0.34%) | Technical project manager | Technical Program Manager | Technical Account Manager |
| 119 | 107 | 2024-Q3 | 118 | 0.92% | 2024-Q3 | 42% | defense 85% | 4% | 0.29 | 18% | -0.03% (-0.07% to +0.00%) | Systems Engineer | System Engineer | System engineer |
| 5 | 64 | 2024-Q3 | 117 | 0.91% | 2024-Q3 | 2% | defense 100% | 5% | 0.13 | 25% | +0.46% (-0.02% to +1.32%) | Java Developer | Freelance Java Developer | Fixed Income eTrading Rates Distribution Java  |
| 83 | 94 | 2025-Q2 | 114 | 0.81% | 2025-Q2 | 2% | defense 100% | 5% | 0.12 | 20% | +1.14% (+0.33% to +2.49%) | Java Angular Developer | Angular Developer | Senior Developer - .NET - .NET Core - Angular |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| - | | none | | | | | |

## Returning after a dip (not counted as new)

Clearly above the line now and wholly below it in the previous quarter, but clearly above it in an earlier quarter, or with an interval that reaches the line there: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 152 | 212 | returns 2025-Q2; interval C reaches the line in 2024-Q3 | 2% | 3% | 0% | eligible | QA Engineer | QA Tester | Functional tester |
| 73 | 184 | returns 2025-Q2; interval C reaches the line in 2024-Q3 | 5% | 2% | 0% | eligible | C# Developer | Developer C# | .NET Developer |
| 104 | 172 | returns 2025-Q2; interval C reaches the line in 2024-Q3 | 58% | 8% | 0% | eligible | Embedded Software Engineer | Embedded software engineer | Embedded electronic systems engi |
| 159 | 129 | returns 2025-Q2; interval C reaches the line in 2024-Q3 | 39% | 8% | 0% | eligible | Cybersecurity engineer | Cybersecurity Engineer | Network security engineer - Cybersecurit |
| 156 | 294 | returns 2026-Q1; clearly above earlier in 2024-Q3, 2025-Q2, 2025-Q3; interval C reaches the line in 2024-Q4, 2025-Q1 | 3% | 3% | 0% | eligible | Consultant SAP | Expert SAP HR TIME | Consultant/e SAP - Business Line SAP |
| 161 | 164 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2025-Q2, 2025-Q3 | 1% | 11% | 0% | eligible | Consultant(e) Senior Infrastructures et Solutions Data | Consultant(e) Data Advisory | Con |

## Largest rise in share, first usable period (2024-Q3) to last (2026-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 162 | 104 | 0.32% (0.10% to 0.72%) | 1.37% (0.59% to 2.01%) | no | 9% | 24% | 0% | eligible | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) seni |
| 161 | 164 | 0.67% (0.25% to 1.02%) | 1.41% (0.81% to 1.93%) | no | 1% | 11% | 0% | eligible | Consultant(e) Senior Infrastructures et Solutions Data | Consultant(e) Data Advi |
| 152 | 212 | 0.61% (0.43% to 0.88%) | 1.29% (0.72% to 1.72%) | no | 2% | 3% | 0% | eligible | QA Engineer | QA Tester | Functional tester |
| 130 | 136 | 0.16% (0.02% to 0.40%) | 0.68% (0.31% to 1.22%) | no | 5% | 4% | 0% | eligible | Data Manager | Manager Data (H-F) | Data Quality Manager |
| 73 | 184 | 0.86% (0.55% to 1.20%) | 1.38% (1.05% to 1.71%) | no | 5% | 2% | 0% | eligible | C# Developer | Developer C# | .NET Developer |
| 72 | 126 | 0.44% (0.12% to 0.97%) | 0.91% (0.45% to 1.40%) | no | 3% | 40% | 0% | not eligible | Internship - Java / Cobol Developer - Financial Services | Java Developer - Fina |
| 89 | 91 | 0.18% (0.09% to 0.38%) | 0.64% (0.22% to 0.92%) | no | 6% | 5% | 0% | not eligible | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 78 | 41 | 0.06% (0.00% to 0.14%) | 0.45% (0.19% to 0.63%) | yes | 0% | 17% | 0% | not eligible | Consultant Infrastructure Microsoft | Administrateur Office 365 | Ingénieur Offi |
| 67 | 72 | 0.11% (0.01% to 0.24%) | 0.49% (0.07% to 0.97%) | no | 2% | 8% | 0% | not eligible | Senior Fullstack Engineer | Lead Software Engineer Fullstack | Architecte Fullst |
| 13 | 106 | 0.24% (0.06% to 0.39%) | 0.62% (0.28% to 0.92%) | no | 28% | 34% | 0% | not eligible | Consultant(e) - SAP - Aeroline | Chef(fe) de projet - Aeroline | Architect - Clo |
| 21 | 90 | 0.31% (0.08% to 0.75%) | 0.67% (0.45% to 1.03%) | no | 92% | 20% | 0% | not eligible | IVVQ Engineer | IVVQ engineer | Ingénieur IVVQ |
| 15 | 47 | 0.06% (0.01% to 0.15%) | 0.42% (0.09% to 0.69%) | no | 6% | 19% | 0% | not eligible | Product Owner | Product Owner RPA | Product Owner All About My Water App |
| 60 | 46 | 0.06% (0.01% to 0.14%) | 0.41% (0.14% to 0.72%) | yes | 0% | 17% | 0% | not eligible | Tech lead Java / Angular / Craft | Tech Lead Java Angular | Tech Lead - Full sta |
| 10 | 183 | 0.70% (0.49% to 0.81%) | 1.04% (0.66% to 1.78%) | no | 6% | 8% | 0% | eligible | Proxy Product Owner | Product Owner IAM | Product Owner SI Infrastructures |
| 103 | 135 | 0.40% (0.16% to 0.77%) | 0.74% (0.42% to 1.04%) | no | 16% | 7% | 0% | not eligible | Adjoint Coordinateur Technique pour notre Data Center | IT Operations Manager |  |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 21 | 90 | 82 | 92% | defense 100% | 0.67% |  | 20% | 0.45 | 26% | -0.03% (-0.31% to +0.22%) | IVVQ Engineer | IVVQ engineer | Ingénieur IVVQ |
| 146 | 126 | 85 | 62% | defense 92% | 0.97% | 2024-Q4 | 17% | 0.09 | 5% | -0.54% (-1.46% to +0.19%) | Ingénieur en électronique de puissance | Ingénieur Qualité éléctronique | Ingénieur concep |
| 104 | 172 | 94 | 58% | defense 90% | 1.19% | 2024-Q3 | 8% | 0.19 | 20% | +0.70% (+0.28% to +1.28%) | Embedded Software Engineer | Embedded software engineer | Embedded electronic systems engi |
| 113 | 100 | 59 | 56% | defense 100% | 0.71% |  | 5% | 0.33 | 23% | +0.35% (+0.01% to +0.86%) | Engineering Manager | Ingénieur Responsable Produit Série électronique | Series Product Ma |
| 102 | 122 | 60 | 54% | defense 99% | 0.85% | 2025-Q2 | 7% | 0.28 | 21% | +0.47% (+0.12% to +1.06%) | Software validation engineer | Ingénieur validation software | Validation engineer test be |
| 124 | 163 | 89 | 53% | defense 88% | 1.04% | 2024-Q3 | 6% | 0.13 | 18% | +0.31% (-0.29% to +1.13%) | Electronics Engineer | Electronic Methods Engineer | Electronic Quality Engineer |
| 142 | 65 | 38 | 50% | defense 84% | 0.69% |  | 12% | 0.11 | 17% | +0.12% (-0.02% to +0.38%) | Mechanical development engineer | Mechanical engineer | General Installation Designer |
| 119 | 107 | 45 | 42% | defense 85% | 0.92% | 2024-Q3 | 4% | 0.29 | 18% | -0.03% (-0.07% to +0.00%) | Systems Engineer | System Engineer | System engineer |
| 9 | 98 | 41 | 42% | defense 99% | 0.49% |  | 12% | 0.35 | 10% | +0.23% (-0.11% to +0.54%) | PMO | Project Management Officer | PMO IT |
| 145 | 139 | 58 | 40% | defense 91% | 1.50% | 2024-Q4 | 15% | 0.19 | 1% | -1.87% (-2.66% to -1.31%) | Ingénieur Système | Ingénieur Systèmes | Ingénieur Intégration Systèmes |
| 159 | 129 | 44 | 39% | defense 91% | 1.00% | 2025-Q2 | 8% | 0.34 | 16% | +0.88% (+0.45% to +1.36%) | Cybersecurity engineer | Cybersecurity Engineer | Network security engineer - Cybersecurit |
| 144 | 92 | 35 | 36% | defense 97% | 1.42% | 2025-Q1 | 11% | 0.15 | 3% | -0.38% (-1.81% to +0.88%) | Développeur C++ | Stage - Développeur/se JAVA API Rest - Edition de logiciels | Stage - In |
| 133 | 75 | 25 | 34% | defense 91% | 0.95% | 2025-Q1 | 15% | 0.37 | 4% | -0.79% (-1.50% to -0.28%) | Pentester expérimenté - Cybersécurité | Architecte Transverse - Cybersécurité | Architecte |
| 150 | 47 | 15 | 33% | defense 55% | 0.46% |  | 6% | 0.30 | 38% | +0.03% (-0.10% to +0.26%) | Consultant GRC | GRC Consultant - Cybersecurity | IS Security Consultant - GRC - Cybersecu |
| 93 | 83 | 25 | 30% | defense 85% | 0.55% |  | 8% | 0.08 | 12% | +0.43% (-0.17% to +1.60%) | Production Integrator Application Systems | Application integrator | Web Integrator |
| 117 | 52 | 17 | 29% | defense 82% | 0.35% |  | 8% | 0.19 | 27% | -0.09% (-0.20% to -0.02%) | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 95 | 133 | 38 | 26% | defense 75% | 1.08% | 2024-Q3 | 4% | 0.12 | 15% | +0.50% (+0.01% to +1.34%) | C++ Developer | Developer C ++ | C ++ developer |
| 122 | 112 | 33 | 26% | defense 90% | 0.85% | 2025-Q2 | 4% | 0.21 | 12% | +0.61% (-0.10% to +1.91%) | Project manager | Project Manager | Project manager if |
| 138 | 57 | 16 | 24% | defense 76% | 0.34% |  | 5% | 0.61 | 19% | -0.09% (-0.34% to +0.26%) | CYBERSECURITY PROJECT MANAGER | Cybersecurity Manager | Project Manager Cyber |
| 110 | 57 | 12 | 24% | defense 100% | 0.52% |  | 9% | 0.15 | 2% | -0.32% (-0.65% to -0.04%) | Ingénieur système Linux | Ingénieur développement Linux embarqué bureau étude | Ingénieur  |
| 136 | 84 | 19 | 24% | defense 57% | 0.76% | 2025-Q3 | 2% | 0.28 | 17% | +0.42% (+0.07% to +1.16%) | Head of the IT project | Chief the project IT | Head of the BI/Data project |
| 79 | 719 | 162 | 24% | defense 91% | 4.43% | 2024-Q3 | 4% | 0.32 | 20% | -0.73% (-1.56% to +0.64%) | Architecte Cloud | Data Architect | Architecte Infrastructure Cloud |
| 127 | 89 | 22 | 20% | defense 96% | 0.93% | 2024-Q3 | 6% | 0.33 | 9% | -0.04% (-0.27% to +0.34%) | Technical project manager | Technical Program Manager | Technical Account Manager |
| 101 | 69 | 16 | 20% | defense 97% | 0.68% |  | 3% | 0.14 | 22% | +0.47% (-0.01% to +1.09%) | Software Development Engineer | Software Developer | Software development engineer |
| 149 | 57 | 13 | 20% | defense 53% | 0.61% |  | 9% | 0.33 | 24% | +0.34% (+0.00% to +0.73%) | IAM Cybersecurity Consultant | Cybersecurity Consultant | Senior Detection and Response Co |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 71 | 51 | 172 | 35% | 0% | 0% | Alternation - Developer (SE) Java - Public Services | Alternation - IT recruitment/e - Lyo |
| 72 | 126 | 113 | 40% | 0% | 25% | Internship - Java / Cobol Developer - Financial Services | Java Developer - Financial Serv |
| 13 | 106 | 105 | 34% | 0% | 20% | Consultant(e) - SAP - Aeroline | Chef(fe) de projet - Aeroline | Architect - Cloud - Aerol |
| 143 | 67 | 105 | 36% | 0% | 5% | Chef.fe de projet delivery - Défense & Sécurité | Architecte / Directeur Technique Lutte a |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2): 163. Share in the first 3 usable period(s) (2024-Q3, 2024-Q4, 2025-Q1) against the last 3 (2025-Q3, 2025-Q4, 2026-Q1), each pooled over its periods; the rate is the compound growth per period between the two windows (4 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 12. Clearly down: 19. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 2. Not clear: 130.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 88 | 14 | 29 | 0.10% (0.04% to 0.17%) | 0.37% (0.23% to 0.54%) | +40% | 4% | 6% | not eligible | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 15 | 20 | 24 | 0.11% (0.05% to 0.18%) | 0.37% (0.19% to 0.54%) | +37% | 6% | 19% | not eligible | Product Owner | Product Owner RPA | Product Owner All About My Water App |
| 67 | 19 | 34 | 0.12% (0.06% to 0.20%) | 0.42% (0.23% to 0.66%) | +37% | 2% | 8% | not eligible | Senior Fullstack Engineer | Lead Software Engineer Fullstack | Architecte Fullst |
| 152 | 55 | 118 | 0.48% (0.33% to 0.63%) | 1.49% (1.17% to 1.79%) | +33% | 2% | 3% | eligible | QA Engineer | QA Tester | Functional tester |
| 8 | 21 | 30 | 0.12% (0.06% to 0.19%) | 0.37% (0.23% to 0.54%) | +32% | 0% | 8% | not eligible | Product Owner Data | Data Product Owner | Product Owner DATA QUALITY |
| 28 | 12 | 22 | 0.09% (0.04% to 0.13%) | 0.27% (0.15% to 0.38%) | +32% | 14% | 8% | not eligible | Linux System Administrator | DevOps Linux Administrator | Linux Systems Administ |
| 89 | 30 | 42 | 0.21% (0.13% to 0.32%) | 0.58% (0.38% to 0.77%) | +28% | 6% | 5% | not eligible | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 101 | 20 | 30 | 0.13% (0.08% to 0.20%) | 0.36% (0.20% to 0.57%) | +28% | 20% | 3% | not eligible | Software Development Engineer | Software Developer | Software development engine |
| 115 | 29 | 39 | 0.22% (0.10% to 0.35%) | 0.56% (0.39% to 0.76%) | +26% | 6% | 6% | eligible | Data Project Manager | Data project manager | Data Migration Project Manager - T |
| 73 | 60 | 93 | 0.50% (0.28% to 0.70%) | 1.20% (1.00% to 1.42%) | +24% | 5% | 2% | eligible | C# Developer | Developer C# | .NET Developer |
| 104 | 61 | 72 | 0.48% (0.27% to 0.66%) | 0.96% (0.67% to 1.33%) | +19% | 58% | 8% | eligible | Embedded Software Engineer | Embedded software engineer | Embedded electronic sy |
| 10 | 88 | 86 | 0.61% (0.51% to 0.70%) | 1.10% (0.79% to 1.45%) | +16% | 6% | 8% | eligible | Proxy Product Owner | Product Owner IAM | Product Owner SI Infrastructures |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 153 | 63 | 1 | 0.42% (0.24% to 0.64%) | 0.01% (0.00% to 0.02%) | -66% | 12% | 3% | eligible | Ingénieur Réseau | Technicien Systèmes et Réseaux | Ingénieur Systèmes et Réseau |
| 1 | 42 | 1 | 0.25% (0.12% to 0.38%) | 0.01% (0.00% to 0.02%) | -61% | 6% | 14% | not eligible | Versatile Hairdresser | Experienced versatile hairdresser | Versatile digital pr |
| 81 | 39 | 1 | 0.22% (0.12% to 0.33%) | 0.01% (0.00% to 0.02%) | -60% | 6% | 8% | not eligible | Développeur Front-End | DEVELOPPEUR FRONT/MOBILE | Développeur Front End |
| 148 | 211 | 5 | 1.22% (0.69% to 1.95%) | 0.06% (0.00% to 0.12%) | -54% | 12% | 6% | eligible | Chef de Projet IT | Chef de projet IT | Chef de projet technique |
| 154 | 75 | 2 | 0.48% (0.26% to 0.78%) | 0.02% (0.00% to 0.06%) | -54% | 17% | 6% | not eligible | Administrateur Systèmes et Réseaux | Administrateur Infrastructures: Systèmes et |
| 84 | 49 | 1 | 0.34% (0.17% to 0.54%) | 0.02% (0.00% to 0.05%) | -53% | 0% | 10% | not eligible | Développeur C# | Développeur C# .NET | Développeur C#.NET |
| 144 | 89 | 2 | 0.59% (0.28% to 1.00%) | 0.03% (0.00% to 0.12%) | -51% | 36% | 11% | eligible | Développeur C++ | Stage - Développeur/se JAVA API Rest - Edition de logiciels |  |
| 145 | 133 | 4 | 0.85% (0.45% to 1.40%) | 0.05% (0.00% to 0.13%) | -51% | 40% | 15% | eligible | Ingénieur Système | Ingénieur Systèmes | Ingénieur Intégration Systèmes |
| 6 | 59 | 2 | 0.34% (0.17% to 0.56%) | 0.02% (0.00% to 0.06%) | -49% | 0% | 10% | not eligible | Technico-commercial | Commercial BtoB | Technico-commercial Sédentaire |
| 133 | 67 | 5 | 0.38% (0.17% to 0.68%) | 0.05% (0.01% to 0.12%) | -40% | 34% | 15% | eligible | Pentester expérimenté - Cybersécurité | Architecte Transverse - Cybersécurité |  |
| 110 | 50 | 5 | 0.28% (0.16% to 0.43%) | 0.04% (0.01% to 0.09%) | -39% | 24% | 9% | not eligible | Ingénieur système Linux | Ingénieur développement Linux embarqué bureau étude |  |
| 135 | 228 | 18 | 1.45% (0.88% to 2.28%) | 0.23% (0.13% to 0.32%) | -37% | 18% | 6% | eligible | Responsable informatique | Responsable Informatique | Chargé de Data RH |
| 85 | 49 | 5 | 0.30% (0.17% to 0.47%) | 0.05% (0.01% to 0.12%) | -36% | 2% | 9% | not eligible | Développeur .NET | Ingéveloppement WEB | Concepteur Développeur Java/Angular |
| 18 | 103 | 8 | 0.74% (0.49% to 0.97%) | 0.12% (0.05% to 0.20%) | -36% | 8% | 7% | eligible | Coiffeur(se) | Supplier | Server/s |
| 143 | 56 | 7 | 0.29% (0.14% to 0.55%) | 0.05% (0.02% to 0.12%) | -36% | 91% | 36% | not eligible | Chef.fe de projet delivery - Défense & Sécurité | Architecte / Directeur Techniq |
| 7 | 67 | 6 | 0.43% (0.31% to 0.57%) | 0.08% (0.02% to 0.16%) | -35% | 0% | 5% | not eligible | Technicien Helpdesk | Technicien helpdesk | Technicien Helpdesk Réseau |
| 24 | 187 | 27 | 1.32% (0.88% to 1.87%) | 0.27% (0.13% to 0.44%) | -33% | 0% | 7% | eligible | Support Technician Level 2* | Technicien helpdesk N2 | Support Technician Level  |
| 151 | 54 | 6 | 0.35% (0.18% to 0.57%) | 0.08% (0.02% to 0.15%) | -31% | 9% | 10% | not eligible | Testeur QA | Ingénieur QA | Testeur Automaticien |
| 35 | 117 | 14 | 0.69% (0.47% to 1.01%) | 0.16% (0.08% to 0.24%) | -31% | 5% | 3% | eligible | Technicien support helpdesk en informatique | Technicien support IT | Technicien |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
