# Title-less postings placed through their inferred title: jobbland input A

1,385 title-less postings with an inferred title; 396 validation postings (titled, title hidden). Nearest k titled postings by cosine similarity; a cluster is taken when at least a share `min-agree` of them agree, otherwise -1. Chosen for the output: k = 15, min-agree = 50%.

## Validation: cluster from the inferred title against the cluster of the real title

250 of the 396 validation postings have a real title that lies in a cluster (not -1). The ceiling column places the same postings through their REAL title, the same way: it shows how well the nearest-neighbour rule reproduces a cluster at all (clusters of script 92 are not perfectly separable by neighbours). Top-3 = the true cluster is among the three most voted clusters of the neighbours.

| k | min-agree | inferred: same cluster (of those in a cluster) | inferred: put in -1 | inferred: top-3 hit | ceiling (real title): same cluster | ceiling: put in -1 |
|---|---|---|---|---|---|---|
| 15 | 50% | 44% | 21% | 55% | 84% | 14% |
| 15 | 30% | 46% | 15% | 55% | 90% | 6% |
| 30 | 50% | 42% | 23% | 59% | 76% | 21% |
| 30 | 30% | 45% | 13% | 59% | 86% | 7% |
| 30 | 20% | 45% | 13% | 59% | 86% | 7% |

Postings whose real title is in no cluster (-1), 146: inferred title also placed in -1 in 50%.

## Disagreements: are they other clusters of the same occupation?

Twenty validation postings with the chosen settings whose inferred title landed in a different cluster (not -1) than the real title. The cluster names are its three most frequent titles.

| real title | inferred title | cluster of the real title | cluster found |
|---|---|---|---|
| temporary workers | Childminder | 139: temporary workers; dedicated temporary workers; temporary work | 47: babysitter; nanny; childminder |
| Windows Server Specialist | Windows Server Technician | 326: network consultant; it security specialist; it consultant | 302: it technician; network technicians; network technician |
| Service technician Workshop | Service Technician | 294: truck mechanic; maintenance mechanic; vehicle technicians | 293: maintenance technician; service technician; maintenance technicians |
| Senior Software Engineer | Software Engineer | 307: senior software engineer; senior developer; senior software developer | 190: software engineer; program engineer; unsolicited application: software engineer |
| Electricity Manager - Stiftelsen Idre Fjäll | Electricity Manager | 97: manager civil administration to vattenfall - susta; automation and communication engineer nord - vatte; automation and communication engineer south - vatt | 285: it project manager; technical project manager; construction project manager |
| Create the car business of the future with us | Car Salesman | 254: do you want to inspire the next generation; spontaneous application - do you want to grow with; join us | 217: car salesman; car vendors; car sales |
| Senior Embedded Developer, Medtech | Embedded Software Consultant | 292: embedded software developer; embedded developer; senior embedded developer | 291: embedded software engineer; embedded software engineer - knightec; embedded engineer |
| Project manager in electricity / telecommunication | Project Manager | 285: it project manager; technical project manager; construction project manager | 102: project manager; project interface manager; project manager via afry partner network |
| Research Assistants and Teaching Assistants - Hous | Research Assistant/Teaching Assistant | 268: the customs administration seeks customs inspector; project manager it for our stockholm office; ombudsman training - trade employees' association | 66: research assistant; research assistant with interest in pursuing an ac; assistant researcher in dementia diseases |
| Responsible and driven project manager in construc | Project Manager | 285: it project manager; technical project manager; construction project manager | 102: project manager; project interface manager; project manager via afry partner network |
| Paving worker for NCC Asphalt North Norrbotten, St | Paving Worker | 264: production manager for roads and infrastructure ce; production manager south for frigoscandia åkeri; project manager manufacturing skanska - dalarna /  | 297: concrete workers; construction workers; construction worker |
| Special Educator for Vocational High School Skarpn | Special Education Teacher | 85: special teacher/special pedagogue for adapted high; special teacher for adapted elementary school; special teacher noblaskolan | 84: special education teacher; special teacher/special pedagogue; special educator/special teacher |
| Summer job Ambulance paramedic | Ambulance Paramedic | 146: summer substitute; summer substitutes; summer substitute nurse | 166: specialist nurse - experience of intensive care; nurse for the emergency department; ambulance nurse |
| Fullstack developer | System Developer | 37: full stack developer; fullstack developer; full stack web developer - paradox interactive | 239: system developer; system developer for growing it consulting company; software developers in system solutions |
| Self-propelled carpenter with a sense of responsib | Site Manager's Assistant | 301: carpenters; roofer; self-propelled carpenter | 189: site manager; experienced site manager; site manager-falun |
| Dental hygieneist Folktandvården Malung | Dental Hygienist | 41: dentists; dental nurse; dentist - smile | 38: dental hygienist; leg dental hygienist; hygienist |
| Senior project or program manager in digitization  | Consultant | 285: it project manager; technical project manager; construction project manager | 316: consultant manager; consultants; business consultant |
| Internal medicine specialist to the section for Em | Specialist in Internal Medicine | 160: specialist doctor in general medicine; specialist doctor; st doctor in general medicine | 157: specialist in general medicine; general medical resident; general specialist iso district physician |
| Nurse | Nurse in Primary Care | 1: nurse | 176: nurses for the home service; nurse for home care; nurses for home health care |
| Court Master | Head Chef | 24: manager; court master; general manager | 245: head chef; sous chef; sushi chef |

## Where the title-less postings were and where they go

Old clusters (by first 150 description characters): 203 (883), -1 (333), 204 (16), 7 (11), 245 (8), 20 (7), 154 (7), 168 (6).

New clusters: 208 different; in -1: 420 (30%). Largest destinations: -1 (420), 108 (36), 21 (33), 123 (32), 253 (26), 137 (21), 198 (21), 132 (17), 178 (15), 131 (14), 192 (14), 182 (14).

Clusters 171 and 168 (the title-less clusters) after the move: 171: 50 -> 48, 168: 43 -> 37.

