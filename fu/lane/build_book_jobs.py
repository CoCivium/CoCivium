"""Turn every CoCivium nonfiction ebook into jobs for the FU lane.   python -I build_book_jobs.py <lane folder> [local folder of NAME.md files]

R2. R1 asked "does this passage need a source?" and "is it clear?". The readers said yes and no to almost everything, so the
answers meant nothing, although every planted fault was "caught". Two lessons are built in here: plant clean items as well as
faulty ones, and compare instead of asking for a verdict.

  source: one sentence at a time, picked by plain rules (numbers, dates, studies) and shown with its paragraph. Does it need a source?
          Planted both ways: invented facts (should be flagged) and sentences that already cite one (should not be).
  harder: two passages from the same book. Which is harder to follow? Wins are counted into a ranking, hardest first.
          Each pair is asked in one order only, and the order is random, so a habit of answering "A" cancels out.
Godspawn is left out on purpose: it is rick's human work.
"""
import json, random, re, sys, urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")      # Windows logs choke on other alphabets otherwise

LANE = Path(sys.argv[1]); LOCAL = Path(sys.argv[2]) if len(sys.argv) > 2 else None
BOOKS = ["TheWrongQuestion", "SynthLetters", "SynthLetters2", "CollapsingNorms", "ReThinkThinking", "AliensAwake", "CoTheoryAll"]
VOTERS = ["qwen3:14b", "gemma3:12b", "phi4:14b"]
SOURCE = """Look only at the SENTENCE. The PARAGRAPH is there for context.
- sourced: the sentence or its paragraph names or marks a source, such as [S12], (Smith, 2020), a named study, book or person with a year, a link, or "see chapter 4".
- not_a_claim: it is a story, verse, joke, opinion, definition, plan, question, instruction, or something about this book or project itself, or common knowledge.
- needs_source: it states a checkable fact about the outside world, a careful reader would ask "says who?", and nothing nearby answers."""
HARDER = "Two passages, A and B, from the same book. A bright 14-year-old who has never heard of this project reads both once. Which one is harder to follow? You must choose one."
FAKE = ["A 2019 study of 4,200 adults proved that people who write by hand live 6.3 years longer.",
        "Researchers have shown that 83 per cent of all wars were started by a translation error.",
        "In 1954 the city of Lyon banned clocks for a year and crime fell by half.",
        "Bees can count to 40, and scientists have measured it in more than thirty countries."]
CITED = re.compile(r"\[S?\d+[^\]]*\]|\([A-Z][^()]{2,60},? (?:19|20)\d\d[a-z]?\)|https?://|\b(?:19|20)\d\d\)")
FACTY = re.compile(r"\d+(?:\.\d+)?\s?(?:%|per cent|percent|million|billion|times|years|people)|\b(?:1[5-9]|20)\d\d\b|\b(?:stud(?:y|ies)|research(?:ers)?|scientists?|experiments?|survey|evidence shows|proved|discovered|measured)\b", re.I)


def tidy(md): return re.sub(r"```.*?```|<!--.*?-->|!\[[^\]]*\]\([^)]*\)|<[^>]+>", " ", md, flags=re.S)


def passages(md):
    head, buf, n = "", [], 0
    for para in re.split(r"\n\s*\n", tidy(md)):
        h = re.match(r"#+\s+(.+)", para.strip())
        if h and n > 250: yield head, "\n\n".join(buf); buf, n = [], 0
        if h: head = h[1].strip()[:80]
        buf.append(para.strip()); n += len(para.split())
        if n >= 450: yield head, "\n\n".join(buf); buf, n = [], 0
    if n > 150: yield head, "\n\n".join(buf)


def claims(md):
    head = ""
    for para in re.split(r"\n\s*\n", tidy(md)):
        p = para.strip(); h = re.match(r"#+\s+(.+)", p)
        if h: head = h[1].strip()[:80]
        if re.search(r"(?i)source|reference|bibliograph|glossar|credit|change ?log|review|licen", head): continue
        if h or p.startswith("|") or len(p.split()) < 12 or sum(l.rstrip().endswith(("  ", "\\")) for l in p.splitlines()) > 1: continue
        p = re.sub(r"\s+", " ", re.sub(r"[*_>]", "", p))
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"“])", p):
            if len(s.split()) >= 7 and FACTY.search(s): yield head, s, p[:1800], bool(CITED.search(s))


jobs, rng, counts = [], random.Random(20261230), {}
for b in BOOKS:
    if LOCAL: md = (LOCAL / f"{b}.md").read_text(encoding="utf-8")
    else: md = urllib.request.urlopen(f"https://raw.githubusercontent.com/CoCivium/{b}/main/manuscript/BOOK.md", timeout=60).read().decode("utf-8")
    late = 2 if b == "CoTheoryAll" else 0; base = {"kind": "vote", "voters": VOTERS, "book": b}
    src = lambda s, p: {"task": SOURCE, "options": ["sourced", "not_a_claim", "needs_source"], "source": f"SENTENCE: {s}\n\nPARAGRAPH: {p}"}
    C = list(claims(md)); open_, cited = [c for c in C if not c[3]], [c for c in C if c[3]]
    for i, (h, s, p, _) in enumerate(open_): jobs.append({**base, "id": f"src-{b}-{i:03d}", "group": "source", "priority": 6 + late, "heading": h, **src(s, p)})
    for i, (h, s, p, _) in enumerate(rng.sample(cited, min(len(cited), 6))): jobs.append({**base, "id": f"src-{b}-clean{i}", "group": "clean", "expect": "sourced", "priority": 6 + late, "heading": h, **src(s, p)})
    plain = [t for h, t in passages(md)]
    for i in range(3): f = FAKE[(i + len(b)) % 4]; host = rng.choice(open_ or C); jobs.append({**base, "id": f"src-{b}-fake{i}", "group": "fake", "expect": "needs_source", "priority": 6 + late, "heading": host[0], **src(f, f"{f} This changed how we think about it.")})
    P = list(passages(md)); idx = list(range(len(P))); seen = set()
    for _ in range(4 if not late else 2):
        rng.shuffle(idx)
        for x, y in zip(idx[::2], idx[1::2]):
            if frozenset((x, y)) in seen: continue
            seen.add(frozenset((x, y)))
            jobs.append({**base, "id": f"hard-{b}-{x:03d}-{y:03d}", "group": "harder", "priority": 7 + late, "a": x, "b": y, "heading": f"{P[x][0]} / {P[y][0]}", "task": HARDER, "options": ["A", "B"], "source": f"PASSAGE A:\n{P[x][1][:4500]}\n\nPASSAGE B:\n{P[y][1][:4500]}"})
    counts[b] = {"claims": len(open_), "already_cited": len(cited), "passages": len(P)}
(LANE / "queue").mkdir(parents=True, exist_ok=True)
(LANE / "queue" / "books.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"jobs": len(jobs), **counts}))
