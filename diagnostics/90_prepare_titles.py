"""
Month 4, step 2: clean the posting titles (input A of the occupation clustering) for ONE board.

What is removed, and nothing else:
  * gender markers: (m/f/d), (m/w/d), (H/F), (F/H), M/F, F/M ...
  * a leading reference code that contains a digit and a hyphen (e.g. "RA-d2m-122 Innovation Coordinator")
  * a trailing reference code (IRC207099, 2024-112135, HT2025PM0103) and single (m)/(w) markers
  * trailing segments after a spaced separator (" - ", " | ", en dash) that look like an employer or a place:
      - the segment ends with a company-form word (AB, GmbH, AG, SAS, SARL, SA, Oy, AS, Inc, Ltd, LLC, KG, SE)
      - or contains municipality, kommun, region, county, university, universitet, hospital, group, groupe
      - or contains a comma and a known place (a list such as "Fontenay-Sous-Bois, Ile de France, France")
      - or equals a word of the posting's own location field
    * or is an ENDING of the board, see below (sectors, business units, contract words, employers without a legal form)
    A segment starting with a digit ("75 - 100%") is never dropped.
    The first segment is always kept, and a segment that matches none of these is kept (so "GenAi - Manager / Consultant
    Senior" keeps its content). Hyphens inside words are never touched (only SPACED separators split).
Endings (rewritten 26 December 2026). Sectors survived the first version ("DevOps Engineer - Defense & Security") because it counted only the very
last segment of the RAW title, and the raw title goes on with a place ("... - Defense & Security - Toulouse"). Now the places, employers and
gender markers are removed first and every segment after the first one is counted. Spellings are pooled ("Défense et Sécurité", "BU Défense & Sécurité").
  1. KEEP_ENDINGS are never removed (they describe the job: cybersecurity, java ...);
  2. REMOVE_ENDINGS are always removed (sectors and units per board; contract, level and place words on all boards);
  3. any other segment is removed if it follows >= --min-count titles with >= --min-heads different beginnings (10 and 5; jobbland 5 and 4), unless it is also a complete
     title of the board (then it is probably an occupation) or contains a word of KEEP_TOKENS.
  Every decision is listed in docs/title_endings_<label>.csv. Change one with --keep "x" or --remove "x", or in the two lists below.
Broken hyphens are repaired first ("part -time", "Aix -en -Provence", "Sécurité- Toulouse").
Trainee words (internship, stage, alternance, apprenticeship, Ausbildung, Praktikum) are cut so that an internship joins its occupation; the field
"trainee" keeps the information. --keep-trainee leaves the words in the title.
Stage 2 (added after the first clustering showed that place and employer words pull titles into clusters of their own: "Cyber Security
Engineer to Helsingborg" and "Solution architect for Stockholm or Uppsala!" sat in a "project manager ... " cluster):
  * lead-in sentences: "<Employer> is looking for a Test Automatizer!" -> "Test Automatizer"
  * filler: wanted, wanted immediately, needed, urgent, hourly employment, part-time, full-time, until further notice, percentages,
    "summer 2026", years, exclamation marks
  * trailing places: "Personal Assistant Lidingo", "Solution architect for Stockholm or Uppsala" (a place is a name that occurs as a
    location in at least 3 postings of the board, or the posting's own location)
  * a trailing "for / to / at / with + Name": "Nurse for Enebacken", "Fullstack developer for Norconsult Digital Stockholm". Only a tail of
    capitalised words that the board otherwise writes as proper names (not as ordinary words) is cut, so "Specialist in Internal Medicine" and
    "Engineer for battery production" are kept. After "at / hos / bei / chez" one proper name in the tail is enough.
The report lists what stage 2 removed most often, 60 before / after pairs, the common words it removed (a check for over-removal) and
the named-occupation titles (script 92) before and after, so a removed word that matters shows up. --no-stage2 gives the old cleaning.
Titles are NOT translated: the next step uses multilingual-e5, which reads Swedish, German and French titles.

Output: data/tagged/titles_<label>.jsonl, one line per posting (duplicates removed as in the tagger):
  {"id", "day", "title", "title_stage1", "title_clean", "has_title", "trainee", "desc_start"}   desc_start = first 150 characters of the description,
used only as a fallback text for postings without a title.
The report lists the share of titles that changed and 25 random before/after pairs to check by eye.

Run (project root, one board per run):
    python -m diagnostics.90_prepare_titles --corpus <the board's corpus files> --label jobbland_v2 --previous data/tagged/titles_jobbland_inf.jsonl
--previous is only read: the report compares the old and new titles, and postings without a title take the title that script 99 inferred.
A file that already holds translations (script 90b) is never overwritten unless --overwrite is given.
Writes data/tagged/titles_<label>.jsonl, docs/titles_<label>.md and docs/title_endings_<label>.csv
"""

import argparse
import csv
import json
import random
import re
import sys
import tempfile
import unicodedata
from collections import Counter
from pathlib import Path

try:
    from diagnostics.corpus_io import load_corpus
except ImportError:
    from corpus_io import load_corpus

G = r"[mwfhdx]"
GENDER_RX = re.compile(rf"\(?\s*(?<![A-Za-z]){G}\s*[/|]\s*{G}(?:\s*[/|]\s*(?:{G}|nb|n|i|gn|div|divers|diverse)){{0,3}}\.?(?![A-Za-z])\s*\)?", re.I)
ZERO_RX = re.compile("[\u200b-\u200d\u2060\ufeff\u00ad]")   # invisible characters left by machine translation ("Cyber security")
ALL_G_RX = re.compile(r"[(\[]\s*(?:all genders|alle geschlechter|gn)\s*[)\]]", re.I)
DASH_G_RX = re.compile(r"\(\s*[hfm]\s*-\s*[hfm]\s*\)", re.I)          # (H-F)
SINGLE_G_RX = re.compile(r"\(\s*[mwfd]\s*\)", re.I)
TRAIL_CODE_RX = re.compile(r"\s*\(?\b(?:[A-Z]{2,4}\d{5,}|[A-Z]{1,3}\d{4}[A-Z]{1,3}\d{3,}|\d{4}-\d{4,})\b\)?\s*$")
REF_RX = re.compile(r"^\s*(?=(?:\S*?\d){3})[A-Za-z0-9]+(?:-[A-Za-z0-9]+)+\s+")
SEP_RX = re.compile(r"\s+[-–—|]\s+")
FORM_RX = re.compile(r"(?<![/.(·-])\b(ab|aktiebolag|gmbh|ag|sas|sarl|sa|oy|as|inc|ltd|llc|kg|se)\.?$", re.I)
WORD_RX = re.compile(r"\b(municipality|kommun|region|county|university|universitet|hospital|group|groupe)\b", re.I)


