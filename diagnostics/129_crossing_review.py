"""
Month 4: read the whole cluster, not its top three titles (review of the newly crossing clusters)

For every cluster you name, the report lists
  1. the size, the number of postings carrying a Month 3 flag (and their channels);
  2. ALL distinct titles with their counts (normalised; --top-titles of them), so an occupation hidden below the top three shows;
  3. the words that distinguish the cluster from the rest of the board (log-odds of the word in the cluster's title + first
     --chars characters of the description against the other clusters; words seen in at least --min-docs postings of the
     cluster). The words come from the data, no list of ours;
  4. optional --terms: regular expressions for industries you want to look for (semiconductor, battery, data centre ...).
     For each, how many postings of the cluster match and up to three example titles. The terms are yours, a probe, not a test;
  5. a random sample of postings (title and the start of the description).

Options
    --clusters 126 132 271 ...   clusters of script 92 (labels_<board>_<input>.jsonl)
    --top-titles 40   --n 10 (sample size)   --chars 300   --min-docs 5   --terms "semiconductor|chip" "batter" ...   --show-hits 3
    --from / --to     day range

Run (project root, venv active), Jobbland (the 36 newly crossing clusters):
    python -m diagnostics.129_crossing_review --board jobbland_inf --input A --clusters 37 73 84 112 129 132 151 165 190 198 204 261 268 3 86 182 194 199 231 2 61 76 150 271 13 46 99 100 185 191 36 157 170 126 169 217 --corpus (Get-ChildItem data\\raw\\corpus_jobbland.se_*.jsonl).FullName --tags data/tagged/tags_v12_jobbland.final.post.jsonl --terms "semiconductor|halvledar|chip|wafer|cleanroom|renrum" "batter|lithium|litium|cell manufactur" "data ?cent|datacent|serverhall" "solar|sol ?cell|vindkraft|wind ?turbine|nuclear|k.rnkraft" "ammunition|f.rsvar|defen[cs]e|vapen|missil" "robot|automation|cnc" "export control|exportkontroll|sanction|tull|customs"

Output: docs/crossing_review_<board>_<input>.md
"""

import argparse
import json
import math
import random
import re
import tempfile
from collections import Counter
from pathlib import Path

try:
    from diagnostics.corpus_io import load_corpus
except ImportError:
    from corpus_io import load_corpus

CH = ["reshoring", "defense", "critical materials", "energy security", "trade compliance", "diversification"]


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


