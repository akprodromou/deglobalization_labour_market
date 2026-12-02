# Title coherence of the clusters: lesjeudis

22,468 postings. Coherence = length of the mean of the centred, unit title embeddings of a cluster (1 = identical titles, 0 = unrelated); lift = coherence minus that of random sets of the same size; top-token share = share of the cluster's titles holding its most frequent title word. The weak cutoff is the 10th percentile of the lift of the clusters of A (0.441), the same bar for every input. Input A is built from the title embedding alone, so it has an advantage on coherence by construction; read the top-token share next to it.

| input | clusters | noise | lift Q1 / median / Q3 | lift, median per posting | top-token share, median | clusters below the weak cutoff | postings in them (of clustered) |
|---|---|---|---|---|---|---|---|
| A | 171 | 25.0% | 0.497 / 0.551 / 0.621 | 0.541 | 89% | 17 (10%) | 1,384 (8%) |
| Dv2 | 104 | 24.3% | 0.121 / 0.217 / 0.382 | 0.261 | 41% | 87 (84%) | 14,930 (88%) |
| Dv3 | 137 | 30.6% | 0.493 / 0.564 / 0.608 | 0.568 | 89% | 18 (13%) | 1,330 (9%) |

Postings clustered in every input: 10,033 (44.7% of all).
Agreement of A and Dv2 on the 12,820 postings clustered in both: ARI 0.092 (1 = same partition; a value near 0.3 to 0.5 means the inputs group the postings quite differently).
Agreement of A and Dv3 on the 13,132 postings clustered in both: ARI 0.589 (1 = same partition; a value near 0.3 to 0.5 means the inputs group the postings quite differently).

## Weakest 12 clusters of A

| cluster | size | lift | top token (share) | top ESCO skill (share) | sample titles |
|---|---|---|---|---|---|
| 121 | 74 | 0.367 | sales (54%) |  (0%) | Head of Pre-sales (Paris, London or Brussels) / Deployment Strategist, AI & Hybrid Cloud / Solution Area Specialist (Cloud & AI) / Microsoft Solution Sales Specialist - Data &  / Senior Sales Specialist - Cloud & AI |
| 106 | 191 | 0.389 | engineer (53%) |  (0%) | Naval Engineer - Mechanical Reference / Engineer / Mechanical design engineer and industrial met / Mechanical Engineer - Medical R&D / Engineer Thermal and Mechanical Studies |
| 23 | 58 | 0.392 | high (53%) |  (0%) | JDE Peet's - Sector Manager Belfort/Montbélia / JDE Peet's - Demand & Supply Planner - 6 mont / Head of Sector High Tech / High-Tech Rhône-Alpes sector manager / Sector manager - High Tech |
| 46 | 65 | 0.393 | engineer (80%) |  (0%) | Applications Engineer / Field Application Specialist FMT/BT / Functional systems engineer / IXL Application Design Engineer / Application Engineer |
| 160 | 75 | 0.395 | manager (76%) |  (0%) | Senior IT Operations & Security Manager / IT operating manager / IT OPERATIONS MANAGER - INDIAN OCEAN / Training Officer - Toulouse Parc de La Plaine / Operational accommodation account |
| 113 | 69 | 0.405 | engineer (78%) |  (0%) | Flow simulation manager / Product Service Manager Ground Master Radars / Design Engineer - Tracking - Radar / Dimping engineer & fluid/thermal simulations / Algorithms and simulations engineer |
| 37 | 53 | 0.416 | intelligence (42%) |  (0%) | Data Analyst Power BI / Project & Data Coordinator (Power BI) / Research Competitive Intelligence Manager / Business intelligence engineer / Team Lead Business Intelligence |
| 130 | 75 | 0.419 | assistant (83%) |  (0%) | Executive assistant to the CIO / SPECIALIZED TECHNICAL EDUCATIONER CMS BAYOT-S / ADMINISTRATOR SALESFORCE / Assistant Commercial & ADV / Assistant(e) IT |
| 32 | 63 | 0.419 | server (37%) |  (0%) | Adjuster / Other / Server/s / Server/s / Server(s) |
| 66 | 98 | 0.421 | developer (85%) |  (0%) | Engineer Study and Development Front Office A / software developer / Graphics Programmer / APPLICATION DEVELOPER / IT Developer - IVALUA Buyer |
| 135 | 70 | 0.425 | lawyer (40%) |  (0%) | Dry juriste tech & digital / Legal Adviser / Public accounting support consultant / Banking Advisor / Juriste Innovation, IT&IP, Services ITPS, Gov |
| 21 | 53 | 0.425 | installation (32%) |  (0%) | Data Analyst - Internal auditor Laval (53) / Maître d'Hôtel - Le Saint-Paul R&C 5* - seaso / Machining grinding machine (12) / Team Leader IT Supply Laval (53) / Mayenne Automated Installation Operator (53) |

## Weakest 12 clusters of Dv2

