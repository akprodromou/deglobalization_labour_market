# Cluster series: lesjeudis, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

22,468 postings after 1,501 duplicates; 171 clusters plus noise; 0 postings without a label. Noise holds 25.0% of the postings.

Threshold: 100 weighted postings a quarter (adjusted to all calendar days of the quarter) and, as a share version, 0.10% of the quarter. Eligible = crosses the threshold and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 41 of 171.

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
| 2024-Q3 | 20 | 0 | 155 | 0 | 5 | 0 | 0 | 0 |
| 2024-Q4 | 12 | 0 | 157 | 0 | 7 | 0 | 0 | 0 |
| 2025-Q1 | 13 | 0 | 155 | 0 | 4 | 0 | 0 | 0 |
| 2025-Q2 | 23 | 0 | 153 | 0 | 7 | 0 | 0 | 0 |
| 2025-Q3 | 15 | 3 | 147 | 0 | 4 | 0 | 0 | 0 |
| 2025-Q4 | 2 | 0 | 138 | 0 | 0 | 0 | 0 | 6 |
| 2026-Q1 | 18 | 4 | 153 | 0 | 5 | 0 | 1 | 1 |

Clearly above = the lower end of interval C is at or above the threshold. Clearly new = clearly above now and the upper end of interval C was below the threshold in every earlier usable quarter (with --new-rule previous: in the previous quarter only). Returning after a dip = clearly above now, wholly below in the previous quarter, but above the line in an earlier one: not an emerging occupation. The count version moves with the weighted population of the board (see the coverage table); the share version does not.

