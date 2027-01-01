"""
Month 4, step 2b: translate the titles that are not in English, so that input A of the clustering is in one language.

Why. The API translates descriptions into English in every quarter, but the TITLE is translated only in some quarters: in 2024-Q4 and
2025-Q1 the titles of all three boards come in the original language (French on lesjeudis, German on jobs.de, Swedish on jobbland;
30 to 90% of the titles of those two quarters, 2 to 10% elsewhere). Input A clusters on the title alone, so one occupation then sits in two
clusters, one per language, and a cluster can 'appear' or 'disappear' only because its title language changed (see docs/title_language_<board>.md).

What it does. Reads data/tagged/titles_<board>.jsonl (script 90), finds the titles written in the board's local language and translates
only those, with a local machine-translation model (Helsinki-NLP opus-mt, <language> -> English; no API, no cost). All other titles are
left exactly as they are. A title is translated when a two-language detector (lingua, English against the board's language only) gives the
local language a probability of at least 0.5 (--p-local): with two languages, 0.5 is the detector's own majority decision (the local language is
more likely than English), so the rule has no free parameter. Earlier versions used 0.7, a value set by hand that a check of 100 titles per 0.1 band
between 0.5 and 0.9 (docs/translation_model_check.csv, script 131) did not support. The detector reads the title in two ways and takes the larger probability: without its capitalised names after the first word (so that "Dentist at Lövånger Dentistry" is not read as Swedish) and the whole title in lower case (so that Title Case French such as "Chef de Projet IT" is still read as French). The second reading was added after the first pass left about 430 French titles of 2024-Q4 and 2025-Q1 untranslated on Lesjeudis (--core-only gives the first rule). Two candidates make short titles reliable ("Taxi driver" 0.46 and "Controller" stay, "Sjuksköterska"
1.0 is translated); a title that is English with a local place name ("Dentist at Lövånger Dentistry") can still be translated. This is NOT harmless: the
translation model sometimes alters English titles, above all on jobbland, where English and Swedish share words ("Store employee" -> "Great employer");
see docs/translation_model_check.csv and the check in Appendix F. Titles shorter than 4 characters and postings without a title are
never translated. The report lists 30 borderline titles (probability 0.3 to the limit) that were left alone.
Needs: pip install lingua-language-detector sentencepiece transformers sacremoses

Changes of 26 December 2026 (the list of bad translations in the Month 4 notes: Kock -> Cock, Lagerist -> Camper, Store employee -> Big employer):
  * the input file is only read; the result goes to a NEW file, <input>_en.jsonl. (Before, the step always read titles_<board>_orig.jsonl, so new
    titles would have been replaced by the old ones.)
  * titles in CAPITALS are put in normal case first, for the detector, the translator and the embedding;
  * a title that consists mostly of English words is left alone even when the detector says local. English words are learned from the board
    itself: words that are more common in its clearly English titles (probability below 0.2) than in its clearly local ones (above 0.8).
    A title with a local function word (de, till, und ...) or a letter such as e-acute or a-ring is always translated (on jobbland, names are ignored). --no-english-check: old rule;
  * GLOSSARY: checked translations of frequent short titles, used when the whole title matches, or every part of it between slashes.

Changes of 27 December 2026 (review of the Month 4 translations inside the clusters, docs/translation_review_<board>.csv):
  * OCC: about 90 occupations that the model translated wrongly or in several ways (undersköterska -> nurse or substance, truckförare -> truck driver,
    Chef de projet -> project leader / manager / head). The wrong word is replaced; when the occupation is still missing it is put in front of the title;
  * German and French gender endings (/in, :in, (se)) are removed before the model;
  * "Chef" alone on jobbland is translated as cook: the descriptions of all 57 such postings were checked, and all of them look for a cook;
  * employer names that still held Jobbland clusters together (EMPLOYERS_SV), and the API's wording of "chef de projet" on lesjeudis
    ("Boss the project it", "Head of the IT project"), are corrected before the translation; the report lists every changed title;
  * wrong acronyms of the model (ERP -> LES, GRC -> RCMP) are put back.

Output (for --titles data/tagged/titles_lesjeudis_v2.jsonl)
  data/tagged/titles_lesjeudis_v2_en.jsonl     same records; title_clean is the final title, and the record gains title_clean_orig (the title before
                                               this step), translated (true / false) and translation (model / glossary / "")
  docs/title_translation_lesjeudis_v2.md       share translated by quarter, local-language share before and after, 40 random pairs, the 100 most
                                               frequent translations, English titles left alone, borderline titles
  docs/title_translation_lesjeudis_v2.csv      every distinct translated title with its translation, most frequent first
Script 92 reuses an embedding cache of the same length, so run it with a new --out folder.

Review of the translation inside the clusters (--review; no model, no GPU, no lingua, nothing is changed). Did the translation put different
occupations into one cluster, or one occupation into several? Reads a file that is already translated and the cluster labels made from it, and marks:
  new word        the translation has a word that no untranslated title of the board has ("Cock", "Camper")
  English changed the original already consisted of words of the board's English titles, but the translation differs ("Store employee" -> "Big employer")
  other cluster   the translation shares more words (tf-idf cosine) with the untranslated titles of another cluster than with those of its own
The marks only say where to look; they are not a measured error rate. Writes
  docs/translation_review_<board>.csv   every distinct translated title: cluster, postings, original, translation, marks
  docs/translation_review_<board>.md    the 15 clusters with the largest marked share, 8 random clusters as a control, local words whose titles are
                                        spread over many clusters (one occupation split?), equal translations of different originals (mixed?)

Run (project root, GPU recommended):
    python -m diagnostics.90b_translate_titles --titles data/tagged/titles_lesjeudis_v2.jsonl
    python -m diagnostics.90b_translate_titles --titles data/tagged/titles_jobsde_v2.jsonl --mock   # no model: tags titles with [T]
    python -m diagnostics.90b_translate_titles --review --titles data/tagged/titles_lesjeudis.jsonl --labels data/cluster/labels_lesjeudis_A.jsonl
"""
import argparse
import csv
import json
import math
import random
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

LOCAL = {"lesjeudis": "fr", "jobsde": "de", "jobbland": "sv"}

