"""Script 130: share of Lesjeudis postings with AI, cloud and control terms
around InvestAI (11 Feb 2025) and the AI Act GPAI obligations (2 Aug 2025).

Reads script 52's day-stratified corpus files (data/raw/corpus_lesjeudis.com_*.jsonl),
searches title + full description, weights each sampled posting by the day's
total / sampled, and gives 95% bootstrap intervals (B = 1,000) that resample
postings within each day.

Run from the project root:  python diagnostics/130_lesjeudis_event_term_shares.py
"""
import glob, json, re, sys
import numpy as np

B, SEED = 1000, 0
FILES = sorted(glob.glob("data/raw/corpus_lesjeudis.com_*.jsonl"))

AI = re.compile(r"intelligence artificielle|artificial intelligence|machine[- ]learning|"
                r"apprentissage automatique|deep[- ]learning|data scien|\bllm|\bnlp\b|"
                r"computer vision|vision par ordinateur|\bgen ?ai\b|ia g[ée]n[ée]rative", re.I)
AI_CS = re.compile(r"\b(AI|IA)\b")                     # standalone AI / IA, case-sensitive
CLOUD = re.compile(r"\bcloud|data[- ]?cent(er|re)|centres? de donn[ée]es|"
                   r"calcul haute perf|\bhpc\b", re.I)
CONTROL_TITLE = re.compile(r"d[ée]velopp|developer|devops|chef de projet|project manager|"
                           r"\bsap\b|s[ée]curit|security", re.I)

EVENTS = {
    "InvestAI (11 Feb 2025)": (("2024-11-01", "2025-01-31"), ("2025-02-11", "2025-04-30")),
    "AI Act (2 Aug 2025)":    (("2025-05-01", "2025-06-30"), ("2025-08-01", "2025-09-30")),
}

def texts(item):
    """Title and description, whatever the field names; falls back to all strings."""
    t = item.get("title") or item.get("t") or ""
    d = item.get("description") or item.get("desc") or item.get("text") or ""
    if not d:
        d = " ".join(v for k, v in item.items() if isinstance(v, str) and k not in ("title", "t"))
    return str(t), str(d)

# day -> (total, list of (ai, cloud, control) indicators)
days = {}
for f in FILES:
    with open(f, encoding="utf-8") as fh:
        for line in fh:
            r = json.loads(line)
            items = r.get("items") or []
            if not items:
                continue
            day = r["day"]
            rows = []
            for it in items:
                t, d = texts(it)
                full = t + " " + d
                ai = bool(AI.search(full) or AI_CS.search(full))
                rows.append((ai, bool(CLOUD.search(full)), bool(CONTROL_TITLE.search(t)) and not ai))
            tot, prev = days.get(day, (0, []))
            days[day] = (max(tot, r.get("total") or len(items)), prev + rows)

def window(a, b):
    return [(days[d][0], np.array(days[d][1], dtype=float)) for d in sorted(days) if a <= d <= b]

def share(win):
    num = np.zeros(3); den = 0.0
    for tot, x in win:
        w = tot / len(x)
        num += w * x.sum(0); den += w * len(x)
    return 100 * num / den

def boot(win, rng):
    out = np.empty((B, 3))
    for b in range(B):
        num = np.zeros(3); den = 0.0
        for tot, x in win:
            s = x[rng.integers(0, len(x), len(x))]
            w = tot / len(x)
            num += w * s.sum(0); den += w * len(x)
        out[b] = 100 * num / den
    return out

rng = np.random.default_rng(SEED)
print(f"files: {FILES}\n")
for name, (pre, post) in EVENTS.items():
    wb, wa = window(*pre), window(*post)
    nb, na = sum(len(x) for _, x in wb), sum(len(x) for _, x in wa)
    sb, sa = share(wb), share(wa)
    diff = boot(wa, rng) - boot(wb, rng)
    lo, hi = np.percentile(diff, [2.5, 97.5], axis=0)
    print(f"## {name}: before {pre} ({len(wb)} days, {nb} postings), after {post} ({len(wa)} days, {na} postings)")
    for i, g in enumerate(["AI and machine learning", "Cloud and data centre", "Control"]):
        print(f"  {g:26s} {sb[i]:5.1f}% -> {sa[i]:5.1f}%  {sa[i]-sb[i]:+.1f} ({lo[i]:+.1f} to {hi[i]:+.1f})")
    print()
print("Check against Month 3: InvestAI AI 19.5 -> 24.9; AI Act AI 33.3 -> 32.8, cloud 41.3 -> 35.9, control 27.0 -> 27.2")