def words(text):
    return set(re.findall(r"[^\W\d_]{3,}", (text or "").lower()))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--board", required=True)
    ap.add_argument("--input", default="A")
    ap.add_argument("--clusters", nargs="+", type=int, required=True)
    ap.add_argument("--corpus", nargs="+", required=True)
    ap.add_argument("--labels")
    ap.add_argument("--tags", nargs="+")
    ap.add_argument("--terms", nargs="*", default=[])
    ap.add_argument("--top-titles", type=int, default=40)
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--show-hits", type=int, default=0, help="print up to this many text snippets (80 characters either side) around the matches of each probe term")
    ap.add_argument("--chars", type=int, default=300)
    ap.add_argument("--min-docs", type=int, default=5)
    ap.add_argument("--from", dest="d_from", default="0000-00-00")
    ap.add_argument("--to", dest="d_to", default="9999-99-99")
    ap.add_argument("--seed", type=int, default=1)
    a, _ignored = ap.parse_known_args()
    labels_p = a.labels or f"data/cluster/labels_{a.board}_{a.input}.jsonl"
    if not Path(labels_p).exists():
        raise SystemExit(f"labels file not found: {labels_p}")
    lab = {}
    for l in open(labels_p, encoding="utf-8"):
        if l.strip():
            r = json.loads(l)
            lab[str(r["id"])] = int(r["cluster"])
    flag = {}
    for p in a.tags or []:
        for l in open(p, encoding="utf-8"):
            if l.strip():
                r = json.loads(l)
                if r.get("ok") and r.get("channel") in CH:
                    flag[str(r["posting_id"])] = r["channel"]
    rows, _dup = load_all(a.corpus)
    rows = [r for r in rows if a.d_from <= r["day"] <= a.d_to and str(r["item"]["id"]) in lab]

    def bag(it):
        return words((it.get("title") or "") + " " + re.sub(r"\s+", " ", it.get("description") or "")[:a.chars * 2])

    # document frequency per cluster and for the whole board (data-derived distinguishing words)
    df_all, df_c, n_c = Counter(), {}, Counter()
    bags = {}
    for r in rows:
        i = str(r["item"]["id"])
        c = lab[i]
        b = bag(r["item"])
        bags[i] = b
        df_all.update(b)
        df_c.setdefault(c, Counter()).update(b)
        n_c[c] += 1
    N = len(rows)
    rnd = random.Random(a.seed)
    rxs = [(t, re.compile(t, re.I)) for t in a.terms]
    out = [f"# Review of clusters {a.clusters}: {a.board} input {a.input}\n"]
    for c in a.clusters:
        mine = [r for r in rows if lab[str(r["item"]["id"])] == c]
        if not mine:
            out.append(f"## Cluster {c}: no postings found\n")
            continue
        fl = Counter(flag[str(r["item"]["id"])] for r in mine if str(r["item"]["id"]) in flag)
        out.append(f"## Cluster {c}: {len(mine):,} postings, days {min(r['day'] for r in mine)} to {max(r['day'] for r in mine)}; "
                   f"flagged {sum(fl.values())}" + (" (" + ", ".join(f"{k} {v}" for k, v in fl.most_common()) + ")" if fl else "") + "\n")
        tc = Counter(re.sub(r"\s+", " ", (r["item"].get("title") or "").strip().lower()) or "(no title)" for r in mine)
        out.append(f"**All distinct titles** ({len(tc)}; top {min(a.top_titles, len(tc))} shown):\n")
        out.append("; ".join(f"{t} ({k})" for t, k in tc.most_common(a.top_titles)) + "\n")
        nc, rest = n_c[c], max(N - n_c[c], 1)
        sc = []
        for w, k in df_c[c].items():
            if k < a.min_docs:
                continue
            o_in = (k + 0.5) / (nc - k + 0.5)
            o_out = (df_all[w] - k + 0.5) / (rest - (df_all[w] - k) + 0.5)
            sc.append((math.log(o_in / o_out), w, k))
        sc.sort(reverse=True)
        out.append("**Words that distinguish the cluster from the rest of the board** (log-odds; postings containing the word in brackets): "
                   + ", ".join(f"{w} ({k})" for _, w, k in sc[:20]) + "\n")
        if rxs:
            hits = []
            for t, rx in rxs:
                m = [r for r in mine if rx.search((r["item"].get("title") or "") + " " + (r["item"].get("description") or ""))]
                ex = "; ".join(sorted({(r["item"].get("title") or "(no title)").strip()[:50] for r in m})[:3])
                hits.append(f"`{t[:40]}`: {len(m)}" + (f" (e.g. {ex})" if m else ""))
            out.append("**Probe terms** (postings of the cluster matching): " + " | ".join(hits) + "\n")
            if a.show_hits:
                for t, rx in rxs:
                    k = 0
                    for r in mine:
                        txt = re.sub(r"\s+", " ", (r["item"].get("title") or "") + " | " + (r["item"].get("description") or ""))
                        m = rx.search(txt)
                        if m and k < a.show_hits:
                            k += 1
                            out.append(f"  - `{t[:30]}` in id {r['item']['id']} ({r['day']}): ...{txt[max(0, m.start() - 80):m.end() + 80]}...")
                if any(True for _ in rxs):
                    out.append("")
        out.append("**Sample postings:**\n")
        for r in rnd.sample(mine, min(a.n, len(mine))):
            it = r["item"]
            title = (it.get("title") or "").strip() or "(no title)"
            desc = re.sub(r"\s+", " ", it.get("description") or "").strip()[:a.chars]
            out.append(f"- **{r['day']}** | channel: {flag.get(str(it['id']), 'none')} | {title}\n  {desc}\n")
    Path("docs").mkdir(exist_ok=True)
    out_p = f"docs/crossing_review_{a.board}_{a.input}.md"
    Path(out_p).write_text("\n".join(out) + "\n", encoding="utf-8")
    print(out_p + " written")


if __name__ == "__main__":
    main()
