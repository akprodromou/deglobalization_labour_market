# Cluster series: lesjeudis, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

22,468 postings after 1,501 duplicates; 177 clusters plus noise; 0 postings without a label. Noise holds 25.4% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 39 of 177.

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
| 2024-Q3 | 20 | 0 | 152 | 0 | 7 | 0 | 0 | 0 |
| 2024-Q4 | 13 | 0 | 163 | 0 | 7 | 0 | 0 | 0 |
| 2025-Q1 | 12 | 0 | 157 | 0 | 4 | 0 | 0 | 1 |
| 2025-Q2 | 22 | 0 | 161 | 0 | 7 | 0 | 1 | 3 |
| 2025-Q3 | 15 | 2 | 154 | 0 | 5 | 0 | 1 | 3 |
| 2025-Q4 | 2 | 0 | 142 | 0 | 0 | 0 | 0 | 11 |
| 2026-Q1 | 13 | 3 | 157 | 0 | 6 | 0 | 2 | 4 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q2.** 3 of the 10 clusters that were clearly above the line earlier are wholly below it in 2025-Q2 (44 of 91 days sampled; clusters 67, 101, 151). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

**Joint dip in 2025-Q4.** 11 of the 15 clusters that were clearly above the line earlier are wholly below it in 2025-Q4 (57 of 92 days sampled; clusters 8, 50, 51, 65, 67, 69, 80, 101, 107, 151, 161). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 163 | 635 | 2025-Q2 | 476 | 3.38% | 2024-Q3 | 1% | defense 78% | 2% | 0.20 | 23% | +0.56% (-0.46% to +2.24%) | Consultant SAP | SAP Project Manager | SAP Database Manager |
| 128 | 458 | 2025-Q2 | 310 | 2.20% | 2024-Q3 | 1% | defense 88% | 3% | 0.50 | 15% | +1.14% (-0.57% to +2.46%) | Digital Project Manager | Digital Marketing Manager | Digital project manager |
| 14 | 286 | 2025-Q3 | 265 | 2.01% | 2024-Q3 | 2% | defense 100% | 11% | 0.35 | 29% | -0.23% (-0.92% to +0.34%) | Product Owner | Proxy Product Owner | Product Owner IAM |
| 175 | 179 | 2026-Q1 | 234 | 1.88% | 2025-Q2 | 1% | defense 100% | 9% | 0.64 | 37% | +0.23% (-0.14% to +0.54%) | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data Marketing  |
| 8 | 251 | 2025-Q1 | 220 | 1.94% | 2024-Q3 | 0% |  0% | 7% | 0.19 | 6% | +1.19% (-1.31% to +3.24%) | Support Technician Level 2* | Technicien helpdesk N2 | Support Technician Level 2 |
| 22 | 59 | 2025-Q1 | 198 | 1.75% | 2025-Q1 | 0% |  0% | 29% | 0.24 | 16% | -0.50% (-2.18% to +0.64%) | Head of Sector High Tech | High Tech Sales Advisor - Telephony - 35h | Manager Régional Hi |
| 101 | 209 | 2024-Q3 | 197 | 1.54% | 2024-Q3 | 13% | defense 85% | 4% | 0.21 | 13% | -0.50% (-1.13% to +0.01%) | Artificial Intelligence Engineer | AI Engineer | Developer in Artificial Intelligence - So |
| 65 | 288 | 2026-Q1 | 193 | 1.55% | 2024-Q3 | 1% | defense 100% | 2% | 0.07 | 22% | +0.43% (-0.37% to +1.52%) | .NET Developer | Developer C# | C# Developer |
| 96 | 278 | 2025-Q3 | 184 | 1.39% | 2024-Q4 | 2% | defense 86% | 4% | 0.13 | 26% | +0.21% (-0.72% to +1.45%) | QA Tester | QA Engineer | Automatic Tester |
| 44 | 174 | 2024-Q3 | 182 | 1.42% | 2024-Q3 | 11% | defense 98% | 6% | 0.14 | 23% | +0.83% (+0.24% to +1.63%) | Linux System Engineer | Linux Systems Engineer | Linux & network engineer |
| 67 | 137 | 2024-Q3 | 178 | 1.39% | 2024-Q3 | 10% | defense 100% | 7% | 0.17 | 21% | -0.33% (-0.50% to -0.14%) | Management Controller | Product Manager Cybersecurity on permanent contract | Permanent co |
| 50 | 191 | 2024-Q3 | 174 | 1.36% | 2024-Q3 | 23% | defense 87% | 4% | 0.14 | 13% | +0.95% (-0.37% to +1.93%) | C++ Developer | Embedded C/C++ Developer | Developer C++ |
| 107 | 203 | 2025-Q2 | 174 | 1.23% | 2025-Q2 | 59% | defense 91% | 8% | 0.18 | 20% | +0.33% (-0.24% to +1.01%) | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 51 | 244 | 2024-Q4 | 171 | 1.38% | 2024-Q3 | 1% | defense 100% | 19% | 0.26 | 12% | -0.10% (-0.76% to +0.27%) | Product Designer | UX RESEARCHER | UX Designer |
| 80 | 244 | 2024-Q4 | 171 | 1.38% | 2024-Q3 | 5% | defense 93% | 9% | 0.34 | 15% | -0.83% (-1.27% to -0.03%) | Business Analyst IT | IT Business Analyst | Business Analyst - Services Publics |
| 69 | 260 | 2024-Q3 | 170 | 1.32% | 2024-Q3 | 8% | defense 89% | 6% | 0.08 | 11% | -0.38% (-0.98% to +0.39%) | Systems and Networks Administrator | Systems and Network Administrator | Systems Administr |
| 137 | 128 | 2024-Q3 | 167 | 1.30% | 2024-Q3 | 9% | diversification 58% | 4% | 0.26 | 18% | +0.37% (-0.22% to +1.01%) | Cloud Engineer | Cloud engineer | Data Engineer Cloud |
| 151 | 146 | 2024-Q4 | 165 | 1.33% | 2024-Q4 | 5% | defense 93% | 5% | 0.18 | 1% | -1.40% (-2.53% to -0.57%) | Chef de Projet IT | Chef de Projet ERP | Chef de Projets Data |
| 141 | 213 | 2024-Q3 | 160 | 1.25% | 2024-Q3 | 43% | defense 99% | 5% | 0.35 | 22% | -0.38% (-0.77% to +0.09%) | Software Architect | Application Architect | System Architect |
| 57 | 185 | 2025-Q2 | 159 | 1.13% | 2024-Q3 | 3% | defense 58% | 3% | 0.30 | 15% | -0.27% (-0.65% to +0.01%) | Tech Lead | Tech Lead informatique | Tech lead |
| 176 | 95 | 2026-Q1 | 155 | 1.25% | 2026-Q1 | 3% | defense 100% | 25% | 0.69 | 41% | -0.08% (-0.28% to +0.07%) | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) senior formati |
| 110 | 172 | 2024-Q3 | 148 | 1.15% | 2024-Q3 | 51% | defense 87% | 6% | 0.11 | 14% | -0.39% (-0.85% to +0.17%) | Electronics Engineer | Electronic Methods Engineer | Engineer Electronic Methods |
| 161 | 169 | 2025-Q2 | 145 | 1.03% | 2025-Q2 | 29% | defense 89% | 11% | 0.27 | 12% | +0.19% (-0.54% to +1.37%) | Project manager | Project Manager | Program Manager |
| 1 | 100 | 2024-Q3 | 139 | 1.09% | 2024-Q3 | 2% | defense 100% | 7% | 0.12 | 13% | +0.11% (-0.20% to +0.46%) | Scrum Master | Scrum master | SCRUM MASTER |
| 117 | 149 | 2025-Q3 | 134 | 1.02% | 2025-Q3 | 60% | defense 100% | 8% | 0.33 | 21% | +0.25% (-0.09% to +0.81%) | Engineering Manager | Engineering Delivery Manager | Hardware Electronics Project Manager  |
| 99 | 193 | 2024-Q3 | 134 | 1.05% | 2024-Q3 | 42% | defense 92% | 9% | 0.08 | 14% | -0.36% (-1.21% to +0.47%) | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 123 | 85 | 2025-Q2 | 122 | 0.87% | 2025-Q2 | 8% | defense 100% | 6% | 0.09 | 8% | -0.07% (-0.41% to +0.39%) | Devops Engineer | Engineer Devops | DEVOPS engineer |
| 29 | 157 | 2025-Q2 | 120 | 0.85% | 2025-Q2 | 5% | defense 88% | 3% | 0.18 | 21% | +0.33% (-0.18% to +0.88%) | Full-Stack Java Developer Angular | Developer/full stack - Java and Angular | Developer Se |
| 162 | 117 | 2024-Q3 | 119 | 0.93% | 2024-Q3 | 16% | defense 94% | 6% | 0.29 | 12% | -0.10% (-0.33% to +0.17%) | Technical project manager | Technical Project Manager | Technical Program Manager |
| 75 | 132 | 2025-Q2 | 118 | 0.84% | 2025-Q2 | 7% | defense 100% | 7% | 0.12 | 18% | -0.10% (-0.38% to +0.53%) | Java Development Engineer | Senior Java Developer | Experienced Java Developer |
| 89 | 155 | 2025-Q1 | 118 | 1.03% | 2025-Q1 | 1% | defense 50% | 5% | 0.42 | 15% | -0.06% (-0.64% to +0.43%) | Front-End Developer | Front-End Engineer | ReactJS Developer |
| 45 | 74 | 2024-Q3 | 117 | 0.91% | 2024-Q3 | 2% | defense 100% | 4% | 0.11 | 21% | +0.01% (-0.31% to +0.35%) | Java Developer | Freelance Java Developer | Developer Java |
| 126 | 116 | 2025-Q2 | 116 | 0.82% | 2025-Q2 | 2% | defense 100% | 5% | 0.42 | 23% | +0.80% (+0.12% to +1.25%) | Data Project Manager | Data project manager | Project Manager Data |
| 74 | 175 | 2025-Q3 | 108 | 0.82% | 2025-Q1 | 0% |  0% | 3% | 0.44 | 24% | +0.31% (-0.20% to +0.80%) | Data analyst | Business Data Analyst | Experienced Data Analyst |
| 170 | 127 | 2026-Q1 | 106 | 0.85% | 2026-Q1 | 14% | defense 80% | 9% | 0.31 | 23% | +0.23% (-0.12% to +0.73%) | Consultant GRC | IAM Cybersecurity Consultant | IS Security Consultant - GRC - Cybersecuri |
| 150 | 151 | 2025-Q2 | 105 | 0.75% | 2025-Q2 | 3% | defense 88% | 2% | 0.18 | 21% | +0.12% (-0.25% to +0.83%) | IT Project Manager | IT project manager | Confirmed IT project manager |
| 92 | 127 | 2025-Q2 | 103 | 0.73% | 2025-Q2 | 56% | defense 99% | 7% | 0.34 | 19% | -0.25% (-0.66% to +0.27%) | Software validation engineer | Software Validation Engineer | Validation engineer test ben |
| 152 | 92 | 2025-Q3 | 103 | 0.78% | 2025-Q3 | 11% | defense 65% | 2% | 0.26 | 17% | +0.28% (-0.10% to +1.09%) | Head of the IT project | Chief the project IT | Head of the BI/Data project |
| 64 | 80 | 2025-Q2 | 101 | 0.72% | 2025-Q2 | 9% | defense 71% | 2% | 0.43 | 18% | +0.25% (-0.26% to +0.91%) | Data Scientist - Innovation / Digital / Project / Organization | Data Analyst - Innovation |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| - | | none | | | | | |

