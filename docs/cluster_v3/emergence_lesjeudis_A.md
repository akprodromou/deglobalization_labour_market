# Cluster series: lesjeudis, input A

**Design weights (main estimator).** Every posting of a day weighs ceil(day total / 100), the inverse of its chance of being on the randomly drawn page; the denominator is the day total.

22,468 postings after 1,501 duplicates; 184 clusters plus noise; 0 postings without a label. Noise holds 24.2% of the postings.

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
| 2024-Q3 | 171 | 0 | 0 | 0 |
| 2024-Q4 | 180 | 0 | 0 | 4 |
| 2025-Q1 | 173 | 0 | 4 | 11 |
| 2025-Q2 | 168 | 0 | 10 | 16 |
| 2025-Q3 | 164 | 0 | 7 | 20 |
| 2025-Q4 | 155 | 0 | 10 | 29 |
| 2026-Q1 | 165 | 0 | 22 | 19 |

Every test uses the point estimate of the share against the line (no interval is used to assess emergence). Newly crossing = at or above the line for the first time, in a quarter after the baseline. Returning after a dip = at or above the line now, below it in the previous quarter, at or above it in an earlier one: not an emerging occupation. The count of weighted postings is not used to assess emergence, because it moves with the weighted population of the board (see the coverage table).

The first 4 usable periods (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2) are the baseline: crossings in them are not counted as new, and clusters above the line then count as present from the start. A crossing counts as new from 2025-Q3 on, and only for a cluster that was not at or above the line in any earlier period.

## Clusters that reach the share line (largest peak first)