**Joint dip in 2025-Q4.** 6 of the 10 clusters that were clearly above the line earlier are wholly below it in 2025-Q4 (57 of 92 days sampled; clusters 25, 30, 33, 61, 104, 107). When many clusters drop in the same quarter, suspect the quarter (thin or unusual sampling, one source missing) before reading the drops as declines, and do not read the returns the quarter after as emergence.

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 119 | 748 | 2024-Q3 | 556 | 4.34% | 2024-Q3 | 22% | defense 93% | 4% | 0.33 | 19% | -1.07% (-1.98% to +0.36%) | Enterprise Architect | Architecte Cloud | Data Architect |
| 154 | 497 | 2025-Q2 | 383 | 2.72% | 2024-Q3 | 1% | defense 60% | 2% | 0.24 | 21% | +0.00% (-0.93% to +0.95%) | Consultant SAP | SAP Project Manager | SAP Database Manager |
| 158 | 420 | 2025-Q2 | 310 | 2.20% | 2024-Q3 | 2% | defense 88% | 2% | 0.48 | 17% | +1.37% (-0.25% to +2.57%) | Digital Project Manager | Digital Marketing Manager | Digital project manager |
| 69 | 416 | 2025-Q3 | 272 | 2.06% | 2024-Q3 | 6% | defense 93% | 3% | 0.11 | 23% | +0.09% (-0.96% to +1.33%) | QA Tester | QA Engineer | Automatic Tester |
| 110 | 250 | 2024-Q3 | 259 | 2.02% | 2024-Q3 | 13% | defense 92% | 2% | 0.15 | 21% | -0.28% (-0.91% to +0.43%) | Senior DevOps Engineer | DevSecOps Engineer | Engineer DevOps |
| 61 | 290 | 2024-Q4 | 205 | 1.65% | 2024-Q3 | 4% | defense 93% | 8% | 0.27 | 15% | -0.62% (-1.27% to +0.12%) | Business Analyst IT | IT Business Analyst | Business Analyst - Services Publics |
| 23 | 58 | 2025-Q1 | 198 | 1.75% | 2025-Q1 | 0% |  0% | 29% | 0.24 | 15% | -0.50% (-2.15% to +0.69%) | Head of Sector High Tech | High Tech Sales Advisor - Telephony - 35h | Manager Régional Hi |
| 86 | 185 | 2024-Q3 | 190 | 1.49% | 2024-Q3 | 12% | defense 98% | 6% | 0.14 | 23% | +0.81% (+0.18% to +1.52%) | Linux System Engineer | Linux Systems Engineer | Linux & network engineer |
| 11 | 209 | 2025-Q3 | 189 | 1.43% | 2024-Q3 | 1% | defense 100% | 8% | 0.38 | 28% | +0.20% (-0.45% to +0.78%) | Proxy Product Owner | PRODUCT OWNER | Product owner |
| 33 | 215 | 2025-Q2 | 186 | 1.32% | 2025-Q1 | 7% | defense 94% | 11% | 0.12 | 20% | -0.05% (-0.69% to +0.55%) | Full-Stack Java Developer Angular | Full Stack Developer - Defense & Security | Expert Dev |
| 170 | 109 | 2026-Q1 | 182 | 1.46% | 2026-Q1 | 2% | defense 100% | 24% | 0.73 | 42% | -0.09% (-0.28% to +0.05%) | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) senior formati |
| 30 | 266 | 2024-Q3 | 179 | 1.40% | 2024-Q3 | 8% | defense 89% | 6% | 0.08 | 11% | -0.38% (-1.04% to +0.46%) | Systems and Networks Administrator | Systems and Network Administrator | Systems Administr |
| 25 | 248 | 2024-Q4 | 178 | 1.43% | 2024-Q3 | 2% | defense 100% | 19% | 0.27 | 12% | -0.17% (-0.73% to +0.32%) | Product Designer | UX RESEARCHER | Product Designer Senior |
| 104 | 194 | 2024-Q3 | 176 | 1.37% | 2024-Q3 | 23% | defense 85% | 4% | 0.14 | 13% | +0.56% (-0.39% to +1.27%) | C++ Developer | Embedded C/C++ Developer | Developer C++ |
| 107 | 207 | 2025-Q2 | 174 | 1.23% | 2024-Q3 | 58% | defense 91% | 8% | 0.18 | 19% | +0.30% (-0.20% to +1.04%) | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 98 | 175 | 2025-Q1 | 156 | 1.37% | 2024-Q3 | 2% | defense 75% | 4% | 0.47 | 14% | +0.06% (-0.74% to +0.86%) | Front-End Developer | Front-End Engineer | ReactJS Developer |
| 6 | 187 | 2024-Q4 | 152 | 1.22% | 2024-Q4 | 0% |  0% | 4% | 0.20 | 8% | +1.03% (-1.04% to +2.81%) | Support Technician Level 2 | Technicien helpdesk N2 | Helpdesk N2 Technician |
| 71 | 176 | 2025-Q2 | 149 | 1.06% | 2024-Q3 | 3% | defense 50% | 3% | 0.34 | 16% | -0.28% (-0.60% to -0.02%) | Tech Lead | Tech Lead informatique | Tech lead |
| 109 | 104 | 2025-Q2 | 149 | 1.06% | 2025-Q2 | 10% | defense 100% | 5% | 0.08 | 8% | -0.05% (-0.39% to +0.37%) | Devops Engineer | Engineer Devops | DEVOPS engineer |
| 169 | 144 | 2026-Q1 | 142 | 1.14% | 2025-Q2 | 0% |  0% | 8% | 0.62 | 31% | +0.08% (-0.37% to +0.38%) | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data Marketing  |
| 0 | 123 | 2024-Q3 | 142 | 1.10% | 2024-Q3 | 1% | defense 100% | 7% | 0.12 | 13% | +0.18% (-0.29% to +1.00%) | Scrum Master | Coach Agile | Scrum master |
| 126 | 101 | 2024-Q3 | 141 | 1.10% | 2024-Q3 | 13% | defense 100% | 9% | 0.19 | 26% | -0.17% (-0.37% to +0.00%) | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 106 | 191 | 2024-Q3 | 130 | 1.02% | 2024-Q3 | 42% | defense 94% | 9% | 0.09 | 14% | -0.37% (-1.12% to +0.38%) | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 125 | 137 | 2024-Q3 | 130 | 1.02% | 2024-Q3 | 9% | defense 53% | 4% | 0.30 | 21% | +0.34% (-0.26% to +0.96%) | Cloud Engineer | Cloud engineer | Cloud Engineer - Infrastructure |
| 118 | 147 | 2025-Q3 | 129 | 0.98% | 2025-Q3 | 63% | defense 100% | 11% | 0.34 | 19% | +0.19% (-0.18% to +0.80%) | Engineering Manager | Engineering Delivery Manager | Engineer Responsible Product Electron |
| 35 | 136 | 2026-Q1 | 128 | 1.02% | 2025-Q2 | 3% | defense 100% | 5% | 0.19 | 29% | +0.34% (-0.28% to +1.28%) | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 165 | 110 | 2024-Q3 | 123 | 0.96% | 2024-Q3 | 18% | defense 94% | 5% | 0.35 | 11% | -0.16% (-0.41% to +0.18%) | Technical project manager | Technical Project Manager | Technical Program Manager |
| 12 | 60 | 2025-Q3 | 122 | 0.92% | 2025-Q3 | 2% | defense 100% | 13% | 0.17 | 25% | -0.07% (-0.14% to -0.02%) | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 79 | 178 | 2024-Q4 | 120 | 0.97% | 2024-Q3 | 5% | defense 100% | 6% | 0.08 | 12% | -0.58% (-1.13% to -0.19%) | IT Support Technician | Support Technician | Technicien support IT |
| 83 | 160 | 2026-Q1 | 119 | 0.96% | 2025-Q3 | 2% | defense 100% | 2% | 0.06 | 25% | +0.08% (-0.35% to +0.67%) | C# Developer | C#.NET Developer | Developer C# .NET |
| 117 | 105 | 2025-Q2 | 116 | 0.82% | 2025-Q2 | 1% | defense 100% | 5% | 0.40 | 24% | +0.83% (+0.06% to +1.31%) | Data Project Manager | Data project manager | Project Manager Data |
| 55 | 151 | 2026-Q1 | 115 | 0.92% | 2026-Q1 | 7% | defense 100% | 12% | 0.18 | 24% | +0.10% (-0.43% to +0.87%) | Tech Lead - Full Stack - Defense & Security | LEADER TECHNIQUE JAVA/ANGULAR | Tech lead Ja |
| 147 | 113 | 2026-Q1 | 111 | 0.89% | 2026-Q1 | 17% | defense 81% | 12% | 0.30 | 26% | +0.34% (+0.03% to +0.77%) | Consultant GRC | IAM Cybersecurity Consultant | Cybersecurity Consultant |
| 161 | 120 | 2024-Q4 | 110 | 0.88% | 2024-Q4 | 11% | defense 83% | 3% | 0.17 | 17% | -0.47% (-0.94% to -0.08%) | Head of the IT project | Head of IT | Head of Infrastructure Project |
| 156 | 133 | 2025-Q2 | 110 | 0.78% | 2025-Q2 | 35% | defense 95% | 14% | 0.37 | 9% | +0.08% (-0.38% to +0.57%) | Cybersecurity engineer | Cybersecurity Engineer | PKI Engineer - Cybersecurity |
| 168 | 119 | 2025-Q2 | 110 | 0.78% | 2025-Q2 | 19% | defense 92% | 4% | 0.23 | 11% | +0.23% (-0.32% to +1.07%) | Project manager | Project Manager | Project manager if |
| 99 | 85 | 2025-Q2 | 108 | 0.76% | 2025-Q2 | 5% | defense 73% | 2% | 0.43 | 17% | +0.33% (-0.35% to +1.16%) | Data Scientist - Innovation / Digital / Project / Organization | Data Analyst - Innovation |
| 151 | 159 | 2025-Q2 | 108 | 0.76% | 2025-Q2 | 5% | reshoring 50% | 2% | 0.17 | 21% | +0.26% (-0.14% to +0.94%) | IT Project Manager | IT project manager | Confirmed IT project manager |
| 114 | 132 | 2025-Q2 | 105 | 0.75% | 2025-Q2 | 53% | defense 89% | 8% | 0.11 | 17% | -0.22% (-0.69% to +0.34%) | Electronics Engineer | Electronic Methods Engineer | Engineer Electronic Methods |
| 132 | 129 | 2025-Q1 | 103 | 0.90% | 2025-Q1 | 6% | defense 100% | 4% | 0.30 | 20% | +0.20% (-0.45% to +1.08%) | Application Manager | Application project manager | Application Project Leader |

