# Cluster series: lesjeudis, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

22,468 postings after 1,501 duplicates; 171 clusters plus noise; 0 postings without a label. Noise holds 25.0% of the postings.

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
| 2024-Q3 | 155 | 0 | 0 | 0 |
| 2024-Q4 | 157 | 0 | 0 | 5 |
| 2025-Q1 | 155 | 0 | 5 | 11 |
| 2025-Q2 | 153 | 0 | 9 | 18 |
| 2025-Q3 | 147 | 0 | 10 | 24 |
| 2025-Q4 | 138 | 0 | 12 | 33 |
| 2026-Q1 | 153 | 0 | 25 | 18 |

Every test uses the point estimate of the share against the line (no interval is used to assess emergence). Newly crossing = at or above the line for the first time, in a quarter after the baseline. Returning after a dip = at or above the line now, below it in the previous quarter, at or above it in an earlier one: not an emerging occupation. The count of weighted postings is not used to assess emergence, because it moves with the weighted population of the board (see the coverage table).

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Clusters that reach the share line (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 119 | 748 | 2024-Q3 | 556 | 4.34% | 2024-Q3 | 24% | defense 92% | 4% | 0.33 | 747 | 0% | -1.07% (-2.08% to +0.38%) | Architecte Cloud | Data Architect | Architecte Infrastructure Cloud |
| 154 | 497 | 2025-Q2 | 383 | 2.72% | 2024-Q3 | 3% | defense 89% | 2% | 0.26 | 497 | 0% | +0.00% (-0.93% to +1.07%) | Consultant SAP | Expert SAP HR TIME | Consultant/e SAP - Business Line SAP |
| 158 | 420 | 2025-Q2 | 310 | 2.20% | 2024-Q3 | 4% | defense 95% | 2% | 0.47 | 419 | 0% | +1.37% (-0.28% to +2.69%) | Digital Project Manager | Digital project manager | Digital Marketing Manager |
| 69 | 416 | 2025-Q3 | 272 | 2.06% | 2024-Q3 | 8% | defense 92% | 3% | 0.11 | 415 | 0% | +0.09% (-0.97% to +1.40%) | QA Engineer | QA Tester | Functional tester |
| 110 | 250 | 2024-Q3 | 259 | 2.02% | 2024-Q3 | 17% | defense 77% | 2% | 0.16 | 250 | 0% | -0.28% (-0.94% to +0.47%) | Senior DevOps Engineer | Engineer DevOps | DevSecOps Engineer |
| 61 | 290 | 2024-Q4 | 205 | 1.65% | 2024-Q3 | 8% | defense 81% | 8% | 0.28 | 290 | 0% | -0.62% (-1.32% to +0.16%) | Business Analyst IT | IT Business Analyst | Business Analyst - Services Publics |
| 23 | 58 | 2025-Q1 | 198 | 1.75% | 2025-Q1 | 0% |  0% | 29% | 0.23 | 58 | 0% | -0.50% (-2.24% to +0.71%) | Chef de secteur High Tech | High Tech Sales Advisor - Telephony - 35h | Manager Régional H |
| 86 | 185 | 2024-Q3 | 190 | 1.49% | 2024-Q3 | 15% | defense 99% | 6% | 0.17 | 183 | 2% | +0.81% (+0.23% to +1.47%) | Linux System Engineer | Ingénieur système Linux | Linux Systems Engineer |
| 11 | 209 | 2025-Q3 | 189 | 1.43% | 2024-Q3 | 3% | defense 100% | 8% | 0.43 | 209 | 0% | +0.20% (-0.48% to +0.81%) | Proxy Product Owner | PRODUCT OWNER | Product owner |
| 33 | 215 | 2025-Q2 | 186 | 1.32% | 2024-Q3 | 11% | defense 96% | 11% | 0.12 | 215 | 0% | -0.05% (-0.69% to +0.53%) | Développeur Full-Stack Java Angular | Développeur/se full stack - Java et Angular | Dévelo |
| 170 | 109 | 2026-Q1 | 182 | 1.46% | 2024-Q3 | 9% | defense 70% | 24% | 0.56 | 109 | 0% | -0.09% (-0.28% to +0.07%) | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) senior formati |
| 30 | 266 | 2024-Q3 | 179 | 1.40% | 2024-Q3 | 18% | defense 92% | 6% | 0.09 | 266 | 0% | -0.38% (-0.99% to +0.58%) | Systems and Network Administrator | Administrateur Systèmes et Réseaux | System Administra |
| 25 | 248 | 2024-Q4 | 178 | 1.43% | 2024-Q3 | 2% | defense 100% | 19% | 0.29 | 248 | 0% | -0.17% (-0.78% to +0.29%) | Product Designer | UX RESEARCHER | UX Designer |
| 104 | 194 | 2024-Q3 | 176 | 1.37% | 2024-Q3 | 27% | defense 80% | 4% | 0.15 | 194 | 0% | +0.56% (-0.41% to +1.31%) | C++ Developer | Embedded C/C++ Developer | Développeur C++ |
| 107 | 207 | 2025-Q2 | 174 | 1.23% | 2024-Q3 | 60% | defense 92% | 8% | 0.18 | 207 | 0% | +0.30% (-0.21% to +0.97%) | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 74 | 53 | 2025-Q2 | 161 | 1.15% | 2025-Q2 | 19% | defense 100% | 36% | 0.07 | 53 | 0% | +1.83% (+0.16% to +4.90%) | Alternation - Developer (SE) Java - Public Services | Alternation - IT recruitment/e - Lyo |
| 98 | 175 | 2025-Q1 | 156 | 1.37% | 2024-Q3 | 3% | defense 87% | 4% | 0.42 | 175 | 0% | +0.06% (-0.71% to +0.92%) | Front-End Engineer | Front-End Engineer Senior | Développeur Front-End |
| 6 | 187 | 2024-Q4 | 152 | 1.22% | 2024-Q3 | 1% | defense 100% | 4% | 0.18 | 187 | 0% | +1.03% (-0.97% to +2.83%) | Technicien helpdesk N2 | Support Technician Level 2 | Technicien Helpdesk N2 |
| 71 | 176 | 2025-Q2 | 149 | 1.06% | 2024-Q3 | 4% | defense 56% | 3% | 0.33 | 176 | 0% | -0.28% (-0.63% to -0.03%) | Tech Lead | Tech Lead informatique | Tech lead |
| 109 | 104 | 2025-Q2 | 149 | 1.06% | 2024-Q3 | 11% | defense 100% | 5% | 0.08 | 104 | 0% | -0.05% (-0.40% to +0.39%) | Devops Engineer | Ingénieur Devops | DEVOPS engineer |
| 169 | 144 | 2026-Q1 | 142 | 1.14% | 2024-Q3 | 1% | defense 100% | 8% | 0.63 | 144 | 0% | +0.08% (-0.34% to +0.41%) | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data Marketing  |
| 0 | 123 | 2024-Q3 | 142 | 1.10% | 2024-Q3 | 6% | defense 100% | 7% | 0.12 | 122 | 1% | +0.18% (-0.30% to +1.02%) | Scrum Master | Coach Agile | Scrum master |
| 126 | 101 | 2024-Q3 | 141 | 1.10% | 2024-Q3 | 15% | defense 100% | 9% | 0.20 | 101 | 0% | -0.17% (-0.36% to +0.00%) | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 106 | 191 | 2024-Q3 | 130 | 1.02% | 2024-Q3 | 50% | defense 87% | 9% | 0.09 | 191 | 0% | -0.37% (-1.11% to +0.30%) | Mechanical development engineer | Ingénieur conception mécanique et méthodes industrielles |
| 125 | 137 | 2024-Q3 | 130 | 1.02% | 2024-Q3 | 12% | diversification 50% | 4% | 0.27 | 137 | 0% | +0.34% (-0.33% to +0.96%) | Cloud Engineer | Cloud engineer | Data Engineer Cloud |
| 118 | 147 | 2025-Q3 | 129 | 0.98% | 2024-Q3 | 67% | defense 100% | 11% | 0.33 | 146 | 1% | +0.19% (-0.21% to +0.81%) | Engineering Manager | Engineering Delivery Manager | Ingénieur Responsable Produit Série é |
| 35 | 136 | 2026-Q1 | 128 | 1.02% | 2024-Q3 | 3% | defense 100% | 5% | 0.19 | 136 | 0% | +0.34% (-0.31% to +1.32%) | Senior Fullstack Engineer | Full Stack web developer | DEVELOPPEUR FULL STACK |
| 165 | 110 | 2024-Q3 | 123 | 0.96% | 2024-Q3 | 24% | defense 96% | 5% | 0.36 | 110 | 0% | -0.16% (-0.42% to +0.19%) | Technical project manager | Technical Program Manager | Technical Account Manager |
| 12 | 60 | 2025-Q3 | 122 | 0.92% | 2024-Q3 | 3% | defense 75% | 13% | 0.21 | 60 | 0% | -0.07% (-0.14% to -0.02%) | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 79 | 178 | 2024-Q4 | 120 | 0.97% | 2024-Q3 | 11% | defense 100% | 6% | 0.09 | 178 | 0% | -0.58% (-1.11% to -0.13%) | IT Support Technician | Technicien support IT | Technicien Support |
| 83 | 160 | 2026-Q1 | 119 | 0.96% | 2024-Q3 | 4% | defense 93% | 2% | 0.07 | 160 | 0% | +0.08% (-0.31% to +0.68%) | C# Developer | C#.NET Developer | C# .Net Developer |
| 117 | 105 | 2025-Q2 | 116 | 0.82% | 2024-Q3 | 4% | defense 64% | 5% | 0.41 | 105 | 0% | +0.83% (+0.11% to +1.31%) | Data Project Manager | Data project manager | Data Migration Project Manager - TALEND |
| 55 | 151 | 2026-Q1 | 115 | 0.92% | 2024-Q3 | 9% | defense 97% | 12% | 0.18 | 151 | 0% | +0.10% (-0.42% to +0.93%) | Tech Lead - Full Stack - Defense & Security | LEADER TECHNIQUE JAVA/ANGULAR | Tech lead Ja |
| 147 | 113 | 2026-Q1 | 111 | 0.89% | 2024-Q3 | 29% | defense 59% | 12% | 0.29 | 113 | 0% | +0.34% (-0.02% to +0.78%) | Consultant GRC | IAM Cybersecurity Consultant | IS Security Consultant - GRC - Cybersecuri |
| 161 | 120 | 2024-Q4 | 110 | 0.88% | 2024-Q3 | 19% | defense 76% | 3% | 0.21 | 119 | 1% | -0.47% (-0.98% to -0.09%) | Head of the IT project | Responsable IT | Responsable Infrastructure |
| 156 | 133 | 2025-Q2 | 110 | 0.78% | 2024-Q3 | 42% | defense 89% | 14% | 0.38 | 133 | 0% | +0.08% (-0.36% to +0.58%) | Cybersecurity engineer | Cybersecurity Engineer | Pentester expérimenté - Cybersécurité |
| 168 | 119 | 2025-Q2 | 110 | 0.78% | 2024-Q3 | 28% | defense 92% | 4% | 0.24 | 118 | 1% | +0.23% (-0.32% to +1.05%) | Project manager | Project Manager | Project manager if |
| 99 | 85 | 2025-Q2 | 108 | 0.76% | 2024-Q3 | 5% | defense 73% | 2% | 0.37 | 85 | 0% | +0.33% (-0.38% to +1.20%) | Data Scientist - Innovation / Digital / Project / Organization | Data Analyst - Innovation |
| 151 | 159 | 2025-Q2 | 108 | 0.76% | 2024-Q3 | 7% | defense 52% | 2% | 0.17 | 159 | 0% | +0.26% (-0.19% to +0.96%) | IT Project Manager | IT project manager | Chef de projet IT |
| 73 | 87 | 2026-Q1 | 106 | 0.85% | 2024-Q3 | 3% | defense 100% | 39% | 0.10 | 87 | 0% | +0.11% (-0.54% to +1.12%) | Internship - Java / Cobol Developer - Financial Services | Java Developer - Financial Serv |