| cluster | taken | peak quarter | peak adjusted | peak share | first crossing | flagged | top channel | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 181 | 378 | 2026-Q1 | 334 | 2.68% | 2024-Q3 | 2% | defense 85% | 5% | 0.54 | 378 | 0% | -0.32% (-0.82% to +0.30%) | Senior Infrastructure Consultant and Data Solutions | Consultant(e) Data Advisory | IT con |
| 38 | 421 | 2024-Q3 | 309 | 2.41% | 2024-Q3 | 13% | defense 77% | 2% | 0.17 | 421 | 0% | -0.15% (-1.11% to +1.04%) | Engineer DevOps | DevSecOps Engineer | DevSecOps |
| 174 | 335 | 2026-Q1 | 270 | 2.17% | 2024-Q3 | 4% | defense 89% | 3% | 0.26 | 335 | 0% | -0.37% (-0.84% to +0.08%) | SAP consultant | SAP FICO Consultant | SAP FI/CO Consultant |
| 18 | 254 | 2025-Q1 | 248 | 2.18% | 2024-Q3 | 0% | defense 100% | 7% | 0.14 | 254 | 0% | +1.06% (-1.39% to +3.06%) | Support Technician Level 2* | Support Technician Level 2 | Support Technician Level 1* |
| 134 | 234 | 2025-Q2 | 230 | 1.63% | 2024-Q3 | 31% | defense 91% | 3% | 0.19 | 232 | 1% | +0.01% (-1.22% to +1.70%) | Project manager | Project Manager | Project manager if |
| 138 | 214 | 2024-Q3 | 198 | 1.54% | 2024-Q3 | 34% | defense 83% | 9% | 0.18 | 214 | 0% | +0.92% (-0.34% to +1.77%) | C++ Developer | Embedded C/C++ Developer | C++ developer |
| 61 | 193 | 2024-Q3 | 194 | 1.51% | 2024-Q3 | 16% | defense 99% | 6% | 0.17 | 191 | 2% | +0.98% (+0.25% to +2.11%) | Linux systems engineer | Linux System Engineer | Engineer - Linux Systems |
| 157 | 211 | 2025-Q3 | 189 | 1.43% | 2024-Q3 | 15% | defense 96% | 4% | 0.24 | 208 | 2% | +0.03% (-0.69% to +0.96%) | Expert Active Directory | IT Specialist | Expert(e) Big Data |
| 54 | 241 | 2024-Q3 | 178 | 1.39% | 2024-Q3 | 39% | defense 96% | 4% | 0.31 | 241 | 0% | -0.57% (-1.09% to +0.15%) | System architect | IT infrastructure architect | IT architect |
| 31 | 208 | 2025-Q2 | 178 | 1.26% | 2024-Q3 | 16% | defense 93% | 4% | 0.12 | 208 | 0% | -0.86% (-1.17% to -0.54%) | DevOps Engineer | DevOps engineer | Devops Engineer |
| 120 | 260 | 2024-Q4 | 167 | 1.34% | 2024-Q3 | 7% | defense 95% | 3% | 0.10 | 259 | 0% | +0.43% (-1.11% to +1.70%) | Systems and Networks Technician | Local IT Technician | Computer network technician |
| 75 | 191 | 2025-Q2 | 165 | 1.18% | 2024-Q3 | 6% | defense 70% | 4% | 0.35 | 191 | 0% | -0.31% (-0.65% to -0.00%) | Tech Lead | Tech Lead informatique | Tech lead |
| 160 | 197 | 2024-Q3 | 163 | 1.28% | 2024-Q3 | 15% | defense 81% | 4% | 0.19 | 197 | 0% | -0.32% (-1.05% to +0.23%) | Artificial Intelligence Engineer | AI Engineer | Developer in Artificial Intelligence |
| 180 | 97 | 2026-Q1 | 160 | 1.29% | 2024-Q3 | 11% | defense 57% | 18% | 0.52 | 97 | 0% | +0.31% (-0.18% to +1.04%) | Consultant - Digital Transformation | Junior Consultant - Digital Transformation | Digital |
| 91 | 206 | 2026-Q1 | 155 | 1.25% | 2024-Q3 | 4% | defense 100% | 4% | 0.07 | 206 | 0% | +0.12% (-0.55% to +0.88%) | Developer C# | C# .NET developer | Developer C# .NET |
| 137 | 209 | 2025-Q3 | 154 | 1.17% | 2024-Q3 | 60% | defense 88% | 9% | 0.15 | 209 | 0% | +0.24% (-0.37% to +0.90%) | Embedded Software Engineer | Embedded software engineer | Embedded software development en |
| 132 | 198 | 2025-Q2 | 149 | 1.06% | 2024-Q3 | 9% | defense 95% | 2% | 0.32 | 198 | 0% | -0.11% (-0.86% to +1.44%) | Data Manager | Data manager | AI Project Manager |
| 62 | 225 | 2025-Q3 | 149 | 1.13% | 2024-Q3 | 2% | defense 67% | 4% | 0.36 | 225 | 0% | -0.34% (-0.81% to +0.28%) | Data Analyst | Data analyst | data analyst |
| 98 | 178 | 2025-Q1 | 145 | 1.28% | 2024-Q3 | 5% | defense 90% | 3% | 0.38 | 178 | 0% | -0.07% (-0.75% to +0.75%) | Front-End Engineer | ReactJS Developer | Front-End Engineer Senior |
| 148 | 141 | 2024-Q3 | 142 | 1.10% | 2024-Q3 | 26% | defense 93% | 6% | 0.29 | 141 | 0% | -0.03% (-0.38% to +0.49%) | Technical project manager | Technical Program Manager | Technical Account Manager |
| 4 | 100 | 2024-Q3 | 139 | 1.09% | 2024-Q3 | 7% | defense 100% | 7% | 0.11 | 99 | 1% | +0.11% (-0.20% to +0.45%) | Scrum Master | Scrum master | Scrum Master CRM Salesforce |
| 87 | 193 | 2024-Q4 | 137 | 1.10% | 2024-Q3 | 3% | defense 100% | 21% | 0.36 | 193 | 0% | +0.16% (-0.52% to +0.57%) | Product Designer | Product Designer Senior | UX Designer |
| 89 | 121 | 2025-Q2 | 136 | 0.97% | 2024-Q3 | 7% | defense 95% | 7% | 0.06 | 121 | 0% | +0.45% (-0.56% to +2.14%) | Experienced Java Developer | Java & Efficiency CRM Technical Expert | Developer Reconversi |
| 86 | 153 | 2024-Q4 | 135 | 1.09% | 2024-Q3 | 7% | defense 93% | 8% | 0.27 | 153 | 0% | -0.28% (-0.80% to +0.30%) | Developer | Software Developer | Community Developer - The Crew |
| 183 | 171 | 2025-Q2 | 128 | 0.91% | 2024-Q3 | 3% | defense 100% | 4% | 0.42 | 170 | 1% | +0.43% (-0.06% to +1.05%) | Digital marketing manager | Digital Marketing Manager | Marketing and Communication Manage |
| 37 | 104 | 2025-Q3 | 124 | 0.94% | 2024-Q3 | 9% | defense 70% | 4% | 0.35 | 104 | 0% | -0.12% (-0.35% to +0.06%) | Senior DevOps Engineer | Data Engineer GCP | Experienced engineer/E Cloud GCP - Google Clo |
| 128 | 129 | 2026-Q1 | 123 | 0.99% | 2024-Q3 | 12% | diversification 52% | 7% | 0.27 | 129 | 0% | +0.30% (-0.35% to +0.88%) | Cloud Engineer | Cloud engineer | Cloud Engineer - Infrastructure |
| 20 | 108 | 2024-Q3 | 120 | 0.93% | 2024-Q3 | 8% | defense 100% | 10% | 0.09 | 108 | 0% | -0.10% (-0.45% to +0.36%) | System Administrator | Network Administrator | Systems administrator |
| 52 | 102 | 2024-Q3 | 119 | 0.93% | 2024-Q3 | 10% | diversification 61% | 5% | 0.33 | 102 | 0% | +0.05% (-0.29% to +0.55%) | Cloud architect | Cloud infrastructure architect | Cloud Architect |
| 27 | 179 | 2025-Q3 | 119 | 0.90% | 2024-Q3 | 14% | defense 85% | 7% | 0.15 | 179 | 0% | -0.50% (-0.90% to -0.18%) | Business Analyst | Business analyst | Business Analyst gestion actif/passif |
| 173 | 153 | 2024-Q4 | 114 | 0.92% | 2024-Q3 | 3% | defense 100% | 3% | 0.28 | 153 | 0% | -0.63% (-1.07% to -0.11%) | SAP project manager | SAP Database Manager | SAP Project Director |
| 133 | 106 | 2025-Q3 | 110 | 0.83% | 2024-Q3 | 5% | defense 43% | 7% | 0.35 | 106 | 0% | +0.73% (-0.14% to +1.26%) | Data Project Manager | Data project manager | Data Migration Project Manager - TALEND |
| 116 | 80 | 2024-Q3 | 104 | 0.81% | 2024-Q3 | 22% | defense 100% | 11% | 0.14 | 80 | 0% | -0.11% (-0.22% to -0.02%) | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 58 | 123 | 2025-Q2 | 103 | 0.73% | 2024-Q3 | 11% | defense 81% | 5% | 0.23 | 122 | 1% | -0.32% (-0.70% to +0.07%) | Python Developer | Python developer | Senior Python Developer |
| 99 | 103 | 2025-Q2 | 103 | 0.73% | 2024-Q3 | 59% | defense 95% | 10% | 0.42 | 103 | 0% | -0.05% (-0.33% to +0.53%) | Software Validation Engineer | Validation Engineer - Cybersecurity | Software validation e |
| 178 | 151 | 2025-Q3 | 103 | 0.78% | 2024-Q3 | 26% | defense 73% | 9% | 0.42 | 151 | 0% | -0.36% (-0.78% to +0.20%) | IT Compliance Officer | Responsible for information systems security (RSSI) | Cybersecurit |
| 12 | 73 | 2024-Q3 | 102 | 0.80% | 2024-Q3 | 8% | defense 100% | 10% | 0.07 | 73 | 0% | +0.44% (-0.04% to +1.18%) | Java Developer | Java developer | JAVA Developer |
| 76 | 124 | 2025-Q3 | 101 | 0.76% | 2024-Q3 | 3% | defense 67% | 9% | 0.40 | 124 | 0% | +0.45% (-0.17% to +1.37%) | Lead Data Engineer | Tech Lead Data | Tech Lead Data Engineer |
| 96 | 104 | 2025-Q2 | 99 | 0.71% | 2024-Q3 | 1% | defense 100% | 10% | 0.10 | 104 | 0% | +0.87% (+0.21% to +1.73%) | Java Angular Developer | Angular Developer | Java Developer Angular |
| 48 | 75 | 2025-Q3 | 99 | 0.75% | 2024-Q4 | 5% | defense 56% | 17% | 0.23 | 75 | 0% | +0.05% (-0.18% to +0.30%) | Product Owner | Product owner | Product Owner MedTech |