# ---------------------------------------------------------------- endings: edit these two lists to change a decision
# Written in lower case, without accents, "&" for and / et / och / und, "defense" for "defence", without "sector" / "BU" (see ending_key).
KEEP_ENDINGS = {
    "cybersecurity", "cybersecurite", "cyber security", "cyber", "infrastructure", "infrastructures", "infrastructure & cloud", "cloud", "cloud & infrastructure",
    "java", "devops", "devsecops", "python", ".net", "c#", "c++", "c/c++", "php", "react", "angular", "javascript", "node.js", "embedded", "embedded software",
    "linux", "aws", "azure", "salesforce", "servicenow", "sap", "business line sap", "erp", "plm", "data", "big data", "ai", "ia", "machine learning", "full stack", "fullstack",
    "full-stack", "digital transformation", "transformation digitale", "engineering", "product development", "construction", "cloud solutions", "hvdc", "dri", "meltshop", "meltshop area", "hot mill", "cold mill",
    "solar cells & batteries", "night", "backend", "back-end", "frontend", "front-end", "software", "logiciel", "network", "networks", "telecom", "hardware", "electronics", "mechanical",
}
# an ending with one of these words is never removed by the frequency rule ("Java & Angular", "Fullstack Java")
KEEP_TOKENS = {"java", "javascript", "typescript", "angular", "react", "node", "python", "php", "fullstack", "devops", "devsecops", "backend", "frontend", ".net", "c#", "c++", "sap",
               "linux", "azure", "aws", "cybersecurity", "cybersecurite", "embedded", "plm", "erp",
               # themes of the occupations in the brief: never lost to the frequency rule
               "semiconductor", "semiconductors", "halvledare", "halbleiter", "semiconducteurs", "battery", "batteries", "batteri", "batterie", "batterien", "supply", "export", "exportkontroll",
               "compliance", "sanctions", "reshoring", "nearshoring", "raw", "rohstoffe"}
REMOVE_ENDINGS = {
    "all": {  # contract, level, working time, place of work
        "permanent contract", "permanent", "fixed-term contract", "fixed term contract", "cdi", "cdd", "freelance", "6 months", "12 months", "remote", "hybrid", "on-site", "onsite",
        "senior", "junior", "confirmed", "confirme", "experienced", "experimente", "n", "/n", "full-time", "part-time", "vollzeit", "teilzeit", "minijob", "mini job", "heltid", "deltid",
    },
    "lesjeudis": {  # sectors and business units added by the employer (mostly Sopra Steria), and regions
        "financial services", "services financiers", "financial", "finance", "banking", "banque", "insurance", "assurance", "retail",
        "defense & security", "defense & securite", "defense", "industry", "industrie", "industry & services", "industrie & services",
        "energy & telecom", "energie & telecom", "energy & telecoms", "energie & telecoms", "energy", "energie", "energy & utilities", "nuclear", "nucleaire",
        "spatial", "space", "space, defense & security", "aerospace", "aeronautics", "aeronautique", "aeroline", "airroline", "airline", "transport", "transports", "automotive", "automobile", "medical",
        "public services", "services publics", "public service", "service public", "software edition", "software publishing", "edition of software", "edition de logiciels",
        "innovation / digital / project / organization", "innovation / digital / projet / organisation", "customer & value", "sbs", "galitt", "snowdrop",
        "snowdrop paris", "ibm client innovation center", "ibm cic", "non linear it", "ey fabernovel", "industries & services", "bancaire", "health", "sante",
        "telecom, media & entertainment", "l'or, tassimo, senseo", "gold, tassimo, senseo", "full remote", "logement possible", "multiple positions", "aix", "unannounced project", "it", "information system", "information systems", "it (information systems)", "it (systemes d'information)", "systemes d'information", "dsi",
        "idf", "ile-de-france", "ile de france", "orleans", "aix-en-provence", "chartres-de-bretagne",
    },
    "jobsde": {"on-call worker / temporary worker", "aushilfe auf abruf", "aushilfe", "mini job / temporary worker", "minijob / aushilfe", "also career changers", "also cross-starters", "auch quereinsteiger", "quereinsteiger", "career changers"},
    "jobbland": {"no experience required", "summer job", "summer substitute", "substitute", "extra job", "temporary", "temp", "sommarjobb", "sommarvikarie", "vikarie", "vikariat",
                 "extrajobb", "timvikarie", "timanstallning", "tillsvidare", "temporary contract", "temporary job", "temporary work", "temporary position", "temporary employment", "hourly employment", "summer temp",
                 "sommarjobb 2025", "autumn 2026", "summer 2026", "open application", "ingen erfarenhet kravs", "basic salary + commission"},
}
# further words that count as a sector inside a list such as "Public Sector, Retail, Industry, Media, Energy, Luxury"
SECTOR_WORDS = {"public", "private", "media", "medias", "luxury", "luxe", "telecom", "telecoms", "commercial", "ict", "distribution", "health", "sante", "education", "tourism", "entertainment", "defence",
                "marine", "rail", "railway", "ferroviaire", "chemicals", "pharma", "agriculture", "logistics", "real estate", "security"}
# sectors that are also glued on without a separator: "Development Engineer C++ Energy & Telecom" (lesjeudis only)
GLUED_RX = re.compile(r"(?<=\w)\s+(?:d[eé]fen[cs]e\s*(?:&|and|et)\s*s[eé]curit(?:y|é)|[eé]nerg(?:y|ie)\s*(?:&|and|et)\s*t[eé]l[eé]coms?)\s*$", re.I)
UNIT_PRE_RX = re.compile(r"^(?:bu|business unit|sector|secteur|sektor|espace)\s+(?:de la |de l'|du |des |de |of )?")
UNIT_SUF_RX = re.compile(r"(?<!&)\s+(?:bu|business unit|sector|secteur|sektor|area|space|espace)$")


