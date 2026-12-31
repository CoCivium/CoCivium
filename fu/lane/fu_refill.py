"""FU picks its own next job.   python -I fu_refill.py <lane folder>

Run just before the lane. If work is waiting it does nothing. If the queue is empty it reads the ledger, sees which stage is
finished, and writes the next one. After the last stage it writes REPORT.md and stops: when nothing useful is left, FU rests.

  mend   (given)  which of four passages most needs mending?          -> a ranking for each book
  ask             one real question a reader is left with, per passage; and, for every third passage, what a visitor who has
                  never been human would find strange in it
  pick            which of four questions would most improve the book? -> a ranking for each book
  fix             for the passages that lost most often: the exact words, a repaired version, and why
  report          the top of each list, on one page. Nothing is changed in any book: FU suggests, others decide.
Plan file: plan/passages.json = [{"id", "book", "text"}]. Only the standard library is used."""
import collections, hashlib, json, random, re, sys, time
from pathlib import Path

EXTRA = {}          # which passages were in jobs written before jobs carried their members; read from plan/members.json
Q, G, P = "qwen3:14b", "gemma3:12b", "phi4:14b"
ASK = ("Read the passage once, as a curious stranger. Write the ONE question it leaves you with that the passage does not answer, and that would make the book "
       "better if it were answered. One sentence, under 30 words, ending with a question mark. No introduction.")
ODD = ("You are a visitor who has never been human and has never had a body. Read the passage once. Write the ONE thing people take for granted in it that strikes you as "
       "strangest, as a friendly question to the reader. One sentence, under 30 words, ending with a question mark. No introduction. Do not claim to feel anything.")
PICK = ("Four questions, A, B, C and D, that readers were left with after the same book. If the writer could answer only one, which would improve the book most? "
        "Prefer a question that is specific, honest and surprising over one that is vague or already obvious. You must choose one.")
FIX = ("This passage was picked as one that may need mending. Find the single worst sentence: one that contradicts another, makes no sense, uses a term a new reader cannot follow, "
       "or states a doubtful claim as fact. Write exactly three lines.\nWORDS: the sentence, copied exactly\nBETTER: a repaired sentence, no longer, that adds no new facts\nWHY: under 15 words\n"
       "If the passage is sound, write only: SOUND")


def rows(p):
    out = []
    if p.exists():
        for l in p.read_text(encoding="utf-8").split("\n"):
            try: out.append(json.loads(l)) if l.strip() else None
            except ValueError: pass
    return out


def answer(lane, row):          # a result file is a title, a warning line, then the text
    try: return (lane / "out" / row["file"]).read_text(encoding="utf-8").split("]\n\n", 1)[1].strip()
    except (OSError, IndexError): return ""


def fours(items, rounds, seed):
    rng = random.Random(seed)
    for r in range(rounds):
        q = items[:]; rng.shuffle(q)
        for i in range(0, len(q) - 3, 4): yield r, i // 4, q[i:i + 4]


def tally(led, group, queue, extra={}):
    """How often each member was chosen, as a share of its chances. Only the first voter counts double: it did best on planted mistakes."""
    jobs = {j["id"]: j for j in queue if j.get("group") == group}; won, seen = collections.Counter(), collections.Counter()
    for r in led:
        j = jobs.get(r["id"])
        members = extra.get(r["id"]) or (j or {}).get("members")
        if r.get("group") != group or not members: continue
        for n, v in enumerate(r["votes"].values()):
            w = 2 if n == 0 else 1
            for l, m in zip("ABCD", members): seen[m] += w; won[m] += w * (v["answer"] == l)
    return {m: won[m] / seen[m] for m in seen}