## Newly crossing clusters (at or above the share line for the first time, after the baseline)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first crossing | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|
| - | | none | | | | |

## Returning after a dip (not counted as new)

At or above the line now, below it in the previous quarter, and at or above it in an earlier quarter: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|
| 129 | 53 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 4% | 9% | 0% | Talent Acquisition IT | Senior Tech Recruiter - Education / Formation / Recrutement | Tale |
| 121 | 74 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 16% | 5% | 0% | Cyber Security Pre-Sales Engineer | Architect - Network and Pre-Sales | Pre Sales DATA |
| 91 | 47 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 0% | 9% | 0% | Senior Java Developer | Developer Java Senior | Senior Java Developer Vannes - (44-46K €) |
| 97 | 45 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 9% | 4% | 0% | Machine Learning Engineer | Machine Learning Research Engineer | Software development engi |
| 122 | 45 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 0% | 9% | 0% | Consultant ServiceNow | ServiceNow Developer | Consultant/Consultante ITSM EasyVista &Serv |
| 72 | 72 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 1% | 18% | 0% | IT Technician | Technicien IT | IT technician/IT |
| 166 | 51 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 7% | 4% | 0% | Consultant(e) IT Relation Client | Consultant IT | Consultant IT Solution Designer |
| 53 | 64 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 4% | 5% | 0% | Senior Data Engineer | Data Engineer Senior | Senior PO Data Platform |
| 108 | 71 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 46% | 4% | 0% | System Engineer | Ingénieur Système | System engineer |
| 43 | 49 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 0% | 4% | 0% | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 36 | 61 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 12% | 3% | 0% | Full Stack Developer | Full stack developer | Full Stack developer |
| 124 | 43 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 5% | 7% | 0% | Microsoft Azure Systems Engineer | Ingénieur Cloud Azure Confirmé | Azure SysOps Engineer |
| 152 | 49 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 20% | 6% | 0% | Team Leader IT | Responsable Equipe Consulting | Team Leader Growth - Application Mobile |
| 155 | 42 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 10% | 7% | 0% | Network and Security Engineer | Security and Network Engineer | Network and security engin |
| 12 | 60 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4 | 3% | 13% | 0% | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 162 | 72 | returns 2025-Q3; at or above the line earlier in 2024-Q4, 2025-Q1 | 3% | 6% | 0% | Chef de Projet IT | Chef de Projet | Chef de Projet Intégration |
| 18 | 53 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 8% | 0% | Technicien support helpdesk en informatique | Helpdesk technician | Hotline IT Technician |
| 21 | 53 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 4% | 19% | 0% | Ingénieur Calcul en simulation numérique à Bouguenais (44) | Manufacturing Installation Ma |
| 149 | 58 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 39% | 10% | 0% | Expert cybersecurity auditor - Cybersecurity | Cybersecurity Auditor | Technical Auditor - |
| 136 | 49 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 25% | 8% | 0% | Operations Technician | IT Operations Technician | IT operations technician |
| 88 | 46 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 3% | 4% | 0% | CTO | Chief Technology Officer | CTO - Fintech |
| 8 | 42 | returns 2025-Q3; at or above the line earlier in 2024-Q4, 2025-Q1 | 4% | 24% | 0% | Product Owner | Product Owner Meeting & Event | Product Owner RPA |
| 93 | 41 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 33% | 10% | 0% | Systems Engineer | Ingénieur Systèmes | Inside Systems Engineer |
| 81 | 40 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 18% | 0% | Itinerant Local Technician | Roaming support/maintenance technician | Technicien de mainte |
| 126 | 101 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 15% | 9% | 0% | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 157 | 43 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 1% | 7% | 0% | MANAGER E-COMMERCE | Chef de projet E-commerce Luxe | E-COMMERCE PROJECT MANAGER |
| 95 | 54 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 1% | 6% | 0% | JAVA Developer | Développeur JAVA | Java Spring Developer |
| 19 | 83 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 6% | 0% | Technicien Helpdesk | IT helpdesk support technician | Helpdesk Technician |
| 32 | 63 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 14% | 8% | 0% | Supplier | Server/s | Serveur/se |
| 34 | 40 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 2% | 8% | 0% | Développeur Fullstack | Fullstack Developer | Developpeur Fullstack |
| 159 | 51 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 5% | 4% | 0% | Coordinateur IT | Coordinator | IT coordinator |
| 4 | 47 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 5% | 4% | 0% | DevOps Engineer | Ingénieur DevOps | Ingénieur(e) DevOps |
| 134 | 51 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 10% | 0% | Auditeur IT Interne Expérimenté | IT Auditor - Internal | CROSS FI'IT Program - Double Tra |
| 84 | 40 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 1% | 5% | 0% | Développeur .NET | .NET Developer | Developer .NET |
| 115 | 41 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4 | 32% | 10% | 0% | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 170 | 109 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 9% | 24% | 0% | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) senior formati |
| 109 | 104 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 11% | 5% | 0% | Devops Engineer | Ingénieur Devops | DEVOPS engineer |
| 73 | 87 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 3% | 39% | 0% | Internship - Java / Cobol Developer - Financial Services | Java Developer - Financial Serv |
| 116 | 101 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 11% | 7% | 0% | PhD Position Type-based security properties assurance in operating systems | PhD Position  |
| 7 | 100 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 26% | 37% | 0% | Consultant(e) - SAP - Aeroline | Chef(fe) de projet - Aeroline | Architect - Cloud - Aerol |
| 128 | 99 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 94% | 47% | 0% | Systems Engineer - Defense & Security | Experienced Developer Engineer C/C++/Qt Applicatio |
| 9 | 101 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 93% | 19% | 0% | IVVQ Engineer | IVVQ engineer | Ingénieur IVVQ |
| 113 | 69 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 70% | 19% | 0% | Radar Systems Engineer | Design Engineer - Tracking - Radar | Radar processing systems eng |
| 46 | 65 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 20% | 9% | 0% | Application Engineer | MES Application Engineer | Software Engineer - Applicative |
| 47 | 90 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 21% | 6% | 0% | Application integrator | Ingénieur Intégration Systèmes | Web Integrator |
| 67 | 47 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 0% | 26% | 0% | Programming Architect - Unannounced project | Gameplay Architect - Unannounced project | L |
| 58 | 81 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 7% | 25% | 0% | Data Engineer - Financial Services | Data Engineer - Services Financiers | Data Engineer - |
| 85 | 41 | returns 2026-Q1; at or above the line earlier in 2025-Q1, 2025-Q2, 2025-Q3 | 12% | 5% | 0% | Site Reliability Engineer (SRE) | DevOps SRE | DevSecOps/SRE |
| 15 | 47 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 53% | 0% | User Support Technician | Technicien Support Utilisateur | USER SUPPORT TECHNICIAN |
| 14 | 48 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 10% | 15% | 0% | Workstation Engineer | Workstation engineer | Windows Workstation Security Manager - DSI |
| 48 | 41 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 10% | 0% | VIP Support Technician | VIP IT Technician | VIP support technician |
| 24 | 47 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 19% | 28% | 0% | RSSI | Experienced Network Engineer - DSI | Experienced network engineer - DSI |
| 96 | 43 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 12% | 9% | 0% | Lead DevOps | Tech Lead DevOps | Lead Devops |
| 140 | 45 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 23% | 7% | 0% | Systems and Networks Engineer | System and network engineer | Ingénieur Systèmes et Réseau |