## Newly crossing clusters (at or above the share line for the first time, after the baseline)

Candidates for emerging occupations. Read the share in the next periods too: a real new occupation stays above the line.

| cluster | taken | first crossing | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|
| - | | none | | | | |

## Returning after a dip (not counted as new)

At or above the line now, below it in the previous quarter, and at or above it in an earlier quarter: a gap in the series, not a new occupation.

| cluster | taken | returns | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|
| 45 | 66 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 3% | 6% | 0% | Data architect | Data Architect | Experienced Data Architect |
| 81 | 41 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 0% | 5% | 0% | Senior Java Developer | Developer Java Senior | Senior JAVA Developer |
| 156 | 45 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 33% | 13% | 0% | Expert cybersecurity auditor - Cybersecurity | Datacenter Cybersecurity Expert | HSM Exper |
| 114 | 50 | returns 2025-Q1; at or above the line earlier in 2024-Q3 | 12% | 4% | 0% | Machine Learning Engineer | Machine Learning Research Engineer | Software development engi |
| 149 | 66 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 41% | 17% | 0% | Program Manager | Cloud project manager | Solution Manager Cloud |
| 100 | 51 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 63% | 8% | 0% | testing engineer | Test Engineer | Validation engineer test bench |
| 56 | 64 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 14% | 14% | 0% | Tech Lead - Full Stack | Tech Lead Full-stack Java / Angular | Tech Lead - Full stack Java |
| 82 | 49 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 37% | 8% | 0% | GRC consultant | GRC Cybersecurity Consultant | GRC Consultant Cybersecurity |
| 78 | 48 | returns 2025-Q2; at or above the line earlier in 2024-Q4 | 13% | 4% | 0% | IT developer | Data Developer | ETL Developer |
| 92 | 67 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 7% | 3% | 0% | IT Coordinator | Coordinator | IT coordinator |
| 88 | 49 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 23% | 6% | 0% | Java Development Engineer | JAVA development engineer | Java Software Development Engineer |
| 74 | 55 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 5% | 9% | 0% | Tech Lead - Java | Tech lead C# .NET Financial Services | Tech Lead Python |
| 39 | 41 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 2% | 10% | 0% | Lead DevOps | Tech Lead DevOps | Lead Devops |
| 90 | 43 | returns 2025-Q2; at or above the line earlier in 2024-Q3, 2024-Q4 | 0% | 5% | 0% | .NET developer | .NET Developer | Developer .NET |
| 44 | 76 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 6% | 4% | 0% | ERP project manager | ERP Deployment Manager D 365 | Project manager IT ESR |
| 47 | 61 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 7% | 11% | 0% | Product Owner | Product owner | ̈Product Owner LIMS |
| 144 | 55 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 34% | 9% | 0% | Engineer Electronic Quality | Project quality engineer | Electronic Quality Engineer |
| 22 | 40 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 7% | 15% | 0% | Digital Product Owner | Product Owner E-Commerce | Product Owner E-commerce |
| 179 | 56 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 20% | 9% | 0% | Head of information systems security | Deputy CSR Manager - Social Center | Deputy Informa |
| 65 | 52 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 9% | 8% | 0% | Developer Fullstack | Fullstack Developer | Developer FullStack |
| 169 | 48 | returns 2025-Q3; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 12% | 4% | 0% | Functional Analyst | Business Analyst / Functional referent | Information System Functiona |
| 116 | 80 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4 | 22% | 11% | 0% | Product Manager Cybersecurity on permanent contract | Permanent contract - ERP finance and |
| 7 | 55 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 1% | 13% | 0% | IT deployment technician | IT deployment coordinator | Printing system deployment technici |
| 42 | 66 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 8% | 0% | Application Support Technician | Application support technician | Application Support Offi |
| 84 | 41 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 17% | 0% | Mainframe Developer | Designer Developer MAINFRAME | Mainframe software engineer |
| 26 | 50 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 2% | 24% | 0% | IT technician | IT Technician | TOIP Technician |
| 153 | 44 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 0% | 7% | 0% | Business intelligence engineer | Data Analyst Power BI | Esports Business Intelligence Spe |
| 139 | 51 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 8% | 0% | IT Auditor Experienced Internal | Digital & IT Audit Manager | IT Auditor - Internal |
| 97 | 44 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 18% | 7% | 0% | Tester | Software tester | Computer tester |
| 123 | 41 | returns 2025-Q4; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 12% | 10% | 0% | Data Officer RH | Data Management Officer | Data Officer (DM Entities) |
| 180 | 97 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 11% | 18% | 0% | Consultant - Digital Transformation | Junior Consultant - Digital Transformation | Digital |
| 20 | 108 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 8% | 10% | 0% | System Administrator | Network Administrator | Systems administrator |
| 6 | 99 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 92% | 18% | 0% | IVVQ engineer | IVVQ Engineer | Head of IVVQ |
| 158 | 48 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 83% | 21% | 0% | Technical base system engineer | Radar Systems Engineer | Design Engineer - Tracking - Rad |
| 79 | 79 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 16% | 8% | 0% | Software Engineer | Software Engineer Professional | Software engineer |
| 66 | 56 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 6% | 20% | 0% | Expert Developer - Java Fullstack | Full Stack JAVA Developer | Java Full Stack Developer |
| 161 | 69 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 56% | 9% | 0% | Electronics Engineer | Hardware design engineer | Electronic Hardware Engineer |
| 136 | 60 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 19% | 7% | 0% | Application Engineer | MES Application Engineer | Software Engineer - Applicative |
| 25 | 64 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 6% | 11% | 0% | IT technician | IT Technician | IT technician/IT |
| 80 | 58 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 39% | 9% | 0% | Systems Engineer | Systems engineer | Inside Systems Engineer |
| 50 | 50 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 0% | 14% | 0% | VIP Support Technician | VIP IT Technician | VIP Computer Technician |
| 16 | 46 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 10% | 15% | 0% | Workstation Engineer | Workstation engineer | Windows Workstation Security Manager |
| 106 | 50 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1 | 8% | 8% | 0% | Automation tester | Test Automation Engineer | Automation Tester |
| 126 | 58 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 15% | 5% | 0% | Systems and Networks Engineer | System and network engineer | System and network developme |
| 14 | 53 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 0% | 9% | 0% | Helpdesk technician | Helpdesk Technician | Helpdesk technician / technician |
| 146 | 46 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2, 2025-Q3 | 24% | 4% | 0% | Senior IT Project Manager | Senior Technical Project Manager | Senior Project Manager |
| 127 | 44 | returns 2026-Q1; at or above the line earlier in 2024-Q4, 2025-Q1, 2025-Q2 | 12% | 7% | 0% | Production engineer | Production Engineer | Production and Operations Engineer |
| 32 | 43 | returns 2026-Q1; at or above the line earlier in 2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2 | 0% | 9% | 0% | Sage X3 Administrator | ERP developer | ERP Administrator |

