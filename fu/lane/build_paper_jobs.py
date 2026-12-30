"""Turn every white paper into jobs for the FU lane.   python -I build_paper_jobs.py <papers folder> <lane folder>

1. support: does the abstract of the cited work back the sentence that cites it? Three model families vote, each alone.
   One in six is planted: a sentence paired with the abstract of an unrelated work. A panel that does not catch those is not worth believing.
2. cold read: a model sees only the title and abstract, and says what the paper claims and what would prove it wrong.
Abstracts come from arXiv, Semantic Scholar and Crossref, matched on title and year, and are kept in abstracts.json. No abstract, no job: listed as not checkable here.
"""
import difflib, html, json, random, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")      # Windows logs choke on other alphabets otherwise

PAPERS, LANE = Path(sys.argv[1]), Path(sys.argv[2])
VOTERS = ["qwen3:14b", "gemma3:12b", "phi4:14b"]
TASK = """A paper contains the SENTENCE below and cites the work whose ABSTRACT follows. Judge only the part of the sentence that rests on this work.
- supports: the abstract states it or clearly implies it.
- silent: the abstract is about the right subject but does not show it.
- unrelated: the abstract is about something else.
- contradicts: the abstract says otherwise."""


def get(url):
    r = urllib.request.Request(url, headers={"User-Agent": "CoCivium-refcheck/1.0 (mailto:contact@inseed.com)"})
    return urllib.request.urlopen(r, timeout=40).read().decode("utf-8", "replace")


norm = lambda t: re.sub(r"\W+", " ", html.unescape(re.sub("<[^>]+>", "", t)).lower()).strip()
clean = lambda t: re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", " ", t))).strip()


def same(a, b):
    a, b = norm(a), norm(b)
    return difflib.SequenceMatcher(None, a, b).ratio() > 0.86 or (len(b) > 18 and (a.startswith(b) or b.startswith(a)))


def abstract(title, year, ref):
    m = re.search(r"arXiv:(\d{4}\.\d{4,5})", ref)
    if m:
        x = re.search(r'<blockquote class="abstract[^>]*>(.*?)</blockquote>', get("https://arxiv.org/abs/" + m[1]), re.S)
        if x: return clean(x[1]).removeprefix("Abstract:").strip(), "arXiv:" + m[1]
    q = urllib.parse.quote(title)
    for wait in (0, 5, 20):                              # shared free service: slow down when asked
        time.sleep(wait)
        try: d = json.loads(get(f"https://api.semanticscholar.org/graph/v1/paper/search/match?query={q}&fields=title,year,abstract"))["data"][0]
        except urllib.error.HTTPError as e:
            if e.code == 429: continue
            if e.code == 404: break                      # no match
            raise
        if d.get("abstract") and same(title, d["title"]) and d.get("year") and abs(d["year"] - year) <= 2: return clean(d["abstract"]), "s2:" + d["paperId"]
        break
    for it in json.loads(get(f"https://api.crossref.org/works?rows=5&select=title,issued,abstract,DOI&query.bibliographic={q}"))["message"]["items"]:
        t = (it.get("title") or [""])[0]; y = it.get("issued", {}).get("date-parts", [[None]])[0][0]
        if it.get("abstract") and same(title, t) and y and abs(y - year) <= 2: return clean(it["abstract"]), "doi:" + it["DOI"]
    return None, None


def sentences(body):
    body = re.sub(r"```.*?```", " ", body, flags=re.S)
    for para in re.split(r"\n\s*\n|\n(?=[-*#|>])", body):
        para = re.sub(r"\s+", " ", re.sub(r"[*_`#>]+", "", para)).strip()
        para = re.sub(r"\b(et al|e\.g|i\.e|vs|cf|Dr|eds?|pp?|n\.d)\.", lambda m: m[0].replace(".", "\0"), para)
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\[“\"])", para): yield s.replace("\0", ".")