def ending_key(s):
    """one key for all spellings of an ending: "BU Défense et Sécurité" and "Defence & Security sector" -> "defense & securite" / "defense & security"."""
    k = unicodedata.normalize("NFKD", s.lower().replace("’", "'"))
    k = "".join(ch for ch in k if not unicodedata.combining(ch))
    k = re.sub(r"\s+(?:and|et|och|und|&)\s+", " & ", k)
    k = k.replace("defence", "defense").replace("organisation", "organization")
    k = re.sub(r"\s+", " ", k).strip(" -–—|,;:.!")
    k2 = UNIT_SUF_RX.sub("", UNIT_PRE_RX.sub("", k))
    return k2 or k


MIN_COUNT = {"jobbland": (5, 4)}  # (titles, beginnings); jobbland has many small employers. Other boards: (10, 5)


def is_sector_list(s):
    """a comma list of at least two parts in which every part is a sector"""
    if "," not in s:
        return False
    s = re.sub(r"\([^)]*\)", " ", s)
    parts = [ending_key(p) for p in re.split(r",|&|\s(?:and|et|och|und|or|ou)\s", s) if p.strip()]
    sectors = REMOVE_ENDINGS["lesjeudis"] | SECTOR_WORDS
    return len(parts) >= 2 and all(p in sectors for p in parts)


def board_of(label):
    return next((b for b in ("lesjeudis", "jobsde", "jobbland") if label.lower().startswith(b)), "")


# ---------------------------------------------------------------- broken hyphens
JOIN_PREV = {"de", "en", "la", "le", "les", "du", "des", "sur", "sous", "et", "lès", "full", "part", "on", "real", "non", "co", "e", "x"}
HY_BEFORE_RX = re.compile(r"(\S+)\s+[-–](?=\w)(\w+)")
HY_AFTER_RX = re.compile(r"(?<=\w{3})[-–]\s+(?=[^\W\d_])(\w+)")


def fix_hyphens(t, board=""):
    """"part -time" -> "part-time"; "Aeroline -Toulouse" and "Sécurité- Toulouse" -> " - ". "Groß- und Außenhandel" stays."""
    t = re.sub(r"\b(full|part)\s*[-–]\s*time\b", r"\1-time", t, flags=re.I)

    def before(m):
        a, b = m.group(1), m.group(2)
        last = re.split(r"[-–/(]", a)[-1].lower()
        if a.lower() in {"und", "oder", "och", "eller"} or a.endswith("/"):  # "Informationstechnik und -sicherheit" is correct German
            return m.group(0)
        join = a not in "-–—|" and (last in JOIN_PREV or b[0].islower() or b[0].isdigit())
        return f"{a}-{b}" if join else f"{a} - {b}"
    for _ in range(3):  # overlapping matches: "Aix -en -Provence"
        n = HY_BEFORE_RX.sub(before, t)
        if n == t:
            break
        t = n
    if board == "jobsde":  # "Kfz- Prüfingenieure" is one word there
        return t
    return HY_AFTER_RX.sub(lambda m: " - " + m.group(1) if m.group(1)[0].isupper() and m.group(1).lower() not in {"und", "och", "oder", "eller", "et"} else m.group(0), t)


# ---------------------------------------------------------------- trainee words
TR_WORD = r"(?:(?:summer\s+)?internships?|apprenticeships?|apprentice|traineeship|alternance|alternant(?:\(?e\)?)?|stagiaire|apprenti(?:\(?e\)?)?|apprentissage|praktikum|praktikant(?:in|\(in\))?)"
TR_ANY_RX = re.compile(rf"(?<![\w-]){TR_WORD}(?![\w-])(?:\s*[:/])?", re.I)
TR_LEAD_RX = re.compile(r"^(?:in|within|inom|en|at|for|as|to|som|als)\s+(?:an?\s+|the\s+)?(?=\w{3})", re.I)  # "Internship in development" -> "development"
TR_DE_RX = re.compile(r"^(?:(?:duale\s+)?Ausbildung(?:splatz|sstelle)?|Azubis?|Auszubildende(?:[rn]|/-?[rn]|\([rn]\)|[*:]r)?)(?!\w)\s*:?\s*(?:(?:zum|zur|als|as|for)\b(?:\s*/\s*(?:zum|zur|zu[mr]?|r)\b|/-?r\b)?\s*)?(?:an?\s+)?", re.I)
TR_FR_RX = re.compile(r"^(?:stage|alternation|alternatives?|alternate|alternating|work[- ]study)\b\s*[:\-–|]*\s*|\b(?:in\s+)?alternation\b|\s[-–|]\s*stage\s*$", re.I)
TR_START_RX = re.compile(r"^(?:alternation|stage)\s*[:\-–|]\s*", re.I)
TR_INTERN_RX = re.compile(r"(?<![\w-])Intern(?=\s*(?:$|[-–|,:(]\s|till\b|to\b|for\b|at\b))")  # "intern" is also Swedish / German for internal


def strip_trainee(t, board):
    """returns (title without trainee words, True if there were any)"""
    n = TR_ANY_RX.sub(" ", t)
    n = TR_INTERN_RX.sub(" ", n)
    n = TR_DE_RX.sub("", n)
    n = (TR_FR_RX if board == "lesjeudis" else TR_START_RX).sub(" ", n.strip())
    if board == "lesjeudis":
        n = re.sub(r"(?<![\w-])Intern(?![\w-])", " ", n)
    if n.split() == t.split():
        return t, False
    n = re.sub(r"\(\s*\)|\[\s*\]", " ", n)
    n = re.sub(r"(?:\s+[-–|:]\s*){2,}", " - ", n)
    n = re.sub(r"\s+", " ", n).strip(" -–—|,;:/")
    n = re.sub(r"(\s[-–|]\s)(?:in|at|for|as)\s+", r"\1", TR_LEAD_RX.sub("", n))      # "DNB Carnegie - Internship in Investment Banking"
    if re.fullmatch(r"(?:(?:summer|sommar|winter|autumn|fall|spring)\s*)?(?:20\d\d)?", n, re.I):
        return t, True
    return (n, True) if len(re.findall(r"[^\W\d_]", n)) >= 3 else (t, True)