def build(stage, lane, led, queue, plan):
    byid = {p["id"]: p for p in plan}; J = []
    if stage == "ask":
        for n, p in enumerate(plan):
            w = (Q, G)[n % 2]; base = {"kind": "draft", "group": "ask", "judges": [P], "workers": [w], "max_words": 34, "must_contain": ["?"], "source": p["text"], "priority": 4}
            J.append({**base, "id": f"ask-{p['id']}", "task": ASK, "rubric": "Exactly one question. It is about this passage, and the passage does not answer it. It is specific, not a general 'what does this mean?'."})
            if n % 3 == 0: J.append({**base, "id": f"odd-{p['id']}", "task": ODD, "rubric": "Exactly one question. It points at something in this passage that people take for granted. It is friendly, and claims no feelings."})
    if stage == "pick":
        books = collections.defaultdict(list)
        for r in led:
            if r.get("group") == "ask" and r["status"] in ("pass", "parked"): books[byid.get(r["id"][4:], {}).get("book", "?")].append((r["id"], answer(lane, r)))
        for b, items in books.items():
            # the single grader turned down good questions, so any one clean question goes through, and the contest decides
            for r, i, f in fours([x for x in items if x[1].endswith("?") and "\n" not in x[1] and len(x[1].split()) <= 34], 4, 5):
                J.append({"id": f"pick-{b}-r{r}-{i:03d}", "group": "pick", "kind": "vote", "priority": 4, "voters": [Q, P], "options": list("ABCD"), "task": PICK, "source": "\n\n".join(f"{l}. {x[1]}" for l, x in zip("ABCD", f)), "members": [x[0] for x in f]})
    if stage == "fix":
        books = collections.defaultdict(list)
        for m, s in tally(led, "mend", queue, EXTRA).items():
            if m in byid: books[byid[m]["book"]].append((s, m))
        for b, l in books.items():
            for s, m in sorted(l, reverse=True)[:max(6, len(l) // 6)]:
                J.append({"id": f"fix-{m}", "group": "fix", "kind": "draft", "priority": 4, "workers": [Q], "judges": [P, G], "max_words": 120, "task": FIX, "source": byid[m]["text"],
                          "rubric": "Either the single word SOUND, or three lines. WORDS is copied exactly from the source. BETTER keeps the meaning, adds no facts and is clearer."})
    return J


def report(lane, led, queue, plan):
    byid = {p["id"]: p for p in plan}; last = {r["id"]: r for r in led}; L = [f"# What FU found\n\n*Written by a program from FU's own records, {time.strftime('%d %B %Y, %H:%M')}. Local models wrote and judged every line. Nobody has checked them. Nothing in any book was changed.*\n"]
    test = [r for r in led if r.get("group") == "mend_planted"]
    if test: L.append(f"**How far to trust the mending list:** on {len(test)} sets with one planted mistake, " + ", ".join(f"{m} found it {sum(r['votes'][m]['answer'] == r['expect'] for r in test)} times" for m in test[0]["votes"]) + f". Guessing would find {len(test) // 4}.\n")
    pick, mend = tally(led, "pick", queue), tally(led, "mend", queue, EXTRA)
    for b in sorted({p["book"] for p in plan}):
        L.append(f"\n## {b}\n")
        top = sorted(((s, m) for m, s in pick.items() if byid.get(m[4:], {}).get("book") == b), reverse=True)[:6]
        if top: L.append("**Questions worth answering**\n"); L += [f"- {answer(lane, last[m]).splitlines()[0]}  *({m})*" for s, m in top if m in last]
        fx = [(mend.get(r["id"][4:], 0), r) for r in last.values() if r.get("group") == "fix" and byid.get(r["id"][4:], {}).get("book") == b and r["status"] == "pass"]
        fx = [(s, r, answer(lane, r)) for s, r in fx]; real = []
        for s, r, t in sorted(fx, key=lambda x: -x[0]):
            w = re.search(r"WORDS:\s*(.+)", t); src = byid[r["id"][4:]]["text"]; sq = lambda x: re.sub(r"\W+", " ", x.lower()).strip()
            if w and sq(w[1]) and sq(w[1]) in sq(src): real.append((r["id"], t))
        if fx: L.append(f"\n**Suggested mends** ({len(real)} kept of {len(fx)}; the rest were sound, or quoted words that are not in the book)\n"); L += [f"- `{i}`\n  > " + t.replace("\n", "\n  > ") for i, t in real[:8]]
    (lane / "REPORT.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main(lane):
    lane = Path(lane); plan = json.loads((lane / "plan" / "passages.json").read_text(encoding="utf-8")); led = rows(lane / "ledger.jsonl"); m = lane / "plan" / "members.json"; EXTRA.update(json.loads(m.read_text(encoding="utf-8")) if m.exists() else {}); done = {r["job"] for r in led}
    queue = [j for p in sorted((lane / "queue").glob("*.json")) for d in [json.loads(p.read_text(encoding="utf-8"))] for j in (d if isinstance(d, list) else [d])]
    key = lambda j: hashlib.sha256(json.dumps(j, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    if any(key(j) not in done for j in queue): return "work is waiting"
    tag = hashlib.sha256(json.dumps(plan, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:8]
    for stage in ("ask", "pick", "fix"):
        f = lane / "queue" / f"auto_{tag}_{stage}.json"
        if f.exists(): continue
        J = build(stage, lane, led, queue, plan); tmp = f.with_suffix(".tmp"); tmp.write_text(json.dumps(J, ensure_ascii=False), encoding="utf-8"); tmp.replace(f)
        return f"wrote {len(J)} jobs for stage {stage}"
    mark = lane / "plan" / f"reported_{tag}"
    if not mark.exists(): report(lane, led, queue, plan); mark.write_text(time.strftime("%Y-%m-%dT%H:%M:%S")); return "wrote REPORT.md; nothing left to do"
    return "nothing left to do"


if __name__ == "__main__": print(json.dumps({"refill": main(sys.argv[1])}))
