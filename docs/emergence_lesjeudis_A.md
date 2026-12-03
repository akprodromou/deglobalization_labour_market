# Cluster series: lesjeudis, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

22,468 postings after 1,501 duplicates; 171 clusters plus noise; 0 postings without a label. Noise holds 25.0% of the postings.

Line: 0.10% of the quarter's weighted postings (the only line used to assess emergence). Eligible = crosses the line and its largest template group holds under 30% of its postings and at most 50% of its postings lack a title. Eligible clusters: 161 of 171.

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
| 2024-Q3 | 155 | 0 | 0 | 0 |
| 2024-Q4 | 157 | 0 | 0 | 5 |
| 2025-Q1 | 155 | 0 | 5 | 11 |
| 2025-Q2 | 153 | 0 | 9 | 18 |
| 2025-Q3 | 147 | 0 | 10 | 24 |
| 2025-Q4 | 138 | 0 | 12 | 33 |
| 2026-Q1 | 153 | 0 | 25 | 18 |

Every test uses the point estimate of the share against the line (no interval is used to assess emergence). Newly crossing = at or above the line for the first time, in a quarter after the baseline. Returning after a dip = at or above the line now, below it in the previous quarter, at or above it in an earlier one: not an emerging occupation. The count of weighted postings is not used to assess emergence, because it moves with the weighted population of the board (see the coverage table).

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Eligible clusters (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 119 | 748 | 2024-Q3 | 556 | 4.34% | 2024-Q3 | 24% | defense 92% | 4% | 0.33 | 0% | - | Enterprise Architect | Architecte Cloud | Data Architect |
| 154 | 497 | 2025-Q2 | 383 | 2.72% | 2024-Q3 | 3% | defense 89% | 2% | 0.26 | 0% | - | Consultant SAP | SAP Project Manager | SAP Database Manager |
| 158 | 420 | 2025-Q2 | 310 | 2.20% | 2024-Q3 | 4% | defense 95% | 2% | 0.47 | 0% | - | Digital Project Manager | Digital Marketing Manager | Digital project manager |
| 69 | 416 | 2025-Q3 | 272 | 2.06% | 2024-Q3 | 8% | defense 92% | 3% | 0.11 | 0% | - | QA Tester | QA Engineer | Automatic Tester |
| 110 | 250 | 2024-Q3 | 259 | 2.02% | 2024-Q3 | 17% | defense 77% | 2% | 0.16 | 0% | - | Senior DevOps Engineer | DevSecOps Engineer | Engineer DevOps |
| 61 | 290 | 2024-Q4 | 205 | 1.65% | 2024-Q3 | 8% | defense 81% | 8% | 0.28 | 0% | - | Business Analyst IT | IT Business Analyst | Business Analyst - Services Publics |
| 23 | 58 | 2025-Q1 | 198 | 1.75% | 2025-Q1 | 0% |  0% | 29% | 0.23 | 0% | - | Head of Sector High Tech | High Tech Sales Advisor - Telephony - 35h | Manager Régional Hi |
| 86 | 185 | 2024-Q3 | 190 | 1.49% | 2024-Q3 | 15% | defense 99% | 6% | 0.17 | 2% | - | Linux System Engineer | Linux Systems Engineer | Linux & network engineer |
| 11 | 209 | 2025-Q3 | 189 | 1.43% | 2024-Q3 | 3% | defense 100% | 8% | 0.43 | 0% | - | Proxy Product Owner | PRODUCT OWNER | Product owner |
| 33 | 215 | 2025-Q2 | 186 | 1.32% | 2024-Q3 | 11% | defense 96% | 11% | 0.12 | 0% | - | Full-Stack Java Developer Angular | Full Stack Developer - Defense & Security | Expert Dev |
| 170 | 109 | 2026-Q1 | 182 | 1.46% | 2024-Q3 | 9% | defense 70% | 24% | 0.56 | 0% | - | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) senior formati |
| 30 | 266 | 2024-Q3 | 179 | 1.40% | 2024-Q3 | 18% | defense 92% | 6% | 0.09 | 0% | - | Systems and Networks Administrator | Systems and Network Administrator | Systems Administr |
| 25 | 248 | 2024-Q4 | 178 | 1.43% | 2024-Q3 | 2% | defense 100% | 19% | 0.29 | 0% | - | Product Designer | UX RESEARCHER | Product Designer Senior |
| 104 | 194 | 2024-Q3 | 176 | 1.37% | 2024-Q3 | 27% | defense 80% | 4% | 0.15 | 0% | - | C++ Developer | Embedded C/C++ Developer | Developer C++ |
| 107 | 207 | 2025-Q2 | 174 | 1.23% | 2024-Q3 | 60% | defense 92% | 8% | 0.18 | 0% | - | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 98 | 175 | 2025-Q1 | 156 | 1.37% | 2024-Q3 | 3% | defense 87% | 4% | 0.42 | 0% | - | Front-End Developer | Front-End Engineer | ReactJS Developer |
| 6 | 187 | 2024-Q4 | 152 | 1.22% | 2024-Q3 | 1% | defense 100% | 4% | 0.18 | 0% | - | Support Technician Level 2 | Technicien helpdesk N2 | Helpdesk N2 Technician |
| 71 | 176 | 2025-Q2 | 149 | 1.06% | 2024-Q3 | 4% | defense 56% | 3% | 0.33 | 0% | - | Tech Lead | Tech Lead informatique | Tech lead |
| 109 | 104 | 2025-Q2 | 149 | 1.06% | 2024-Q3 | 11% | defense 100% | 5% | 0.08 | 0% | - | Devops Engineer | Engineer Devops | DEVOPS engineer |
| 169 | 144 | 2026-Q1 | 142 | 1.14% | 2024-Q3 | 1% | defense 100% | 8% | 0.63 | 0% | - | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data Marketing  |
| 0 | 123 | 2024-Q3 | 142 | 1.10% | 2024-Q3 | 6% | defense 100% | 7% | 0.12 | 1% | - | Scrum Master | Coach Agile | Scrum master |
| 126 | 101 | 2024-Q3 | 141 | 1.10% | 2024-Q3 | 15% | defense 100% | 9% | 0.20 | 0% | - | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 106 | 191 | 2024-Q3 | 130 | 1.02% | 2024-Q3 | 50% | defense 87% | 9% | 0.09 | 0% | - | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 125 | 137 | 2024-Q3 | 130 | 1.02% | 2024-Q3 | 12% | diversification 50% | 4% | 0.27 | 0% | - | Cloud Engineer | Cloud engineer | Cloud Engineer - Infrastructure |
| 118 | 147 | 2025-Q3 | 129 | 0.98% | 2024-Q3 | 67% | defense 100% | 11% | 0.33 | 1% | - | Engineering Manager | Engineering Delivery Manager | Engineer Responsible Product Electron |
| 35 | 136 | 2026-Q1 | 128 | 1.02% | 2024-Q3 | 3% | defense 100% | 5% | 0.19 | 0% | - | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 165 | 110 | 2024-Q3 | 123 | 0.96% | 2024-Q3 | 24% | defense 96% | 5% | 0.36 | 0% | - | Technical project manager | Technical Project Manager | Technical Program Manager |
| 12 | 60 | 2025-Q3 | 122 | 0.92% | 2024-Q3 | 3% | defense 75% | 13% | 0.21 | 0% | - | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 79 | 178 | 2024-Q4 | 120 | 0.97% | 2024-Q3 | 11% | defense 100% | 6% | 0.09 | 0% | - | IT Support Technician | Support Technician | Technicien support IT |
| 83 | 160 | 2026-Q1 | 119 | 0.96% | 2024-Q3 | 4% | defense 93% | 2% | 0.07 | 0% | - | C# Developer | C#.NET Developer | Developer C# .NET |
| 117 | 105 | 2025-Q2 | 116 | 0.82% | 2024-Q3 | 4% | defense 64% | 5% | 0.41 | 0% | - | Data Project Manager | Data project manager | Project Manager Data |
| 55 | 151 | 2026-Q1 | 115 | 0.92% | 2024-Q3 | 9% | defense 97% | 12% | 0.18 | 0% | - | Tech Lead - Full Stack - Defense & Security | LEADER TECHNIQUE JAVA/ANGULAR | Tech lead Ja |
| 147 | 113 | 2026-Q1 | 111 | 0.89% | 2024-Q3 | 29% | defense 59% | 12% | 0.29 | 0% | - | Consultant GRC | IAM Cybersecurity Consultant | Cybersecurity Consultant |
| 161 | 120 | 2024-Q4 | 110 | 0.88% | 2024-Q3 | 19% | defense 76% | 3% | 0.21 | 1% | - | Head of the IT project | Head of IT | Head of Infrastructure Project |
| 156 | 133 | 2025-Q2 | 110 | 0.78% | 2024-Q3 | 42% | defense 89% | 14% | 0.38 | 0% | - | Cybersecurity engineer | Cybersecurity Engineer | PKI Engineer - Cybersecurity |
| 168 | 119 | 2025-Q2 | 110 | 0.78% | 2024-Q3 | 28% | defense 92% | 4% | 0.24 | 1% | - | Project manager | Project Manager | Project manager if |
| 99 | 85 | 2025-Q2 | 108 | 0.76% | 2024-Q3 | 5% | defense 73% | 2% | 0.37 | 0% | - | Data Scientist - Innovation / Digital / Project / Organization | Data Analyst - Innovation |
| 151 | 159 | 2025-Q2 | 108 | 0.76% | 2024-Q3 | 7% | defense 52% | 2% | 0.17 | 0% | - | IT Project Manager | IT project manager | Confirmed IT project manager |
| 114 | 132 | 2025-Q2 | 105 | 0.75% | 2024-Q3 | 55% | defense 85% | 8% | 0.10 | 0% | - | Electronics Engineer | Electronic Methods Engineer | Engineer Electronic Methods |
| 132 | 129 | 2025-Q1 | 103 | 0.90% | 2024-Q3 | 9% | defense 100% | 4% | 0.30 | 0% | - | Application Manager | Application project manager | Application Project Leader |