GLOSSARY = {
    "sv": {"kock": "cook", "kockar": "cooks", "undersköterska": "assistant nurse", "undersköterskor": "assistant nurses", "sjuksköterska": "nurse", "sjuksköterskor": "nurses",
           "distriktssköterska": "district nurse", "barnmorska": "midwife", "tandsköterska": "dental nurse", "tandhygienist": "dental hygienist", "tandläkare": "dentist",
           "läkare": "physician", "överläkare": "senior physician", "specialistläkare": "specialist physician", "fysioterapeut": "physiotherapist", "arbetsterapeut": "occupational therapist",
           "personlig assistent": "personal assistant", "personliga assistenter": "personal assistants", "vårdbiträde": "care assistant", "stödassistent": "support assistant",
           "barnskötare": "childcare worker", "förskollärare": "preschool teacher", "lärare": "teacher", "elevassistent": "student assistant", "fritidsledare": "youth recreation leader",
           "socialsekreterare": "social worker", "kurator": "counsellor", "säljare": "salesperson", "innesäljare": "inside salesperson", "utesäljare": "field salesperson",
           "butikssäljare": "shop assistant", "butiksmedarbetare": "shop assistant", "butikschef": "store manager", "mötesbokare": "appointment setter", "kundtjänstmedarbetare": "customer service representative",
           "lagerarbetare": "warehouse worker", "lagermedarbetare": "warehouse worker", "truckförare": "forklift driver", "lastbilschaufför": "truck driver", "chaufför": "driver", "chaufförer": "drivers",
           "bussförare": "bus driver", "städare": "cleaner", "lokalvårdare": "cleaner", "fastighetsskötare": "building caretaker", "servitör": "waiter", "servitris": "waitress", "serveringspersonal": "waiting staff",
           "servispersonal": "waiting staff", "köksbiträde": "kitchen assistant", "restaurangbiträde": "restaurant assistant", "pizzabagare": "pizza chef", "bagare": "baker", "receptionist": "receptionist",
           "elektriker": "electrician", "snickare": "carpenter", "målare": "painter", "svetsare": "welder", "rörmokare": "plumber", "vvs-montör": "plumber", "montör": "assembler", "mekaniker": "mechanic",
           "maskinoperatör": "machine operator", "processoperatör": "process operator", "processoperatörer": "process operators", "cnc-operatör": "CNC operator", "produktionschef": "production manager",
           "projektledare": "project manager", "enhetschef": "unit manager", "platschef": "site manager", "arbetsledare": "supervisor", "verksamhetschef": "operations manager", "ekonomiassistent": "accounting assistant",
           "redovisningsekonom": "accountant", "löneadministratör": "payroll administrator", "administratör": "administrator", "handläggare": "case officer", "ingenjör": "engineer", "systemutvecklare": "software developer",
           "väktare": "security guard", "ordningsvakt": "public order guard", "frisör": "hairdresser", "jurist": "legal counsel", "inköpare": "purchaser",
           "fastighetstekniker": "building technician", "drifttekniker": "operations technician", "besiktningstekniker": "inspection technician",
           "produktionstekniker": "production technician", "underhållstekniker": "maintenance technician", "servicetekniker": "service technician",
           "fordonstekniker": "vehicle technician", "mättekniker": "surveying technician", "skadetekniker": "damage technician",
           "systemtekniker": "system technician", "it-tekniker": "IT technician", "säkerhetstekniker": "security technician",
           "apotekstekniker": "pharmacy technician", "däcktekniker": "tyre technician", "tekniker": "technician", "mekanikkonstruktör": "mechanical design engineer",
           "elkonstruktör": "electrical design engineer", "konstruktör": "design engineer", "maskiningenjör": "mechanical engineer", "projektör": "project designer",
           "projektingenjör": "project engineer", "automationsingenjör": "automation engineer", "underhållsingenjör": "maintenance engineer",
           "entreprenadingenjör": "construction engineer", "systemingenjör": "systems engineer", "byggprojektledare": "construction project manager",
           "montageledare": "assembly supervisor", "produktionsledare": "production supervisor", "platschefer": "site managers", "försäljare": "salesperson",
           "företagssäljare": "business salesperson", "fältsäljare": "field salesperson", "bilförsäljare": "car salesperson", "bilsäljare": "car salesperson",
           "resande säljare": "travelling salesperson", "butiksförsäljare": "shop assistant", "kundservicemedarbetare": "customer service representative",
           "kundrådgivare": "customer advisor", "servicerådgivare": "service advisor", "säljchef": "sales manager", "försäljningschef": "sales manager",
           "timvikarie": "hourly substitute", "timvikarier": "hourly substitutes", "sommarvikarie": "summer substitute", "sommarvikarier": "summer substitutes",
           "sommarvikariat": "summer substitute", "sommarpersonal": "summer staff", "sommarjobb": "summer job", "extrajobb": "extra job",
           "extrapersonal": "extra staff", "medarbetare": "employee", "spontanansökan": "spontaneous application", "billackerare": "car painter",
           "plattsättare": "tiler", "vaktmästare": "caretaker", "maskinförare": "machine operator", "grävmaskinist": "excavator operator",
           "industrielektriker": "industrial electrician", "serviceelektriker": "service electrician", "ventilationsmontör": "ventilation fitter",
           "servicemontör": "service fitter", "installatör": "installer", "lastbilsmekaniker": "truck mechanic", "verkstadsmekaniker": "workshop mechanic",
           "sprängare": "blaster", "taxiförare": "taxi driver", "ce-chaufför": "truck driver (CE)", "c-chaufför": "truck driver (C)",
           "truckförare/lagermedarbetare": "forklift driver / warehouse worker", "operationssjuksköterska": "operating theatre nurse",
           "ambulanssjuksköterska": "ambulance nurse", "skolsköterska": "school nurse", "specialistundersköterska": "specialist assistant nurse",
           "boendestödjare": "housing support worker", "behandlingsassistent": "treatment assistant", "behandlingspedagog": "treatment assistant",
           "socialpedagog": "social pedagogue", "specialpedagog": "special needs educator", "speciallärare": "special needs teacher",
           "st-läkare": "resident physician", "veterinär": "veterinarian", "medicinsk sekreterare": "medical secretary", "läkarsekreterare": "medical secretary",
           "biomedicinsk analytiker": "biomedical laboratory scientist", "hudterapeut": "skin therapist", "audionom": "audiologist",
           "legitimerad audionom": "registered audiologist", "legitimerad sjuksköterska": "registered nurse", "sjukgymnast": "physiotherapist",
           "barnvakt": "babysitter", "rektor": "principal", "biträdande rektor": "assistant principal", "lärare i fritidshem": "after-school teacher",
           "avdelningschef": "department manager", "gruppchef": "group manager", "områdeschef": "area manager", "förvaltare": "property manager",
           "fastighetsförvaltare": "property manager", "fastighetsmäklare": "real estate agent", "samordnare": "coordinator", "planerare": "planner",
           "utredare": "investigator", "lönespecialist": "payroll specialist", "redovisningskonsult": "accounting consultant", "ekonomichef": "finance manager",
           "rekryterare": "recruiter", "bemanningsplanerare": "staff scheduler", "kommunikatör": "communications officer", "kökschef": "head chef",
           "souschef": "sous chef", "restaurangchef": "restaurant manager", "hovmästare": "head waiter", "kallskänka": "cold buffet cook",
           "kallskänk": "cold buffet cook", "thai kock": "Thai cook", "sushikock": "sushi cook", "kock, à la carte": "à la carte cook",
           "à la carte kock": "à la carte cook", "wokkock": "wok cook", "restaurangmedarbetare": "restaurant worker", "bistromedarbetare": "bistro worker",
           "cafébiträde": "café assistant", "hotellreceptionist": "hotel receptionist", "hemstädare": "home cleaner", "städerska": "cleaner",
           "fönsterputsare": "window cleaner", "kyrkogårdsarbetare": "cemetery worker", "trädgårdsarbetare": "garden worker",
           "fullstackutvecklare": "full stack developer", "fullstack-utvecklare": "full stack developer", "javautvecklare": "Java developer", "hr-chef": "HR manager",
           "amanuens": "amanuensis", "rörläggare": "plumber", "vikariat": "temporary position", "underläkare": "junior physician",
           "lärarvikarie": "substitute teacher", "lärarvikarier": "substitute teachers", "skiftledare": "shift manager", "hemtjänstpersonal": "home care staff",
           "djurvårdare": "animal caretaker", "glasmontör": "glazier", "fasadmontör": "facade fitter", "behandlare": "therapist", "däckskiftare": "tyre fitter",
           "preppkock": "prep cook"},
    "de": {"lagerist": "warehouse clerk", "lageristen": "warehouse clerks", "bürokraft": "office clerk", "lagerhelfer": "warehouse assistant", "lagermitarbeiter": "warehouse worker", "fachlagerist": "warehouse specialist",
           "fachkraft für lagerlogistik": "warehouse logistics specialist", "staplerfahrer": "forklift driver", "verkäufer": "salesperson", "koch": "cook", "köche": "cooks", "beikoch": "assistant cook",
           "küchenhilfe": "kitchen assistant", "reinigungskraft": "cleaner", "reinigungskräfte": "cleaners", "pflegefachkraft": "nurse", "pflegefachfrau/-mann": "nurse", "pflegehelfer": "nursing assistant",
           "pflegehilfskraft": "nursing assistant", "altenpfleger": "geriatric nurse", "erzieher": "childcare educator", "erzieher:in": "childcare educator", "kinderpfleger": "childcare assistant", "sozialpädagoge": "social pedagogue",
           "elektroniker": "electronics technician", "elektriker": "electrician", "mechatroniker": "mechatronics technician", "kfz-mechatroniker": "automotive mechatronics technician", "industriemechaniker": "industrial mechanic",
           "zerspanungsmechaniker": "CNC machinist", "schlosser": "metalworker", "schweißer": "welder", "maler": "painter", "maurer": "bricklayer", "dachdecker": "roofer", "tischler": "carpenter", "schreiner": "carpenter",
           "bauleiter": "construction site manager", "anlagenmechaniker shk": "plumbing and heating installer", "lkw-fahrer": "truck driver", "berufskraftfahrer": "truck driver", "busfahrer": "bus driver", "kraftfahrer": "driver",
           "fahrer": "driver", "postbote": "postman", "zusteller": "delivery person", "zeitungszusteller": "newspaper deliverer", "disponent": "dispatcher", "sachbearbeiter": "clerk", "buchhalter": "accountant",
           "finanzbuchhalter": "financial accountant", "bilanzbuchhalter": "senior accountant", "steuerfachangestellte": "tax assistant", "lohnbuchhalter": "payroll accountant", "industriekaufmann": "industrial clerk",
           "kaufmann für büromanagement": "office management clerk", "kaufmann/kauffrau für büromanagement": "office management clerk", "bankkaufmann": "bank clerk", "medizinische fachangestellte": "medical assistant",
           "rechtsanwaltsfachangestellter": "legal assistant", "teamassistenz": "team assistant", "vorstandsassistenz": "executive assistant", "hausmeister": "caretaker", "produktionshelfer": "production assistant",
           "produktionsmitarbeiter": "production worker", "fachinformatiker für systemintegration": "IT specialist for system integration", "filialleiter": "branch manager", "servicetechniker": "service technician",
           "postbote für pakete und briefe": "postman for parcels and letters", "paketzusteller": "parcel delivery person", "verkäuferin": "salesperson",
           "fachverkäufer": "salesperson", "verkäufer / kaufleute im einzelhandel": "retail salesperson", "kaufmann im einzelhandel": "retail salesperson",
           "fleischereifachverkäuferin": "butcher's shop salesperson", "personalsachbearbeiter": "HR clerk", "personalreferent": "HR officer",
           "personaldisponent": "staffing coordinator", "kreditorenbuchhalter": "accounts payable accountant", "lohn- und gehaltsbuchhalter": "payroll accountant",
           "steuerfachangestellter": "tax assistant", "steuerfachwirt": "tax specialist", "finanzkaufmann": "financial sales agent",
           "immobilienkaufmann": "real estate clerk", "versicherungskaufmann": "insurance salesperson", "tourismuskaufmann": "travel agent",
           "speditionskaufmann": "freight forwarding clerk", "kaufmännischer mitarbeiter": "commercial clerk", "kaufmännische fachkraft": "commercial clerk",
           "pädagogische fachkraft": "pedagogical specialist", "pädagogische fachkräfte": "pedagogical specialists", "pflegefachkräfte": "nurses",
           "examinierte pflegefachkraft": "registered nurse", "krankenpfleger": "nurse", "altenpflegehelfer": "nursing assistant", "pflegekraft": "caregiver",
           "pflegedienstleitung": "nursing services manager", "wohnbereichsleitung": "residential ward manager", "einrichtungsleitung": "care facility manager",
           "kita-leitung": "daycare centre manager", "kitaleitung": "daycare centre manager", "filialleitung": "branch manager", "marktleitung": "store manager",
           "teamleitung": "team leader", "therapieleitung": "head of therapy", "zahnmedizinische fachangestellte": "dental assistant",
           "zahnmedizinischer fachangestellter": "dental assistant", "medizinischer fachangestellter": "medical assistant",
           "rechtsanwaltsfachangestellte": "legal assistant", "hebamme": "midwife", "ergotherapeuten": "occupational therapist", "diätassistent": "dietitian",
           "verkäufer im innendienst": "inside salesperson", "vertriebsmitarbeiter": "sales representative", "vertriebsmitarbeiter im innendienst": "inside sales representative",
           "servicekraft": "service worker", "servicemitarbeiter": "service worker", "haustechniker": "building technician", "hauswart": "caretaker",
           "objektbetreuer": "building caretaker", "betriebselektriker": "industrial electrician", "elektrofachkraft": "electrician",
           "elektrohelfer": "electrician's assistant", "elektroniker für betriebstechnik": "industrial electronics technician",
           "elektroniker für energie- und gebäudetechnik": "building electronics technician", "anlagenmechaniker": "plant mechanic",
           "anlagenmechaniker für sanitär-, heizungs- und klimatechnik": "plumbing and heating installer", "karosseriebauer": "car body mechanic",
           "karosserie- und fahrzeugbaumechaniker": "car body mechanic", "kfz.-mechatroniker": "automotive mechatronics technician", "reifenmonteur": "tyre fitter",
           "monteur": "fitter", "cnc-dreher": "CNC lathe operator", "cnc-fräser": "CNC milling machine operator", "cnc-bohrwerker": "CNC boring machine operator",
           "cnc-abkanter": "CNC press brake operator", "cnc abkanter": "CNC press brake operator", "maschinenführer": "machine operator",
           "maschinen- und anlagenführer": "machine and plant operator", "kranführer": "crane operator", "baumaschinenführer": "construction machine operator",
           "triebfahrzeugführer": "train driver", "estrichleger": "floor screed layer", "maler und lackierer": "painter",
           "straßenwärter oder straßenbauer": "road maintenance worker or road builder", "geselle": "journeyman", "gesellen": "journeymen",
           "lagerarbeiter": "warehouse worker", "fleischer": "butcher", "metzger": "butcher", "bäcker": "baker", "drucker": "printer", "gärtner": "gardener",
           "glasreiniger": "window cleaner", "fahrlehrer": "driving instructor", "kalkulator": "cost estimator",
           "flugzeug- und gepäckabfertiger": "aircraft and baggage handler", "tiefbaufacharbeiter": "civil engineering worker",
           "gleisbaufacharbeiter": "track construction worker", "sachbearbeitung innendienst": "office clerk",
           "veranstaltungshausmeister": "event caretaker", "mechatroniker meister": "master mechatronics technician",
           "industriemechaniker meister": "master industrial mechanic"},
    "fr": {"cuisinier": "cook", "plongeur": "dishwasher", "conducteur poids lourds": "truck driver", "chauffeur poids lourds": "truck driver", "chef de cuisine": "head chef", "commis de cuisine": "kitchen assistant", "chef de partie": "section chef", "second de cuisine": "sous chef", "serveur": "waiter", "chef de rang": "head waiter",
           "réceptionniste": "receptionist", "chef de projet": "project manager", "chef(fe) de projet": "project manager", "chef de projet informatique": "IT project manager", "chef de projet it": "IT project manager",
           "ingénieur système": "systems engineer", "administrateur système": "system administrator", "administrateur systèmes et réseaux": "systems and network administrator", "développeur": "developer", "développeur web": "web developer",
           "développeur full stack": "full stack developer", "développeur fullstack": "full stack developer", "développeur java": "Java developer", "développeur .net": ".NET developer", "développeur php": "PHP developer",
           "technicien support": "support technician", "technicien informatique": "IT technician", "acheteur": "purchaser", "comptable": "accountant", "contrôleur de gestion": "management controller", "commercial": "salesperson",
           "ingénieur commercial": "sales engineer", "ingénieur d'affaires": "business engineer", "responsable d'exploitation": "operations manager", "magasinier": "warehouse worker", "conducteur de travaux": "construction site manager",
           "infirmier": "nurse", "soudeur": "welder", "électricien": "electrician", "architecte logiciel": "software architect", "architecte solution": "solution architect", "analyste": "analyst", "alternance": "apprenticeship", "stage": "internship",
           "coiffeur": "hairdresser", "coiffeur polyvalent": "versatile hairdresser", "technicien helpdesk": "helpdesk technician",
           "technicien support utilisateur": "user support technician", "technicien support utilisateurs": "user support technician",
           "technicien support it": "IT support technician", "technicien support informatique": "IT support technician",
           "technicien support applicatif": "application support technician", "technicien support de proximité": "on-site support technician",
           "technicien de proximité": "on-site support technician", "technicien support de proximité en informatique": "on-site IT support technician",
           "technicien support helpdesk en informatique": "helpdesk support technician", "technicien déploiement en informatique": "IT deployment technician",
           "technicien it": "IT technician", "technico-commercial": "technical sales representative",
           "technico-commercial sédentaire": "inside technical sales representative", "commercial sédentaire": "inside salesperson",
           "architecte data": "data architect", "architecte cloud": "cloud architect", "architecte solutions": "solution architect",
           "architecte infrastructure": "infrastructure architect", "architecte infrastructure cloud": "cloud infrastructure architect",
           "architecte infrastructure it": "IT infrastructure architect", "architecte système": "system architect", "architecte it": "IT architect",
           "architecte d'entreprise": "enterprise architect", "architecte fonctionnel": "functional architect", "ingénieur devops": "DevOps engineer",
           "ingénieur système linux": "Linux systems engineer", "ingénieur systèmes linux": "Linux systems engineer", "ingénieur systèmes": "systems engineer",
           "ingénieur système informatique": "IT systems engineer", "ingénieur réseau": "network engineer", "ingénieur réseaux": "network engineer",
           "ingénieur qa": "QA engineer", "ingénieur iam": "IAM engineer", "ingénieur décisionnel": "business intelligence engineer",
           "ingénieur ivvq": "IVVQ engineer", "testeur": "tester", "testeur qa": "QA tester", "testeur automaticien": "automation tester",
           "testeur logiciel": "software tester", "responsable it": "IT manager", "responsable informatique": "IT manager",
           "responsable si": "information systems manager", "responsable d'application": "application manager", "responsable d'applications": "application manager",
           "responsable d’application": "application manager", "responsable support": "support manager", "responsable support it": "IT support manager",
           "responsable infrastructure": "infrastructure manager", "responsable delivery": "delivery manager",
           "responsable marketing digital": "digital marketing manager", "chef de projets": "project manager",
           "chef de projet technique": "technical project manager", "chef de projet applicatif": "application project manager",
           "chef de projet erp": "ERP project manager", "chef de projet sap": "SAP project manager", "chef de projets sap": "SAP project manager",
           "chef de projet digital": "digital project manager", "chef de projets digital": "digital project manager", "chef de projet data": "data project manager",
           "chef de projets data": "data project manager", "développeur c++": "C++ developer", "développeur c/c++": "C/C++ developer",
           "développeur c#": "C# developer", "développeur c# .net": "C# .NET developer", "développeur c#.net": "C# .NET developer",
           "développeur erp": "ERP developer", "développeur salesforce": "Salesforce developer", "développeur python": "Python developer",
           "developpeur fullstack": "full stack developer", "developpeur full stack": "full stack developer", "développeur full-stack": "full stack developer",
           "developpeur backend": "back-end developer", "développeur backend": "back-end developer", "développeur front-end": "front-end developer",
           "consultant grc": "GRC consultant", "consultant sap": "SAP consultant", "consultant it": "IT consultant", "journaliste web": "web journalist",
           "administrateur systèmes": "systems administrator", "administrateur système & réseaux": "systems and network administrator",
           "automaticien": "automation technician"},
}
LOCAL_WORDS = {
    "fr": set("de du des la le les et en au aux un une pour sur dans avec chez ou d l à".split()),
    "sv": set("och till för på med av i en ett som hos inom vid om eller söker sökes".split()),
    "de": set("und für im in der die das den dem des mit zum zur als oder bei von auf am".split()) - {"in", "die"},
}
# frequent English title words that the detector often reads as local when they stand alone ("Seller solar", "Store employee")
ENGLISH = set("seller sellers store employee employees solar branch manager engineer driver nurse nurses cook clerk worker assistant technician specialist sales warehouse accountant event vat".split())
# more of them for jobbland, where the API's English titles carry Swedish shop and place names ("Store assistant (extra job), Willys Hemma")
ENGLISH_SV = ENGLISH | set("shop assistants personal housing support care staff extra summer job jobs work works substitute substitutes temporary temp part full time team fresh produce checkout cashier supervisor teacher teachers "
                           "school preschool principal truck taxi bus car drivers developer fullstack stack engineers technicians picker order planner cleaner cleaners cooks salesperson salespeople salesman inner inside new young "
                           "old man woman women girl boy looking the and for with our you are your from leader project health home service food restaurant kitchen waiter customer advisor officer administrator".split())