## Largest rise in share, first usable period (2024-Q3) to last (2026-Q1)

Both ends are weighted shares of the whole board with interval C. Clear = the lower end at the last period is above the upper end at the first.

| cluster | taken | share first (interval C) | share last (interval C) | clear | flagged | same-text ads | inferred title | top titles |
|---|---|---|---|---|---|---|---|---|
| 181 | 378 | 1.68% (0.93% to 2.31%) | 2.68% (1.86% to 3.49%) | no | 2% | 5% | 0% | Senior Infrastructure Consultant and Data Solutions | Consultant(e) Data Advisor |
| 180 | 97 | 0.40% (0.14% to 0.78%) | 1.29% (0.60% to 1.88%) | no | 11% | 18% | 0% | Consultant - Digital Transformation | Junior Consultant - Digital Transformation |
| 108 | 64 | 0.08% (0.00% to 0.20%) | 0.62% (0.29% to 0.96%) | yes | 1% | 6% | 0% | QA Engineer - Automation Software | Engineer Qa Automation | QA Automation Engin |
| 35 | 62 | 0.07% (0.01% to 0.21%) | 0.55% (0.26% to 1.15%) | yes | 4% | 5% | 0% | Product Owner Mobile | Product Owner Meeting & Event | Product Owner Applicable  |
| 132 | 198 | 0.44% (0.19% to 0.83%) | 0.91% (0.54% to 1.24%) | no | 9% | 2% | 0% | Data Manager | Data manager | AI Project Manager |
| 91 | 206 | 0.80% (0.41% to 1.33%) | 1.25% (0.90% to 1.76%) | no | 4% | 4% | 0% | Developer C# | C# .NET developer | Developer C# .NET |
| 111 | 86 | 0.19% (0.03% to 0.45%) | 0.64% (0.29% to 1.17%) | no | 4% | 7% | 0% | Senior Data Scientist | Pricing Actuary | Senior Product Data Scientist |
| 174 | 335 | 1.73% (1.16% to 2.09%) | 2.17% (1.35% to 2.73%) | no | 4% | 3% | 0% | SAP consultant | SAP FICO Consultant | SAP FI/CO Consultant |
| 73 | 66 | 0.02% (0.00% to 0.06%) | 0.45% (0.13% to 0.82%) | yes | 0% | 5% | 0% | Senior Fullstack Engineer | Senior Fullstack Software Engineer | Senior Full Sta |
| 130 | 96 | 0.17% (0.10% to 0.26%) | 0.59% (0.34% to 0.75%) | yes | 8% | 9% | 0% | Microsoft Azure Systems Engineer | Architect Cloud Azure | Cloud Engineer Azure  |
| 154 | 103 | 0.16% (0.04% to 0.35%) | 0.58% (0.27% to 0.99%) | no | 11% | 6% | 0% | Infrastructure project manager | Technical project manager - Infrastructure | Te |
| 48 | 75 | 0.07% (0.02% to 0.12%) | 0.47% (0.12% to 0.87%) | yes | 5% | 17% | 0% | Product Owner | Product owner | Product Owner MedTech |
| 83 | 47 | 0.09% (0.02% to 0.17%) | 0.46% (0.20% to 0.93%) | yes | 0% | 9% | 0% | Cobol Developer | Java / Cobol Developer | Cobol Mainframe Engineer |
| 11 | 62 | 0.06% (0.00% to 0.17%) | 0.43% (0.15% to 0.81%) | no | 5% | 8% | 0% | Product Owner Data | Data Product Owner | Product Owner DATA QUALITY |
| 82 | 49 | 0.10% (0.04% to 0.18%) | 0.46% (0.09% to 0.86%) | no | 37% | 8% | 0% | GRC consultant | GRC Cybersecurity Consultant | GRC Consultant Cybersecurity |