## Newly crossing clusters (at or above the share line for the first time, after the baseline)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first crossing | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| - | | none | | | | | |

## Returning after a dip (not counted as new)

At or above the line now, below it in the previous quarter, and at or above it in an earlier quarter: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|
| 129 | 53 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 4% | 9% | 0% | eligible | Talent Acquisition IT | Senior Tech Recruiter - Education / Formation / Recrutement | Tale |
| 121 | 74 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 16% | 5% | 0% | eligible | Cyber Security Pre-Sales Engineer | Architect - Network and Pre-Sales | Pre Sales DATA |
| 91 | 47 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 0% | 9% | 0% | eligible | Senior Java Developer | Developer Java Senior | Senior Java Developer Vannes - (44-46K €) |
| 97 | 45 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 9% | 4% | 0% | eligible | Machine Learning Engineer | Machine Learning Research Engineer | Software development engi |
| 122 | 45 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 0% | 9% | 0% | eligible | Consultant ServiceNow | ServiceNow Developer | ServiceNow Functional Consultant |
| 72 | 72 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 1% | 18% | 0% | eligible | IT Technician | IT technician/IT | IT TECHNICIAN |
| 166 | 51 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 7% | 4% | 0% | eligible | Consultant IT Customer relationship | Consultant IT | Consultant IT Solution Designer |
| 53 | 64 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 4% | 5% | 0% | eligible | Senior Data Engineer | Data Engineer Senior | Senior PO Data Platform |
| 108 | 71 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 46% | 4% | 0% | eligible | System Engineer | System engineer | System expert |
| 43 | 49 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 0% | 4% | 0% | eligible | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 36 | 61 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 12% | 3% | 0% | eligible | Full Stack Developer | Full stack developer | Full Stack developer |
| 124 | 43 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 5% | 7% | 0% | eligible | Microsoft Azure Systems Engineer | Cloud Engineer Azure Confirmed | Azure SysOps Engineer |
| 152 | 49 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 20% | 6% | 0% | eligible | Team Leader IT | Head of Team Consulting | Team Leader Growth - Application Mobile |
| 155 | 42 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 10% | 7% | 0% | eligible | Network and Security Engineer | Security and Network Engineer | Network and security engin |
| 12 | 60 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4 | 3% | 13% | 0% | eligible | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 162 | 72 | returns 2025-Q3; at or above the line earlier in 2024-Q4, 2025-Q1 | 3% | 6% | 0% | eligible | IT Project Leader | Project Leader | Project Leader Integration |
| 18 | 53 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 8% | 0% | eligible | Computer support technician helpdesk | Helpdesk technician | Hotline IT Technician |
| 21 | 53 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 4% | 19% | 0% | eligible | Computational Engineer in Numerical Simulation in Bouguenais (44) | Manufacturing Installa |
| 149 | 58 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 39% | 10% | 0% | eligible | Expert cybersecurity auditor - Cybersecurity | Cybersecurity Auditor | Technical Auditor - |
| 136 | 49 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 25% | 8% | 0% | eligible | Operations Technician | Transport Operator | IT Operations Technician |
| 88 | 46 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 3% | 4% | 0% | eligible | CTO | Chief Technology Officer | CTO - Fintech |
| 8 | 42 | returns 2025-Q3; at or above the line earlier in 2024-Q4, 2025-Q1 | 4% | 24% | 0% | eligible | Product Owner | Product Owner Meeting & Event | Product Owner RPA |
| 93 | 41 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 33% | 10% | 0% | eligible | Systems Engineer | Inside Systems Engineer | Junior Systems Modeling Engineer |
| 81 | 40 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 18% | 0% | eligible | Roaming support/maintenance technician | Itinerant Local Technician | Maintenance Technici |
| 126 | 101 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 15% | 9% | 0% | eligible | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 157 | 43 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 1% | 7% | 0% | eligible | MANAGER E-COMMERCE | Project Manager E-commerce Luxe | E-COMMERCE PROJECT MANAGER |
| 95 | 54 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 1% | 6% | 0% | eligible | JAVA Developer | Java Spring Developer | JAVA Developer/ Functional Analyst |
| 19 | 83 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 6% | 0% | eligible | Helpdesk Technician | IT helpdesk support technician | HelpDesk Support Technician |
| 32 | 63 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 14% | 8% | 0% | eligible | Supplier | Server | Server/s |
| 34 | 40 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 2% | 8% | 0% | eligible | Fullstack Developer | Fullstack developer - REMOTE | Fullstack C++ Developer |
| 159 | 51 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 5% | 4% | 0% | eligible | IT Coordinator | Coordinator | IT coordinator |
| 4 | 47 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 5% | 4% | 0% | eligible | DevOps Engineer | DevOps Specialist | DevOps Support Engineer |
| 134 | 51 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 10% | 0% | eligible | IT Auditor Experienced Internal | IT Auditor - Internal | CROSS FI'IT Program - Double Tra |
| 84 | 40 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 1% | 5% | 0% | eligible | .NET Developer | Developer .NET | .NET Visual Studio Developer |
| 115 | 41 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4 | 32% | 10% | 0% | eligible | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 170 | 109 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 9% | 24% | 0% | eligible | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) senior formati |
| 109 | 104 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 11% | 5% | 0% | eligible | Devops Engineer | Engineer Devops | DEVOPS engineer |
| 73 | 87 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 3% | 39% | 0% | not eligible | Java Developer - Financial Services | Internship - Java / Cobol Developer - Financial Serv |
| 116 | 101 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 11% | 7% | 0% | eligible | PhD Position Type-based security properties assurance in operating systems | PhD Position  |
| 7 | 100 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 26% | 37% | 0% | not eligible | Consultant(e) - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project Leader - Ae |
| 128 | 99 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 94% | 47% | 0% | not eligible | Systems Engineer - Defense & Security | Experienced Developer Engineer C/C++/Qt Applicatio |
| 9 | 101 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 93% | 19% | 0% | eligible | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 113 | 69 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 70% | 19% | 0% | eligible | Radar Systems Engineer | Design Engineer - Tracking - Radar | Radar processing systems eng |
| 46 | 65 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 20% | 9% | 0% | eligible | Application Engineer | MES Application Engineer | Software Engineer - Applicative |
| 47 | 90 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 21% | 6% | 0% | eligible | Systems Integration Engineer | Web Integrator | Application integrator |
| 67 | 47 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 0% | 26% | 0% | eligible | Programming Architect - Unannounced project | Gameplay Architect - Unannounced project | L |
| 58 | 81 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 7% | 25% | 0% | eligible | Data Engineer - Financial Services | Data Engineer - Services Financiers | Data Engineer - |
| 85 | 41 | returns 2026-Q1; at or above the line earlier in 2025-Q1, 2025-Q2, 2025-Q3 | 12% | 5% | 0% | eligible | Site Reliability Engineer (SRE) | DevOps SRE | DevSecOps/SRE |
| 15 | 47 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 53% | 0% | not eligible | User Support Technician | USER SUPPORT TECHNICIAN | Specialist, Tech Service Sup |
| 14 | 48 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 10% | 15% | 0% | eligible | Workstation Engineer | Workstation engineer | Windows Workstation Security Manager - DSI |
| 48 | 41 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 10% | 0% | eligible | VIP Support Technician | VIP IT Technician | VIP Computer Technician |
| 24 | 47 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 19% | 28% | 0% | eligible | RSSI | Experienced Network Engineer - DSI | Experienced network engineer - DSI |
| 96 | 43 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 12% | 9% | 0% | eligible | Lead DevOps | Tech Lead DevOps | Lead Devops |
| 140 | 45 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 23% | 7% | 0% | eligible | Systems and Networks Engineer | System and network engineer | System and network developme |