## Largest rise in share, first usable period (2024-Q3) to last (2026-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|---|---|
| 170 | 109 | 0.33% (0.11% to 0.77%) | 1.46% (0.46% to 2.23%) | no | 9% | 24% | 0% | Consultant - Digital Transformation - Public Services - IDF | Consultant(e) seni |
| 35 | 136 | 0.17% (0.04% to 0.32%) | 1.02% (0.57% to 1.51%) | yes | 3% | 5% | 0% | Senior Fullstack Engineer | Full Stack web developer | DEVELOPPEUR FULL STACK |
| 73 | 87 | 0.21% (0.05% to 0.56%) | 0.85% (0.37% to 1.66%) | no | 3% | 39% | 0% | Internship - Java / Cobol Developer - Financial Services | Java Developer - Fina |
| 69 | 416 | 1.19% (0.69% to 1.96%) | 1.83% (1.35% to 2.08%) | no | 8% | 3% | 0% | QA Engineer | QA Tester | Functional tester |
| 82 | 97 | 0.15% (0.02% to 0.37%) | 0.75% (0.28% to 1.22%) | no | 4% | 6% | 0% | Systems and Networks Technician | Computer network technician | Multipurpose IT  |
| 52 | 89 | 0.18% (0.09% to 0.37%) | 0.64% (0.24% to 0.92%) | no | 6% | 6% | 0% | Senior Software Engineer | Sr. Software Engineer | Senior Software Development E |
| 11 | 209 | 0.79% (0.55% to 0.91%) | 1.21% (0.68% to 1.89%) | no | 3% | 8% | 0% | Proxy Product Owner | PRODUCT OWNER | Product owner |
| 169 | 144 | 0.73% (0.31% to 1.08%) | 1.14% (0.65% to 1.84%) | no | 1% | 8% | 0% | Consultant(e) Data Advisory | Consultant Sénior Data Strategy | Consultant Data  |
| 33 | 215 | 0.59% (0.32% to 0.75%) | 0.99% (0.66% to 1.39%) | no | 11% | 11% | 0% | Développeur Full-Stack Java Angular | Développeur/se full stack - Java et Angula |
| 153 | 86 | 0.27% (0.08% to 0.49%) | 0.64% (0.19% to 1.58%) | no | 2% | 5% | 0% | PLM functional consultant | Consultant Fonctionnel INFOR M3 | Functional Consult |
| 43 | 49 | 0.02% (0.00% to 0.09%) | 0.39% (0.09% to 0.70%) | yes | 0% | 4% | 0% | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 142 | 98 | 0.17% (0.04% to 0.41%) | 0.54% (0.38% to 0.74%) | no | 10% | 3% | 0% | Data Manager | Manager Data (H-F) | Data Quality Manager |
| 9 | 101 | 0.31% (0.07% to 0.72%) | 0.67% (0.43% to 1.00%) | no | 93% | 19% | 0% | IVVQ Engineer | IVVQ engineer | Ingénieur IVVQ |
| 83 | 160 | 0.65% (0.29% to 0.97%) | 0.96% (0.67% to 1.37%) | no | 4% | 2% | 0% | C# Developer | C#.NET Developer | C# .Net Developer |
| 7 | 100 | 0.24% (0.08% to 0.40%) | 0.54% (0.15% to 0.91%) | no | 26% | 37% | 0% | Consultant(e) - SAP - Aeroline | Chef(fe) de projet - Aeroline | Architect - Clo |