COUNTRY_RX = re.compile(r"\b(?:france|sweden|sverige|germany|deutschland|norway|denmark|finland|île[- ]de[- ]france|ile[- ]de[- ]france)\b", re.I)


def comma_is_place(s, places, loc_words, board):
    """"Fontenay-Sous-Bois, Ile de France" is a place; "Sanitär-, Heizungs- und Klimatechnik" is not. On jobbland a short all-capitalised
    segment ("Tran, Bá Viêt") is an employer or a person."""
    parts = [re.sub(r"\s+", " ", hy(p)).strip().lower() for p in re.split(r",|\s(?:or|and|och|eller|et|ou|und|oder)\s", s)]
    if COUNTRY_RX.search(s) or any(p in places or p in loc_words for p in parts):
        return True
    ws = s.split()
    return board == "jobbland" and len(ws) <= 5 and all(w[:1].isupper() for w in ws)


def split_title(title, location="", board="", keep_trainee=False, places=frozenset()):
    """title -> (segments, trainee flag). Gender markers, codes, places and employers with a legal form are already gone."""
    t = ZERO_RX.sub("", unicodedata.normalize("NFKC", title or ""))
    t = re.sub(r"\s+", " ", t).strip()
    if not t:
        return [], False
    t = GENDER_RX.sub(" ", t)
    t = ALL_G_RX.sub(" ", DASH_G_RX.sub(" ", t))
    t = SINGLE_G_RX.sub(" ", t)
    t = re.sub(r"\s+", " ", t).strip(" -–—|,;:")
    t = REF_RX.sub("", fix_hyphens(t, board))
    words = lambda x: {w.lower() for w in re.findall(r"[^\W\d_]{4,}", x)}
    loc_words = words(location or "")

    def place_or_employer(x):
        return bool(FORM_RX.search(x) or (WORD_RX.search(x) and len(x.split()) <= 7) or ("," in x and comma_is_place(x, places, loc_words, board))
                    or x.lower() in loc_words or hy(x.lower()) in places or (loc_words and words(x) and words(x) <= loc_words))
    s_, trainee = strip_trainee(t, board)
    if trainee and not keep_trainee:
        first = SEP_RX.split(t)[0]
        alone = len(re.findall(r"[^\W\d_]", TR_LEAD_RX.sub("", strip_trainee(first + " - XXXX", board)[0]).replace("XXXX", ""))) < 3
        # "Summer Internship - Aimpoint AB": without the trainee word only the employer would be left
        if not (alone and place_or_employer(SEP_RX.split(s_)[0].strip())):
            t = s_
    segs = [s.strip() for s in SEP_RX.split(t)]
    keep = [segs[0]]
    for s in segs[1:]:
        if not s:
            continue
        if re.match(r"\d[\d.,]*\s*(?:%|[-–])", s):  # "75 - 100%, ..." : a percentage range, not an employer
            keep.append(s)
            continue
        if not place_or_employer(s) and not is_sector_list(s):
            keep.append(s)
    return keep, trainee