## Clusters with a flagged share above the board's overall flagged share (14.0%), largest first

| cluster | taken | flagged taken | flagged share (weighted) | top channel | peak share | first crossing | same-text ads | HHI norm | placed postings | unplaced | change vs event (95% interval) | top titles |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 6 | 99 | 90 | 92% | defense 100% | 0.60% | 2024-Q3 | 18% | 0.40 | 99 | 0% | +0.08% (-0.29% to +0.46%) | IVVQ engineer | IVVQ Engineer | Head of IVVQ |
| 158 | 48 | 39 | 83% | defense 100% | 0.52% | 2024-Q3 | 21% | 0.35 | 48 | 0% | -0.21% (-0.34% to -0.09%) | Technical base system engineer | Radar Systems Engineer | Design Engineer - Tracking - Rad |
| 162 | 76 | 49 | 63% | defense 82% | 0.43% | 2024-Q3 | 5% | 0.16 | 76 | 0% | -0.25% (-0.46% to -0.09%) | System Engineer | System engineer | Engineer Flight Management System |
| 100 | 51 | 26 | 63% | defense 96% | 0.50% | 2024-Q3 | 8% | 0.14 | 51 | 0% | -0.13% (-0.48% to +0.24%) | testing engineer | Test Engineer | Validation engineer test bench |
| 151 | 68 | 43 | 62% | defense 93% | 0.46% | 2024-Q3 | 18% | 0.15 | 68 | 0% | -0.12% (-0.47% to +0.17%) | Naval engineer - Design/Mechanical design | Mechanical engineer | Naval Engineer - Designe |
| 152 | 97 | 61 | 62% | defense 100% | 0.48% | 2024-Q3 | 9% | 0.41 | 96 | 1% | +0.10% (-0.22% to +0.57%) | Engineering Manager | Hardware Electronics Project Manager Engineer | System Engineering M |
| 137 | 209 | 120 | 60% | defense 88% | 1.17% | 2024-Q3 | 9% | 0.15 | 209 | 0% | +0.24% (-0.37% to +0.90%) | Embedded Software Engineer | Embedded software engineer | Embedded software development en |
| 145 | 52 | 30 | 60% | defense 100% | 0.42% | 2024-Q3 | 10% | 0.25 | 52 | 0% | +0.15% (-0.16% to +0.49%) | Software project manager | SoftWare Project Manager | Software Product Team Manager |
| 99 | 103 | 58 | 59% | defense 95% | 0.73% | 2024-Q3 | 10% | 0.42 | 103 | 0% | -0.05% (-0.33% to +0.53%) | Software Validation Engineer | Validation Engineer - Cybersecurity | Software validation e |
| 161 | 69 | 38 | 56% | defense 91% | 0.43% | 2024-Q3 | 9% | 0.10 | 69 | 0% | +0.11% (-0.33% to +0.61%) | Electronics Engineer | Hardware design engineer | Electronic Hardware Engineer |
| 140 | 70 | 36 | 50% | defense 99% | 0.51% | 2024-Q3 | 11% | 0.10 | 70 | 0% | +0.44% (-0.16% to +1.31%) | Software Development Engineer | Design and development engineer | Software development eng |
| 143 | 117 | 50 | 49% | defense 94% | 0.68% | 2024-Q3 | 9% | 0.39 | 117 | 0% | -0.07% (-0.46% to +0.41%) | Cybersecurity engineer | Cybersecurity Engineer | Cyberark Engineer - Cybersecurity |
| 135 | 65 | 32 | 48% | defense 98% | 0.51% | 2024-Q3 | 14% | 0.20 | 65 | 0% | +0.13% (-0.23% to +0.75%) | PLM DevOps Engineer | PLM functional consultant | Expert Solution IT PLM / 3Dexperience |
| 55 | 75 | 32 | 46% | defense 97% | 0.46% | 2024-Q3 | 7% | 0.23 | 74 | 1% | -0.13% (-0.40% to +0.22%) | Software Architect | Application Architect | Software architect |
| 149 | 66 | 31 | 41% | defense 75% | 0.58% | 2024-Q3 | 17% | 0.26 | 66 | 0% | -0.19% (-0.41% to -0.01%) | Program Manager | Cloud project manager | Solution Manager Cloud |
| 94 | 109 | 44 | 41% | defense 99% | 0.57% | 2024-Q3 | 12% | 0.29 | 109 | 0% | +0.47% (+0.00% to +0.78%) | PMO | Project Management Officer | PMO IT |
| 54 | 241 | 92 | 39% | defense 96% | 1.39% | 2024-Q3 | 4% | 0.31 | 241 | 0% | -0.57% (-1.09% to +0.15%) | System architect | IT infrastructure architect | IT architect |
| 80 | 58 | 23 | 39% | defense 94% | 0.33% | 2024-Q3 | 9% | 0.46 | 58 | 0% | -0.33% (-0.51% to -0.17%) | Systems Engineer | Systems engineer | Inside Systems Engineer |
| 82 | 49 | 18 | 37% | defense 59% | 0.46% | 2024-Q4 | 8% | 0.30 | 49 | 0% | -0.02% (-0.17% to +0.24%) | GRC consultant | GRC Cybersecurity Consultant | GRC Consultant Cybersecurity |
| 144 | 55 | 20 | 34% | defense 93% | 0.53% | 2024-Q3 | 9% | 0.14 | 55 | 0% | +0.05% (-0.39% to +0.73%) | Engineer Electronic Quality | Project quality engineer | Electronic Quality Engineer |
| 138 | 214 | 79 | 34% | defense 83% | 1.54% | 2024-Q3 | 9% | 0.18 | 214 | 0% | +0.92% (-0.34% to +1.77%) | C++ Developer | Embedded C/C++ Developer | C++ developer |
| 156 | 45 | 15 | 33% | defense 62% | 0.41% | 2024-Q3 | 13% | 0.17 | 45 | 0% | -0.02% (-0.20% to +0.29%) | Expert cybersecurity auditor - Cybersecurity | Datacenter Cybersecurity Expert | HSM Exper |
| 150 | 90 | 33 | 32% | defense 66% | 0.77% | 2024-Q3 | 10% | 0.06 | 90 | 0% | -0.34% (-0.62% to -0.02%) | Electrotechnician | General Installation Designer | Naval engineer - Electric Studies Offi |
| 170 | 41 | 15 | 32% | defense 89% | 0.26% | 2024-Q3 | 7% | 0.27 | 41 | 0% | -0.02% (-0.35% to +0.27%) | Engineer Responsible Product Electronic Series | Responsible Engineer Product Series | Res |
| 134 | 234 | 69 | 31% | defense 91% | 1.63% | 2024-Q3 | 3% | 0.19 | 232 | 1% | +0.01% (-1.22% to +1.70%) | Project manager | Project Manager | Project manager if |

