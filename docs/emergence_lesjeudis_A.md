# Cluster series: lesjeudis, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

22,468 postings after 1,501 duplicates; 182 clusters plus noise; 0 postings without a label. Noise holds 25.5% of the postings.

Line: 0.10% of the quarter's weighted postings (the only line used to assess emergence). No cluster is excluded. 'Same-text ads' is the share of a cluster's postings whose descriptions begin with the same 80 characters (largest group); 'inferred title' is the share of its postings whose title was inferred from the description.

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

| quarter | at or above the share line | newly crossing (share) | returning after a dip | below the line now, at or above it earlier |
|---|---|---|---|---|
| 2024-Q3 | 164 | 0 | 0 | 0 |
| 2024-Q4 | 171 | 0 | 0 | 6 |
| 2025-Q1 | 168 | 0 | 3 | 12 |
| 2025-Q2 | 165 | 0 | 12 | 17 |
| 2025-Q3 | 159 | 0 | 9 | 23 |
| 2025-Q4 | 151 | 0 | 13 | 31 |
| 2026-Q1 | 163 | 0 | 24 | 19 |

Every test uses the point estimate of the share against the line (no interval is used to assess emergence). Newly crossing = at or above the line for the first time, in a quarter after the baseline. Returning after a dip = at or above the line now, below it in the previous quarter, at or above it in an earlier one: not an emerging occupation. The count of weighted postings is not used to assess emergence, because it moves with the weighted population of the board (see the coverage table).

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Clusters that reach the share line (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 106 | 436 | 2025-Q2 | 308 | 2.19% | 2024-Q3 | 4% | defense 95% | 2% | 0.46 | 435 | 0% | +1.39% (-0.32% to +2.77%) | Digital Project Manager | Digital Marketing Manager | Digital project manager |
| 153 | 317 | 2025-Q2 | 269 | 1.91% | 2024-Q3 | 3% | defense 84% | 3% | 0.28 | 317 | 0% | +0.32% (-0.42% to +1.48%) | SAP Consultant | Expert SAP HR TIME | SAP Consultant - Business Line SAP |
| 126 | 341 | 2024-Q4 | 248 | 1.99% | 2024-Q3 | 8% | defense 91% | 7% | 0.25 | 341 | 0% | -0.86% (-1.69% to +0.11%) | Business Analyst IT | Product owner / business analyst | IT Business Analyst |
| 26 | 103 | 2025-Q1 | 217 | 1.91% | 2024-Q3 | 1% | defense 100% | 17% | 0.23 | 102 | 0% | -0.78% (-2.34% to +0.46%) | Sales Developer | Head of Sector High Tech | High Tech Sales Advisor - Telephony - 35h |
| 108 | 213 | 2025-Q2 | 199 | 1.41% | 2024-Q3 | 17% | defense 68% | 2% | 0.25 | 212 | 0% | +0.03% (-0.75% to +0.87%) | Head of the IT project | Boss the project it | Head of IT |
| 9 | 205 | 2025-Q1 | 195 | 1.71% | 2024-Q3 | 0% | defense 100% | 6% | 0.16 | 205 | 0% | +0.69% (-1.36% to +2.50%) | Support Technician Level 2 | Helpdesk Technician N2 | Helpdesk Technician N1 |
| 88 | 142 | 2024-Q3 | 186 | 1.45% | 2024-Q3 | 13% | defense 100% | 6% | 0.19 | 142 | 0% | -0.35% (-0.56% to -0.14%) | Management Controller | Product Manager Cybersecurity on permanent contract | Permanent co |
| 111 | 264 | 2025-Q3 | 182 | 1.38% | 2024-Q3 | 3% | defense 89% | 4% | 0.11 | 263 | 0% | +0.20% (-0.53% to +1.25%) | QA Tester | QA Engineer | Automatic Tester |
| 40 | 216 | 2025-Q2 | 182 | 1.29% | 2024-Q3 | 5% | defense 71% | 3% | 0.30 | 216 | 0% | -0.33% (-0.67% to -0.07%) | Tech Lead | Tech Lead informatique | Tech lead |
| 78 | 251 | 2025-Q2 | 182 | 1.29% | 2024-Q3 | 13% | defense 88% | 6% | 0.08 | 251 | 0% | -0.53% (-1.19% to +0.40%) | Systems and Networks Administrator | Systems and Network Administrator | Systems Administr |
| 180 | 117 | 2026-Q1 | 180 | 1.44% | 2024-Q3 | 7% | defense 80% | 25% | 0.58 | 117 | 0% | -0.05% (-0.29% to +0.23%) | Consultant - Digital Transformation - Customer & Value | Manager - Digital Transformation  |
| 164 | 203 | 2025-Q2 | 180 | 1.28% | 2024-Q3 | 60% | defense 91% | 8% | 0.17 | 203 | 0% | +0.45% (-0.08% to +1.20%) | Embedded Software Engineer | Embedded software engineer | Embedded C++/QT Software Archite |
| 179 | 164 | 2026-Q1 | 175 | 1.41% | 2024-Q3 | 0% | defense 100% | 9% | 0.67 | 164 | 0% | -0.07% (-0.40% to +0.23%) | Consultant Data Advisory | Data Scientist Consultant - Marketing & Strategy | Senior Data  |
| 136 | 194 | 2024-Q3 | 174 | 1.36% | 2024-Q3 | 27% | defense 82% | 4% | 0.16 | 194 | 0% | +0.85% (-0.33% to +1.71%) | C++ Developer | Embedded C/C++ Developer | Developer C++ |
| 79 | 142 | 2024-Q3 | 170 | 1.32% | 2024-Q3 | 14% | defense 98% | 8% | 0.14 | 140 | 2% | +0.90% (+0.38% to +1.67%) | Linux System Engineer | Linux Systems Engineer | Linux & network engineer |
| 161 | 199 | 2024-Q3 | 170 | 1.32% | 2024-Q3 | 17% | defense 80% | 4% | 0.17 | 199 | 0% | -0.47% (-1.11% to +0.05%) | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 5 | 208 | 2025-Q3 | 168 | 1.27% | 2024-Q3 | 4% | defense 100% | 8% | 0.40 | 208 | 0% | +0.19% (-0.60% to +0.80%) | Proxy Product Owner | PRODUCT OWNER | Product Owner IAM |
| 45 | 234 | 2024-Q4 | 163 | 1.31% | 2024-Q3 | 1% | defense 100% | 20% | 0.30 | 234 | 0% | -0.11% (-0.75% to +0.35%) | Product Designer | UX RESEARCHER | Product Designer Senior |
| 3 | 130 | 2025-Q3 | 152 | 1.15% | 2024-Q3 | 3% | defense 50% | 16% | 0.25 | 130 | 0% | +0.07% (-0.29% to +0.40%) | Product Owner | Product Owner MedTech | Product Owner Technique |
| 117 | 135 | 2024-Q3 | 147 | 1.15% | 2024-Q3 | 14% | diversification 56% | 4% | 0.26 | 135 | 0% | +0.33% (-0.29% to +0.91%) | Cloud Engineer | Cloud engineer | Data Engineer Cloud |
| 0 | 110 | 2024-Q3 | 146 | 1.14% | 2024-Q3 | 6% | defense 100% | 6% | 0.10 | 109 | 1% | -0.03% (-0.35% to +0.34%) | Scrum Master | Release Manager | Scrum master |
| 122 | 186 | 2025-Q2 | 145 | 1.03% | 2024-Q3 | 8% | defense 100% | 5% | 0.21 | 184 | 1% | -0.03% (-0.53% to +0.34%) | IT Manager | Business Manager | IT manager |
| 162 | 183 | 2024-Q3 | 130 | 1.02% | 2024-Q3 | 50% | defense 86% | 9% | 0.09 | 183 | 0% | -0.29% (-1.09% to +0.39%) | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 102 | 142 | 2025-Q3 | 127 | 0.96% | 2024-Q3 | 67% | defense 100% | 9% | 0.34 | 141 | 1% | +0.20% (-0.16% to +0.79%) | Engineering Manager | Engineering Delivery Manager | Engineer Responsible Product Electron |
| 173 | 168 | 2025-Q2 | 124 | 0.88% | 2024-Q3 | 42% | defense 92% | 11% | 0.26 | 167 | 1% | +0.14% (-0.36% to +0.86%) | Project manager | Project Manager | Program Manager |
| 47 | 156 | 2025-Q2 | 122 | 0.87% | 2024-Q3 | 8% | defense 93% | 3% | 0.17 | 156 | 0% | +0.33% (-0.23% to +0.87%) | Full-Stack Java Developer Angular | Developer/full stack - Java and Angular | Developer Se |
| 85 | 91 | 2025-Q2 | 122 | 0.87% | 2024-Q3 | 16% | defense 78% | 5% | 0.10 | 91 | 0% | -0.10% (-0.46% to +0.33%) | Devops Engineer | Engineer Devops | DEVOPS engineer |
| 50 | 115 | 2025-Q2 | 120 | 0.85% | 2024-Q3 | 3% | defense 100% | 5% | 0.20 | 115 | 0% | +0.39% (-0.08% to +1.17%) | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 128 | 129 | 2024-Q3 | 120 | 0.93% | 2024-Q3 | 0% |  0% | 4% | 0.29 | 126 | 3% | -0.20% (-0.62% to +0.12%) | Power Platform Developer - Power Apps | Salesforce Consultant | Technical Expert Dynamics  |
| 96 | 129 | 2025-Q2 | 118 | 0.84% | 2024-Q3 | 4% | defense 69% | 5% | 0.43 | 129 | 0% | +0.70% (-0.01% to +1.15%) | Data Project Manager | Data project manager | Project Manager Data |
| 65 | 153 | 2025-Q3 | 117 | 0.88% | 2024-Q3 | 4% | defense 94% | 2% | 0.07 | 153 | 0% | +0.17% (-0.21% to +0.56%) | C# Developer | C#.NET Developer | Developer C# .NET |
| 167 | 118 | 2024-Q3 | 117 | 0.91% | 2024-Q3 | 25% | defense 96% | 7% | 0.30 | 118 | 0% | -0.13% (-0.38% to +0.20%) | Technical project manager | Technical Project Manager | Technical Program Manager |
| 23 | 112 | 2025-Q1 | 112 | 0.99% | 2024-Q3 | 25% | defense 73% | 34% | 0.26 | 112 | 0% | -0.39% (-1.15% to +0.70%) | Consultant - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project Leader - Aerol |
| 176 | 133 | 2025-Q2 | 108 | 0.76% | 2024-Q3 | 40% | defense 91% | 9% | 0.41 | 133 | 0% | +0.16% (-0.19% to +0.55%) | Cybersecurity engineer | Cybersecurity Engineer | Industrial Cybersecurity Engineer |
| 41 | 56 | 2024-Q3 | 106 | 0.83% | 2024-Q3 | 4% | reshoring 50% | 5% | 0.09 | 56 | 0% | +0.07% (-0.25% to +0.42%) | Java Developer | Freelance Java Developer | SOGETI Java Developer |
| 59 | 113 | 2025-Q2 | 105 | 0.75% | 2024-Q3 | 12% | defense 100% | 4% | 0.13 | 113 | 0% | -0.06% (-0.32% to +0.34%) | Java Development Engineer | Experienced Java Developer | Java & Efficiency CRM Technical E |
| 56 | 106 | 2025-Q2 | 103 | 0.73% | 2024-Q3 | 2% | defense 100% | 33% | 0.09 | 106 | 0% | +0.98% (-0.44% to +3.57%) | Java Developer - Financial Services | Internship - Java / Cobol Developer - Financial Serv |
| 107 | 122 | 2025-Q3 | 103 | 0.78% | 2024-Q3 | 13% | defense 92% | 5% | 0.30 | 120 | 2% | +0.10% (-0.51% to +1.12%) | Expert Active Directory | SEO Lead | SEO SEO |
| 119 | 103 | 2025-Q1 | 101 | 0.89% | 2024-Q3 | 7% | defense 76% | 18% | 0.20 | 103 | 0% | -0.35% (-0.89% to +0.09%) | Infrastructure Engineer | Cloud Engineer - Infrastructure | Senior Infrastructure Consulta |
| 97 | 81 | 2025-Q2 | 99 | 0.71% | 2024-Q3 | 8% | defense 81% | 2% | 0.37 | 81 | 0% | +0.15% (-0.43% to +0.80%) | Data Scientist - Innovation / Digital / Project / Organization | Data Analyst - Innovation |

## Newly crossing clusters (at or above the share line for the first time, after the baseline)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first crossing | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|
| - | | none | | | | |

## Returning after a dip (not counted as new)

At or above the line now, below it in the previous quarter, and at or above it in an earlier quarter: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|
| 151 | 49 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 63% | 10% | 0% | Software Architect - Defense & Security | Network Architect | Security Architect Solution  |
| 144 | 46 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 10% | 4% | 0% | Machine Learning Engineer | Machine Learning Research Engineer | Software development engi |
| 51 | 50 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 9% | 6% | 0% | Developer Fullstack | Developer FullStack | Developer Fullstack .NET |
| 77 | 54 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 12% | 7% | 0% | Data Engineer GCP | Experienced engineer/E Cloud GCP - Google Cloud Platform | DevOps Clou |
| 154 | 69 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 23% | 4% | 0% | Information Systems Manager | Head of information systems security | Responsible for infor |
| 99 | 59 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 39% | 10% | 0% | Software Development Engineer | ATC (Air Traffic Control) Software Development Engineer |  |
| 49 | 78 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 9% | 4% | 0% | Full Stack Developer | Full stack developer | Full Stack developer |
| 113 | 49 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 0% | 6% | 0% | Senior Data Scientist | Senior Economist | Data Scientist Senior Compliance |
| 133 | 64 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 5% | 5% | 0% | Senior Data Engineer | Data Engineer Senior | Senior PO Data Platform |
| 25 | 42 | returns 2025-Q2; at or above the line earlier in 2024-Q3 | 2% | 45% | 0% | User support technician | support technician | USER TECHNICIAN SUPPORT |
| 94 | 50 | returns 2025-Q2; at or above the line earlier in 2024-Q3 | 5% | 4% | 0% | IT Coordinator | Coordinator | IT coordinator |
| 175 | 50 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 6% | 6% | 0% | Network and Security Engineer | Security and Network Engineer | Network and security engin |
| 127 | 42 | returns 2025-Q2; at or above the line earlier in 2024-Q3 | 8% | 10% | 0% | Data Architect | DATA ARCHITECT | Experienced Data Architect |
| 114 | 45 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 19% | 7% | 0% | Team Leader IT | Team Leader Growth - Application Mobile | Support Lead IT BO FX |
| 143 | 43 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 12% | 5% | 0% | AWS Cloud Architect | Cloud solution architect - DSI | Functional Solution Architect, Seni |
| 41 | 56 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 4% | 5% | 0% | Java Developer | Freelance Java Developer | SOGETI Java Developer |
| 156 | 70 | returns 2025-Q3; at or above the line earlier in 2024-Q4, 2025-Q1 | 3% | 6% | 0% | IT Project Leader | Project Leader | Project Leader Integration |
| 12 | 87 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 7% | 0% | Computer support technician helpdesk | IT helpdesk support technician | Helpdesk technicia |
| 28 | 53 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 4% | 19% | 0% | Computational Engineer in Numerical Simulation in Bouguenais (44) | Manufacturing Installa |
| 116 | 48 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 10% | 0% | Data Analyst Power BI | Esports Business Intelligence Specialist | BI Developer |
| 84 | 43 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 3% | 5% | 0% | CTO | Chief Technology Officer | CTO - Fintech |
| 71 | 47 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 3% | 4% | 0% | Front-End Developer | Frontend Developer | Frontend Developer @ startup |
| 178 | 52 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 38% | 12% | 0% | Expert cybersecurity auditor - Cybersecurity | Cybersecurity Auditor | Technical Auditor - |
| 105 | 41 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 7% | 0% | MANAGER E-COMMERCE | Project Manager E-commerce Luxe | E-COMMERCE PROJECT MANAGER |
| 60 | 52 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 1% | 6% | 0% | JAVA Developer | Java Spring Developer | Java Developer - Stack Big Data - IA |
| 87 | 41 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 1% | 12% | 0% | Devops Engineer - Infrastructure | DevOps / Automation Engineer | DevOps Engineer - Infras |
| 44 | 41 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 2% | 7% | 0% | Fullstack Developer | Fullstack developer - REMOTE | Fullstack C++ Developer |
| 11 | 80 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 8% | 0% | Helpdesk Technician | Helpdesk Network Technician | Network Helpdesk Technician |
| 67 | 75 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 11% | 13% | 0% | IT Support Technician | Computer Support Technician | IT SUPPORT TECHNICIAN |
| 118 | 62 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 3% | 11% | 0% | Microsoft Azure Systems Engineer | Cloud Engineer Azure Confirmed | Azure SysOps Engineer |
| 110 | 48 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 33% | 4% | 0% | Software Tester | testing engineer | Test Engineer |
| 132 | 51 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 10% | 0% | IT Auditor Experienced Internal | IT Auditor - Internal | CROSS FI'IT Program - Double Tra |
| 64 | 42 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 1% | 5% | 0% | .NET Developer | Developer .NET | Net Developer |
| 66 | 46 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 2% | 9% | 0% | Lead developer back-end - Java | Back-End Java Developer | Back-end JAVA Developer |
| 158 | 40 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 8% | 0% | Head of the ERP project | ERP project manager | ERP Project Leader |
| 180 | 117 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 7% | 25% | 0% | Consultant - Digital Transformation - Customer & Value | Manager - Digital Transformation  |
| 85 | 91 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 16% | 5% | 0% | Devops Engineer | Engineer Devops | DEVOPS engineer |
| 23 | 112 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 25% | 34% | 0% | Consultant - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project Leader - Aerol |
| 56 | 106 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 2% | 33% | 0% | Java Developer - Financial Services | Internship - Java / Cobol Developer - Financial Serv |
| 139 | 120 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 82% | 37% | 0% | Alternation - IT recruitment/e - Lyon recruitment | Systems Engineer - Defense & Security  |
| 16 | 98 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 93% | 19% | 0% | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 48 | 76 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 12% | 37% | 0% | Full Stack Developer - Defense & Security | Expert Developer - Java Fullstack - Financial  |
| 91 | 56 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 21% | 0% | Programming Architect - Unannounced project | Animation programr | Gameplay Architect - Un |
| 163 | 73 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 74% | 19% | 0% | Radar Systems Engineer | Design Engineer - Tracking - Radar | Radar processing systems eng |
| 75 | 67 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 20% | 9% | 0% | Application Engineer | MES Application Engineer | Software Engineer - Applicative |
| 32 | 92 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 20% | 5% | 0% | Systems Integration Engineer | Web Integrator | Application integrator |
| 120 | 86 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 17% | 5% | 0% | Architect Solution | Architect Solutions | Architect Solution - Public Services |
| 140 | 72 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 2% | 4% | 0% | IT Compliance Officer | Legal Counsel IT | Enforcement Officer |
| 148 | 69 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 20% | 9% | 0% | Technical Architect | Architect SI | IT Architect |
| 165 | 65 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 48% | 6% | 0% | System Engineer | System engineer | System expert |
| 76 | 42 | returns 2026-Q1; at or above the line earlier in 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 12% | 5% | 0% | Site Reliability Engineer (SRE) | DevOps SRE | DevSecOps/SRE |
| 15 | 48 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 10% | 15% | 0% | Workstation Engineer | Workstation engineer | Windows Workstation Security Manager - DSI |
| 159 | 50 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 26% | 8% | 0% | Systems and Networks Engineer | System and network engineer | System and network developme |
| 34 | 41 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 10% | 0% | VIP Support Technician | VIP IT Technician | VIP Computer Technician |
| 83 | 44 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 11% | 9% | 0% | Lead DevOps | Tech Lead DevOps | Lead Devops |

## Largest rise in share, first usable period (2024-Q3) to last (2026-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|---|---|
| 180 | 117 | 0.37% (0.13% to 0.76%) | 1.44% (0.52% to 2.24%) | no | 7% | 25% | 0% | Consultant - Digital Transformation - Customer & Value | Manager - Digital Trans |
| 111 | 264 | 0.62% (0.42% to 0.90%) | 1.41% (0.87% to 1.74%) | no | 3% | 4% | 0% | QA Tester | QA Engineer | Automatic Tester |
| 50 | 115 | 0.11% (0.02% to 0.23%) | 0.80% (0.23% to 1.37%) | yes | 3% | 5% | 0% | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 179 | 164 | 0.80% (0.24% to 1.30%) | 1.41% (0.91% to 1.91%) | no | 0% | 9% | 0% | Consultant Data Advisory | Data Scientist Consultant - Marketing & Strategy | Se |
| 56 | 106 | 0.23% (0.06% to 0.56%) | 0.81% (0.30% to 1.67%) | no | 2% | 33% | 0% | Java Developer - Financial Services | Internship - Java / Cobol Developer - Fina |
| 92 | 90 | 0.19% (0.06% to 0.38%) | 0.64% (0.24% to 0.92%) | no | 6% | 6% | 0% | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 137 | 83 | 0.27% (0.07% to 0.49%) | 0.71% (0.22% to 1.57%) | no | 2% | 5% | 0% | PLM functional consultant | Functional Consultant | Functional Consultant INFOR  |
| 146 | 99 | 0.12% (0.03% to 0.32%) | 0.54% (0.38% to 0.73%) | yes | 10% | 3% | 0% | Data Manager | Manager Data (H-F) | Data Quality Manager |
| 42 | 52 | 0.13% (0.03% to 0.25%) | 0.54% (0.27% to 0.87%) | yes | 0% | 13% | 0% | JAVA/ANGULAR TECHNICAL LEADER | Tech lead Java / Angular / Craft | Tech Lead Jav |
| 61 | 66 | 0.17% (0.04% to 0.35%) | 0.58% (0.17% to 1.06%) | no | 1% | 11% | 0% | Roaming support/maintenance technician | IT Maintenance Technician | Itinerant L |
| 5 | 208 | 0.84% (0.64% to 0.98%) | 1.25% (0.80% to 1.94%) | no | 4% | 8% | 0% | Proxy Product Owner | PRODUCT OWNER | Product Owner IAM |
| 119 | 103 | 0.21% (0.05% to 0.46%) | 0.59% (0.42% to 0.73%) | no | 7% | 18% | 0% | Infrastructure Engineer | Cloud Engineer - Infrastructure | Senior Infrastructur |
| 3 | 130 | 0.23% (0.10% to 0.38%) | 0.59% (0.19% to 1.04%) | no | 3% | 16% | 0% | Product Owner | Product Owner MedTech | Product Owner Technique |
| 16 | 98 | 0.31% (0.08% to 0.70%) | 0.67% (0.42% to 1.01%) | no | 93% | 19% | 0% | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 49 | 78 | 0.16% (0.05% to 0.37%) | 0.51% (0.24% to 0.94%) | no | 9% | 4% | 0% | Full Stack Developer | Full stack developer | Full Stack developer |

## Clusters with a flagged share above the board's overall flagged share (14.0%), largest first

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 104 | 69 | 64 | 95% | defense 98% | 0.37% | 2024-Q3 | 30% | 0.33 | 69 | 0% | -0.25% (-0.54% to +0.11%) | Project Delivery Manager - Defence & Security | Air Traffic Management Project Manager - D |
| 16 | 98 | 90 | 93% | defense 100% | 0.60% | 2024-Q3 | 19% | 0.41 | 98 | 0% | +0.08% (-0.23% to +0.46%) | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 139 | 120 | 96 | 82% | defense 100% | 0.66% | 2024-Q3 | 37% | 0.28 | 120 | 0% | +0.42% (-0.37% to +1.67%) | Alternation - IT recruitment/e - Lyon recruitment | Systems Engineer - Defense & Security  |
| 157 | 101 | 77 | 75% | defense 84% | 0.68% | 2024-Q3 | 37% | 0.62 | 101 | 0% | -0.00% (-0.28% to +0.32%) | HEAD KITCHEN SATELLITE | #ET14R Navigation System Engineer | SATELLITE KITCHEN MANAGER |
| 163 | 73 | 57 | 74% | defense 97% | 0.64% | 2024-Q3 | 19% | 0.34 | 73 | 0% | -0.36% (-0.57% to -0.18%) | Radar Systems Engineer | Design Engineer - Tracking - Radar | Radar processing systems eng |
| 102 | 142 | 97 | 67% | defense 100% | 0.96% | 2024-Q3 | 9% | 0.34 | 141 | 1% | +0.20% (-0.16% to +0.79%) | Engineering Manager | Engineering Delivery Manager | Engineer Responsible Product Electron |
| 151 | 49 | 31 | 63% | defense 100% | 0.46% | 2024-Q3 | 10% | 0.26 | 49 | 0% | -0.03% (-0.19% to +0.27%) | Software Architect - Defense & Security | Network Architect | Security Architect Solution  |
| 109 | 127 | 69 | 61% | defense 97% | 0.68% | 2024-Q3 | 8% | 0.33 | 127 | 0% | -0.23% (-0.65% to +0.28%) | Software validation engineer | Software Validation Engineer | Validation engineer test ben |
| 164 | 203 | 117 | 60% | defense 91% | 1.28% | 2024-Q3 | 8% | 0.17 | 203 | 0% | +0.45% (-0.08% to +1.20%) | Embedded Software Engineer | Embedded software engineer | Embedded C++/QT Software Archite |
| 171 | 112 | 70 | 58% | defense 81% | 0.71% | 2024-Q3 | 6% | 0.09 | 112 | 0% | -0.09% (-0.60% to +0.46%) | Electronics Engineer | Electronic Methods Engineer | Engineer Electronic Methods |
| 149 | 77 | 40 | 56% | defense 98% | 0.62% | 2024-Q3 | 5% | 0.19 | 76 | 1% | -0.32% (-0.46% to -0.18%) | System Architect | Software Architect | System architect |
| 162 | 183 | 101 | 50% | defense 86% | 1.02% | 2024-Q3 | 9% | 0.09 | 183 | 0% | -0.29% (-1.09% to +0.39%) | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 165 | 65 | 29 | 48% | defense 88% | 0.43% | 2024-Q3 | 6% | 0.24 | 65 | 0% | -0.37% (-0.69% to -0.17%) | System Engineer | System engineer | System expert |
| 27 | 104 | 45 | 45% | defense 99% | 0.50% | 2024-Q3 | 12% | 0.32 | 104 | 0% | +0.49% (+0.01% to +0.82%) | PMO | Project Management Officer | PMO IT |
| 173 | 168 | 74 | 42% | defense 92% | 0.88% | 2024-Q3 | 11% | 0.26 | 167 | 1% | +0.14% (-0.36% to +0.86%) | Project manager | Project Manager | Program Manager |
| 176 | 133 | 44 | 40% | defense 91% | 0.76% | 2024-Q3 | 9% | 0.41 | 133 | 0% | +0.16% (-0.19% to +0.55%) | Cybersecurity engineer | Cybersecurity Engineer | Industrial Cybersecurity Engineer |
| 99 | 59 | 25 | 39% | defense 73% | 0.49% | 2024-Q3 | 10% | 0.11 | 59 | 0% | +0.38% (-0.07% to +1.02%) | Software Development Engineer | ATC (Air Traffic Control) Software Development Engineer |  |
| 170 | 48 | 19 | 38% | defense 93% | 0.50% | 2024-Q3 | 10% | 0.20 | 48 | 0% | +0.09% (-0.34% to +0.77%) | Engineer Electronic Quality | Electronic Quality Engineer | Electronic quality engineer |
| 178 | 52 | 19 | 38% | defense 58% | 0.29% | 2024-Q3 | 12% | 0.17 | 52 | 0% | -0.13% (-0.36% to +0.21%) | Expert cybersecurity auditor - Cybersecurity | Cybersecurity Auditor | Technical Auditor - |
| 100 | 41 | 16 | 36% | defense 85% | 0.24% | 2024-Q3 | 10% | 0.49 | 41 | 0% | -0.17% (-0.31% to -0.06%) | Systems Engineer | Inside Systems Engineer | Bare Metal Systems Engineer |
| 110 | 48 | 16 | 33% | defense 94% | 0.31% | 2024-Q3 | 4% | 0.13 | 48 | 0% | +0.12% (-0.22% to +0.65%) | Software Tester | testing engineer | Test Engineer |
| 129 | 43 | 13 | 30% | defense 52% | 0.46% | 2025-Q2 | 7% | 0.34 | 43 | 0% | +0.00% (-0.09% to +0.15%) | Cloud project manager | Senior Digital Project Manager - Cloud Platform Engineering | Solu |
| 147 | 41 | 13 | 30% | defense 100% | 0.31% | 2024-Q4 | 37% | 0.37 | 41 | 0% | -0.05% (-0.17% to +0.08%) | Embedded Linux development engineer office study | Embedded development engineer - Linux e |
| 168 | 53 | 17 | 27% | defense 89% | 0.40% | 2024-Q3 | 13% | 0.14 | 53 | 0% | -0.15% (-0.44% to +0.06%) | Industrial IT Project Manager | Project Manager - Transformation IT - Services Publics | I |
| 136 | 194 | 56 | 27% | defense 82% | 1.36% | 2024-Q3 | 4% | 0.16 | 194 | 0% | +0.85% (-0.33% to +1.71%) | C++ Developer | Embedded C/C++ Developer | Developer C++ |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2): 182. Share in the first 3 usable period(s) (2024-Q3, 2024-Q4, 2025-Q1) against the last 3 (2025-Q3, 2025-Q4, 2026-Q1), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (4 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 10. Clearly down: 8. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 2. Not clear: 162.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | same-text ads | top titles |
|---|---|---|---|---|---|---|---|---|
| 22 | 1 | 16 | 0.01% (0.00% to 0.05%) | 0.23% (0.09% to 0.37%) | +116% | 1% | 5% | Depreciation Full stack | Depreciation Fullstack | Depreciation Fullstack Java / |
| 129 | 9 | 26 | 0.05% (0.02% to 0.09%) | 0.40% (0.21% to 0.63%) | +70% | 30% | 7% | Cloud project manager | Senior Digital Project Manager - Cloud Platform Engineer |
| 77 | 15 | 34 | 0.09% (0.05% to 0.14%) | 0.40% (0.26% to 0.57%) | +47% | 12% | 7% | Data Engineer GCP | Experienced engineer/E Cloud GCP - Google Cloud Platform | D |
| 113 | 13 | 28 | 0.08% (0.03% to 0.15%) | 0.38% (0.21% to 0.54%) | +46% | 0% | 6% | Senior Data Scientist | Senior Economist | Data Scientist Senior Compliance |
| 49 | 29 | 34 | 0.17% (0.10% to 0.27%) | 0.54% (0.31% to 0.81%) | +33% | 9% | 4% | Full Stack Developer | Full stack developer | Full Stack developer |
| 3 | 59 | 63 | 0.33% (0.24% to 0.44%) | 0.96% (0.61% to 1.27%) | +31% | 3% | 16% | Product Owner | Product Owner MedTech | Product Owner Technique |
| 6 | 24 | 34 | 0.18% (0.09% to 0.27%) | 0.50% (0.30% to 0.74%) | +29% | 0% | 8% | Product Owner Data | Data Product Owner | Product Owner DATA QUALITY |
| 50 | 32 | 55 | 0.24% (0.14% to 0.34%) | 0.62% (0.40% to 0.89%) | +27% | 3% | 5% | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 5 | 97 | 98 | 0.70% (0.55% to 0.88%) | 1.29% (0.98% to 1.66%) | +16% | 4% | 8% | Proxy Product Owner | PRODUCT OWNER | Product Owner IAM |
| 111 | 115 | 113 | 0.93% (0.69% to 1.15%) | 1.54% (1.21% to 1.79%) | +13% | 3% | 4% | QA Tester | QA Engineer | Automatic Tester |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | same-text ads | top titles |
|---|---|---|---|---|---|---|---|---|
| 31 | 49 | 1 | 0.30% (0.16% to 0.49%) | 0.00% (0.00% to 0.02%) | -65% | 1% | 11% | Computer Technician | Computer technician | Computer Technician Printers |
| 20 | 75 | 5 | 0.45% (0.27% to 0.70%) | 0.04% (0.01% to 0.10%) | -44% | 3% | 7% | Technical/Commercial | Commercial BtoB | Sedentary Technico-Commercial |
| 156 | 65 | 5 | 0.41% (0.24% to 0.62%) | 0.05% (0.01% to 0.10%) | -41% | 3% | 6% | IT Project Leader | Project Leader | Project Leader Integration |
| 8 | 41 | 2 | 0.29% (0.17% to 0.45%) | 0.04% (0.00% to 0.09%) | -40% | 0% | 58% | User Support Technician | Specialist, Tech Service Sup | Mobile User Support Tec |
| 159 | 41 | 6 | 0.26% (0.17% to 0.39%) | 0.06% (0.01% to 0.09%) | -32% | 26% | 8% | Systems and Networks Engineer | System and network engineer | System and network |
| 91 | 44 | 9 | 0.37% (0.21% to 0.56%) | 0.09% (0.02% to 0.20%) | -29% | 0% | 21% | Programming Architect - Unannounced project | Animation programr | Gameplay Arch |
| 9 | 157 | 31 | 1.22% (0.73% to 1.80%) | 0.40% (0.25% to 0.57%) | -24% | 0% | 6% | Support Technician Level 2 | Helpdesk Technician N2 | Helpdesk Technician N1 |
| 78 | 161 | 49 | 1.06% (0.87% to 1.30%) | 0.57% (0.42% to 0.72%) | -14% | 13% | 6% | Systems and Networks Administrator | Systems and Network Administrator | Systems |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