## Returning after a dip (not counted as new)

Clearly above the line now and wholly below it in the previous quarter, but clearly above it in an earlier quarter, or with an interval that reaches the line there: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 161 | 169 | returns 2025-Q2; interval C reaches the line in 2024-Q3 | 29% | 11% | 0% | eligible | Project manager | Project Manager | Program Manager |
| 14 | 286 | returns 2025-Q3; interval C reaches the line in 2024-Q3, 2024-Q4, 2025-Q1 | 2% | 11% | 0% | eligible | Product Owner | Proxy Product Owner | Product Owner IAM |
| 175 | 179 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2025-Q2, 2025-Q3 | 1% | 9% | 0% | eligible | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data Marketing  |
| 65 | 288 | returns 2026-Q1; clearly above earlier in 2025-Q2, 2025-Q3; interval C reaches the line in 2024-Q3, 2024-Q4, 2025-Q1 | 1% | 2% | 0% | eligible | .NET Developer | Developer C# | C# Developer |

## Largest rise in share, first usable period (2024-Q3) to last (2026-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 175 | 179 | 0.73% (0.31% to 1.08%) | 1.88% (0.86% to 2.79%) | no | 1% | 9% | 0% | eligible | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data  |
| 176 | 95 | 0.33% (0.12% to 0.81%) | 1.25% (0.49% to 1.88%) | no | 3% | 25% | 0% | eligible | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) seni |
| 14 | 286 | 0.88% (0.63% to 1.02%) | 1.64% (1.03% to 2.40%) | yes | 2% | 11% | 0% | eligible | Product Owner | Proxy Product Owner | Product Owner IAM |
| 96 | 278 | 0.71% (0.49% to 1.06%) | 1.47% (0.92% to 1.81%) | no | 2% | 4% | 0% | eligible | QA Tester | QA Engineer | Automatic Tester |
| 62 | 101 | 0.24% (0.05% to 0.61%) | 0.81% (0.16% to 1.65%) | no | 0% | 45% | 0% | not eligible | Java Developer - Financial Services | Internship - Java / Cobol Developer - Fina |
| 65 | 288 | 1.06% (0.64% to 1.76%) | 1.55% (1.25% to 2.02%) | no | 1% | 2% | 0% | eligible | .NET Developer | Developer C# | C# Developer |
| 35 | 65 | 0.04% (0.00% to 0.10%) | 0.53% (0.07% to 1.03%) | no | 0% | 9% | 0% | not eligible | Senior Fullstack Engineer | Lead Software Engineer Fullstack | Architecte Fullst |
| 68 | 92 | 0.19% (0.09% to 0.36%) | 0.64% (0.19% to 0.91%) | no | 5% | 5% | 0% | not eligible | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 167 | 100 | 0.17% (0.06% to 0.34%) | 0.62% (0.26% to 1.09%) | no | 4% | 3% | 0% | not eligible | Data Manager | Manager Data (H-F) | Data Quality Manager |
| 163 | 635 | 3.09% (2.33% to 3.78%) | 3.49% (1.79% to 4.57%) | no | 1% | 2% | 0% | eligible | Consultant SAP | SAP Project Manager | SAP Database Manager |
| 10 | 100 | 0.31% (0.09% to 0.70%) | 0.67% (0.46% to 1.08%) | no | 92% | 19% | 0% | not eligible | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 150 | 151 | 0.31% (0.12% to 0.47%) | 0.64% (0.41% to 0.80%) | no | 3% | 2% | 0% | eligible | IT Project Manager | IT project manager | Confirmed IT project manager |
| 15 | 107 | 0.29% (0.14% to 0.41%) | 0.62% (0.17% to 0.94%) | no | 20% | 35% | 0% | not eligible | Consultant(e) - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project L |
| 66 | 49 | 0.06% (0.00% to 0.17%) | 0.38% (0.11% to 0.69%) | no | 4% | 6% | 0% | not eligible | Senior Data Scientist | Senior Economist | Data Scientist Senior Compliance |
| 97 | 106 | 0.32% (0.15% to 0.54%) | 0.64% (0.25% to 1.04%) | no | 5% | 4% | 0% | not eligible | AI Solutions Specialist | Sales Engineer | Cyber Security Pre-Sales Engineer |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 100 | 91 | 92% | defense 100% | 0.63% |  | 19% | 0.43 | 24% | +0.08% (-0.30% to +0.47%) | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 117 | 149 | 92 | 60% | defense 100% | 1.02% | 2025-Q3 | 8% | 0.33 | 21% | +0.25% (-0.09% to +0.81%) | Engineering Manager | Engineering Delivery Manager | Hardware Electronics Project Manager  |
| 107 | 203 | 115 | 59% | defense 91% | 1.23% | 2025-Q2 | 8% | 0.18 | 20% | +0.33% (-0.24% to +1.01%) | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 92 | 127 | 64 | 56% | defense 99% | 0.73% | 2025-Q2 | 7% | 0.34 | 19% | -0.25% (-0.66% to +0.27%) | Software validation engineer | Software Validation Engineer | Validation engineer test ben |
| 110 | 172 | 96 | 51% | defense 87% | 1.15% | 2024-Q3 | 6% | 0.11 | 14% | -0.39% (-0.85% to +0.17%) | Electronics Engineer | Electronic Methods Engineer | Engineer Electronic Methods |
| 109 | 77 | 33 | 45% | defense 96% | 0.49% |  | 4% | 0.20 | 13% | -0.43% (-0.73% to -0.18%) | System Engineer | System engineer | System expert |
| 141 | 213 | 84 | 43% | defense 99% | 1.25% | 2024-Q3 | 5% | 0.35 | 22% | -0.38% (-0.77% to +0.09%) | Software Architect | Application Architect | System Architect |
| 99 | 193 | 88 | 42% | defense 92% | 1.05% | 2024-Q3 | 9% | 0.08 | 14% | -0.36% (-1.21% to +0.47%) | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 111 | 51 | 17 | 35% | defense 95% | 0.53% |  | 10% | 0.20 | 21% | +0.07% (-0.34% to +0.73%) | Engineer Electronic Quality | Electronic Quality Engineer | Electronic quality engineer |
| 95 | 47 | 15 | 34% | defense 95% | 0.26% |  | 4% | 0.10 | 19% | +0.13% (-0.26% to +0.65%) | Software Tester | testing engineer | Test Engineer |
| 173 | 121 | 33 | 33% | defense 94% | 0.68% |  | 9% | 0.39 | 12% | +0.16% (-0.24% to +0.60%) | Cybersecurity engineer | Cybersecurity Engineer | Cyberark Engineer - Cybersecurity |
| 94 | 56 | 20 | 32% | defense 92% | 0.49% |  | 11% | 0.11 | 25% | +0.38% (-0.08% to +1.03%) | Software Development Engineer | ATC (Air Traffic Control) Software Development Engineer |  |
| 98 | 40 | 14 | 30% | defense 82% | 0.24% |  | 10% | 0.59 | 16% | -0.17% (-0.31% to -0.06%) | Systems Engineer | Inside Systems Engineer | Bare Metal Systems Engineer |
| 161 | 169 | 56 | 29% | defense 89% | 1.03% | 2025-Q2 | 11% | 0.27 | 12% | +0.19% (-0.54% to +1.37%) | Project manager | Project Manager | Program Manager |
| 48 | 108 | 30 | 27% | defense 98% | 0.50% |  | 12% | 0.36 | 10% | +0.49% (-0.17% to +0.94%) | PMO | Project Management Officer | PMO IT |
| 136 | 81 | 18 | 27% | defense 96% | 0.37% |  | 5% | 0.36 | 14% | -0.50% (-0.74% to -0.29%) | Architecte Infrastructure IT | Architecte Système | Architect SI |
| 50 | 191 | 48 | 23% | defense 87% | 1.36% | 2024-Q3 | 4% | 0.14 | 13% | +0.95% (-0.37% to +1.93%) | C++ Developer | Embedded C/C++ Developer | Developer C++ |
| 53 | 89 | 19 | 19% | defense 83% | 0.50% |  | 6% | 0.14 | 14% | +0.63% (+0.02% to +1.73%) | Systems Integration Engineer | Web Integrator | Application integrator |
| 162 | 117 | 22 | 16% | defense 94% | 0.93% | 2024-Q3 | 6% | 0.29 | 12% | -0.10% (-0.33% to +0.17%) | Technical project manager | Technical Project Manager | Technical Program Manager |
| 170 | 127 | 23 | 14% | defense 80% | 0.85% | 2026-Q1 | 9% | 0.31 | 23% | +0.23% (-0.12% to +0.73%) | Consultant GRC | IAM Cybersecurity Consultant | IS Security Consultant - GRC - Cybersecuri |
| 133 | 113 | 18 | 14% | defense 97% | 0.57% |  | 4% | 0.31 | 16% | +0.28% (-0.19% to +0.55%) | Project Director | IT Support Manager | Project director |
| 124 | 80 | 12 | 14% | defense 82% | 0.73% |  | 5% | 0.30 | 21% | +0.15% (-0.26% to +0.45%) | Cloud DevOps Engineer | Expert Devops - CICD - Azure | DevOps Cloud Engineer |
| 168 | 116 | 17 | 13% | defense 77% | 0.57% |  | 14% | 0.60 | 18% | -0.41% (-0.75% to -0.02%) | Professional services manager - Cybersecurity | IT Risk and Resilience Officer | CYBERSECU |
| 101 | 209 | 31 | 13% | defense 85% | 1.54% | 2024-Q3 | 4% | 0.21 | 13% | -0.50% (-1.13% to +0.01%) | Artificial Intelligence Engineer | AI Engineer | Developer in Artificial Intelligence - So |
| 157 | 88 | 11 | 12% | defense 91% | 0.58% |  | 5% | 0.24 | 15% | -0.02% (-0.28% to +0.26%) | Information Systems Manager | IT Compliance Officer | Head of information systems security |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 63 | 52 | 165 | 35% | 0% | 0% | Alternation - Developer (SE) Java - Public Services | Alternation - IT recruitment/e - Lyo |
| 15 | 107 | 105 | 35% | 0% | 20% | Consultant(e) - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project Leader - Ae |
| 62 | 101 | 101 | 45% | 0% | 31% | Java Developer - Financial Services | Internship - Java / Cobol Developer - Financial Serv |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2): 177. Share in the first 3 usable period(s) (2024-Q3, 2024-Q4, 2025-Q1) against the last 3 (2025-Q3, 2025-Q4, 2026-Q1), each pooled over its periods; the rate is the compound growth per period between the two windows (4 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 10. Clearly down: 11. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 1. Not clear: 155.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 27 | 1 | 16 | 0.01% (0.00% to 0.03%) | 0.23% (0.08% to 0.43%) | +145% | 0% | 5% | not eligible | Depreciation Full stack | Depreciation Fullstack | Depreciation Fullstack Java / |
| 160 | 8 | 24 | 0.05% (0.01% to 0.09%) | 0.31% (0.19% to 0.45%) | +58% | 22% | 8% | not eligible | Cloud project manager | Solution Manager Cloud | Manager Cloud |
| 58 | 10 | 26 | 0.06% (0.02% to 0.11%) | 0.31% (0.17% to 0.48%) | +51% | 0% | 7% | not eligible | IT support technician | Confirmed IT support technician | English support techni |
| 35 | 15 | 33 | 0.08% (0.03% to 0.14%) | 0.41% (0.19% to 0.62%) | +50% | 0% | 9% | not eligible | Senior Fullstack Engineer | Lead Software Engineer Fullstack | Architecte Fullst |
| 118 | 12 | 27 | 0.07% (0.03% to 0.11%) | 0.34% (0.21% to 0.54%) | +48% | 0% | 9% | not eligible | Data Engineer GCP | Experienced engineer/E Cloud GCP - Google Cloud Platform | D |
| 66 | 13 | 28 | 0.09% (0.04% to 0.15%) | 0.36% (0.23% to 0.51%) | +43% | 4% | 6% | not eligible | Senior Data Scientist | Senior Economist | Data Scientist Senior Compliance |
| 68 | 29 | 42 | 0.20% (0.12% to 0.31%) | 0.55% (0.35% to 0.76%) | +28% | 5% | 5% | not eligible | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 14 | 127 | 144 | 0.85% (0.72% to 0.96%) | 1.89% (1.48% to 2.43%) | +22% | 2% | 11% | eligible | Product Owner | Proxy Product Owner | Product Owner IAM |
| 21 | 41 | 44 | 0.26% (0.18% to 0.36%) | 0.55% (0.44% to 0.68%) | +21% | 0% | 12% | not eligible | Lead Data Engineer | Lead Data Scientist | Tech Lead Data Analyst |
| 96 | 122 | 118 | 0.92% (0.71% to 1.17%) | 1.52% (1.21% to 1.79%) | +13% | 2% | 4% | eligible | QA Tester | QA Engineer | Automatic Tester |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 20 | 47 | 1 | 0.25% (0.14% to 0.42%) | 0.01% (0.00% to 0.02%) | -61% | 0% | 11% | not eligible | Computer Technician | Computer technician | Computer Technician Printers |
| 24 | 41 | 1 | 0.31% (0.18% to 0.47%) | 0.01% (0.00% to 0.04%) | -56% | 0% | 35% | not eligible | Sales Developer | Account Director / Client Development Director CJ Affiliate |  |
| 23 | 61 | 3 | 0.36% (0.20% to 0.55%) | 0.02% (0.00% to 0.04%) | -53% | 0% | 9% | not eligible | Technico-commercial | Commercial BtoB | Technico-commercial Sédentaire |
| 39 | 55 | 3 | 0.46% (0.27% to 0.65%) | 0.04% (0.00% to 0.10%) | -46% | 5% | 8% | not eligible | Supplier | Server | Server/s |
| 151 | 133 | 9 | 0.83% (0.44% to 1.33%) | 0.11% (0.03% to 0.21%) | -39% | 5% | 5% | eligible | Chef de Projet IT | Chef de Projet ERP | Chef de Projets Data |
| 8 | 206 | 28 | 1.45% (0.93% to 2.04%) | 0.29% (0.14% to 0.50%) | -33% | 0% | 7% | eligible | Support Technician Level 2* | Technicien helpdesk N2 | Support Technician Level  |
| 6 | 39 | 4 | 0.27% (0.14% to 0.43%) | 0.06% (0.02% to 0.11%) | -30% | 0% | 56% | not eligible | User Support Technician | USER SUPPORT TECHNICIAN | Mobile User Support Technici |
| 112 | 60 | 18 | 0.43% (0.31% to 0.56%) | 0.18% (0.09% to 0.27%) | -20% | 0% | 6% | not eligible | Application Support Technician | Technician Applicative Support | Application Su |
| 32 | 53 | 16 | 0.47% (0.27% to 0.68%) | 0.20% (0.15% to 0.25%) | -19% | 1% | 9% | not eligible | Lead FullStack (Python/React.js) | Fullstack Java/React/AWS Developer | FullStac |
| 51 | 168 | 56 | 1.20% (0.94% to 1.55%) | 0.61% (0.44% to 0.84%) | -16% | 1% | 19% | eligible | Product Designer | UX RESEARCHER | UX Designer |
| 69 | 171 | 50 | 1.20% (0.98% to 1.46%) | 0.66% (0.49% to 0.84%) | -14% | 8% | 6% | eligible | Systems and Networks Administrator | Systems and Network Administrator | Systems |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