## Growth of clusters present from the start

Clusters at or above the share line in the baseline (2024-Q3, 2024-Q4, 2025-Q1, 2025-Q2): 184. Share in the first 3 usable period(s) (2024-Q3, 2024-Q4, 2025-Q1) against the last 3 (2025-Q3, 2025-Q4, 2026-Q1), each averaged over its periods (the share of each period, then their plain average, so every period weighs the same); the rate is the compound growth per period between the two windows (4 period(s) between their centres). No minimum number of postings is applied: a change is clear only when interval A and interval C (weeks redrawn) both separate. The rate is undefined when the first window has no posting. This is separate from the emergence rate and from the event analysis.

Clearly up: 7. Clearly down: 11. Separated only because one window holds no posting of the cluster (an interval from redrawn weeks has no width at zero, so these are counted apart and not read as clear): up from zero 0, down to zero 2. Not clear: 164.

### Clearly up

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | same-text ads | top titles |
|---|---|---|---|---|---|---|---|---|
| 48 | 28 | 42 | 0.16% (0.09% to 0.26%) | 0.73% (0.33% to 1.12%) | +46% | 5% | 17% | Product Owner | Product owner | Product Owner MedTech |
| 35 | 19 | 39 | 0.12% (0.07% to 0.20%) | 0.54% (0.35% to 0.80%) | +45% | 4% | 5% | Product Owner Mobile | Product Owner Meeting & Event | Product Owner Applicable  |
| 108 | 14 | 39 | 0.12% (0.04% to 0.21%) | 0.50% (0.33% to 0.68%) | +42% | 1% | 6% | QA Engineer - Automation Software | Engineer Qa Automation | QA Automation Engin |
| 111 | 24 | 43 | 0.18% (0.10% to 0.29%) | 0.55% (0.35% to 0.81%) | +33% | 4% | 7% | Senior Data Scientist | Pricing Actuary | Senior Product Data Scientist |
| 37 | 34 | 55 | 0.23% (0.16% to 0.31%) | 0.66% (0.47% to 0.88%) | +29% | 9% | 4% | Senior DevOps Engineer | Data Engineer GCP | Experienced engineer/E Cloud GCP -  |
| 45 | 24 | 34 | 0.17% (0.11% to 0.25%) | 0.47% (0.30% to 0.65%) | +28% | 3% | 6% | Data architect | Data Architect | Experienced Data Architect |
| 181 | 160 | 151 | 1.32% (1.01% to 1.58%) | 2.18% (1.65% to 2.80%) | +14% | 2% | 5% | Senior Infrastructure Consultant and Data Solutions | Consultant(e) Data Advisor |