ENGLISH_CHEF = set("sous pizza sushi pastry head executive restaurant kitchen cook for with and asian indian thai grill private junior experienced".split())
ACRONYMS = set("SCADA HVAC SIRH GMAO ABAP CATIA HTML REST GDPR RGPD CMDB ITIL ITSM MES AMOA CFAO LIDAR FPGA ASIC SIEM CRUD SOAP HTTP MOE MOA JIRA CICD MLOPS BIOS UEFI VHDL COBOL".split())
KEEP_CASE = {"DEVOPS": "DevOps", "JAVA": "Java", "PYTHON": "Python", "LINUX": "Linux", "JAVASCRIPT": "JavaScript", "ANGULAR": "Angular", "REACT": "React", "ORACLE": "Oracle", "AZURE": "Azure"}
SMALL_EN = {"OF", "THE", "AND", "TO", "FOR", "IN", "AT", "OR", "WITH", "A"}


# Occupations that the model gets wrong or translates in several ways, taken from the review of the Month 4 translations inside the clusters.
# (occupation in the original title, wrong or uneven translation to replace, right translation, what must be in the result). All patterns are
# matched in lower case. When the last pattern is still missing after the replacement, the right occupation is put in front of the title.
OCC = {
    "sv": [
        (r"undersköterskor|undersköterska|\busk\b", r"(?<!assistant )(?<!district )\bnurses?\b(?: assistants?)?|\bsubstance\b", "assistant nurse", r"assistant nurse|nursing assist"),
        (r"(?<!under)(?<!distrikts)(?<!skol)sjuksköterskor|(?<!under)(?<!distrikts)(?<!skol)sjuksköterska", None, "nurse", r"nurse|sister"),
        (r"(?<!\w)kock(?:ar|en)?(?!\w)", r"\b(?:cocks?|kocks?|chefs?)\b", "cook", r"\bcook"),
        (r"undersköt(?!ersk)", r"\bsuspended\b", "assistant nurse", r"assistant nurse"),
        (r"preppkock", r"\bprep[- ]cheese\b", "prep cook", r"cook"),
        (r"truckförare", r"\b(?:fork-?lift )?truck (?:drivers?|operators?|operates)\b|\bforklifts? (?:drivers?|operators?)\b|\btrucker\b", "forklift driver", r"forklift"),
        (r"innesäljare", r"\b(?:retailers?|resellers?|insellers?|insiders?|(?:inside |internal |indoor |inner )?(?:sellers?|salesm[ae]n|salesperson)|(?:technical )?vendors)\b", "inside salesperson", r"inside sales"),
        (r"butiksf?ö?r?säljare", r"\b(?:retailers?|(?:shop|store|retail) (?:sellers?|salesm[ae]n|vendors?|selling)|store sales(?:man|men|person))\b", "shop assistant", r"shop|store|retail"),
        (r"butiksmedarbetare", r"\b(?:(?:shop|store|retail) (?:employees?|staff|workers?|associates?|assists?))\b", "shop assistant", r"shop|store|retail"),
        (r"(?<!inne)(?<!butiks)(?<!butiksför)säljare", r"\b(?:sellers?|selling|salesm[ae]n|vendors?|retailers?)\b", "salesperson", r"sales"),
        (r"timvikari\w*|timvikki\w*", r"\b(?:timvi\w+|hourly \w*vic\w+|time ?vic\w+)\b", "hourly substitute", r"substitut|temp|hour"),
        (r"sommarvikari\w*", r"\b(?:summer (?:vi[ckgv]\w*|folds?|bays?|temps?|temporar\w+|temperatures?)|sommarvi\w+|summervi\w+)\b", "summer substitute", r"substitut|temp"),
        (r"(?:lokalvårdare|(?<!hem)(?<!flytt)städare)", r"\b(?:cleaning(?: officer| staff)?|local ?care(?: workers?|takers?)|local caretakers?|housekeepers?(?:/processors)?|cleaners?/creative|cleaners?)\b", "cleaner", r"clean"),
        (r"(?<!\w)billackerare", r"\bbillionaires?\b|\bcar (?:polish|paint)ers?\b", "car painter", r"paint"),
        (r"platschef", r"\bhead of (?:the )?(?:plat\w*|site|place|location)\b|\bplatch?ef\b", "site manager", r"site"),
        (r"kurator(?:er)?(?!\w)", r"\bcurators?\b", "counsellor", r"counsel|welfare"),
        (r"hovmästare", r"\b(?:hover\w+|governors?)\b", "head waiter", r"head waiter"),
        (r"plattsättare", r"\b(?:flatten\w*|tilt setters?|plate setters?|flat setters?|tilers?|tiles)\b", "tiler", r"\btiler"),
        (r"kallskänk\w*", r"\bcold[- ](?:drilled )?(?:\w+)\b(?: cheetah)?|\bkallsv\w+", "cold buffet cook", r"cold buffet"),
        (r"(?<!\w)väktare", r"\b(?:watchers?|watchmen|guards?)\b", "security guard", r"security guard"),
        (r"ordningsvakt\w*", r"\border guards?\b", "public order guard", r"public order guard"),
        (r"socialsekreterare", r"\bsocial secretar(?:y|ies)\b", "social worker", r"social worker"),
        (r"behandlingspedagog\w*", r"\btreatment (?:pedagogues?|educators?|teachers?)\b", "treatment assistant", r"treatment"),
        (r"redovisningsekonom\w*", r"\baccounting economists?\b", "accountant", r"account"),
        (r"produktionsledare", r"\bproduction (?:managers?|leaders?)\b", "production supervisor", r"production"),
        (r"distriktssköterskor|distriktssköterska", r"\bdistrict(?:/infirmary| nurses?)\b", "district nurse", r"district nurse"),
        (r"entreprenadingenjör\w*", None, "construction engineer", r"construction|engineer"),
        (r"konstruktör(?:er)?(?!\w)", r"\b(?:engineering )?constructors?\b", "design engineer", r"design|construct|engineer"),
        (r"montör(?:er)?(?!\w)", r"\b(?:mounts?|mounters?|fitters|stands?)\b", "fitter", r"fitter|install|assembl|technician|monte?u?r"),
        (r"\w*tekniker(?!\w)", r"\b(?:techniques?|technologies|technologists?|technics|technicians)\b", "technician", r"technic|technolog|engineer"),
        (r"^(?!.*ingenj).*tekniker(?!\w)", r"\bengineers?\b", "technician", r"\w"),
        (r"vikarierande", r"\b(?:vic(?:ari|to)\w+|vikari\w+)\b", "substitute", r"substitut|temp|deputy|acting"),
        (r"projektledare", r"\bproject leaders?\b", "project manager", r"project"),
        (r"\w*mekaniker(?!\w)", r"\b(?:mechanics|mechanisms?|mechanists?)\b", "mechanic", r"mechanic"),
        (r"snickare", r"\b(?:carpenters|joiners?|woodworkers(?:/creators)?)\b", "carpenter", r"carpenter"),
        (r"svetsare", r"\b(?:welders|svetsare)\b", "welder", r"weld"),
        (r"lagermedarbetare|lagerarbetare|lagerpersonal", r"\b(?:stock|storage|stocking|lager|store|storehouse|forklift card) (?:workers?|employees?|staff)\b", "warehouse worker", r"warehouse"),
        (r"fordonstekniker", None, "vehicle technician", r"vehicle|car"),
        (r"arbetsterapeut\w*", None, "occupational therapist", r"occupational therap"),
        (r"projektör", r"\bprojectors?\b", "project designer", r"design|project"),
        (r"rektor(?!\w)", r"\b(?:rectors?|vice-chancellors?|principals?)\b", "principal", r"principal"),
        (r"fastighetstekniker", r"\breal estate technicians?\b", "building technician", r"technician"),
        (r"enhetschef", r"\bhead of (?:the )?unit\b", "unit manager", r"unit"),
        (r"elektriker", r"\belectricians\b", "electrician", r"electric"),
        (r"underläkare", r"\b(?:underd\w+|junior doctors?|assistant physicians?)\b", "junior physician", r"physician|doctor|resident"),
        (r"beredare.*(?:nät|kraft)", r"\bprocessors?\b", "power network planner", r"plan|prepar"),
        (r"beredare(?!\w)", r"\bprocessors?\b", "production planner", r"plan|prepar"),
        (r"(?<!\w)behandlare", r"\bretailers?\b", "therapist", r"therap|treat|practitioner"),
        (r"skiftledare", r"\bshift (?:conductors?|leaders?)\b", "shift manager", r"shift"),
        (r"rörläggare", r"\bpipe ?(?:layers?|fitters?)\b", "plumber", r"plumb"),
        (r"lärarvikari\w*", r"\bteachers? vi\w+\b", "substitute teacher", r"substitut|temp"),
        (r"chaufför(?:er)?(?!\w)", r"\b(?:chauf\w*(?: drivers?)?|chairman)", "driver", r"driver"),
        (r"konstruktör(?:er)?(?!\w)", r"\bdesignators?\b", "design engineer", r"\w"),
        (r"montör(?:er)?(?!\w)", r"\bmonters?\b", "fitter", r"\w"),
        (r"(?<!\w)vikariat(?!\w)", r"\b(?:vi[ck]+ariate?|victoriat)\b", "temporary position", r"\w"),
        # English titles that were translated although they are English
        (r"\bbrands\b", r"\bfires\b", "brands", r"\w"),
        (r"\bbrand (?:merch|manag|ambass|market)", r"\bfire\b", "brand", r"\w"),      # Swedish brand = fire
        (r"\bpersonal assistants?\b", r"\bstaff assist\w*", "personal assistant", r"assist"),
        (r"\bassistants?\b", r"\bassists?\b", "assistant", r"assist"),
        (r"\bstore\b", r"\b(?:great|big)\b", "store", r"\w"),
        (r"\bemployees?\b", r"\bemployere?s?\b", "employee", r"\w"),
        (r"\bsellers?\b", r"\bcelery\b", "seller", r"\w"),
        (r"\border pickers?\b", r"\border (?:dicks?|cockers?|pick\w*)\b", "order picker", r"order"),
        (r"semestervikari\w*", r"\bholiday ?(?:vi\w+)\b", "holiday substitute", r"substitut|temp"),
        (r"legitimerade?", r"\b(?:legitimate|legitimated|licensed|certified|leg)\b", "registered", r"\w"),
    ],
    "de": [
        (r"postbot\w+", r"\bpostbots?(?: / delivery)?\b", "postman", r"post(?:al|man|men)|mail"),
        (r"(?<!\w)(?:fach)?lagerist\w*", r"\b(?:camp(?:er|ee|ist)s?|camp(?: is(?: in the)?)?|lagerist|specialised warehouse|warehouse(?: operator| is| clerk| specialist)?)\b", "warehouse clerk", r"warehouse"),
        (r"lager(?:mitarbeiter|arbeiter|helfer|aushilfe|hilfe)\w*", r"\b(?:(?:camp|stor(?:age|e)|warehousing|warehouse|stock) (?:staff(?: member)?|employees?|workers?|helpers?|aids?|assistants?|assistance))\b", "warehouse worker", r"warehouse"),
        (r"zusteller\w*", r"\b(?:distributors?|suppliers?|deliver(?:y|ers?)(?: agents?| persons?)?)\b", "delivery person", r"deliver|postman"),
        (r"(?<!\w)(?:koch|köche|köchin\w*)(?!\w)", r"\b(?:chefs?|cookers?|koch)\b", "cook", r"cook"),
        (r"(?<!zahn)medizinische\w* fachangestellte\w*", r"\bmedical (?:professionals?|staff|specialists?|assistance|employees?|clerks?)\b", "medical assistant", r"medical assistant"),
        (r"zahnmedizinische\w* fachangestellte\w*", r"\b(?:professional )?dental (?:workers?|professionals?|staff|specialists?|employees?|medical assistant)\b", "dental assistant", r"dental assistant"),
        (r"rechtsanwaltsfachangestellte\w*", r"\b(?:lawyers?(?: clerks?)?|(?:legal|law|attorney) (?:clerks?|professionals?|specialists?|staff))\b", "legal assistant", r"legal assistant"),
        (r"steuerfachangestellte\w*", r"\btax (?:clerks?|specialists?(?: employees?)?|professionals?)\b", "tax assistant", r"tax"),
        (r"personalsachbearbeit\w+", r"\b(?:staff officers?|personnel (?:officers?|clerks?|administrators?)|personal workers|employed persons)\b:?", "HR clerk", r"\bhr\b|personnel"),
        (r"(?<!personal)sachbearbeiter\w*", r"\b(?:agents?|officers? responsible|officers?|administrators?|case workers?)\b", "clerk", r"clerk|employee|specialist"),
        (r"personalreferent\w*", r"\b(?:personnel|staff) officers?\b", "HR officer", r"\bhr\b|personnel"),
        (r"(?:pflegefach|krankenpfleg|altenpfleg)\w*", r"\b(?:examined nurses?|(?:nursing|care) (?:specialists?|professionals?)|specialist nurses|nurses|senior caregivers?|caregivers?(?::in)?|geriatricians?)\b", "nurse", r"nurs"),
        (r"pflege(?:hilfs?|helf|assist|fachassist)\w*", r"\b(?:care|nursing) (?:workers?|helpers?|aids?|assistants?)\b", "nursing assistant", r"nursing assistant"),
        (r"reinigungskr\w+", r"\bclean(?:ing|sing) (?:powers?|forces?|staff|schools?|services?|workers?|personnel)\b", "cleaner", r"clean"),
        (r"servicekr\w+", r"\bservice (?:powers?|forces?|staff|workers?)\b", "service worker", r"service"),
        (r"bürokr\w+", r"\boffice (?:machinery|powers?|forces?|staff|workers?)\b", "office clerk", r"office"),
        (r"mechatroniker\w*", r"\b(?:mechatronic(?:ian|er)s?(?::in)?|mechatronics(?: (?:engineering|engineers?|technicians?))?)(?!\w)", "mechatronics technician", r"mechatronic"),
        (r"(?<!mech)(?<!mecha)elektroniker\w*", r"\b(?:electronicians?(?::in)?|electronicsians?|electronics?(?: (?:engineers?|technicians?|technologists?))?)(?!\w)", "electronics technician", r"electronic"),
        (r"(?:betriebs|elektro)?elektriker\w*|elektrofachkr\w+", r"\belectricians\b|\belectrical engineers?\b", "electrician", r"electric"),
        (r"schlosser\w*", r"\b(?:locksmiths?|lockers?|locks?|schlosser)\b(?::in)?", "metalworker", r"metalworker"),
        (r"karosseriebau\w*", r"\b(?:body ?builders?|career)\b", "car body mechanic", r"body"),
        (r"dreher\w*", r"\b(?:lathes?|turners?|drivers?)\b", "lathe operator", r"lathe"),
        (r"fräser\w*", r"\b(?:cutters?|milling machines?|mills?)\b", "milling machine operator", r"milling"),
        (r"zerspanungsmechaniker\w*", r"\b(?:machining|cutting) mechanics?\b", "CNC machinist", r"machin|cnc"),
        (r"mauer(?:er)\w*|(?<!\w)maurer\w*", r"\b(?:maurers?|masons?)\b", "bricklayer", r"bricklayer"),
        (r"(?<!\w)gesellen?(?!\w)", r"\b(?:travell?ers|company|companions?)\b", "journeyman", r"journeym"),
        (r"projektleit\w+", r"\bproject leaders?\b", "project manager", r"project"),
        (r"(?<!\w)lager(?!\w)", r"\bcamps?\b", "warehouse", r"\w"),
        (r"quereinst\w+", r"\b(?:(?:cross|transverse|lateral)[- ](?:starters?|beginners?|entr\w+|country bikes?)|new ?(?:entrants|bies))\b", "career changers", r"career"),
        (r"kinderpfleger\w*", r"\b(?:child ?care (?:providers?|workers?)|paediatric (?:caregivers?|nurses?))\b", "childcare assistant", r"child"),
        (r"pädagogische\w* fachkr\w+", r"\b(?:pädagogische fachkr\w+|pedagog\w+ (?:specialists?|experts?|professionals?|staff)|educational (?:staff|specialists?|professionals?))\b", "pedagogical specialist", r"pedagog"),
        (r"kita-?leit\w+", r"\b(?:kita|daycare|day care) (?:lines?|management|leadership|managers?)\b", "daycare centre manager", r"manager|head"),
        (r"\w*kaufmann\w*|(?<!\w)kaufleute|\w*kauffr\w+", r"\b(?:kaufmann(?:/kauffrau)?|kauffrau|merchants?|business(?:man|woman)(?:/(?:businesswoman|man))?)\b", "clerk", r"clerk|business|sales|agent"),
        (r"(?<!\w)verkäufer\w*|fachverkäufer\w*", r"\b(?:sellers?|vendors?|salesm[ae]n|salespersons?|salespeople)\b(?:/(?:seller|salesperson)\b)?", "salesperson", r"sales"),
        (r"berufskraftfahrer\w*|lkw-?\s?fahrer\w*", r"\b(?:professional|truck|lorry) drivers?\b", "truck driver", r"driver"),
        (r"staplerfahrer\w*", r"\b(?:forklift|stacker|fork lift)(?: truck)? drivers?\b", "forklift driver", r"forklift"),
        (r"estrichleger\w*", r"\bstroke racks?\b", "floor screed layer", r"screed"),
        (r"mechaniker\w*", r"\bmechanics\b", "mechanic", r"mechanic|mechatronic|machinist|technician"),
        (r"techniker\w*", r"\btechniker\b|\btechnicians\b", "technician", r"technic|engineer"),
        (r"\wverkäufer\w*", r"\b(?:sellers?|vendors?)\b", "salesperson", r"sales"),
        (r"fleischer|metzger", r"\b(?:fleischer|metzger)\b", "butcher", r"butcher|meat"),
        (r"hausmeister", r"\b(?:janitors?|house ?masters?)\b", "caretaker", r"caretaker"),
    ],
    "fr": [
        (r"chef(?:\(fe?\)|/fe?|\.fe?|·fe|fe|-fe)? de projets?", r"\bproject (?:leaders?|managers?|heads?|chiefs?)\b(?:/\w+)?", "project manager", r"project manager"),
        (r"pentest\w*", r"\bpenist\w+\b|\bpentesters?\b", "penetration tester", r"penetration|pentest"),
        (r"^serveur(?:/se|\(se\)|se)\b|^serveuse|serveur.*(?:room service|salle|restaurant|petit|extra|polyvalent)|^chef de rang", r"\bservers?(?:/se)?\b|^leader\b", "waiter", r"wait"),
        (r"cuisinier|cuisinière", r"\bkitchens?\b|\bcookers?\b|\bchefs?\b", "cook", r"cook"),
        (r"alternances?|alternante?s?|apprentie?s?", r"\b(?:alternati(?:ve|on)s?|alternat(?:e|ing|or)s?|alternances?|alternants?)\b", "apprenticeship", r"apprent"),
        (r"(?<!\w)stages?(?!\w)|stagiaire", r"^stages?\b|\btraineeships?\b|\bwork placements?\b|\bcourses?\b|\bstage(?= -)", "internship", r"intern|trainee"),
        (r"embarquée?s?", r"\bembark(?:ed|ing)?\b", "embedded", r"embedded|on-?board"),
        (r"responsable d['’]applications?", r"\b(?:enforcement officers?|heads? of (?:the )?applications?|application managers?)\b", "application manager", r"application"),
        (r"urbaniste", r"\burbanists?\b|\b(?:town|urban) planners?\b", "enterprise architect", r"architect"),
        (r"architecte\W+solutions?", r"\barchitects? (?:of )?solutions?\b|\bsolutions? architects?\b", "solution architect", r"architect"),
        (r"technico-?commercial\w*", r"\b(?:technic(?:al|o|al/)?[-/ ]commercials?|commercial technology|business technic|technical/commercial)\b", "technical sales representative", r"sales"),
        (r"testeur\w*(?: \w+)? automaticien\w*|automaticien\w* test", r"\bautomatic testers?\b|\bautomaticians?\b", "automation tester", r"automat"),
        (r"(?:technicien\w*|support).*proximité", r"\b(?:proximity|neighbou?ring|near|community)\b", "on-site", r"site|local|proxim"),
        (r"(?:chef|responsable) de secteur", r"\bheads? of sector\b|\bsector (?:heads?|managers?)\b", "area sales manager", r"manager|head"),
        (r"coiffeur\w*", None, "hairdresser", r"hair"),
        (r"plongeu\w+", r"\bdiv(?:ers?|ing)\b", "dishwasher", r"dishwash"),
        (r"poids lourds?", r"\bweights? heavy\b|\bheavy weights?\b", "truck", r"truck|heavy"),
        (r"metteu\S* en service", r"\bmitters? in service\b", "commissioning technician", r"commission|technic|engineer"),
        (r"\bsolution architect\b", r"\barchitect solution\b", "solution architect", r"architect"),
        (r"^ing[ée]nieur", r"\bing[ée]nieur(?:-e)?(?!\w)", "engineer", r"engineer"),
    ],
}
# Employer names that still held Jobbland clusters together after script 90, because they stand inside the title
# ("Store employee, cashier/checkout, Willys Södertälje Vasa"). ICA and Stadium only with a capital.
EMPLOYERS_SV = (r"(?:(?i:willys(?: (?:hemma|home))?|hemköp|city gross|(?:online )?(?:stora |big )?coop|circle k|okq8|lernia|vattenfall|sunderby(?:n)? (?:hospital|sjukhus)|sunderbyns? sjukhus|nordström assist\w*)"
                r"|(?:[Mm]axi |[Mm]axi ICA )?ICA(?: (?:Maxi|Kvantum|Supermarket|Nära))?|Stadium(?: Outlet)?)(?!\w)")