## Largest rise in share, first usable period (2024-Q3) to last (2026-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | top template | without title | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 170 | 109 | 0.33% (0.11% to 0.73%) | 1.46% (0.50% to 2.22%) | no | 9% | 24% | 0% | eligible | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) seni |
| 35 | 136 | 0.17% (0.05% to 0.31%) | 1.02% (0.52% to 1.50%) | yes | 3% | 5% | 0% | eligible | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 73 | 87 | 0.21% (0.05% to 0.54%) | 0.85% (0.39% to 1.57%) | no | 3% | 39% | 0% | not eligible | Java Developer - Financial Services | Internship - Java / Cobol Developer - Fina |
| 69 | 416 | 1.19% (0.70% to 2.01%) | 1.83% (1.30% to 2.08%) | no | 8% | 3% | 0% | eligible | QA Tester | QA Engineer | Automatic Tester |
| 82 | 97 | 0.15% (0.03% to 0.34%) | 0.75% (0.28% to 1.23%) | no | 4% | 6% | 0% | eligible | Systems and Networks Technician | Computer network technician | Multipurpose IT  |
| 52 | 89 | 0.18% (0.09% to 0.41%) | 0.64% (0.26% to 0.92%) | no | 6% | 6% | 0% | eligible | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 11 | 209 | 0.79% (0.56% to 0.92%) | 1.21% (0.69% to 1.86%) | no | 3% | 8% | 0% | eligible | Proxy Product Owner | PRODUCT OWNER | Product owner |
| 169 | 144 | 0.73% (0.32% to 1.12%) | 1.14% (0.62% to 1.72%) | no | 1% | 8% | 0% | eligible | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data  |
| 33 | 215 | 0.59% (0.32% to 0.76%) | 0.99% (0.70% to 1.35%) | no | 11% | 11% | 0% | eligible | Full-Stack Java Developer Angular | Full Stack Developer - Defense & Security |  |
| 153 | 86 | 0.27% (0.09% to 0.47%) | 0.64% (0.18% to 1.55%) | no | 2% | 5% | 0% | eligible | PLM functional consultant | Functional Consultant | Functional Consultant INFOR  |
| 43 | 49 | 0.02% (0.00% to 0.08%) | 0.39% (0.12% to 0.69%) | yes | 0% | 4% | 0% | eligible | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 142 | 98 | 0.17% (0.03% to 0.40%) | 0.54% (0.39% to 0.73%) | no | 10% | 3% | 0% | eligible | Data Manager | Manager Data (H-F) | Data Quality Manager |
| 9 | 101 | 0.31% (0.07% to 0.66%) | 0.67% (0.41% to 1.06%) | no | 93% | 19% | 0% | eligible | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 83 | 160 | 0.65% (0.30% to 1.01%) | 0.96% (0.70% to 1.30%) | no | 4% | 2% | 0% | eligible | C# Developer | C#.NET Developer | Developer C# .NET |
| 7 | 100 | 0.24% (0.05% to 0.41%) | 0.54% (0.12% to 0.89%) | no | 26% | 37% | 0% | not eligible | Consultant(e) - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project L |