| cluster | size | lift | top token (share) | top ESCO skill (share) | sample titles |
|---|---|---|---|---|---|
| 47 | 59 | 0.043 | engineer (25%) |  (0%) | IT Recruitment Consultant / IT Recruitment Manager - Permanent contract - / Observability & monitoring engineer / Consultant SAP PLM - TEAMCENTER / Digital marketing managers |
| 59 | 78 | 0.045 | software (13%) |  (0%) | Health web developer - Full Stack / DevOps & Cloud Engineer AWS / Datacenter Infrastructure Analyst / Sales (SEO / SEA) - Publicité / Marketing / Systems and Simulation Engineer |
| 44 | 68 | 0.053 | developer (25%) |  (0%) | RSC Digital Solution Technical Lead / Visioconferencing project manager - SmartBuil / .NET Visual Studio Developer / Salesforce/Veeva Administrator / Product Owner CRM |
| 35 | 156 | 0.059 | engineer (20%) |  (0%) | Client Partner Health / JDE - Chef.fe de Produit Senior Tassimo / Consultant EPM - Board / Thesis on the Energy Sobriety Resource Alloca / PhD Position Ecological and economic logistic |
| 63 | 43 | 0.063 | manager (21%) |  (0%) | Head IT - RSI / Key Account Manager - Data Center Solutions / System administrator: Microsoft / OTT / Video Technical Product Owner / Responsible actuated |
| 43 | 59 | 0.066 | manager (20%) |  (0%) | Website & Digital content project manager / Product Owner IAM / Reference Trainer Itinerant Bilingual English / Microsoft Cloud Engineer / Tech Lead Mainframe |
| 32 | 202 | 0.067 | technician (14%) |  (0%) | IU / UX Designer / Software Implementation Specialist (Finance) / Computer Support Technician N2 - DataCenter - / Master Data Product Manager (MDM) - Finance & / C&Go - Director. Technical |
| 3 | 73 | 0.071 | engineer (23%) |  (0%) | Contract Manager Public Procurement - Nuclear / C# .NET Developer Analyst / Operational Security Consultant / Data Engineer / Expert PowerApps |
| 25 | 123 | 0.076 | engineer (19%) |  (0%) | Embedded Developer - Web Services / Developer / Architect - Embedded Linux / real / Boss the project infra / Developer C# Winform / Embedded Tester |
| 27 | 68 | 0.081 | sector (25%) |  (0%) | Scrum Master / System Architect / Developer FullStack JS / Lead Test - Expert in test strategy and execu / Chef de Projet IT Supply / TMS |
| 4 | 816 | 0.081 | manager (20%) |  (0%) | Application Project Leader / Engineer Devops / Team Leader Methods Industrialization / Charged (e) Adv Export / Devops engineer, integration and networks -Ce |
| 80 | 58 | 0.081 | engineer (38%) |  (0%) | Network Security Architect - ESN - Defense / Adobe Experience Manager (AEM) Developer / Director (TRICE) Technical (CTO) / CO-FOUNDER / Cloud Engineer Azure Confirmed / Director of architecture |

## Weakest 12 clusters of Dv3

| cluster | size | lift | top token (share) | top ESCO skill (share) | sample titles |
|---|---|---|---|---|---|
| 30 | 58 | 0.211 | engineer (71%) |  (0%) | Windows Systems Engineer / Production engineer built / Engineer Devops / DEVOPS engineer / Expert IAM Usercube/Brainwave |
| 40 | 99 | 0.303 | manager (73%) |  (0%) | MRO Project Deployment Manager - G2/SV Manage / Network Project Manager / Product Value Manager Energy / IT Business Manager - Nantes (44) / Public contracts contract Public contracts -  |
| 85 | 66 | 0.332 | engineer (71%) |  (0%) | Senior R&D Engineer / Application Engineer, Venue Acoustics / Senior Field Application Engineer /div / Technical documentation engineer / Senior R&D Engineer |
| 31 | 67 | 0.368 | developer (91%) |  (0%) | DevOps / Developer Python / Java developer confirmed / Developer Java Fullstack Senior / Developer/Data Engineer Python Streamlit / Developer Back-End Go |
| 17 | 66 | 0.375 | sales (65%) |  (0%) | Field Solutions Architect, Generative AI, Goo / Pre Sales Technical Consultant - IT Service M / Pre-sales / support engineer / Presales Network & Security / Architect - Network and Pre-Sales |
| 38 | 122 | 0.380 | industry (61%) |  (0%) | Engineer internship - Thermohydraulics Design / Embedded Software Technical Manager - Industr / Business manager - Industry / SYSADMIN / DEVOPS - Industry / Industrial Supervision Engineer - Industry |
| 80 | 52 | 0.384 | cto (48%) |  (0%) | Co-founder CTO (partner/permanent) / Chief Technical Officer / CTO / Chief Technology Officer / CTO @ start-up / Railway technical director |
| 37 | 66 | 0.388 | tech (58%) |  (0%) | Sales advisor High Tech / Account Executive - Tech / SaaS / IA / Sr Product Technology Consultant - Travel Tec / High Tech Sales Advisor - Telephony / Head of Sector High Tech |
| 45 | 104 | 0.391 | contract (60%) |  (0%) | Management Controller - 6 month fixed-term co / Permanent contract - Data Office Manager Euro / Permanent contract - Factory Master Data Coor / Confirmed management controller / Management Controller |
| 36 | 79 | 0.394 | talent (57%) |  (0%) | Human Ressources Business Partner - Tech & Pr / BOUCHERON Talent Development Manager / Talent Acquisition Specialist IT / Senior talent acquisition lead (seat) / Talent Acquisition IT |
| 41 | 62 | 0.395 | supply (55%) |  (0%) | Versatile Logistics Agent / Supplier Development Manager / Head of the logistics and dairy supply field / Data Manager - Supply Chain / Supplier Development Manager |
| 28 | 44 | 0.420 | server (52%) |  (0%) | bar server(s) / Server/s / HEAVY / BOOKER / ORDER PREPARATOR(S) / Diver - Continuous position / Server/se |

Reading notes

- A cluster far below the cutoff has titles that have little in common: it is held together by something else (a skill, company text, a template).
- A high top-skill share next to a weak lift is the single-skill pattern seen in D v1; a high top-token share next to a good lift is an ordinary occupation cluster.
- The lift compares clusters of different input spaces on the same scale (the title embedding); it does not say that one input finds more emerging occupations.