## Clusters with a flagged share above the board's overall flagged share (14.0%), largest first

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 127 | 66 | 61 | 94% | defense 98% | 0.37% | 2024-Q3 | 32% | 0.33 | 66 | 0% | -0.21% (-0.46% to +0.12%) | Chef.fe de projet delivery - Défense & Sécurité | Air Traffic Management Project Manager - |
| 128 | 99 | 92 | 94% | defense 100% | 0.73% | 2024-Q3 | 47% | 0.37 | 99 | 0% | -0.23% (-0.61% to +0.24%) | Systems Engineer - Defense & Security | Experienced Developer Engineer C/C++/Qt Applicatio |
| 9 | 101 | 93 | 93% | defense 100% | 0.63% | 2024-Q3 | 19% | 0.41 | 101 | 0% | +0.06% (-0.30% to +0.48%) | IVVQ Engineer | IVVQ engineer | Ingénieur IVVQ |
| 111 | 91 | 71 | 77% | defense 84% | 0.61% | 2024-Q3 | 33% | 0.62 | 91 | 0% | +0.01% (-0.29% to +0.33%) | SATELLITE CUISINE CHEF | SATELLITE KITCHEN MANAGER | Internship - Specification and implem |
| 113 | 69 | 52 | 70% | defense 97% | 0.68% | 2024-Q3 | 19% | 0.36 | 69 | 0% | -0.33% (-0.53% to -0.15%) | Radar Systems Engineer | Design Engineer - Tracking - Radar | Radar processing systems eng |
| 118 | 147 | 102 | 67% | defense 100% | 0.98% | 2024-Q3 | 11% | 0.33 | 146 | 1% | +0.19% (-0.21% to +0.81%) | Engineering Manager | Engineering Delivery Manager | Ingénieur Responsable Produit Série é |
| 107 | 207 | 120 | 60% | defense 92% | 1.23% | 2024-Q3 | 8% | 0.18 | 207 | 0% | +0.30% (-0.21% to +0.97%) | Embedded Software Engineer | Embedded C++/QT Software Architect | Embedded software engine |
| 68 | 126 | 67 | 60% | defense 96% | 0.68% | 2024-Q3 | 7% | 0.32 | 126 | 0% | -0.11% (-0.57% to +0.52%) | Software validation engineer | Ingénieur validation software | Validation engineer test be |
| 114 | 132 | 79 | 55% | defense 85% | 0.75% | 2024-Q3 | 8% | 0.10 | 132 | 0% | -0.22% (-0.69% to +0.37%) | Electronics Engineer | Electronic Methods Engineer | Ingénieur Méthodes Electronique |
| 106 | 191 | 105 | 50% | defense 87% | 1.02% | 2024-Q3 | 9% | 0.09 | 191 | 0% | -0.37% (-1.11% to +0.30%) | Mechanical development engineer | Ingénieur conception mécanique et méthodes industrielles |
| 108 | 71 | 29 | 46% | defense 89% | 0.46% | 2024-Q3 | 4% | 0.27 | 71 | 0% | -0.41% (-0.74% to -0.17%) | System Engineer | Ingénieur Système | System engineer |
| 42 | 97 | 40 | 42% | defense 99% | 0.41% | 2024-Q3 | 13% | 0.32 | 97 | 0% | +0.42% (+0.02% to +0.69%) | PMO | Project Management Officer | PMO IT |
| 156 | 133 | 50 | 42% | defense 89% | 0.78% | 2024-Q3 | 14% | 0.38 | 133 | 0% | +0.08% (-0.36% to +0.58%) | Cybersecurity engineer | Cybersecurity Engineer | Pentester expérimenté - Cybersécurité |
| 112 | 52 | 21 | 40% | defense 93% | 0.53% | 2024-Q3 | 10% | 0.18 | 52 | 0% | +0.07% (-0.34% to +0.75%) | Ingénieur Qualité éléctronique | Electronic Quality Engineer | Electronic quality engineer |
| 149 | 58 | 22 | 39% | defense 54% | 0.34% | 2024-Q3 | 10% | 0.21 | 58 | 0% | -0.13% (-0.34% to +0.17%) | Expert cybersecurity auditor - Cybersecurity | Cybersecurity Auditor | Technical Auditor - |
| 76 | 53 | 20 | 34% | defense 90% | 0.44% | 2024-Q3 | 6% | 0.13 | 53 | 0% | +0.44% (-0.00% to +1.00%) | Software Development Engineer | Software development engineer | Software Development Engin |
| 93 | 41 | 15 | 33% | defense 100% | 0.24% | 2024-Q3 | 10% | 0.51 | 41 | 0% | -0.17% (-0.31% to -0.06%) | Systems Engineer | Ingénieur Systèmes | Inside Systems Engineer |
| 143 | 49 | 15 | 33% | defense 54% | 0.68% | 2025-Q2 | 4% | 0.33 | 49 | 0% | +0.32% (+0.06% to +0.82%) | Chief the project IT | Boss / chiefs the project IT | Chief (fe) the project industrial |
| 141 | 40 | 13 | 33% | defense 52% | 0.47% | 2025-Q2 | 8% | 0.38 | 40 | 0% | +0.00% (-0.10% to +0.15%) | Cloud project manager | Solution Manager Cloud | Manager Cloud |
| 115 | 41 | 13 | 32% | defense 77% | 0.28% | 2024-Q3 | 10% | 0.23 | 41 | 0% | -0.10% (-0.20% to -0.02%) | Artificial Intelligence Engineer | AI Engineer | Post-doctoral engineer in AI |
| 87 | 43 | 14 | 30% | defense 100% | 0.29% | 2024-Q4 | 35% | 0.33 | 43 | 0% | -0.05% (-0.17% to +0.08%) | Embedded Linux development engineer office study | Embedded development engineer - Linux e |
| 147 | 113 | 36 | 29% | defense 59% | 0.89% | 2024-Q3 | 12% | 0.29 | 113 | 0% | +0.34% (-0.02% to +0.78%) | Consultant GRC | IAM Cybersecurity Consultant | IS Security Consultant - GRC - Cybersecuri |
| 168 | 119 | 37 | 28% | defense 92% | 0.78% | 2024-Q3 | 4% | 0.24 | 118 | 1% | +0.23% (-0.32% to +1.05%) | Project manager | Project Manager | Project manager if |
| 104 | 194 | 57 | 27% | defense 80% | 1.37% | 2024-Q3 | 4% | 0.15 | 194 | 0% | +0.56% (-0.41% to +1.31%) | C++ Developer | Embedded C/C++ Developer | Développeur C++ |
| 7 | 100 | 23 | 26% | defense 72% | 0.82% | 2024-Q3 | 37% | 0.27 | 100 | 0% | -0.29% (-0.95% to +0.71%) | Consultant(e) - SAP - Aeroline | Chef(fe) de projet - Aeroline | Architect - Cloud - Aerol |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2): 171. Share in the first 3 usable period(s) (2024-Q3, 2024-Q4, 2025-Q1) against the last 3 (2025-Q3, 2025-Q4, 2026-Q1), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (4 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 9. Clearly down: 12. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 2. Not clear: 148.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | same-text ads | top titles |
|---|---|---|---|---|---|---|---|---|
| 143 | 3 | 28 | 0.03% (0.00% to 0.08%) | 0.38% (0.14% to 0.67%) | +89% | 33% | 4% | Chief the project IT | Boss / chiefs the project IT | Chief (fe) the project ind |
| 141 | 9 | 23 | 0.05% (0.02% to 0.09%) | 0.29% (0.18% to 0.45%) | +57% | 33% | 8% | Cloud project manager | Solution Manager Cloud | Manager Cloud |
| 12 | 22 | 35 | 0.10% (0.05% to 0.17%) | 0.60% (0.25% to 0.92%) | +56% | 3% | 13% | Product Owner | ̈Product Owner LIMS | Chief Product Officer |
| 43 | 12 | 30 | 0.07% (0.03% to 0.12%) | 0.40% (0.22% to 0.57%) | +54% | 0% | 4% | Senior Data Scientist | Senior Economist | Senior Product Data Scientist |
| 60 | 10 | 26 | 0.05% (0.02% to 0.11%) | 0.28% (0.14% to 0.45%) | +51% | 2% | 7% | IT support technician | Confirmed IT support technician | English support techni |
| 89 | 14 | 29 | 0.08% (0.04% to 0.13%) | 0.35% (0.21% to 0.52%) | +44% | 11% | 9% | Data Engineer GCP | Experienced engineer/E Cloud GCP - Google Cloud Platform | I |
| 35 | 41 | 66 | 0.34% (0.18% to 0.52%) | 0.79% (0.57% to 1.02%) | +23% | 3% | 5% | Senior Fullstack Engineer | Full Stack web developer | DEVELOPPEUR FULL STACK |
| 27 | 41 | 43 | 0.25% (0.17% to 0.35%) | 0.55% (0.41% to 0.67%) | +22% | 4% | 13% | Lead Data Engineer | Lead Data Scientist | Tech Lead Data Analyst |
| 11 | 94 | 104 | 0.68% (0.54% to 0.84%) | 1.38% (1.02% to 1.82%) | +19% | 3% | 8% | Proxy Product Owner | PRODUCT OWNER | Product owner |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | same-text ads | top titles |
|---|---|---|---|---|---|---|---|---|
| 38 | 46 | 1 | 0.28% (0.14% to 0.45%) | 0.00% (0.00% to 0.02%) | -65% | 1% | 12% | Technicien informatique | Technicien Informatique | Computer technician |
| 13 | 61 | 2 | 0.39% (0.20% to 0.66%) | 0.03% (0.00% to 0.07%) | -49% | 0% | 9% | Technico-commercial | Commercial BtoB | Technico-commercial Sédentaire |
| 162 | 68 | 4 | 0.46% (0.27% to 0.70%) | 0.04% (0.01% to 0.07%) | -47% | 3% | 6% | Chef de Projet IT | Chef de Projet | Chef de Projet Intégration |
| 28 | 42 | 1 | 0.29% (0.17% to 0.42%) | 0.03% (0.00% to 0.07%) | -45% | 2% | 34% | Sales Developer | Account Director / Client Development Director CJ Affiliate |  |
| 32 | 56 | 3 | 0.42% (0.26% to 0.59%) | 0.06% (0.00% to 0.14%) | -37% | 14% | 8% | Supplier | Server/s | Serveur/se |
| 15 | 43 | 4 | 0.31% (0.19% to 0.46%) | 0.06% (0.02% to 0.12%) | -32% | 0% | 53% | User Support Technician | Technicien Support Utilisateur | USER SUPPORT TECHNICI |
| 140 | 37 | 5 | 0.23% (0.15% to 0.35%) | 0.05% (0.01% to 0.09%) | -31% | 23% | 7% | Systems and Networks Engineer | System and network engineer | Ingénieur Systèmes |
| 6 | 143 | 27 | 1.02% (0.62% to 1.53%) | 0.33% (0.19% to 0.51%) | -25% | 1% | 4% | Technicien helpdesk N2 | Support Technician Level 2 | Technicien Helpdesk N2 |
| 156 | 86 | 22 | 0.57% (0.40% to 0.80%) | 0.28% (0.14% to 0.38%) | -17% | 42% | 14% | Cybersecurity engineer | Cybersecurity Engineer | Pentester expérimenté - Cybers |
| 79 | 130 | 35 | 0.89% (0.69% to 1.13%) | 0.45% (0.32% to 0.61%) | -16% | 11% | 6% | IT Support Technician | Technicien support IT | Technicien Support |
| 30 | 176 | 51 | 1.17% (0.97% to 1.42%) | 0.61% (0.45% to 0.78%) | -15% | 18% | 6% | Systems and Network Administrator | Administrateur Systèmes et Réseaux | System  |
| 161 | 91 | 23 | 0.59% (0.46% to 0.74%) | 0.31% (0.14% to 0.45%) | -15% | 19% | 3% | Head of the IT project | Responsable IT | Responsable Infrastructure |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
