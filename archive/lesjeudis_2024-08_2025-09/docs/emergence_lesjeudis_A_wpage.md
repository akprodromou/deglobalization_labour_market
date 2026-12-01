# Cluster series: lesjeudis, input A

**Weights transformed (page, cut at percentile 95).** Read the shares and their intervals as a sensitivity check of the inverse-probability weights. The transformed weights are rescaled to the same board total as the inverse-probability weights, so counts and the threshold are in comparable units overall; but the per-day totals change, so read counts as approximate and compare shares and verdicts.

18,625 postings after 1,329 duplicates; 144 clusters plus noise; 0 postings without a label. Noise holds 30.9% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 53 of 144.

## Coverage per quarter

| quarter | sampled days | calendar days | weighted postings (sampled days) | usable |
|---|---|---|---|---|
| 2024-Q3 | 49 | 51 | 12,309 | yes |
| 2024-Q4 | 92 | 92 | 12,432 | yes |
| 2025-Q1 | 49 | 90 | 6,188 | yes |
| 2025-Q2 | 44 | 91 | 6,804 | yes |
| 2025-Q3 | 52 | 92 | 7,462 | yes |

## Occupation Emergence Rate

| quarter | at or above threshold | newly crossing | at or above share threshold | newly crossing (share) | clearly above (interval C) | clearly new (below the line in every earlier quarter) | returning after a dip | clearly below now, clearly above earlier |
|---|---|---|---|---|---|---|---|---|
| 2024-Q3 | 25 | 0 | 124 | 0 | 9 | 0 | 0 | 0 |
| 2024-Q4 | 14 | 0 | 135 | 0 | 6 | 0 | 0 | 0 |
| 2025-Q1 | 23 | 0 | 118 | 0 | 4 | 0 | 0 | 4 |
| 2025-Q2 | 25 | 0 | 130 | 0 | 8 | 0 | 4 | 5 |
| 2025-Q3 | 18 | 3 | 127 | 0 | 7 | 0 | 0 | 4 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q1.** 4 of the 12 clusters that were clearly above the line earlier are wholly below it in 2025-Q1 (49 of 90 days sampled; clusters 41, 44, 69, 75). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q2.** 5 of the 13 clusters that were clearly above the line earlier are wholly below it in 2025-Q2 (44 of 91 days sampled; clusters 10, 44, 46, 116, 137). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 119 | 420 | 2025-Q2 | 430 | 3.06% | 2024-Q3 | 3% | defense 79% | 3% | 0.22 | 1% | +1.05% (-0.07% to +3.11%) | Consultant SAP | Expert SAP HR TIME | Consultant/e SAP - Business Line SAP |
| 3 | 280 | 2025-Q3 | 393 | 2.98% | 2024-Q3 | 3% | defense 94% | 8% | 0.31 | 0% | +0.43% (-0.40% to +1.22%) | Product Owner | Product Owner Data | Data Product Owner |
| 116 | 236 | 2025-Q1 | 351 | 3.09% | 2024-Q4 | 13% | defense 83% | 5% | 0.22 | 1% | -2.50% (-4.05% to -1.22%) | Chef de Projet IT | Chef de projet IT | Chef de projet technique |
| 75 | 188 | 2024-Q3 | 310 | 2.42% | 2024-Q3 | 6% | defense 100% | 3% | 0.08 | 0% | +1.22% (+0.19% to +3.05%) | Java Developer | Confirmed developer | Experienced Java Developer |
| 46 | 204 | 2025-Q1 | 301 | 2.65% | 2024-Q4 | 10% | defense 65% | 8% | 0.12 | 0% | -1.67% (-3.09% to -0.56%) | Ingénieur DevOps | Ingénieur Devops | Ingénieur(e) DevOps |
| 96 | 286 | 2025-Q2 | 300 | 2.13% | 2024-Q3 | 3% | defense 100% | 2% | 0.46 | 0% | +1.34% (+0.28% to +2.85%) | Digital project manager | Digital Project Manager | Digital marketing manager |
| 137 | 230 | 2024-Q4 | 239 | 1.92% | 2024-Q4 | 50% | defense 94% | 9% | 0.09 | 0% | -2.15% (-3.36% to -1.16%) | Ingénieur Système | Ingénieur Systèmes | Ingénieur Qualité éléctronique |
| 50 | 275 | 2025-Q2 | 232 | 1.65% | 2024-Q3 | 6% | defense 82% | 2% | 0.29 | 0% | -0.66% (-1.26% to -0.20%) | Tech Lead | Tech Lead Data Engineer | Tech Lead informatique |
| 130 | 199 | 2024-Q3 | 223 | 1.74% | 2024-Q3 | 50% | defense 81% | 7% | 0.11 | 0% | +0.46% (-0.35% to +1.77%) | Electronics Engineer | Electronic Methods Engineer | General Installation Designer |
| 41 | 204 | 2024-Q3 | 218 | 1.70% | 2024-Q3 | 14% | defense 94% | 4% | 0.07 | 0% | +0.49% (+0.03% to +1.75%) | Systems and Network Administrator | Linux System Administrator | System Administrator |
| 55 | 231 | 2024-Q4 | 214 | 1.72% | 2024-Q3 | 0% | defense 100% | 12% | 0.32 | 0% | -0.31% (-1.02% to +0.25%) | Product Designer | UX RESEARCHER | UX Designer |
| 139 | 201 | 2025-Q2 | 207 | 1.47% | 2024-Q3 | 33% | defense 87% | 4% | 0.31 | 1% | +0.89% (+0.41% to +1.77%) | Cybersecurity engineer | Network and Security Engineer | Security and Network Engineer |
| 44 | 89 | 2024-Q3 | 185 | 1.45% | 2024-Q3 | 12% | defense 100% | 10% | 0.18 | 0% | -0.17% (-0.36% to +0.00%) | Permanent contract - ERP finance and data project manager | Management Controller | Manage |
| 57 | 102 | 2024-Q3 | 179 | 1.40% | 2024-Q3 | 14% | defense 80% | 4% | 0.19 | 0% | +0.01% (-0.32% to +0.49%) | DevOps Engineer | Engineer DevOps | DevOps / Automation Engineer |
| 10 | 187 | 2024-Q4 | 179 | 1.44% | 2024-Q4 | 1% | defense 100% | 4% | 0.19 | 0% | +0.95% (-1.06% to +2.74%) | Technicien support Niveau 1* | Technicien Helpdesk N2 | Support Technician Level 1* |
| 136 | 140 | 2024-Q4 | 173 | 1.39% | 2024-Q4 | 22% | defense 97% | 7% | 0.24 | 0% | -1.44% (-2.42% to -0.65%) | Responsable informatique | Responsable Informatique | Responsable production d'urbanisme |
| 40 | 69 | 2025-Q1 | 171 | 1.50% | 2025-Q1 | 6% | defense 100% | 6% | 0.07 | 0% | -1.10% (-2.08% to -0.35%) | Développeur Fullstack | Developpeur Fullstack | Développeur full stack |
| 69 | 129 | 2024-Q3 | 171 | 1.33% | 2024-Q3 | 28% | defense 85% | 4% | 0.13 | 0% | +0.50% (+0.05% to +1.31%) | C++ Developer | Embedded C/C++ Developer | Developer C ++ |
| 68 | 141 | 2025-Q2 | 170 | 1.21% | 2024-Q3 | 60% | defense 92% | 11% | 0.18 | 0% | +0.50% (+0.13% to +0.91%) | Embedded Software Engineer | Embedded software engineer | Aeronautical Embedded Software E |
| 142 | 148 | 2025-Q3 | 168 | 1.27% | 2025-Q2 | 4% | defense 100% | 3% | 0.11 | 1% | +0.68% (-0.08% to +1.73%) | QA Engineer | QA Tester | Tester |
| 63 | 106 | 2024-Q3 | 155 | 1.21% | 2024-Q3 | 17% | defense 98% | 7% | 0.15 | 3% | +0.91% (+0.18% to +1.85%) | Linux System Engineer | Linux & network engineer | Embedded Linux development engineer off |
| 124 | 141 | 2025-Q2 | 149 | 1.06% | 2024-Q3 | 1% | defense 100% | 10% | 0.66 | 0% | +0.10% (-0.36% to +0.45%) | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data Marketing  |
| 108 | 119 | 2025-Q2 | 145 | 1.03% | 2024-Q3 | 30% | defense 84% | 3% | 0.26 | 1% | +0.58% (-0.16% to +1.94%) | Project manager | Project Manager | IT Production Manager |
| 2 | 117 | 2024-Q3 | 144 | 1.12% | 2024-Q3 | 3% | defense 100% | 7% | 0.14 | 1% | -0.14% (-0.95% to +0.66%) | Scrum Master | Agile Master | Coach Agile |
| 106 | 110 | 2024-Q3 | 143 | 1.11% | 2024-Q3 | 17% | defense 92% | 5% | 0.32 | 0% | +0.01% (-0.30% to +0.47%) | Technical project manager | Technical Account Manager | Infrastructure Project Manager |
| 77 | 124 | 2025-Q2 | 141 | 1.00% | 2024-Q3 | 4% | defense 100% | 3% | 0.08 | 0% | +0.74% (+0.13% to +1.63%) | C# Developer | Developer C# | Developer .NET |
| 52 | 80 | 2024-Q3 | 141 | 1.10% | 2024-Q3 | 10% | defense 77% | 4% | 0.30 | 0% | +0.56% (-0.03% to +1.37%) | Cloud Engineer | Cloud engineer | Senior Cloud Engineer |
| 141 | 70 | 2025-Q1 | 138 | 1.21% | 2025-Q1 | 42% | defense 97% | 7% | 0.17 | 0% | -0.26% (-1.40% to +0.71%) | Développeur C++ | Ingénieur Développement Logiciel ATC (Air Traffic Control) | Ingénieur D |
| 110 | 122 | 2025-Q3 | 134 | 1.02% | 2025-Q3 | 10% | defense 86% | 2% | 0.16 | 0% | +0.47% (+0.02% to +1.42%) | IT project manager | IT Project Manager | ERP Deployment Manager D 365 - Industry |
| 23 | 123 | 2024-Q3 | 133 | 1.04% | 2024-Q3 | 13% | defense 84% | 11% | 0.16 | 1% | +0.11% (-0.09% to +0.48%) | IT Technician | Computer technician | IT technician |
| 107 | 97 | 2025-Q3 | 129 | 0.98% | 2025-Q3 | 48% | defense 100% | 7% | 0.41 | 3% | +0.28% (-0.10% to +0.81%) | Engineering Manager | Software project manager | systems engineering manager |
| 84 | 141 | 2025-Q1 | 129 | 1.13% | 2024-Q3 | 4% | defense 86% | 4% | 0.31 | 0% | +0.36% (-0.45% to +1.11%) | Développeur Front-End | Senior Frontend Developer Vue.js | Frontend Developer @ startup |
| 26 | 132 | 2024-Q3 | 128 | 1.00% | 2024-Q3 | 15% | defense 100% | 5% | 0.12 | 0% | -0.02% (-0.24% to +0.44%) | IT support technician | IT Support Technician | IT Specialist |
| 132 | 98 | 2024-Q4 | 125 | 1.01% | 2024-Q4 | 15% | defense 72% | 7% | 0.12 | 0% | -0.99% (-1.96% to -0.13%) | Administrateur Systèmes et Réseaux | Administrateur Infrastructures : Systèmes et Réseaux  |
| 127 | 94 | 2024-Q3 | 122 | 0.95% | 2024-Q3 | 42% | defense 86% | 5% | 0.29 | 0% | +0.09% (-0.08% to +0.37%) | Systems Engineer | System Engineer | System engineer |
| 43 | 102 | 2025-Q2 | 120 | 0.85% | 2025-Q2 | 7% | defense 88% | 4% | 0.13 | 0% | +0.73% (+0.18% to +1.50%) | Full Stack Developer | Full Stack developer | Full Stack web developer |
| 88 | 119 | 2025-Q2 | 120 | 0.85% | 2025-Q2 | 11% | defense 90% | 4% | 0.30 | 2% | -0.16% (-0.37% to +0.14%) | IT Manager | IT manager | IT Asset Manager |
| 93 | 72 | 2025-Q2 | 120 | 0.85% | 2025-Q2 | 6% | defense 55% | 3% | 0.39 | 0% | +0.67% (-0.15% to +1.54%) | Data Analyst - Innovation / Digital / Project / Organization | Data Engineer - Innovation  |
| 15 | 122 | 2025-Q1 | 119 | 1.05% | 2024-Q4 | 5% | defense 100% | 4% | 0.09 | 1% | -0.51% (-1.59% to +0.50%) | Technicien support helpdesk en informatique | Technicien support IT | Technicien Support |
| 39 | 88 | 2025-Q1 | 118 | 1.03% | 2025-Q1 | 1% | defense 100% | 8% | 0.39 | 0% | -0.60% (-1.38% to +0.06%) | Lead FullStack (Python/React.js) | Développeur Fullstack Java/React/AWS | FullStack JS (Re |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| - | | none | | | | | |

## Returning after a dip (not counted as new)

Clearly above the line now and wholly below it in the previous quarter, but clearly above it in an earlier quarter, or with an interval that reaches the line there: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 75 | 188 | returns 2025-Q2; clearly above earlier in 2024-Q3; interval C reaches the line in 2024-Q4 | 6% | 3% | 0% | eligible | Java Developer | Confirmed developer | Experienced Java Developer |
| 41 | 204 | returns 2025-Q2; clearly above earlier in 2024-Q3; interval C reaches the line in 2024-Q4 | 14% | 4% | 0% | eligible | Systems and Network Administrator | Linux System Administrator | System Administrator |
| 139 | 201 | returns 2025-Q2; interval C reaches the line in 2024-Q3, 2024-Q4 | 33% | 4% | 0% | eligible | Cybersecurity engineer | Network and Security Engineer | Security and Network Engineer |
| 68 | 141 | returns 2025-Q2; interval C reaches the line in 2024-Q3 | 60% | 11% | 0% | eligible | Embedded Software Engineer | Embedded software engineer | Aeronautical Embedded Software E |

## Largest rise in share, first usable period (2024-Q3) to last (2025-Q3)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 280 | 1.08% (0.70% to 1.53%) | 2.98% (1.82% to 4.36%) | yes | 3% | 8% | 0% | eligible | Product Owner | Product Owner Data | Data Product Owner |
| 91 | 41 | 0.00% (0.00% to 0.00%) | 0.66% (0.49% to 0.80%) | yes | 8% | 5% | 0% | not eligible | Boss the project it | Boss the project Erp | Boss the project sap |
| 142 | 148 | 0.67% (0.44% to 1.03%) | 1.27% (0.89% to 1.67%) | no | 4% | 3% | 0% | eligible | QA Engineer | QA Tester | Tester |
| 107 | 97 | 0.44% (0.19% to 0.80%) | 0.98% (0.55% to 1.59%) | no | 48% | 7% | 0% | eligible | Engineering Manager | Software project manager | systems engineering manager |
| 96 | 286 | 1.51% (1.07% to 2.03%) | 2.02% (1.62% to 2.54%) | no | 3% | 2% | 0% | eligible | Digital project manager | Digital Project Manager | Digital marketing manager |
| 110 | 122 | 0.60% (0.36% to 0.93%) | 1.02% (0.46% to 1.79%) | no | 10% | 2% | 0% | eligible | IT project manager | IT Project Manager | ERP Deployment Manager D 365 - Industr |
| 117 | 65 | 0.28% (0.17% to 0.39%) | 0.70% (0.41% to 0.97%) | yes | 30% | 3% | 0% | not eligible | Head of the IT project | Boss / chiefs the project IT | Chief (fe) the project i |
| 113 | 69 | 0.28% (0.07% to 0.51%) | 0.64% (0.29% to 0.96%) | no | 5% | 6% | 0% | eligible | Data Project Manager | Data project manager | Data Migration Project Manager - T |
| 68 | 141 | 0.83% (0.44% to 1.07%) | 1.18% (0.62% to 1.80%) | no | 60% | 11% | 0% | eligible | Embedded Software Engineer | Embedded software engineer | Aeronautical Embedded  |
| 66 | 76 | 0.20% (0.04% to 0.58%) | 0.55% (0.32% to 0.76%) | no | 7% | 5% | 0% | not eligible | Python Developer | Senior Python Developer | Quantitative Developer - Python |
| 22 | 114 | 0.53% (0.29% to 0.78%) | 0.86% (0.44% to 1.30%) | no | 3% | 13% | 0% | eligible | Sales Developer | Chef de secteur High Tech | Talent Acquisition IT |
| 31 | 107 | 0.34% (0.20% to 0.52%) | 0.67% (0.27% to 1.18%) | no | 7% | 4% | 0% | not eligible | DATA ANALYST | Data analyst | Data Analyst - Supply Chain |
| 94 | 46 | 0.05% (0.00% to 0.13%) | 0.36% (0.02% to 1.14%) | no | 2% | 24% | 0% | not eligible | Data Engineer - Financial Services | Data Engineer - Services Financiers | Data  |
| 99 | 58 | 0.15% (0.05% to 0.29%) | 0.46% (0.22% to 0.82%) | no | 48% | 17% | 0% | not eligible | Program Manager | Cloud project manager | Solution Manager Cloud |
| 17 | 117 | 0.41% (0.19% to 0.79%) | 0.71% (0.33% to 1.01%) | no | 6% | 4% | 0% | not eligible | Data Scientist | Data engineer | DATA SCIENTIST |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 33 | 73 | 67 | 92% | defense 100% | 0.63% |  | 25% | 0.47 | 0% | +0.06% (-0.31% to +0.50%) | IVVQ engineer | IVVQ Engineer | Ingénieur IVVQ |
| 68 | 141 | 81 | 60% | defense 92% | 1.21% | 2024-Q3 | 11% | 0.18 | 0% | +0.50% (+0.13% to +0.91%) | Embedded Software Engineer | Embedded software engineer | Aeronautical Embedded Software E |
| 61 | 54 | 28 | 55% | defense 100% | 0.63% |  | 7% | 0.28 | 1% | -0.14% (-0.27% to -0.03%) | Software Architect | System Architect | System architect |
| 67 | 77 | 39 | 55% | defense 100% | 0.72% | 2025-Q2 | 10% | 0.35 | 0% | +0.21% (+0.03% to +0.60%) | Ingénieur validation software CDI | Validation engineer test bench | Validation Engineer - |
| 137 | 230 | 122 | 50% | defense 94% | 1.92% | 2024-Q4 | 9% | 0.09 | 0% | -2.15% (-3.36% to -1.16%) | Ingénieur Système | Ingénieur Systèmes | Ingénieur Qualité éléctronique |
| 130 | 199 | 110 | 50% | defense 81% | 1.74% | 2024-Q3 | 7% | 0.11 | 0% | +0.46% (-0.35% to +1.77%) | Electronics Engineer | Electronic Methods Engineer | General Installation Designer |
| 107 | 97 | 52 | 48% | defense 100% | 0.98% | 2025-Q3 | 7% | 0.41 | 3% | +0.28% (-0.10% to +0.81%) | Engineering Manager | Software project manager | systems engineering manager |
| 99 | 58 | 30 | 48% | defense 83% | 0.46% |  | 17% | 0.35 | 0% | -0.14% (-0.28% to +0.05%) | Program Manager | Cloud project manager | Solution Manager Cloud |
| 56 | 60 | 27 | 44% | defense 100% | 0.47% |  | 13% | 0.50 | 0% | +0.20% (-0.03% to +0.65%) | Software Architect - Defense & Security | Cybersecurity architect | Cyber Technical Archit |
| 127 | 94 | 39 | 42% | defense 86% | 0.95% | 2024-Q3 | 5% | 0.29 | 0% | +0.09% (-0.08% to +0.37%) | Systems Engineer | System Engineer | System engineer |
| 141 | 70 | 30 | 42% | defense 97% | 1.21% | 2025-Q1 | 7% | 0.17 | 0% | -0.26% (-1.40% to +0.71%) | Développeur C++ | Ingénieur Développement Logiciel ATC (Air Traffic Control) | Ingénieur D |
| 8 | 87 | 37 | 41% | defense 99% | 0.51% |  | 13% | 0.34 | 0% | +0.22% (-0.07% to +0.55%) | PMO | Project Management Officer | PMO IT |
| 133 | 48 | 20 | 39% | defense 91% | 0.50% |  | 8% | 0.24 | 0% | -0.05% (-0.12% to +0.00%) | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 139 | 201 | 61 | 33% | defense 87% | 1.47% | 2024-Q3 | 4% | 0.31 | 1% | +0.89% (+0.41% to +1.77%) | Cybersecurity engineer | Network and Security Engineer | Security and Network Engineer |
| 108 | 119 | 41 | 30% | defense 84% | 1.03% | 2024-Q3 | 3% | 0.26 | 1% | +0.58% (-0.16% to +1.94%) | Project manager | Project Manager | IT Production Manager |
| 117 | 65 | 18 | 30% | defense 49% | 0.70% |  | 3% | 0.29 | 1% | +0.42% (+0.08% to +1.07%) | Head of the IT project | Boss / chiefs the project IT | Chief (fe) the project industrial |
| 95 | 49 | 16 | 30% | defense 100% | 0.36% |  | 16% | 0.22 | 0% | -0.21% (-0.47% to +0.28%) | Data Engineer - Industrie & Services | Ingénieur(e) Data Scientist confirmé(e) - Industrie |
| 126 | 70 | 21 | 28% | defense 97% | 1.00% | 2025-Q1 | 13% | 0.35 | 0% | -0.80% (-1.53% to -0.29%) | Architecte Transverse - Cybersécurité | Architecte Cybersécurité | Ingénieur Sécurité Info |
| 69 | 129 | 41 | 28% | defense 85% | 1.33% | 2024-Q3 | 4% | 0.13 | 0% | +0.50% (+0.05% to +1.31%) | C++ Developer | Embedded C/C++ Developer | Developer C ++ |
| 73 | 57 | 12 | 24% | defense 100% | 0.52% |  | 9% | 0.15 | 0% | -0.32% (-0.67% to -0.04%) | Ingénieur système Linux | Ingénieur développement Linux embarqué bureau étude CDI | Ingéni |
| 128 | 52 | 15 | 23% | defense 83% | 0.42% |  | 6% | 0.57 | 0% | -0.09% (-0.34% to +0.25%) | CYBERSECURITY PROJECT MANAGER | Cybersecurity Manager | Product Manager Cybersecurity en C |
| 129 | 61 | 10 | 23% | defense 65% | 0.55% |  | 5% | 0.22 | 0% | +0.08% (-0.14% to +0.33%) | Information Systems Manager | Head of information systems security | Responsible for infor |
| 136 | 140 | 34 | 22% | defense 97% | 1.39% | 2024-Q4 | 7% | 0.24 | 0% | -1.44% (-2.42% to -0.65%) | Responsable informatique | Responsable Informatique | Responsable production d'urbanisme |
| 114 | 112 | 31 | 22% | defense 60% | 0.81% | 2024-Q3 | 9% | 0.29 | 0% | +0.17% (-0.29% to +0.83%) | Consultant GRC | IAM Cybersecurity Consultant | Consultant(e) en Protection des données, e |
| 131 | 70 | 12 | 18% | defense 87% | 0.94% | 2025-Q1 | 3% | 0.14 | 0% | -0.38% (-1.25% to +0.26%) | Ingénieur Réseau | Technicien Systèmes et Réseaux | Ingénieur Systèmes et Réseaux |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 72 | 49 | 163 | 35% | 0% | 0% | Alternation - Developer (SE) Java - Public Services | Alternation - IT recruitment/e - Lyo |

## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