NOT_A_JOB = r"(?i:\b(?:summer|jobs?|work|working|extra|part|full|time|new|to|at|for|in|we|are|is|now|looking|vill|du|jobba|sommarjobb|extrajobb|söker|vi|på|till|hos)\b|[\W\d_])*"
PROJECT_MANAGER = r"(?i)\b(?:boss|chiefs?|chefs?)(?: */ *(?:boss|chiefs?|chefs?))?(?: *(?:[/.-]|& *centerdot;)? *\(?f{1,2}e\)?)? +(?:of +)?(?:the +)?(?:senior +)?"


def fix_api_title(t, lang):
    """Before the language detection: employer names out of Jobbland titles; the API's "Boss the project it" -> "IT project manager" on lesjeudis."""
    out = t
    if lang == "sv":
        m = re.search(r"(?<!\w)" + EMPLOYERS_SV, t)
        if not m:
            return t
        head, tail = t[:m.start()], t[m.end():]
        if re.fullmatch(NOT_A_JOB, head):       # the name comes first: keep what follows "is looking for", or the next part of the title
            k = re.search(r"(?i)\b(?:looking for|seeks?|seeking|söker)\b:?|\s[-–|]\s|[:,]", tail)
            out = head + re.sub(r"(?i)^\s*(?:an?|en|ett)\s+", "", tail[k.end():] if k else tail)
        else:
            out = re.sub(r"(?i)(?:[\s,;:|/(–-]+(?:to|till|at|på|for|för|in|i|hos|with|by|inom|within|part of|en del av|the|our|new|nya|maxi)?)+$", "", head)
            if out.count("(") > out.count(")"):
                out += ")"
    elif lang == "fr":
        out = re.sub(PROJECT_MANAGER + r"projects?\b", "project manager", out)
        out = re.sub(r"(?i)\bhead of (?:the |- )((?:[\w/&+]+ ){0,3})project\b", r"\1project manager", out)
        out = re.sub(r"(?i)\bproject (?:chief|boss)\b", "project manager", out)
        out = re.sub(r"(?i)^project manager (it|sap|erp|digital|data|software|industrial|infrastructure|infra|moa|moe|amoa|crm|web)$", lambda k: k[1] + " project manager", out)
        out = re.sub(r"(?i)\b(?:it|sap|erp|crm|moa|moe|amoa)(?= project manager\b)", lambda k: k[0].upper(), out)
    if out == t:
        return t
    out = re.sub(r"\s+", " ", out).strip(" ,;:|/–-")
    if len(re.findall(r"[^\W\d_]", out)) < 4:
        return t
    return out[:1].upper() + out[1:]


