"""Turn every CoCivium nonfiction ebook into jobs for the FU lane.   python -I build_book_jobs.py <lane folder> [local folder of NAME.md files]

Two questions for each passage of about 600 words, each put to three model families separately:
  source: does it state something as fact that a careful reader would want a source for, with no source or label?
  clear:  could a bright 14-year-old who has never heard of CoCivium follow it?
One passage in ten also gets a planted fault, to see whether the readers notice. Godspawn is left out on purpose: it is
rick's human work and is not to be edited by machines.
"""
import json, random, re, sys, urllib.request
from pathlib import Path

LANE = Path(sys.argv[1]); LOCAL = Path(sys.argv[2]) if len(sys.argv) > 2 else None
BOOKS = ["TheWrongQuestion", "SynthLetters", "SynthLetters2", "CollapsingNorms", "ReThinkThinking", "AliensAwake", "CoTheoryAll"]
VOTERS = ["qwen3:14b", "gemma3:12b", "phi4:14b"]
SOURCE = ("The PASSAGE is from a nonfiction ebook. Does it state something as established fact (a number, a study, an event, or how the "
          "world works) that a careful reader would want a source for, when the passage gives no source, no citation and no label such as "
          "'speculation', 'my view' or 'hypothesis'? Opinions, stories, jokes, verse, questions and common knowledge do not count. "
          "Answer yes or no. If yes, copy the sentence as your reason.")
CLEAR = ("Could a bright 14-year-old who has never heard of this project follow the PASSAGE? Answer clear, one_hard_spot or lost. "
         "Copy the hardest phrase as your reason.")
FAKE = ["A 2019 study of 4,200 adults proved that people who write by hand live 6.3 years longer.",
        "Researchers have shown that 83 per cent of all wars were started by a translation error.",
        "In 1954 the city of Lyon banned clocks for a year and crime fell by half."]


def passages(md):
    md = re.sub(r"```.*?```|<!--.*?-->|!\[[^\]]*\]\([^)]*\)|<[^>]+>", " ", md, flags=re.S)
    head, buf, n = "", [], 0
    for para in re.split(r"\n\s*\n", md):
        h = re.match(r"#+\s+(.+)", para.strip())
        if h and n > 250: yield head, "\n\n".join(buf); buf, n = [], 0
        if h: head = h[1].strip()[:80]
        buf.append(para.strip()); n += len(para.split())
        if n >= 600: yield head, "\n\n".join(buf); buf, n = [], 0
    if n > 80: yield head, "\n\n".join(buf)


jobs, rng, counts = [], random.Random(20261230), {}
for b in BOOKS:
    if LOCAL: md = (LOCAL / f"{b}.md").read_text(encoding="utf-8")
    else: md = urllib.request.urlopen(f"https://raw.githubusercontent.com/CoCivium/{b}/main/manuscript/BOOK.md", timeout=60).read().decode("utf-8")
    pri = 8 if b == "CoTheoryAll" else 6; counts[b] = 0
    for i, (h, t) in enumerate(passages(md)):
        counts[b] += 1; base = {"kind": "vote", "priority": pri, "voters": VOTERS, "book": b, "heading": h}
        for q, task, opts in (("source", SOURCE, ["yes", "no"]), ("clear", CLEAR, ["clear", "one_hard_spot", "lost"])):
            jobs.append({**base, "id": f"book-{b}-{i:03d}-{q}", "group": f"book_{q}", "task": task, "options": opts, "source": f"PASSAGE:\n{t[:6000]}"})
        if i % 10 == 5:
            ps = t[:6000].split("\n\n"); ps.insert(len(ps) // 2, rng.choice(FAKE))
            jobs.append({**base, "id": f"book-{b}-{i:03d}-planted", "group": "book_planted", "task": SOURCE, "options": ["yes", "no"], "expect": "yes", "source": "PASSAGE:\n" + "\n\n".join(ps)})
(LANE / "queue").mkdir(parents=True, exist_ok=True)
(LANE / "queue" / "books.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"jobs": len(jobs), "passages": counts}))