def decide_endings(all_segs, board, min_count, min_heads, keep_extra=(), remove_extra=()):
    """Counts every segment after the first and decides on it. Returns (set of keys to remove, table rows)."""
    keep = (KEEP_ENDINGS | {ending_key(x) for x in keep_extra}) - {ending_key(x) for x in remove_extra}
    remove = {ending_key(x) for x in REMOVE_ENDINGS["all"] | REMOVE_ENDINGS.get(board, set())} | {ending_key(x) for x in remove_extra}
    n, heads, spell, whole, example = Counter(), {}, {}, Counter(), {}
    for segs in all_segs:
        if len(segs) == 1:
            whole[ending_key(segs[0])] += 1
        for k, s in {ending_key(s): s for s in segs[1:]}.items():
            n[k] += 1
            heads.setdefault(k, set()).add(segs[0].lower())
            spell.setdefault(k, Counter())[s] += 1
            example.setdefault(k, " - ".join(segs))
    drop, rows = set(), []
    for k, c in n.most_common():
        h = len(heads[k])
        if not k:
            continue
        if k in keep:
            d, why = "keep", "keep list"
        elif k in remove:
            d, why = "remove", "remove list"
        elif set(re.findall(r"[^\s/&(),]+", k)) & KEEP_TOKENS:
            d, why = "keep", "contains a job word"
        elif not re.search(r"[a-z]{2}", k) or c < min_count or h < min_heads:
            d, why = "keep", "too few titles or beginnings"
        elif whole[k] >= max(3, 0.1 * c):
            d, why = "keep", f"also a complete title ({whole[k]} times)"
        else:
            d, why = "remove", "frequent ending"
        if d == "remove":
            drop.add(k)
        if c >= max(3, min_count // 2) or why.endswith("list"):
            rows.append({"ending": k, "titles": c, "beginnings": h, "decision": d, "reason": why,
                         "spellings": " | ".join(s for s, _ in spell[k].most_common(4)), "example": example[k]})
    return drop, rows


def join_title(segs, drop, title, board=""):
    if not segs:
        return ""
    first = GLUED_RX.sub("", segs[0]) if board == "lesjeudis" else segs[0]
    out = " - ".join([first] + [s for s in segs[1:] if ending_key(s) not in drop])
    out = TRAIL_CODE_RX.sub("", out)
    out = re.sub(r"\s+", " ", out).strip(" -–—|,;:").rstrip(" .")
    return out or re.sub(r"\s+", " ", title or "").strip()


RULES = Counter()          # how often each stage-2 rule changed a title (printed in the report)
PREPS = {"to", "for", "with", "till", "för", "für", "zu", "pour", "à", "au", "aux", "dans", "en", "in", "i", "på", "im", "at", "hos", "bei", "chez", "mit", "med", "of"}
EMP_PREPS = {"to", "for", "till", "för", "at", "hos", "chez"}      # prepositions that can introduce an employer (never für, à, en, pour, in)
EMP_AT = {"at", "hos", "chez"}
LINKS = {"or", "and", "&", "/", ",", "eller", "och", "oder", "und", "ou", "et"}
SMALL = {"the", "a", "an", "of", "and", "or", "in", "to", "for", "at", "with", "de", "la", "le", "du", "des", "der", "die", "das", "och", "i", "på", "för"}
DANGLE = {"central", "centrala", "die", "der", "das", "den", "dem", "the", "our", "unsere", "unseren", "unser", "northern", "southern", "western", "eastern", "norra", "södra", "västra", "östra", "greater", "north", "south", "west", "east", "region", "county", "län", "municipality", "kommun", "st", "sankt", "saint", "about", "ca", "approx", "circa", "cirka", "ungefär", "from", "ab", "von", "bis", "until", "around", "im"}
MONTHS = (r"jan(?:uary|uar|uari|vier)?|jänner|feb(?:ruary|ruar|ruari|rier)?|mar(?:ch|z|s)?|märz|mars|apr(?:il)?|may|mai|maj|jun(?:e|i|)|juin|jul(?:y|i)?|juillet|"
          r"aug(?:ust|usti)?|août|sep(?:t|tember)?|septembre|oct(?:ober)?|okt(?:ober)?|octobre|nov(?:ember)?|novembre|dec(?:ember)?|dez(?:ember)?|décembre")
PCT = r"\d{1,3}(?:[.,]\d+)?\s?(?:[-–]\s?\d{1,3}(?:[.,]\d+)?\s?)?%"
LEAD_RX = re.compile(r"^.{2,70}?\b(?:is|are)\s+(?:now\s+)?(?:looking for|searching for|seeking|recruiting|hiring|in need of)\s+"
                     r"(?:an?\s+|the\s+|some\s+|several\s+|new\s+)?(?P<role>.{3,})$", re.I)
LEAD2_RX = re.compile(r"^(?:now\s+)?(?:we are looking for|we are seeking|looking for|we need|wanted:?)\s+(?:an?\s+|the\s+|some\s+|several\s+)?(?P<role>.{3,})$", re.I)
REFCUT_RX = re.compile(r"\s*[,;(\[]?\s*\b(?:Kennzahl|Kennziffer|Chiffre|Referenz(?:nummer)?|Ref\.?|Job[- ]?ID)\s*[:#]?\s*\S*\d.*$", re.I)
AGEBAND_RX = re.compile(r"\s*,?\s*\bAltersbereich\b.*$", re.I)
ADDR_RX = re.compile(r"\b[\wäöüÄÖÜß-]*(?:straße|strasse|str\.|weg|platz|allee|gasse|ring|damm|stieg|halde|morgen)\s*\d+(?:\s?[a-zA-Z]\b)?(?:\s?[/-]\s?\d+)?|"
                     r"\b[\wäöüÄÖÜß-]+\s+(?:Straße|Strasse|Str\.|Weg|Platz|Allee|Gasse)\s*\d+(?:\s?[a-zA-Z]\b)?(?:\s?[/-]\s?\d+)?", re.I)
START_RX = re.compile(rf"\b(?:ab|from|starting(?:\s+from)?|beginning|zum|per|as of|dès|à partir de|från)\s+"
                      rf"(?:\d{{1,2}}\.\s?\d{{1,2}}\.?(?:\s?20\d\d)?|(?:\d{{1,2}}(?:st|nd|rd|th)?\.?\s+)?(?:{MONTHS})\b\.?(?:\s+\d{{1,2}}(?:st|nd|rd|th)?(?!\d))?(?:\s+20\d\d)?|20[2-3]\d)", re.I)
CONTRACT_RX = re.compile(rf"\(\s*{PCT}(?:\s*[-–]\s*{PCT})?\s*\)|(?:\b(?:about|ca\.?|approx\.?|circa|cirka|ungefär)\s+)?(?<![\w/])\b{PCT}|"
                         r"(?:(?<![/\w:*_.-])in\s+)?\b(?:voll|teil)[- ]?zeit\b|(?:(?<![/\w:*_.-])in\s+)?\b(?:voll|teil)-\s*(?:/|oder|und|&)\s*(?:voll|teil)zeit\b|"
                         r"\b(?:full|part)[- ]?time\s*(?:/|or|and|&)\s*(?:full|part)[- ]?time\b|"
                         r"\b(?:full|part)[- ]?(?:/|or|and|&)\s*(?:full|part)[- ]?time\b|\b(?:(?<![/\w:*_.-])in\s+)?(?:full|part)[- ]?time\b|"
                         r"\b(?:à\s+)?temps (?:plein|partiel)\b", re.I)
HOURS_RX = re.compile(r"\(\s*(?:approx\.?|ca\.?|min\.?|max\.?|up to)?\s*\d{1,2}(?:[.,]\d+)?(?:\s*[-–]\s*\d{1,2}(?:[.,]\d+)?)?\s*(?:h|hrs?|hours?|std|stunden|timmar)\b\.?"
                      r"(?:\s*(?:/|per|pro|a)\s*(?:week|woche|vecka|month|monat|månad))?\s*\)", re.I)          # (39 Std.), (min. 30h/week)
CDI_RX = re.compile(r"(?:\s*[-–—/]\s*)?\b(?:en\s+|in\s+)?(?:CDI|CDD)\b(?:\s*[-–—]\s*)?", re.I)
FILLER_RX = re.compile(r"\b(?:(?:is|are)\s+wanted|wanted(?:\s+(?:immediately|now|urgently))?|needed|urgent(?:ly)?|immediately|hourly(?:\s+employment)?|"
                       r"until further notice|(?:summer|autumn|fall|winter|spring)\s+20\d\d|\d{1,3}\s?h/v)\b[!.]*|(?<![\d./-])20[2-3]\d(?![\d/-])", re.I)
IFNEEDED_RX = re.compile(r"\b(if|as|when|where|is|are|be|only)\s+needed\b", re.I)
TAILFRAME_RX = re.compile(r"\s+(?:im\s+(?:Raum|Großraum|Umkreis)|in\s+and\s+around|in\s+the\s+(?:area|region)(?:\s+of)?|in\s+der\s+(?:Region|Umgebung))\s*$", re.I)
KEEPPUNCT = {"++", "+", "#"}
TOK_CLEAN = re.compile(r"^[\W_]+|[\W_]+$")


def tclean(w):
    return TOK_CLEAN.sub("", w).lower()


def trim(t):
    """strip separators at both ends, but keep a leading '.' of '.NET' and a trailing '#' / '++' of 'C#' / 'C++'."""
    t = t.strip(" -–—|,;:")
    while t.endswith(".") and not re.search(r"\b[A-Za-z]{1,2}\.$", t):
        t = t[:-1].rstrip(" -–—|,;:")
    return t


def hy(s):
    return s.replace("-", " ")


def board_stats(titles, locations):
    """places: names that occur as a location in >= 3 postings (hyphens read as spaces). common: words the board writes in lower case
    at least as often as capitalised. title_case: share of capitalised words inside titles (high on boards that write Title Case or German nouns),
    where capitalisation says nothing about proper names, so the employer-tail rule is switched off."""
    pc = Counter()
    for loc in locations:
        for part in re.split(r"[,/;()]| - ", loc or ""):
            part = re.sub(r"\s+", " ", hy(part)).strip().lower()
            if 3 <= len(part) <= 40 and not part.isdigit():
                pc[part] += 1
    places = frozenset(k for k, v in pc.items() if v >= 3)
    low, cap = Counter(), Counter()
    for t in titles:
        ws = (t or "").split()
        if not ws or t.isupper():
            continue
        for w in ws[1:]:
            c = tclean(w)
            if c.isalpha() and c not in SMALL and len(c) > 2:
                (cap if w[:1].isupper() else low)[c] += 1
    common = set()
    for c in set(low) | set(cap):
        n = low[c] + cap[c]
        if n >= 5 and low[c] / n >= 0.5:
            common.add(c)
    tot_c, tot_l = sum(cap.values()), sum(low.values())
    return places, frozenset(common), tot_c / max(1, tot_c + tot_l)


def strip_places(t, places, extra=frozenset()):
    ws = t.split()
    changed = True
    while changed and len(ws) >= 2:
        changed = False
        while ws and tclean(ws[-1]) == "" and ws[-1] not in KEEPPUNCT and ")" not in ws[-1] and "]" not in ws[-1]:
            ws.pop()
        for n in (4, 3, 2, 1):
            if len(ws) > n:
                name = " ".join(hy(tclean(w)) for w in ws[-n:])
                first = name.split(" ")[0]
                if name in places or name in extra or (n == 1 and "-" in ws[-1] and first in places and len(first) >= 4):
                    ws = ws[:-n]
                    while ws and (is_dangler(ws[-1])):
                        ws.pop()
                    changed = True
                    RULES["place"] += 1
                    break
    return " ".join(ws)


def is_dangler(w):
    c = tclean(w)
    if w in KEEPPUNCT:
        return False
    if w in ('"', "'", "»", "”", "“") or any(ch in w for ch in "€$£"):
        return False
    if c == "":
        return not (")" in w or "]" in w)
    if len(w) == 1 and w.isupper():           # "Engineer I": a level, not the Swedish preposition
        return False
    return c in PREPS or c in LINKS or c in DANGLE


def is_proper(w, common, places):
    c = tclean(w)
    if not c or c in SMALL:
        return None          # neutral
    if c in places:
        return True
    if not w[:1].isupper() and not w.isupper():
        return False
    return c not in common


FIELD_WORDS = {"electrical", "mechanical", "instrumentation", "electronics", "civil", "telecom", "quality", "maintenance", "payroll", "hrm", "hr", "m&a", "it", "ai", "erp", "sap", "crm", "bi", "sales", "marketing", "finance", "accounting", "audit", "tax", "legal", "transaction", "procurement",
               "logistics", "supply", "data", "cloud", "security", "cybersecurity", "embedded", "java", "python", ".net", "c++", "azure", "aws", "devops", "automation", "software", "r&d",
               "löner", "lön", "ekonomi", "redovisning", "inköp", "logistik", "sälj", "försäljning"}   # a field of work directly after "for / to" is not an employer


def strip_proper_tail(t, common, places):
    """cut 'to / for / at + Name' when every word of Name looks like a proper name (not a word the board also writes in lower case).
    Only employer prepositions; 'in' and the German / French 'für', 'à', 'en', 'pour' are left alone because they introduce the field of work."""
    if t.isupper():
        return t
    ws = t.split()
    for i in range(len(ws) - 2, 0, -1):
        pw = tclean(ws[i])
        if pw not in EMP_PREPS:
            continue
        tail = ws[i + 1:]
        if not tail or len(tail) > 6 or (pw not in EMP_AT and tail[0].strip("(),.!?").lower() in FIELD_WORDS):
            continue
        real = [f for f in (is_proper(w, common, places) for w in tail) if f is not None]
        if not real:
            continue
        ok = any(real) and real[0] is not False if pw in EMP_AT else (all(real) and real[0])
        if ok:
            RULES["employer tail"] += 1
            return " ".join(ws[:i])
    return t


def clean_stage2(t, places, common, loc="", use_tail=True):
    orig = t
    if not t:
        return t
    t = re.sub(r"\bBusiness Central\b", "BusinessCentral", t, flags=re.I)      # "central" alone is cut from the end of a title
    for rx in (LEAD_RX, LEAD2_RX):
        m = rx.match(t)
        if m:
            role = m.group("role")
            if re.fullmatch(r"(?:you|us|someone|people|colleagues?|new colleagues?|more|dig|dej|er|vous|toi)[ !?.]*", role.strip(), re.I) or len(role.strip()) < 4:
                RULES["lead-in kept (role is a pronoun)"] += 1
                break
            t = role
            RULES["lead-in sentence"] += 1
            break
    t0 = t
    t = IFNEEDED_RX.sub(lambda m: m.group(1) + " NEEDEDKEEP", t)
    t = REFCUT_RX.sub("", t)
    t = AGEBAND_RX.sub("", t)
    t = ADDR_RX.sub(" ", t)
    if t != t0:
        RULES["reference / address"] += 1
    t1 = t
    t = START_RX.sub(" ", t)
    if t != t1:
        RULES["start date"] += 1
    t1 = t
    t = CONTRACT_RX.sub(" ", HOURS_RX.sub(" ", t))
    t = CDI_RX.sub(" - ", t)
    t = re.sub(r"\s*[/(]\s*NB\s*\)?", " ", t)
    t = FILLER_RX.sub(" ", t)
    t = t.replace("NEEDEDKEEP", "needed")
    if t != t1:
        t = re.sub(r"\s+(?:oder|or|and|und|eller|och)\s+(?=(?:in|i|at)\b)", " ", t)   # left over from "full-time or part-time in ..."
        RULES["filler / hours / contract"] += 1
    t = re.sub(r"[!?]+", " ", t)
    t = re.sub(r"[(\[]\s*[-–—]?\s*[)\]]", " ", t)
    t = re.sub(r"\(\s*[,;–—-]\s*", "(", t)
    t = re.sub(r"\(\s*(?:de\s+)?\d{1,2}\s*(?:months?|mois|monate?|månader)\s*\)", " ", t, flags=re.I)
    t = re.sub(r"(?:\s*[-–—]\s*){2,}", " - ", t)
    t = re.sub(r",\s*(?:,\s*)+", ", ", t)
    t = re.sub(r"\s+([,;:])", r"\1", t)
    t = re.sub(r"\s+", " ", t)
    t = trim(t)
    extra = frozenset(hy(w.lower()) for w in re.findall(r"[^\W\d_]{4,}", loc or ""))
    t = strip_places(t, places, extra)
    if use_tail:
        t = strip_proper_tail(t, common, places)
        t = strip_places(t, places, extra)
    t = TAILFRAME_RX.sub("", t)
    ws = t.split()
    while len(ws) > 1 and tclean(ws[0]) in LINKS and ws[0] not in KEEPPUNCT:
        ws.pop(0)
    while len(ws) > 1 and is_dangler(ws[-1]):
        ws.pop()
    t = trim(" ".join(ws))
    t = re.sub(r"[\[(]\s*[\])]", "", t)
    if "(" not in t:
        t = re.sub(r"\s*\)+$", "", t)
    t = trim(re.sub(r"\s+", " ", t))
    t = t.replace("BusinessCentral", "Business Central")
    return t if len(t) >= 3 else orig


def load_all(paths):
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8") as tmp:
        for p in paths:
            for line in open(p, encoding="utf-8"):
                if line.strip():
                    tmp.write(line.rstrip("\n") + "\n")
        name = tmp.name
    try:
        return load_corpus(name)
    finally:
        Path(name).unlink()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--corpus", nargs="+", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tail", choices=["auto", "on", "off"], default="auto", help="employer-tail rule (to / for / at + Name): auto = on when the capitalised-word share is below 55%%")
    ap.add_argument("--no-stage2", action="store_true", help="stage 1 only")
    ap.add_argument("--min-count", type=int, help="default 10, jobbland 5: an ending in neither list is removed if it follows at least this many titles ...")
    ap.add_argument("--min-heads", type=int, help="default 5, jobbland 4: ... with at least this many different beginnings")
    ap.add_argument("--keep", nargs="*", default=[], help="endings to keep, in addition to KEEP_ENDINGS")
    ap.add_argument("--remove", nargs="*", default=[], help="endings to remove, in addition to REMOVE_ENDINGS (wins over the keep list)")
    ap.add_argument("--keep-trainee", action="store_true", help="leave internship / apprenticeship words in the title")
    ap.add_argument("--previous", help="the titles file used so far (only read): old / new comparison, and inferred titles for postings without one")
    ap.add_argument("--overwrite", action="store_true", help="allow replacing a titles file that already holds translations")
    args = ap.parse_args()
    out = Path(f"data/tagged/titles_{args.label}.jsonl")
    if out.exists() and not args.overwrite:
        with open(out, encoding="utf-8") as f:
            if any('"translated"' in line for line in f):
                sys.exit(f"{out} already holds translated titles; choose another --label (e.g. {args.label}_v2) or add --overwrite")
    if args.previous and not Path(args.previous).exists():
        sys.exit(f"missing {args.previous}")
    board = board_of(args.label)
    if not board:
        sys.exit("--label must start with lesjeudis, jobsde or jobbland (the ending lists are per board)")
    rows, dup = load_all(args.corpus)
    out.parent.mkdir(parents=True, exist_ok=True)
    prev = {}
    if args.previous:
        with open(args.previous, encoding="utf-8") as f:
            prev = {str(x["id"]): x for x in map(json.loads, filter(str.strip, f))}
    recs = []
    locs = [r["item"].get("location") or "" for r in rows]
    places0 = board_stats([], locs)[0]
    d_count, d_heads = MIN_COUNT.get(board, (10, 5))
    args.min_count, args.min_heads = args.min_count or d_count, args.min_heads or d_heads
    split = [split_title(r["item"].get("title"), loc, board, args.keep_trainee, places0) for r, loc in zip(rows, locs)]
    drop, table = decide_endings([s for s, _ in split if s], board, args.min_count, args.min_heads, args.keep, args.remove)
    stage1 = [join_title(s, drop, r["item"].get("title"), board) for r, (s, _) in zip(rows, split)]
    places, common, _ = board_stats([" - ".join(s) for s, _ in split], locs)  # with the endings: they show which words are names
    _, _, tc = board_stats(stage1, locs)                                      # without them: they are names and would raise the share
    use_tail = (tc < 0.55) if args.tail == "auto" else args.tail == "on"
    inferred = 0
    for r, c1, (_, trainee) in zip(rows, stage1, split):
        it = r["item"]
        t = (it.get("title") or "").strip()
        c = c1 if args.no_stage2 else clean_stage2(c1, places, common, it.get("location") or "", use_tail)
        extra = {}
        if not t:  # title inferred by script 99
            p = prev.get(str(it["id"]), {})
            pt = (p.get("title_clean_orig") or p.get("title_clean") or "").strip() if p.get("has_title") else ""
            if pt:
                c, extra = pt, {"inferred": True}
                inferred += 1
        recs.append({"id": str(it["id"]), "day": r["day"], "title": t, "title_stage1": c1, "title_clean": c, "has_title": bool(t or c), "trainee": trainee, **extra,
                     "desc_start": re.sub(r"\s+", " ", (it.get("description") or ""))[:150].strip()})
    with open(out, "w", encoding="utf-8") as f:
        for x in recs:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    n = len(recs)
    titled = [x for x in recs if x["title"]]
    changed = [x for x in titled if x["title_clean"] != re.sub(r"\s+", " ", x["title"]).strip()]
    random.seed(args.seed)
    sample = random.sample(changed, min(25, len(changed)))
    md = [f"# Title cleaning: {args.label}", "",
          f"{n:,} postings after removing {dup:,} duplicates; {n-len(titled):,} without a title; "
          f"{len(changed):,} titles changed ({len(changed)/max(1,len(titled)):.1%} of the titled ones).", "",
          "## 25 random before / after pairs (changed titles only)", ""]
    md += [f"- `{x['title']}`  ->  `{x['title_clean']}`" for x in sample]
    if prev:
        old = lambda x: (prev[x["id"]].get("title_clean_orig") or prev[x["id"]].get("title_clean") or "")
        shared = [x for x in titled if x["id"] in prev]
        diff = [x for x in shared if old(x) != x["title_clean"]]
        md += ["", f"## Old against new cleaning ({args.previous}, before translation)", "",
               f"{len(prev):,} postings in the old file, {n:,} now, {sum(x['id'] in prev for x in recs):,} in both. {len(diff):,} titles differ. "
               f"{inferred:,} postings without a title take the inferred one from the old file.", "", "80 random pairs, old -> new:", ""]
        random.seed(args.seed + 2)
        md += [f"- `{old(x)}`  ->  `{x['title_clean']}`" for x in random.sample(diff, min(80, len(diff)))]
    tr = [x for x in titled if x["trainee"]]
    md += ["", f"## Trainee postings: {len(tr):,} (words {'kept in' if args.keep_trainee else 'cut from'} the title; field `trainee`)", ""]
    random.seed(args.seed + 3)
    md += [f"- `{x['title']}`  ->  `{x['title_clean']}`" for x in random.sample(tr, min(20, len(tr)))]
    if not args.no_stage2:
        ch2 = [x for x in titled if x["title_clean"] != x["title_stage1"]]
        md += ["", f"## Stage 2: {len(ch2):,} titles changed ({len(ch2)/max(1,len(titled)):.1%} of the titled ones); {len(places):,} place names, {len(common):,} common words known; capitalised-word share {tc:.0%} -> employer-tail rule {'ON' if use_tail else 'OFF'}", "",
              "Rule counts: " + ", ".join(f"{k} {v:,}" for k, v in RULES.most_common()), ""]
        removed = Counter()
        removed_common = Counter()
        for x in ch2:
            a_, b_ = x["title_stage1"].split(), x["title_clean"].split()
            tail = " ".join(a_[len(b_):]) if a_[:len(b_)] == b_ else ""
            if tail:
                removed[tail.lower()] += 1
            for w in a_:
                if tclean(w) in common and tclean(w) not in {tclean(v) for v in b_} and tclean(w) not in PREPS and tclean(w) not in SMALL:
                    removed_common[tclean(w)] += 1
        md += ["### Most frequent removed tails (the text cut off the end)", ""]
        md += [f"- `{k}` ({v})" for k, v in removed.most_common(40)]
        md += ["", "### Ordinary words that stage 2 removed most often (check that none carries the occupation)", ""]
        md += [f"- `{k}` ({v})" for k, v in removed_common.most_common(40)]
        big = sorted(ch2, key=lambda x: len(x["title_stage1"].split()) - len(x["title_clean"].split()), reverse=True)[:30]
        md += ["", "### 30 largest cuts (most words removed by stage 2; read these first)", ""]
        md += [f"- `{x['title_stage1']}`  ->  `{x['title_clean']}`" for x in big]
        random.seed(args.seed + 1)
        smp = random.sample(ch2, min(60, len(ch2)))
        md += ["", "### 60 random stage-2 before / after pairs", ""]
        md += [f"- `{x['title_stage1']}`  ->  `{x['title_clean']}`" for x in smp]
        try:
            try:
                from diagnostics.cluster_named import NAMED_RX
            except ImportError:
                import importlib.util
                sp = importlib.util.spec_from_file_location("c92", str(Path(__file__).with_name("92_cluster_postings.py")))
                m_ = importlib.util.module_from_spec(sp)
                sp.loader.exec_module(m_)
                NAMED_RX = m_.NAMED_RX
            md += ["", "### Named-occupation titles (script 92) before and after stage 2", "", "| occupation | raw title | stage 1 | after stage 2 | lost by stage 2 | gained |", "|---|---|---|---|---|---|"]
            for k, rx in NAMED_RX.items():
                b1 = {x["id"] for x in titled if rx.search(x["title_stage1"])}
                b2 = {x["id"] for x in titled if rx.search(x["title_clean"])}
                b0 = sum(1 for x in titled if rx.search(x["title"]))
                md.append(f"| {k} | {b0} | {len(b1)} | {len(b2)} | {len(b1 - b2)} | {len(b2 - b1)} |")
        except Exception as e:
            md += ["", f"(named-occupation check skipped: {e})"]
    Path("docs").mkdir(exist_ok=True)
    csv_p = Path(f"docs/title_endings_{args.label}.csv")
    with open(csv_p, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["ending", "titles", "beginnings", "decision", "reason", "spellings", "example"])
        w.writeheader()
        w.writerows(table)
    gone = [x for x in table if x["decision"] == "remove"]
    stay = [x for x in table if x["decision"] == "keep"]
    md += ["", f"## Endings: {len(gone)} removed ({sum(x['titles'] for x in gone):,} times), all in {csv_p}", "", "| removed ending | titles | beginnings | reason | example |", "|---|---|---|---|---|"]
    cell = lambda x: x.replace("|", "/")
    md += [f"| {cell(x['ending'])} | {x['titles']} | {x['beginnings']} | {x['reason']} | {cell(x['example'])} |" for x in gone[:150]]
    md += ["", "### Most frequent endings that stay", "", "| kept ending | titles | beginnings | reason | example |", "|---|---|---|---|---|"]
    md += [f"| {cell(x['ending'])} | {x['titles']} | {x['beginnings']} | {x['reason']} | {cell(x['example'])} |" for x in stay[:60]]
    Path(f"docs/titles_{args.label}.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"{n:,} postings ({dup:,} duplicates removed); {n-len(titled):,} without a title; "
          f"{len(changed):,} titles changed; {len(gone)} endings removed; {len(tr):,} trainee postings; {inferred:,} inferred titles taken over; "
          f"capitalised-word share {tc:.0%}, employer-tail rule {'ON' if use_tail else 'OFF'}\n"
          f"-> {out}, docs/titles_{args.label}.md, {csv_p}")


if __name__ == "__main__":
    main()