API_FIXES = {"sv": [(r"^cocks?\b(?!pit|tail)", "Cook")], "de": [], "fr": [(PROJECT_MANAGER + r"(?:de +)?projets?\b", "Project manager")]}   # titles that the API itself translated wrongly
WRONG_ACRONYM = {"ERP": "LES", "GRC": "RCMP", "BPC": "PCB", "OPS": "PAHO", "SES": "ITS", "FSM": "WSF", "PMO": "MOP", "ESB": "BSE", "ECC": "CCC", "CSE": "SSC", "EMOA": "EMSA", "SGBD": "SBMD"}   # original: model


def no_gender(t, lang):
    """"Verkäufer/in" -> "Verkäufer", "Chef(fe) de projet" -> "Chef de projet" (only for the translator and the glossary)."""
    if lang == "de":
        t = re.sub(r"(?<=[^\W\d_]{3})(?:[:*_]-?|/-?)(?:innen|in|r)\b|(?<=[^\W\d_]{3})\((?:innen|in|r)\)", "", t)
        t = re.sub(r"\b(\w*)kauf(?:mann|frau)\s*/\s*-?(?:kauf)?(?:frau|mann)\b", r"\1kaufmann", t, flags=re.I)
        t = re.sub(r"\bpflegefach(?:mann|frau)\s*[/*]\s*-?(?:pflegefach)?(?:frau|mann)\b", "Pflegefachkraft", t, flags=re.I)
    elif lang == "fr":
        t = re.sub(r"(?<=[^\W\d_]{3})\((?:e|fe|ne|se|euse|rice|trice|le)\)|(?<=[^\W\d_]{3})[/.·-](?:e|fe|ne|se|euse|rice|trice)\b", "", t)
    return t