jobs, unchecked, real = [], [], []
STORE = LANE / "abstracts.json"
cache = {tuple(k): v for k, v in json.loads(STORE.read_text(encoding="utf-8"))} if STORE.exists() else {}
for p in sorted(PAPERS.glob("WP*.md")):
    txt = p.read_text(encoding="utf-8"); wp = p.name[:4]; body, _, refs = txt.partition("\n## References")
    title = txt.splitlines()[0].lstrip("# "); a = re.search(r"\n## Abstract\s*\n(.*?)(?=\n---|\n## )", txt, re.S)
    if a:
        for reader in VOTERS[1:] + VOTERS[:1]:
            jobs.append({"id": f"cold-{wp}-{reader.split(':')[0]}", "group": "cold_read", "kind": "draft", "priority": 4, "workers": [reader], "judges": [v for v in VOTERS if v != reader], "max_words": 130,
                "task": "You have never heard of this project. Read the title and abstract once. Answer in plain words, numbered: 1. What does this paper claim? One sentence. 2. What would prove it wrong? If the abstract does not say, write exactly: The abstract does not say. 3. Copy the one phrase that was hardest to understand. 4. Would you read on? Yes or no, and why, in one sentence.",
                "source": f"TITLE: {title}\n\nABSTRACT: {a[1].strip()}",
                "rubric": "5 = all four answers given; 1 is faithful to the abstract; 2 is honest about what the abstract does or does not say; 3 is copied exactly; 4 gives a reason. Do not mark down for disliking the paper."})
    sents = list(sentences(re.split(r"\n## Self-review|\n## Appendix Z", body)[0]))
    for ref in re.findall(r"^- (.+)$", refs.split("\n## ")[0], re.M):
        m = re.match(r"(.+?)\((\d{4})([a-z]?)[^)]*\)\.?\s*(.+)", ref)
        if not m or re.match(r"(?i)rick|ballard|cocivium", ref): continue
        head = re.split(r",| \(| and ", m[1].strip())[0].strip(); year = int(m[2])
        t = re.sub(r"[*_]", "", m[4]); t = re.split(r"(?<=[a-z?!)])[.?!] ", t)[0].strip(" .")
        cites = [s for s in sents if re.search(re.escape(head) + r"(?:(?!\d{4}|;).){0,70}?\(?" + m[2] + m[3] + r"\b", s) and len(s) > 40]
        if not cites: unchecked.append([wp, ref[:110], "no citing sentence found"]); continue
        if (t, year) not in cache:
            try: cache[(t, year)] = abstract(t, year, ref)
            except Exception as e: cache[(t, year)] = (None, "lookup failed: " + str(e)[:60])
            if not str(cache[(t, year)][1]).startswith("lookup failed"):
                STORE.write_text(json.dumps([[list(k), v] for k, v in cache.items() if not str(v[1]).startswith("lookup failed")], ensure_ascii=False), encoding="utf-8")
            print(len(cache), "found" if cache[(t, year)][0] else cache[(t, year)][1] or "none", t[:70], flush=True); time.sleep(1.2)
        ab, where = cache[(t, year)]
        if not ab or len(ab) < 200: unchecked.append([wp, ref[:110], where or "no abstract found"]); continue
        for s in cites[:3]: real.append({"wp": wp, "ref": ref, "head": f"{head} ({year})", "sentence": s[:900], "abstract": ab[:2200], "where": where})
rng = random.Random(20261230)
mk = lambda i, r, ab: {"id": i, "group": "support", "kind": "vote", "priority": 2, "voters": VOTERS, "options": ["supports", "silent", "unrelated", "contradicts"], "task": TASK,
                       "source": f"SENTENCE: {r['sentence']}\n\nCITED WORK: {r['head']}\n\nABSTRACT: {ab}"}
for n, r in enumerate(real): jobs.append({**mk(f"support-{r['wp']}-{n:03d}", r, r["abstract"]), "ref": r["ref"], "where": r["where"]})
for n, r in enumerate(rng.sample(real, len(real) // 5)):
    other = rng.choice([x for x in real if x["head"] != r["head"] and x["wp"] != r["wp"]])
    jobs.append({**mk(f"support-planted-{n:03d}", r, other["abstract"]), "group": "planted", "expect": "unrelated", "ref": "PLANTED: abstract of " + other["head"]})
rng.shuffle(jobs)
(LANE / "queue").mkdir(parents=True, exist_ok=True)
(LANE / "queue" / "papers.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
(LANE / "papers_not_checkable.json").write_text(json.dumps(unchecked, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"jobs": len(jobs), "support": len(real), "planted": len(real) // 5, "cold": sum(j["group"] == "cold_read" for j in jobs), "works_with_abstract": sum(bool(v[0]) for v in cache.values()), "not_checkable": len(unchecked)}))