## Clusters with the largest flagged share (at least 10 flagged postings taken, not template-dominated)

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | top template | HHI norm | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 9 | 101 | 93 | 93% | defense 100% | 0.63% | 2024-Q3 | 19% | 0.41 | 0% | - | IVVQ Engineer | IVVQ engineer | Engineer IVVQ |
| 113 | 69 | 52 | 70% | defense 97% | 0.68% | 2024-Q3 | 19% | 0.36 | 0% | - | Radar Systems Engineer | Design Engineer - Tracking - Radar | Radar processing systems eng |
| 118 | 147 | 102 | 67% | defense 100% | 0.98% | 2024-Q3 | 11% | 0.33 | 1% | - | Engineering Manager | Engineering Delivery Manager | Engineer Responsible Product Electron |
| 107 | 207 | 120 | 60% | defense 92% | 1.23% | 2024-Q3 | 8% | 0.18 | 0% | - | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 68 | 126 | 67 | 60% | defense 96% | 0.68% | 2024-Q3 | 7% | 0.32 | 0% | - | Software validation engineer | Software Validation Engineer | Validation engineer test ben |
| 114 | 132 | 79 | 55% | defense 85% | 0.75% | 2024-Q3 | 8% | 0.10 | 0% | - | Electronics Engineer | Electronic Methods Engineer | Engineer Electronic Methods |
| 106 | 191 | 105 | 50% | defense 87% | 1.02% | 2024-Q3 | 9% | 0.09 | 0% | - | Mechanical design engineer and industrial methods | Mechanical development engineer | Nava |
| 108 | 71 | 29 | 46% | defense 89% | 0.46% | 2024-Q3 | 4% | 0.27 | 0% | - | System Engineer | System engineer | System expert |
| 42 | 97 | 40 | 42% | defense 99% | 0.41% | 2024-Q3 | 13% | 0.32 | 0% | - | PMO | Project Management Officer | PMO IT |
| 156 | 133 | 50 | 42% | defense 89% | 0.78% | 2024-Q3 | 14% | 0.38 | 0% | - | Cybersecurity engineer | Cybersecurity Engineer | PKI Engineer - Cybersecurity |
| 112 | 52 | 21 | 40% | defense 93% | 0.53% | 2024-Q3 | 10% | 0.18 | 0% | - | Engineer Electronic Quality | Electronic Quality Engineer | Electronic quality engineer |
| 149 | 58 | 22 | 39% | defense 54% | 0.34% | 2024-Q3 | 10% | 0.21 | 0% | - | Expert cybersecurity auditor - Cybersecurity | Cybersecurity Auditor | Technical Auditor - |
| 76 | 53 | 20 | 34% | defense 90% | 0.44% | 2024-Q3 | 6% | 0.13 | 0% | - | Software Development Engineer | Software development engineer | Software Development Engin |
| 93 | 41 | 15 | 33% | defense 100% | 0.24% | 2024-Q3 | 10% | 0.51 | 0% | - | Systems Engineer | Inside Systems Engineer | Junior Systems Modeling Engineer |
| 143 | 49 | 15 | 33% | defense 54% | 0.68% | 2025-Q2 | 4% | 0.33 | 0% | - | Chief the project IT | Boss / chiefs the project IT | Chief (fe) the project industrial |
| 141 | 40 | 13 | 33% | defense 52% | 0.47% | 2025-Q2 | 8% | 0.38 | 0% | - | Cloud project manager | Solution Manager Cloud | Manager Cloud |
| 115 | 41 | 13 | 32% | defense 77% | 0.28% | 2024-Q3 | 10% | 0.23 | 0% | - | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 147 | 113 | 36 | 29% | defense 59% | 0.89% | 2024-Q3 | 12% | 0.29 | 0% | - | Consultant GRC | IAM Cybersecurity Consultant | Cybersecurity Consultant |
| 168 | 119 | 37 | 28% | defense 92% | 0.78% | 2024-Q3 | 4% | 0.24 | 1% | - | Project manager | Project Manager | Project manager if |
| 104 | 194 | 57 | 27% | defense 80% | 1.37% | 2024-Q3 | 4% | 0.15 | 0% | - | C++ Developer | Embedded C/C++ Developer | Developer C++ |
| 136 | 49 | 11 | 25% | defense 85% | 0.33% | 2024-Q3 | 8% | 0.16 | 0% | - | Operations Technician | Transport Operator | IT Operations Technician |
| 119 | 748 | 173 | 24% | defense 92% | 4.34% | 2024-Q3 | 4% | 0.33 | 0% | - | Enterprise Architect | Architecte Cloud | Data Architect |
| 165 | 110 | 29 | 24% | defense 96% | 0.96% | 2024-Q3 | 5% | 0.36 | 0% | - | Technical project manager | Technical Project Manager | Technical Program Manager |
| 148 | 54 | 10 | 22% | defense 100% | 0.34% | 2024-Q3 | 9% | 0.32 | 0% | - | SOC Detection Analyst - Cybersecurity | SOC Analyst - Cybersecurity Detection | Cybersecur |
| 47 | 90 | 22 | 21% | defense 79% | 0.50% | 2024-Q3 | 6% | 0.17 | 1% | - | Systems Integration Engineer | Web Integrator | Application integrator |