def from_glossary(t, lang):
    """Translation when the whole title, or every part of it between slashes, is in the glossary; else ""."""
    g = GLOSSARY[lang]

    def one(x):
        k = re.sub(r"\s+", " ", no_gender(x, lang).lower()).strip(" *.!-")
        k = re.sub(r"\s+(?:sökes|gesucht|recherché)$|^(?:vi söker|wir suchen)\s+", "", k)
        if k in g:
            return g[k]
        return g.get(k[:-2], "") if lang == "de" and k.endswith("in") else ""
    whole = one(t)
    if not whole and "/" in t:
        parts = [one(x) for x in t.split("/")]
        whole = " / ".join(dict.fromkeys(parts)) if all(parts) else ""
    return whole[:1].upper() + whole[1:]


def fix_occupations(src, tr, lang):
    """Correct the occupation in a model translation with OCC. Returns the title and whether an occupation had to be put in front."""
    low, out, front = src.lower(), tr, []
    if lang == "fr" and re.search(r"chef\S* de projet", low):
        out = re.sub(r"\b(?:heads?|chiefs?) of (?:the )?((?:[^\s,]+ ){0,5}?)projects?\b", r"\1project manager", out, flags=re.I)
    for find, wrong, right, need in OCC[lang]:
        if not re.search(find, low):
            continue
        if wrong and not (right == "assistant nurse" and re.search(r"(?<!under)sjuksköter", low)):
            out = re.sub(wrong, lambda m: right, out, flags=re.I)
        if not re.search(need, out, flags=re.I):
            front.append(right)
    for right, wrong in WRONG_ACRONYM.items():
        if re.search(rf"\b{right}\b", src) and not re.search(rf"\b{right}\b", out):
            out = re.sub(rf"\b{wrong}\b", right, out)
    out = re.sub(r"\b([^\W\d_]{4,}(?: \w+){0,2})(?:\s*/\s*\1)+(?![\w+#])", r"\1", out, flags=re.I)      # "salesperson / salesperson"
    out = re.sub(r"\b([^\W\d_]{4,} [^\W\d_]{4,})(?: \1)+\b", r"\1", out, flags=re.I)                               # "assistant nurse assistant nurse"
    if front:
        out = " / ".join(dict.fromkeys(front)) + " - " + out
    out = out.strip()
    return out[:1].upper() + out[1:], bool(front)


def normal_case(t, lang):
    """"SATELLITE CUISINE CHEF" -> "Satellite cuisine chef". Only when more than half of the words of four letters or more are in capitals.
    German keeps a capital on every word, because its nouns need one."""
    long = [w for w in re.findall(r"[^\W\d_]{4,}", t) if w not in ACRONYMS]
    if not long or sum(w.isupper() for w in long) * 2 <= len(long):
        first = re.match(r"[^\W\d_]{4,}", t)          # "CUISINIER Saint-Cloud": only the occupation is in capitals
        return t[:1] + first.group(0)[1:].lower() + t[first.end():] if first and first.group(0).isupper() and first.group(0).lower() in GLOSSARY[lang] else t
    small = {w.upper() for w in LOCAL_WORDS[lang]} | SMALL_EN
    everything = sum(w.isupper() for w in long) == len(long)

    def one(m):
        w = m.group(0)
        if not w.isupper() or w in ACRONYMS:
            return w
        if w in KEEP_CASE:
            return KEEP_CASE[w]
        if len(w) >= 4:
            return w.capitalize() if lang == "de" and w not in small else w.lower()
        return w.lower() if everything and len(w) > 1 and w in small else w      # IT, HR, SAP stay
    n = re.sub(r"[^\W\d_]+", one, t)
    return n[:1].upper() + n[1:]


def words(t):
    return [w.lower() for w in re.findall(r"[^\W\d_]{3,}", t)]


def quarter(day):
    return f"{day[:4]}-Q{(int(day[5:7]) - 1) // 3 + 1}"