## Clearly new clusters (interval C wholly above the threshold now, wholly below it in every earlier usable period)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first clearly new | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| - | | none | | | | | |

## Returning after a dip (not counted as new)

Clearly above the line now and wholly below it in the previous quarter, but clearly above it in an earlier quarter, or with an interval that reaches the line there: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 110 | 250 | returns 2026-Q1; interval C reaches the line in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 13% | 2% | 0% | eligible | Senior DevOps Engineer | DevSecOps Engineer | Engineer DevOps |

## Largest rise in share, first usable period (2024-Q3) to last (2026-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 170 | 109 | 0.33% (0.11% to 0.73%) | 1.46% (0.50% to 2.22%) | no | 2% | 24% | 0% | eligible | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) seni |
| 35 | 136 | 0.17% (0.05% to 0.31%) | 1.02% (0.52% to 1.50%) | yes | 3% | 5% | 0% | eligible | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 73 | 87 | 0.21% (0.05% to 0.54%) | 0.85% (0.39% to 1.57%) | no | 2% | 39% | 0% | not eligible | Java Developer - Financial Services | Internship - Java / Cobol Developer - Fina |
| 69 | 416 | 1.19% (0.70% to 2.01%) | 1.83% (1.30% to 2.08%) | no | 6% | 3% | 0% | eligible | QA Tester | QA Engineer | Automatic Tester |
| 82 | 97 | 0.15% (0.03% to 0.34%) | 0.75% (0.28% to 1.23%) | no | 2% | 6% | 0% | not eligible | Systems and Networks Technician | Computer network technician | Multipurpose IT  |
| 52 | 89 | 0.18% (0.09% to 0.41%) | 0.64% (0.26% to 0.92%) | no | 5% | 6% | 0% | not eligible | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 11 | 209 | 0.79% (0.56% to 0.92%) | 1.21% (0.69% to 1.86%) | no | 1% | 8% | 0% | eligible | Proxy Product Owner | PRODUCT OWNER | Product owner |
| 169 | 144 | 0.73% (0.32% to 1.12%) | 1.14% (0.62% to 1.72%) | no | 0% | 8% | 0% | eligible | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data  |
| 33 | 215 | 0.59% (0.32% to 0.76%) | 0.99% (0.70% to 1.35%) | no | 7% | 11% | 0% | eligible | Full-Stack Java Developer Angular | Full Stack Developer - Defense & Security |  |
| 153 | 86 | 0.27% (0.09% to 0.47%) | 0.64% (0.18% to 1.55%) | no | 1% | 5% | 0% | not eligible | PLM functional consultant | Functional Consultant | Functional Consultant INFOR  |
| 43 | 49 | 0.02% (0.00% to 0.08%) | 0.39% (0.12% to 0.69%) | yes | 0% | 4% | 0% | not eligible | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 142 | 98 | 0.17% (0.03% to 0.40%) | 0.54% (0.39% to 0.73%) | no | 5% | 3% | 0% | not eligible | Data Manager | Manager Data (H-F) | Data Quality Manager |
| 9 | 101 | 0.31% (0.07% to 0.66%) | 0.67% (0.41% to 1.06%) | no | 92% | 19% | 0% | not eligible | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 83 | 160 | 0.65% (0.30% to 1.01%) | 0.96% (0.70% to 1.30%) | no | 2% | 2% | 0% | eligible | C# Developer | C#.NET Developer | Developer C# .NET |
| 7 | 100 | 0.24% (0.05% to 0.41%) | 0.54% (0.12% to 0.89%) | no | 19% | 37% | 0% | not eligible | Consultant(e) - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project L |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 101 | 92 | 92% | defense 100% | 0.63% |  | 19% | 0.44 | 24% | +0.06% (-0.26% to +0.45%) | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 113 | 69 | 51 | 70% | defense 98% | 0.68% |  | 19% | 0.33 | 8% | -0.33% (-0.54% to -0.15%) | Radar Systems Engineer | Design Engineer - Tracking - Radar | Radar processing systems eng |
| 118 | 147 | 97 | 63% | defense 100% | 0.98% | 2025-Q3 | 11% | 0.34 | 19% | +0.19% (-0.18% to +0.80%) | Engineering Manager | Engineering Delivery Manager | Engineer Responsible Product Electron |
| 107 | 207 | 117 | 58% | defense 91% | 1.23% | 2024-Q3 | 8% | 0.18 | 19% | +0.30% (-0.20% to +1.04%) | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 68 | 126 | 63 | 55% | defense 99% | 0.68% |  | 7% | 0.33 | 18% | -0.11% (-0.59% to +0.48%) | Software validation engineer | Software Validation Engineer | Validation engineer test ben |
| 114 | 132 | 77 | 53% | defense 89% | 0.75% | 2025-Q2 | 8% | 0.11 | 17% | -0.22% (-0.69% to +0.34%) | Electronics Engineer | Electronic Methods Engineer | Engineer Electronic Methods |
| 106 | 191 | 88 | 42% | defense 94% | 1.02% | 2024-Q3 | 9% | 0.09 | 14% | -0.37% (-1.12% to +0.38%) | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 108 | 71 | 26 | 41% | defense 100% | 0.46% |  | 4% | 0.24 | 9% | -0.41% (-0.73% to -0.17%) | System Engineer | System engineer | System expert |
| 112 | 52 | 19 | 37% | defense 95% | 0.53% |  | 10% | 0.20 | 21% | +0.07% (-0.37% to +0.73%) | Engineer Electronic Quality | Electronic Quality Engineer | Electronic quality engineer |
| 156 | 133 | 40 | 35% | defense 95% | 0.78% | 2025-Q2 | 14% | 0.37 | 9% | +0.08% (-0.38% to +0.57%) | Cybersecurity engineer | Cybersecurity Engineer | PKI Engineer - Cybersecurity |
| 115 | 41 | 13 | 32% | defense 77% | 0.28% |  | 10% | 0.25 | 31% | -0.10% (-0.19% to -0.02%) | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 42 | 97 | 30 | 30% | defense 98% | 0.41% |  | 13% | 0.35 | 11% | +0.42% (+0.03% to +0.70%) | PMO | Project Management Officer | PMO IT |
| 93 | 41 | 13 | 27% | defense 100% | 0.24% |  | 10% | 0.59 | 18% | -0.17% (-0.32% to -0.06%) | Systems Engineer | Inside Systems Engineer | Junior Systems Modeling Engineer |
| 76 | 53 | 16 | 26% | defense 90% | 0.44% |  | 6% | 0.12 | 27% | +0.44% (+0.00% to +0.98%) | Software Development Engineer | Software development engineer | Software Development Engin |
| 104 | 194 | 49 | 23% | defense 85% | 1.37% | 2024-Q3 | 4% | 0.14 | 13% | +0.56% (-0.39% to +1.27%) | C++ Developer | Embedded C/C++ Developer | Developer C++ |
| 119 | 748 | 156 | 22% | defense 93% | 4.34% | 2024-Q3 | 4% | 0.33 | 19% | -1.07% (-1.98% to +0.36%) | Enterprise Architect | Architecte Cloud | Data Architect |
| 168 | 119 | 27 | 19% | defense 92% | 0.78% | 2025-Q2 | 4% | 0.23 | 11% | +0.23% (-0.32% to +1.07%) | Project manager | Project Manager | Project manager if |
| 165 | 110 | 22 | 18% | defense 94% | 0.96% | 2024-Q3 | 5% | 0.35 | 11% | -0.16% (-0.41% to +0.18%) | Technical project manager | Technical Project Manager | Technical Program Manager |
| 47 | 90 | 18 | 18% | defense 82% | 0.50% |  | 6% | 0.14 | 14% | +0.57% (-0.10% to +1.68%) | Systems Integration Engineer | Web Integrator | Application integrator |
| 149 | 58 | 11 | 17% | defense 95% | 0.34% |  | 10% | 0.29 | 18% | -0.13% (-0.33% to +0.18%) | Expert cybersecurity auditor - Cybersecurity | Cybersecurity Auditor | Technical Auditor - |
| 147 | 113 | 24 | 17% | defense 81% | 0.89% | 2026-Q1 | 12% | 0.30 | 26% | +0.34% (+0.03% to +0.77%) | Consultant GRC | IAM Cybersecurity Consultant | Cybersecurity Consultant |
| 138 | 127 | 19 | 14% | defense 80% | 0.62% |  | 13% | 0.60 | 18% | -0.37% (-0.74% to -0.02%) | Cybersecurity Manager | Professional services manager - Cybersecurity | Manager By design  |
| 126 | 101 | 14 | 13% | defense 100% | 1.10% | 2024-Q3 | 9% | 0.19 | 26% | -0.17% (-0.37% to +0.00%) | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 110 | 250 | 33 | 13% | defense 92% | 2.02% | 2024-Q3 | 2% | 0.15 | 21% | -0.28% (-0.91% to +0.43%) | Senior DevOps Engineer | DevSecOps Engineer | Engineer DevOps |
| 133 | 95 | 11 | 12% | defense 91% | 0.59% |  | 4% | 0.24 | 15% | -0.04% (-0.31% to +0.23%) | Information Systems Manager | IT Compliance Officer | Head of information systems security |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 74 | 53 | 161 | 36% | 0% | 0% | Alternation - Developer (SE) Java - Public Services | Alternation - IT recruitment/e - Lyo |
| 73 | 87 | 106 | 39% | 0% | 34% | Java Developer - Financial Services | Internship - Java / Cobol Developer - Financial Serv |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2): 171. Share in the first 3 usable period(s) (2024-Q3, 2024-Q4, 2025-Q1) against the last 3 (2025-Q3, 2025-Q4, 2026-Q1), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (4 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 9. Clearly down: 12. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 2. Not clear: 148.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 143 | 3 | 28 | 0.03% (0.00% to 0.09%) | 0.38% (0.14% to 0.65%) | +89% | 16% | 4% | not eligible | Chief the project IT | Boss / chiefs the project IT | Chief (fe) the project ind |
| 141 | 9 | 23 | 0.05% (0.02% to 0.09%) | 0.29% (0.19% to 0.44%) | +57% | 22% | 8% | not eligible | Cloud project manager | Solution Manager Cloud | Manager Cloud |
| 12 | 22 | 35 | 0.10% (0.05% to 0.16%) | 0.60% (0.28% to 0.92%) | +56% | 2% | 13% | eligible | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 43 | 12 | 30 | 0.07% (0.03% to 0.12%) | 0.40% (0.21% to 0.57%) | +54% | 0% | 4% | not eligible | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 60 | 10 | 26 | 0.05% (0.02% to 0.10%) | 0.28% (0.14% to 0.46%) | +51% | 0% | 7% | not eligible | IT support technician | Confirmed IT support technician | English support techni |
| 89 | 14 | 29 | 0.08% (0.04% to 0.13%) | 0.35% (0.23% to 0.52%) | +44% | 0% | 9% | not eligible | Data Engineer GCP | Experienced engineer/E Cloud GCP - Google Cloud Platform | D |
| 35 | 41 | 66 | 0.34% (0.18% to 0.51%) | 0.79% (0.55% to 1.02%) | +23% | 3% | 5% | eligible | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 27 | 41 | 43 | 0.25% (0.18% to 0.36%) | 0.55% (0.42% to 0.66%) | +22% | 0% | 13% | not eligible | Lead Data Engineer | Lead Data Scientist | Tech Lead Data Analyst |
| 11 | 94 | 104 | 0.68% (0.54% to 0.82%) | 1.38% (1.00% to 1.77%) | +19% | 1% | 8% | eligible | Proxy Product Owner | PRODUCT OWNER | Product owner |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 38 | 46 | 1 | 0.28% (0.15% to 0.48%) | 0.00% (0.00% to 0.03%) | -65% | 0% | 12% | not eligible | Computer Technician | Computer technician | Computer Technician Printers |
| 13 | 61 | 2 | 0.39% (0.19% to 0.64%) | 0.03% (0.00% to 0.08%) | -49% | 0% | 9% | not eligible | Technico-commercial | Commercial BtoB | Sedentary Technico-Commercial |
| 162 | 68 | 4 | 0.46% (0.26% to 0.69%) | 0.04% (0.01% to 0.07%) | -47% | 1% | 6% | not eligible | IT Project Leader | Project Leader | Project Leader Integration |
| 28 | 42 | 1 | 0.29% (0.17% to 0.41%) | 0.03% (0.00% to 0.08%) | -45% | 0% | 34% | not eligible | Sales Developer | Account Director / Client Development Director CJ Affiliate |  |
| 32 | 56 | 3 | 0.42% (0.25% to 0.59%) | 0.06% (0.00% to 0.13%) | -37% | 5% | 8% | not eligible | Supplier | Server | Server/s |
| 15 | 43 | 4 | 0.31% (0.19% to 0.47%) | 0.06% (0.02% to 0.12%) | -32% | 0% | 53% | not eligible | User Support Technician | USER SUPPORT TECHNICIAN | Specialist, Tech Service Sup |
| 140 | 37 | 5 | 0.23% (0.15% to 0.36%) | 0.05% (0.01% to 0.09%) | -31% | 23% | 7% | not eligible | Systems and Networks Engineer | System and network engineer | System and network |
| 157 | 36 | 5 | 0.36% (0.19% to 0.51%) | 0.10% (0.02% to 0.17%) | -28% | 1% | 7% | not eligible | MANAGER E-COMMERCE | Project Manager E-commerce Luxe | E-COMMERCE PROJECT MANAGE |
| 6 | 143 | 27 | 1.02% (0.63% to 1.57%) | 0.33% (0.18% to 0.49%) | -25% | 0% | 4% | eligible | Support Technician Level 2 | Technicien helpdesk N2 | Helpdesk N2 Technician |
| 156 | 86 | 22 | 0.57% (0.39% to 0.80%) | 0.28% (0.15% to 0.39%) | -17% | 35% | 14% | eligible | Cybersecurity engineer | Cybersecurity Engineer | PKI Engineer - Cybersecurity |
| 79 | 130 | 35 | 0.89% (0.66% to 1.14%) | 0.45% (0.31% to 0.60%) | -16% | 5% | 6% | eligible | IT Support Technician | Support Technician | Technicien support IT |
| 30 | 176 | 51 | 1.17% (0.96% to 1.43%) | 0.61% (0.44% to 0.77%) | -15% | 8% | 6% | eligible | Systems and Networks Administrator | Systems and Network Administrator | Systems |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