### Clearly down

| cluster | taken first | taken last | share first (interval C) | share last (interval C) | rate per period | flagged | same-text ads | top titles |
|---|---|---|---|---|---|---|---|---|
| 0 | 62 | 1 | 0.33% (0.22% to 0.50%) | 0.00% (0.00% to 0.02%) | -66% | 4% | 13% | Versatile Hairdresser | Versatile hairdresser | Experienced versatile hairdresse |
| 17 | 53 | 3 | 0.30% (0.16% to 0.50%) | 0.04% (0.00% to 0.09%) | -40% | 3% | 11% | Technical sales representative | Sedentary sales technician | Sedentary technica |
| 126 | 46 | 7 | 0.30% (0.20% to 0.45%) | 0.06% (0.02% to 0.10%) | -32% | 15% | 5% | Systems and Networks Engineer | System and network engineer | System and network |
| 7 | 47 | 7 | 0.33% (0.19% to 0.51%) | 0.08% (0.02% to 0.15%) | -30% | 1% | 13% | IT deployment technician | IT deployment coordinator | Printing system deploymen |
| 18 | 208 | 31 | 1.60% (1.10% to 2.24%) | 0.39% (0.27% to 0.54%) | -30% | 0% | 7% | Support Technician Level 2* | Support Technician Level 2 | Support Technician Le |
| 170 | 27 | 10 | 0.21% (0.13% to 0.31%) | 0.06% (0.02% to 0.10%) | -27% | 32% | 7% | Engineer Responsible Product Electronic Series | Responsible Engineer Product Se |
| 158 | 36 | 9 | 0.28% (0.17% to 0.41%) | 0.09% (0.03% to 0.17%) | -24% | 83% | 21% | Technical base system engineer | Radar Systems Engineer | Design Engineer - Trac |
| 42 | 51 | 9 | 0.33% (0.25% to 0.41%) | 0.12% (0.05% to 0.21%) | -22% | 0% | 8% | Application Support Technician | Application support technician | Application Su |
| 21 | 84 | 22 | 0.55% (0.43% to 0.70%) | 0.23% (0.14% to 0.35%) | -20% | 17% | 6% | Systems and network administrator | Systems and Network Administrator | Systems  |
| 177 | 71 | 20 | 0.55% (0.42% to 0.75%) | 0.23% (0.14% to 0.30%) | -20% | 17% | 3% | Head of Software Factory | Head of Team Consulting | Head of Support for IT Proj |
| 134 | 138 | 44 | 0.97% (0.68% to 1.33%) | 0.48% (0.34% to 0.64%) | -16% | 31% | 3% | Project manager | Project Manager | Project manager if |


## Reading notes

- Report interval C (weeks redrawn) when judging a change; A is optimistic when postings of a day are clumped.
- Adjusted counts assume unsampled days resemble sampled ones; quarters with few sampled days are not used for crossings.
- HHI uses placed postings only; read it with the unplaced share and the number of placed postings (data/cluster/hhi_*.csv).
- Baseline windows are the --window-days days before and from the event (default 90), the same length on both sides; check the coverage of each window before reading a difference.