def review(path, labels, label, seed=1, n_sus=15, n_ctl=8, min_tr=5):
    recs = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    if not any(r.get("translated") for r in recs):
        sys.exit(f"{path} holds no translated titles")
    lab = {}
    for l in open(labels, encoding="utf-8"):
        if l.strip():
            x = json.loads(l)
            lab[str(x["id"])] = int(x["cluster"])
    miss = sum(str(r["id"]) not in lab for r in recs)
    if miss > 0.1 * len(recs):
        sys.exit(f"{miss:,} of {len(recs):,} postings have no cluster in {labels}: wrong labels file?")
    if miss:
        print(f"note: {miss:,} postings have no cluster in {labels} and are left out")
    recs = [r for r in recs if str(r["id"]) in lab and (r.get("title_clean") or "").strip()]
    size = Counter(lab[str(r["id"])] for r in recs)
    nat, tra = defaultdict(Counter), defaultdict(Counter)          # cluster -> untranslated titles / (original, translation)
    vocab, ovocab = Counter(), Counter()                           # words of the untranslated titles / of the originals that were translated
    for r in recs:
        c, t = lab[str(r["id"])], r["title_clean"].strip()
        if r.get("translated"):
            tra[c][((r.get("title_clean_orig") or "").strip(), t)] += 1
            ovocab.update(set(words(r.get("title_clean_orig") or "")))
        else:
            nat[c][t] += 1
            vocab.update(set(words(t)))
    # tf-idf profile of the untranslated titles of every cluster
    tf = {c: Counter(w for t, n in ts.items() for w in words(t) for _ in range(n)) for c, ts in nat.items() if c >= 0 and sum(ts.values()) >= 5}
    df = Counter(w for x in tf.values() for w in x)
    idf = {w: math.log(1 + len(tf) / n) for w, n in df.items()}
    prof, inv = {}, defaultdict(list)
    for c, x in tf.items():
        v = {w: (1 + math.log(n)) * idf[w] for w, n in x.items()}
        norm = math.sqrt(sum(y * y for y in v.values())) or 1.0
        prof[c] = {w: y / norm for w, y in v.items()}
        for w, y in prof[c].items():
            inv[w].append((c, y))

    def fit(t):
        v = {w: idf.get(w, 0.0) for w in set(words(t))}
        norm = math.sqrt(sum(y * y for y in v.values()))
        s = defaultdict(float)
        for w, y in v.items():
            for c, z in inv.get(w, ()):
                s[c] += y * z / (norm or 1.0)
        return s

    rows, marked = [], Counter()
    for c, ps in tra.items():
        for (o, t), n in ps.items():
            low = set(re.findall(r"[^\W\d_]{3,}", o.lower()))
            marks = []
            new = [w for w in words(t) if len(w) >= 4 and w not in vocab and w not in low]
            if new:
                marks.append("new word: " + ", ".join(new[:3]))
            ow = words(o)
            if ow and o.lower() != t.lower() and set(ow) != set(words(t)) and all(vocab[w] >= 5 and vocab[w] > ovocab[w] for w in ow):
                marks.append("English changed")
            if c in prof:
                s = fit(t)
                if s:
                    b = max(s, key=s.get)
                    if b != c and s[b] >= 0.15 and s[b] > 2 * s.get(c, 0.0):
                        marks.append(f"other cluster: {b} ({nat[b].most_common(1)[0][0][:40]})")
            marked[c] += n if marks else 0
            rows.append([c, size[c], n, o, t, "; ".join(marks)])
    rows.sort(key=lambda r: (r[0] < 0, -marked[r[0]], r[0], -r[2]))
    Path("docs").mkdir(exist_ok=True)
    csv_p, md_p = Path(f"docs/translation_review_{label}.csv"), Path(f"docs/translation_review_{label}.md")
    with open(csv_p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cluster", "cluster_size", "postings", "original", "translation", "marks"])
        w.writerows(rows)
    ntr = {c: sum(x.values()) for c, x in tra.items()}
    ok = sorted(c for c in ntr if c >= 0 and ntr[c] >= min_tr)
    sus = [c for c in sorted(ok, key=lambda c: (-marked[c] / ntr[c], -marked[c])) if marked[c]][:n_sus]
    rest = [c for c in ok if c not in sus]
    ctl = random.Random(seed).sample(rest, min(n_ctl, len(rest)))
    md = [f"# Translation inside the clusters: {label}", "", f"Titles: {path}; labels: {labels}. {len(recs):,} postings, {sum(ntr.values()):,} with a translated title "
          f"({len(rows):,} distinct cluster-title pairs), {sum(1 for c in size if c >= 0)} clusters, {len(ok)} of them with at least {min_tr} translated postings. "
          f"Marked: {sum(marked.values()):,} postings. A mark says where to look, not that the translation is wrong.", ""]
    by = defaultdict(list)
    for r in rows:
        by[r[0]].append(r)
    cell = lambda x: str(x).replace("|", "/")
    for head, cs in ((f"## {len(sus)} clusters with the largest marked share", sus), (f"## Control: {len(ctl)} random clusters among the others", ctl)):
        md += [head, ""]
        for c in cs:
            md += [f"### Cluster {c}: {size[c]:,} postings, {ntr[c]:,} translated, {marked[c]:,} marked", "",
                   "Untranslated titles: " + ("; ".join(f"{cell(t)} ({n})" for t, n in nat[c].most_common(10)) or "none"), "",
                   "| postings | original | translation | marks |", "|---|---|---|---|"]
            md += [f"| {r[2]} | {cell(r[3])} | {cell(r[4])} | {cell(r[5])} |" for r in sorted(by[c], key=lambda r: (not r[5], -r[2]))[:25]]
            md += ["", f"({len(by[c]) - 25} more in the CSV)" if len(by[c]) > 25 else "", ""]
    # one occupation split: first word of the original, spread over clusters
    sp, eng = defaultdict(Counter), defaultdict(Counter)
    for r in rows:
        w = words(r[3])
        if w:
            sp[w[0]][r[0]] += r[2]
            eng[w[0]][" ".join(words(r[4])[:2])] += r[2]
    md += ["## Local words whose titles are spread over clusters (one occupation split?)", "", "The first word of the original title, at least 15 translated postings. "
           "A general word (chef, ingénieur) is spread for good reasons.", "", "| word | postings | clusters | in the largest | noise | start of the translation | largest clusters |", "|---|---|---|---|---|---|---|"]
    tab = []
    for w, x in sp.items():
        n, inn = sum(x.values()), {c: k for c, k in x.items() if c >= 0}
        if n >= 15 and len(inn) > 1:
            tab.append((max(inn.values()) / n, w, n, inn, x[-1]))
    for sh, w, n, inn, noise in sorted(tab, key=lambda x: -x[2])[:80]:
        md.append(f"| {w} | {n} | {len(inn)} | {sh:.0%} | {noise} | " + "; ".join(f"{cell(k)} ({v})" for k, v in eng[w].most_common(4)) + " | " +
                  "; ".join(f"{c} ({k})" for c, k in Counter(inn).most_common(4)) + " |")
    col = defaultdict(Counter)
    for r in rows:
        col[r[4].lower()][r[3].lower()] += r[2]
    col = {t: x for t, x in col.items() if len({(words(o) or [o])[0] for o in x}) >= 2}
    md += ["", "## Equal translations of different originals (mixed occupations?)", "", "| translation | postings | originals |", "|---|---|---|"]
    md += [f"| {cell(t)} | {sum(x.values())} | " + "; ".join(f"{cell(o)} ({n})" for o, n in x.most_common(6)) + " |" for t, x in sorted(col.items(), key=lambda y: -sum(y[1].values()))[:80]]
    md_p.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{sum(ntr.values()):,} translated postings in {len(ntr)} clusters (noise included), {sum(marked.values()):,} marked -> {md_p}, {csv_p}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--titles", required=True, help="output of script 90, e.g. data/tagged/titles_lesjeudis_v2.jsonl (only read)")
    ap.add_argument("--out", default=None, help="default <titles>_en.jsonl")
    ap.add_argument("--lang", default=None, help="local language of the board's titles (default: fr lesjeudis, de jobsde, sv jobbland)")
    ap.add_argument("--model", default=None, help="default Helsinki-NLP/opus-mt-<lang>-en")
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--p-local", type=float, default=0.5, help="0.5 = the detector's majority decision between English and the local language")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--core-only", action="store_true", help="old rule: read the title without its capitalised names only (misses French titles written in Title Case)")
    ap.add_argument("--no-english-check", action="store_true", help="old rule: translate every title that the detector calls local")
    ap.add_argument("--review", action="store_true", help="check the translated titles inside the clusters; needs --labels, changes nothing")
    ap.add_argument("--labels", help="with --review: the labels of script 92 made from these titles")
    ap.add_argument("--mock", action="store_true", help="no model: translation = '[T] ' + title (tests the plumbing)")
    a = ap.parse_args()
    path = Path(a.titles)
    if not path.exists():
        sys.exit(f"missing {path}")
    label = path.stem.removeprefix("titles_")
    board = next((b for b in LOCAL if label.startswith(b)), None)
    if board is None:
        sys.exit("the file name must be titles_<board>...jsonl")
    if a.review:
        if not a.labels or not Path(a.labels).exists():
            sys.exit(f"--review needs --labels (missing: {a.labels})")
        return review(path, a.labels, label, a.seed)
    out = Path(a.out or path.with_name(path.stem + "_en.jsonl"))
    if out.resolve() == path.resolve():
        sys.exit("--out must differ from --titles")
    recs = [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]
    if any("translated" in r for r in recs):
        sys.exit(f"{path} was already translated; give the output of script 90")
    print(f"{len(recs):,} postings read from {path}")
    from lingua import Language, LanguageDetectorBuilder
    lang = a.lang or LOCAL[board]
    LG = {"fr": Language.FRENCH, "de": Language.GERMAN, "sv": Language.SWEDISH}[lang]
    det = LanguageDetectorBuilder.from_languages(Language.ENGLISH, LG).build()
    n_caps, api_fixed = 0, Counter()
    for r in recs:
        r["title_clean_orig"] = r.get("title_clean")
        t0 = (r.get("title_clean") or "").strip()
        t = fix_api_title(t0, lang)
        if t != t0:
            api_fixed[(t0, t)] += 1
        n = normal_case(t, lang)
        n_caps += n != t
        r["title_clean"] = n
    print(f"{n_caps:,} titles in capitals put in normal case")
    print(f"{sum(api_fixed.values()):,} titles corrected before the translation (employer names on jobbland, 'Boss the project it' on lesjeudis)")

    cache = {}

    def core(t):
        # names (capitalised words after the first word: "Pressbyrån Strömstad", "Lövånger Dentistry") are the same in every language and
        # would read as local; the detector sees the title without them
        w = t.split()
        keep = [w[0]] + [x for x in w[1:] if not x[:1].isupper()] if w else []
        return " ".join(keep)

    def p_local(t):
        if len(t) < 4:
            return 0.0
        if t not in cache:
            def pl(x):
                return {y.language: y.value for y in det.compute_language_confidence_values(x)}.get(LG, 0.0)
            c = core(t)
            v = pl(c) if len(c) >= 3 else 0.0
            if not a.core_only:
                v = max(v, pl(t.lower()))    # whole title in lower case: "Chef de Projet IT" keeps its French words
            cache[t] = v
        return cache[t]

    def is_local(t):
        return p_local(t) >= a.p_local

    titled = [r["title_clean"] for r in recs if r.get("has_title") and r["title_clean"]]
    en_w, lo_w = Counter(), Counter()
    for t in titled:
        p = p_local(t)
        if p < 0.2:
            en_w.update(set(words(t)))
        elif p > 0.8:
            lo_w.update(set(words(t)))
    en_n, lo_n = max(1, sum(en_w.values())), max(1, sum(lo_w.values()))

    def mostly_english(t):
        toks = re.findall(r"[^\W\d_]+", t.lower())
        check = t
        if lang == "sv":   # Swedish has no capitals inside a title: "Electrician, Saab Muskö" is judged without the names
            w0 = t.split()
            check = " ".join([w0[0]] + [w for w in w0[1:] if not w[:1].isupper() or w.isascii() and (en_w[w.strip("(),.:").lower()] >= 3 or w.strip("(),.:").lower() in ENGLISH_SV)])
        if any(w in LOCAL_WORDS[lang] for w in toks) or re.search(r"[^\x00-\x7f–—’‘“”]", check):
            return False
        ws = words(check)
        if lang == "sv" and "chef" in ws and not any(w in ENGLISH_CHEF for w in toks):      # Swedish chef = manager, English chef = cook
            return False
        if ws == ["personal"]:      # Swedish personal = staff
            return False
        good = [w for w in ws if w in (ENGLISH_SV if lang == "sv" else ENGLISH) or en_w[w] >= 3 and en_w[w] / en_n > lo_w[w] / lo_n]
        return bool(ws) and len(good) * 3 >= len(ws) * 2      # at least two thirds

    tr = {t: from_glossary(t, lang) for t in set(titled)}
    tr = {t: e for t, e in tr.items() if e}
    local = {t for t in titled if is_local(t) or t in tr}
    left = {t for t in local if t not in tr and not a.no_english_check and mostly_english(t)}
    by_glossary = set(tr)
    # "Chef" alone on jobbland: all 57 postings of the 2026 run were checked by their descriptions, and all of them look for a cook
    chef, n_chef = {"chef", "chefs"} if lang == "sv" else set(), 0
    n_api = 0
    raw, front = {}, set()          # what the model wrote; titles that got their occupation put in front
    todo = sorted(t for t in local - left - by_glossary if t.lower() not in chef)
    print(f"{len(local):,} distinct titles read as {lang}: {len(by_glossary):,} from the glossary, {len(left):,} left alone as English, {len(todo):,} for the model")
    if not todo:
        pass
    elif a.mock:
        tr |= {t: "[T] " + t for t in todo}
    else:
        import torch
        from transformers import MarianMTModel, MarianTokenizer
        name = a.model or f"Helsinki-NLP/opus-mt-{lang}-en"
        tok = MarianTokenizer.from_pretrained(name)
        mdl = MarianMTModel.from_pretrained(name).to("cuda" if torch.cuda.is_available() else "cpu").eval()
        order = sorted(todo, key=len)
        for i in range(0, len(order), a.batch):
            b = order[i:i + a.batch]
            enc = tok([no_gender(x, lang) for x in b], return_tensors="pt", padding=True, truncation=True, max_length=96).to(mdl.device)
            with torch.no_grad():
                gen = mdl.generate(**enc, num_beams=4, max_length=96)
            for s, o in zip(b, tok.batch_decode(gen, skip_special_tokens=True)):
                raw[s] = o.strip() or s
                tr[s], added = fix_occupations(s, raw[s], lang)
                if added:
                    front.add(s)
            if (i // a.batch) % 20 == 0:
                print(f"  {i + len(b):,} / {len(order):,}", flush=True)

    n_tr = 0
    per = defaultdict(lambda: [0, 0, 0, 0])   # titled, local before, translated, local after
    border = {}
    pairs = []
    freq = Counter()
    with open(out, "w", encoding="utf-8") as f:
        for r in recs:
            t = (r.get("title_clean") or "").strip()
            q = quarter(r["day"])
            r = dict(r)
            r["translated"], r["translation"] = False, ""
            if r.get("has_title") and t:
                per[q][0] += 1
                if t.lower() in chef:
                    n_chef += 1
                    new = "Cook"
                    tr[t] = new
                    raw[t] = "chef rule"
                loc = t in tr
                per[q][1] += loc
                if loc:
                    r["title_clean"] = tr[t]
                    r["translated"], r["translation"] = True, "glossary" if t in by_glossary else "model"
                    n_tr += 1
                    per[q][2] += 1
                    freq[(t, tr[t])] += 1
                    pairs.append((t, tr[t]))
                    per[q][3] += is_local(tr[t])
                else:
                    for find, right in API_FIXES[lang]:
                        new = re.sub(find, right, t, flags=re.I)
                        n_api += new != t
                        r["title_clean"] = t = new
                    if 0.3 <= p_local(t) < a.p_local:
                        border[t] = p_local(t)
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{n_tr:,} postings now carry a translated title; written {out}")
    if chef:
        print(f"title 'Chef' alone: {n_chef} postings read as cook; {n_api} API titles 'Cock' changed to 'Cook'")
    n_fix = sum(n for (x, y), n in freq.items() if x in raw and raw[x] not in ("chef rule", y))
    n_front = sum(n for (x, y), n in freq.items() if x in front)
    print(f"occupation corrected after the model: {n_fix:,} postings, in {n_front:,} of them put in front of the title")

    random.seed(a.seed)
    md = [f"# Title translation: {label} ({lang} -> en)", "",
          f"{len(recs):,} postings; {n_tr:,} titles translated ({len(todo):,} distinct). Model: {'mock' if a.mock else (a.model or f'Helsinki-NLP/opus-mt-{lang}-en')}. "
          f"Rule: two-language detector (English against {lang}) gives the local language a probability of at least {a.p_local}. {len(by_glossary):,} distinct titles come from the glossary; "
          f"{len(left):,} were left alone because they are mostly English; {n_caps:,} titles in capitals were put in normal case. "
          f"The occupation was corrected after the model in {n_fix:,} postings (in {n_front:,} it was missing and put in front of the title)"
          + (f"; the title 'Chef' alone became Cook in {n_chef} postings." if chef else "."), "",
          "## By quarter", "",
          "| quarter | titled postings | local before | share before | translated | local after (same rule on the translation) | share after |", "|---|---|---|---|---|---|---|"]
    for q in sorted(per):
        n, b, t_, af = per[q]
        md.append(f"| {q} | {n:,} | {b:,} | {b / n:.1%} | {t_:,} | {af:,} | {af / n:.1%} |")
    md += ["", "Local after counts titles that the detector still reads as the local language after translation (names, words that are the same in both languages); "
           "it should be small and about equal in every quarter.", "", "## 40 random before / after pairs", ""]
    md += [f"- `{x}`  ->  `{y}`" for x, y in random.sample(pairs, min(40, len(pairs)))]
    md += ["", "## The 100 most frequent translated titles", ""]
    md += [f"- {n}x `{x}`  ->  `{y}`{' (glossary)' if x in by_glossary else ''}" for (x, y), n in freq.most_common(100)]
    fx = [((x, y), n) for (x, y), n in freq.most_common() if x in raw and raw[x] not in ("chef rule", y)]
    md += ["", "## The 60 most frequent corrections of the occupation (OCC)", ""] + ([f"- {n}x `{x}`  ->  `{raw[x]}`  ->  `{y}`" for (x, y), n in fx[:60]] or ["none"])
    put = [(x, y) for (x, y), n in fx if x in front]
    md += ["", "## 40 random titles where the occupation was put in front", ""] + ([f"- `{x}`  ->  `{y}`" for x, y in random.sample(put, min(40, len(put)))] or ["none"])
    md += ["", f"## Titles corrected before the translation ({sum(api_fixed.values()):,} postings)", ""] + ([f"- {n}x `{x}`  ->  `{y}`" for (x, y), n in api_fixed.most_common()] or ["none"])
    lf = Counter(t for t in titled if t in left)
    md += ["", "## The 60 most frequent titles left alone as English although the detector said local", ""]
    md += [f"- {n}x `{x}`" for x, n in lf.most_common(60)] or ["none"]
    md += ["", "## Borderline titles left alone (probability of the local language from 0.3 to the limit)", ""]
    md += [f"- {v:.2f} `{x}`" for x, v in random.sample(sorted(border.items()), min(30, len(border)))] or ["none"]
    Path("docs").mkdir(exist_ok=True)
    with open(f"docs/title_translation_{label}.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["postings", "title", "translation", "source", "model_output"])
        w.writerows([n, x, y, "glossary" if x in by_glossary else "model, occupation in front" if x in front else "model", raw.get(x, "")] for (x, y), n in freq.most_common())
    Path(f"docs/title_translation_{label}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md[:30]))


if __name__ == "__main__":
    main()