## Crossing the threshold but not eligible (one template or mostly title-less)

| cluster | taken | peak adjusted | top template | without title | unplaced | top titles |
|---|---|---|---|---|---|---|
| 74 | 53 | 161 | 36% | 0% | 0% | Alternation - Developer (SE) Java - Public Services | Alternation - IT recruitment/e - Lyo |
| 73 | 87 | 106 | 39% | 0% | 0% | Java Developer - Financial Services | Internship - Java / Cobol Developer - Financial Serv |
| 7 | 100 | 94 | 37% | 0% | 0% | Consultant(e) - SAP - Aeroline | Engineer - Linux Systems - Aeroline | Project Leader - Ae |
| 128 | 99 | 94 | 47% | 0% | 0% | Systems Engineer - Defense & Security | Experienced Developer Engineer C/C++/Qt Applicatio |
| 111 | 91 | 78 | 33% | 0% | 0% | SATELLITE CUISINE CHEF | SATELLITE KITCHEN MANAGER | Internship - Specification and implem |
| 3 | 49 | 57 | 33% | 0% | 0% | Support Technician Level 2* | Support Technician Level 1* | Support Technician Level 3* |
| 28 | 44 | 49 | 34% | 0% | 0% | Sales Developer | Account Director / Client Development Director CJ Affiliate | Regional S |
| 127 | 66 | 47 | 32% | 0% | 0% | Project Delivery Manager - Defence & Security | Air Traffic Management Project Manager - D |
| 15 | 47 | 42 | 53% | 0% | 0% | User Support Technician | USER SUPPORT TECHNICIAN | Specialist, Tech Service Sup |
| 87 | 43 | 39 | 35% | 0% | 0% | Embedded Linux development engineer office study | Embedded development engineer - Linux e |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2): 171. Share in the first 3 usable period(s) (2024-Q3, 2024-Q4, 2025-Q1) against the last 3 (2025-Q3, 2025-Q4, 2026-Q1), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (4 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 9. Clearly down: 12. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 2. Not clear: 148.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 143 | 3 | 28 | 0.03% (0.00% to 0.09%) | 0.38% (0.14% to 0.65%) | +89% | 33% | 4% | eligible | Chief the project IT | Boss / chiefs the project IT | Chief (fe) the project ind |
| 141 | 9 | 23 | 0.05% (0.02% to 0.09%) | 0.29% (0.19% to 0.44%) | +57% | 33% | 8% | eligible | Cloud project manager | Solution Manager Cloud | Manager Cloud |
| 12 | 22 | 35 | 0.10% (0.05% to 0.16%) | 0.60% (0.28% to 0.92%) | +56% | 3% | 13% | eligible | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 43 | 12 | 30 | 0.07% (0.03% to 0.12%) | 0.40% (0.21% to 0.57%) | +54% | 0% | 4% | eligible | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 60 | 10 | 26 | 0.05% (0.02% to 0.10%) | 0.28% (0.14% to 0.46%) | +51% | 2% | 7% | eligible | IT support technician | Confirmed IT support technician | English support techni |
| 89 | 14 | 29 | 0.08% (0.04% to 0.13%) | 0.35% (0.23% to 0.52%) | +44% | 11% | 9% | eligible | Data Engineer GCP | Experienced engineer/E Cloud GCP - Google Cloud Platform | D |
| 35 | 41 | 66 | 0.34% (0.18% to 0.51%) | 0.79% (0.55% to 1.02%) | +23% | 3% | 5% | eligible | Senior Fullstack Engineer | Full Stack Web Developer | Full Stack web developer |
| 27 | 41 | 43 | 0.25% (0.18% to 0.36%) | 0.55% (0.42% to 0.66%) | +22% | 4% | 13% | eligible | Lead Data Engineer | Lead Data Scientist | Tech Lead Data Analyst |
| 11 | 94 | 104 | 0.68% (0.54% to 0.82%) | 1.38% (1.00% to 1.77%) | +19% | 3% | 8% | eligible | Proxy Product Owner | PRODUCT OWNER | Product owner |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | top template | eligible | top titles |
|---|---|---|---|---|---|---|---|---|---|
| 38 | 46 | 1 | 0.28% (0.15% to 0.48%) | 0.00% (0.00% to 0.03%) | -65% | 1% | 12% | eligible | Computer Technician | Computer technician | Computer Technician Printers |
| 13 | 61 | 2 | 0.39% (0.19% to 0.64%) | 0.03% (0.00% to 0.08%) | -49% | 0% | 9% | eligible | Technico-commercial | Commercial BtoB | Sedentary Technico-Commercial |
| 162 | 68 | 4 | 0.46% (0.26% to 0.69%) | 0.04% (0.01% to 0.07%) | -47% | 3% | 6% | eligible | IT Project Leader | Project Leader | Project Leader Integration |
| 28 | 42 | 1 | 0.29% (0.17% to 0.41%) | 0.03% (0.00% to 0.08%) | -45% | 2% | 34% | not eligible | Sales Developer | Account Director / Client Development Director CJ Affiliate |  |
| 32 | 56 | 3 | 0.42% (0.25% to 0.59%) | 0.06% (0.00% to 0.13%) | -37% | 14% | 8% | eligible | Supplier | Server | Server/s |
| 15 | 43 | 4 | 0.31% (0.19% to 0.47%) | 0.06% (0.02% to 0.12%) | -32% | 0% | 53% | not eligible | User Support Technician | USER SUPPORT TECHNICIAN | Specialist, Tech Service Sup |
| 140 | 37 | 5 | 0.23% (0.15% to 0.36%) | 0.05% (0.01% to 0.09%) | -31% | 23% | 7% | eligible | Systems and Networks Engineer | System and network engineer | System and network |
| 157 | 36 | 5 | 0.36% (0.19% to 0.51%) | 0.10% (0.02% to 0.17%) | -28% | 1% | 7% | eligible | MANAGER E-COMMERCE | Project Manager E-commerce Luxe | E-COMMERCE PROJECT MANAGE |
| 6 | 143 | 27 | 1.02% (0.63% to 1.57%) | 0.33% (0.18% to 0.49%) | -25% | 1% | 4% | eligible | Support Technician Level 2 | Technicien helpdesk N2 | Helpdesk N2 Technician |
| 156 | 86 | 22 | 0.57% (0.39% to 0.80%) | 0.28% (0.15% to 0.39%) | -17% | 42% | 14% | eligible | Cybersecurity engineer | Cybersecurity Engineer | PKI Engineer - Cybersecurity |
| 79 | 130 | 35 | 0.89% (0.66% to 1.14%) | 0.45% (0.31% to 0.60%) | -16% | 11% | 6% | eligible | IT Support Technician | Support Technician | Technicien support IT |
| 30 | 176 | 51 | 1.17% (0.96% to 1.43%) | 0.61% (0.44% to 0.77%) | -15% | 18% | 6% | eligible | Systems and Networks Administrator | Systems and Network Administrator | Systems |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
