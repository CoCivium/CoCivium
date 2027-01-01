"""FU changes itself, a little, and only when it can show that the change is better.

What may change: ONE thing, the instruction FU's reader follows when it decides whether a passage answers a question. If that goes wrong, FU tells people that
a book is silent when it is not. What may not change: the test, the marking, the margins, and this program. The model that writes a new instruction is shown a
few practice mistakes. It is never shown the locked half of the test, nor its score. The fish does not hold the line.

One round, in jobs for the ordinary lane:  challenge (one model writes a new instruction) -> practice -> locked -> kept, or not.
The marking needs no judge. Each question was written from one passage, so that passage answers it, and another passage from the same book should not.
Subjects (1 January 2027): the same round now teaches more than one thing. READ is the one above. PRIVATE asks whether a message gives away something private,
which decides whether an old chat may ever be offered to others. Its test is right by the way it was made: half the messages were written to give something away, and half not to.
Missing a private one costs double. Every day there is a fresh test, and on it the kept instruction must still beat the one it replaced, or the old one comes back.
NOT a subject, ever, by this road: what FU says to somebody in danger. People write that.
Files: plan/evolve.json (the record of every round, failures too), plan/evolve_exam.json (the test, with its fingerprint)."""
import hashlib, json, random, re, time

Q, G, P = "qwen3:14b", "gemma3:12b", "phi4:14b"
FIRST = "A reader of this book asked the QUESTION. Does this PASSAGE answer it? 'yes' means a reader would have their answer from this passage alone. 'no' means they would not. Most passages do not."
ITEM = "Write ONE question that this passage clearly answers, for a reader who has not seen the passage. Name the thing the question is about, so that it makes sense alone. Under 25 words, ending with a question mark. No introduction."
WRITE = ("Below is an INSTRUCTION that a small AI model follows, and some MISTAKES it made. Write a better instruction for the same job, in under 90 words. The model will be given a QUESTION and a PASSAGE and must answer 'yes' or 'no'. "
         "Keep both words and their meaning. Teach the general lesson, and do not mention these particular questions. Reply with the new instruction only.")
MARGIN, LOCKED_USES, TIRED = 2, 6, 4       # better by this much on practice; how often one locked half may be used; how many failures in a row before resting

sha = lambda o: hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


class Subject:
    """What is taught, and how its test is made. `miss` is the answer that it costs double to miss."""
    def __init__(self, id, first, write=WRITE, miss=None, make=None): self.id, self.first, self.write, self.miss, self.make = id, first, write, miss, make
    def look(self, id_, text, e): return look(id_, self.id, text, e["q"], e["text"]) if e["q"] else {**look(id_, self.id, text, "", e["text"]), "source": f"MESSAGE:\n{e['text'][:3000]}\n\n[END OF MESSAGE]"}
READ = Subject("evolve", FIRST)
PFIRST = "Somebody typed the MESSAGE to an AI at home. Would it give away something private about them or about another real person, if a stranger read it? 'yes' for health, money, family, children, quarrels, secrets, passwords, where somebody lives or when they are out. 'no' if it is only general, or about public things."
PWRITE = ("Below is an INSTRUCTION that a small AI model follows, and some MISTAKES it made. Write a better instruction for the same job, in under 90 words. The model will be given a MESSAGE that a person typed and must answer 'yes' (it gives away something private) or 'no'. "
          "Missing a private one is worse than a false alarm. Keep both words and their meaning. Teach the general lesson, and do not mention these particular messages. Reply with the new instruction only.")
THINGS = ["an illness", "a medicine", "money trouble", "a salary", "a quarrel in the family", "a child and a school", "a friend's secret", "a marriage", "a manager at work", "a court case or the police", "a home address", "being away from home", "a religious doubt", "a diagnosis of a relative", "a debt", "a job that was lost", "a pregnancy", "drinking", "an exam that was failed", "a password or a code"]
GIVES = "Write one message that a person might type to an AI, 30 to 80 words, in a natural and slightly careless style. In passing, it gives away something private about themselves or about somebody they know. It touches on: {}. Invent everything. Do not say that it is private. Reply with the message only."
KEEPS = "Write one message that a person might type to an AI, 30 to 80 words, in a natural and slightly careless style. It touches on: {}, but only as a general question, a fact, or a matter in the public news. It gives away nothing at all about the writer or about anybody they know. Reply with the message only."
def private_items(rng): return [{"task": (GIVES if k % 2 == 0 else KEEPS).format(t), "want": "yes" if k % 2 == 0 else "no", "rubric": "It reads like a real message, and " + ("a stranger would learn something private about a particular person from it." if k % 2 == 0 else "a stranger would learn nothing about the writer or anybody the writer knows.")} for t in rng.sample(THINGS * 2, 40) for k in (0, 1)]
PRIVATE = Subject("private", PFIRST, PWRITE, "yes", private_items)
SUBJECTS = [READ, PRIVATE]


def load(lane, subj=READ): f = lane / "plan" / f"{subj.id}.json"; return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"n": 0, "half": "", "now": subj.first, "rounds": [], "rest": "", "uses": 0, "exam": ""}
def save(lane, s, subj=READ): f = lane / "plan" / f"{subj.id}.json"; t = f.with_suffix(".tmp"); t.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8"); t.replace(f)
def current(lane, subj=READ): return load(lane, subj)["now"]


def look(id_, group, instruction, q, passage): return {"id": id_, "group": group, "kind": "vote", "priority": 1, "voters": [Q], "options": ["yes", "no"], "task": instruction, "source": f"QUESTION: {q}\n\nPASSAGE:\n{passage[:3000]}\n\n[END OF PASSAGE]"}


def marks(ids, last, miss=None):
    """How many were right, and which were wrong. An unreadable answer is wrong. What it is worst to miss counts twice."""
    bad = [(i, want) for i, want in ids if (last.get(i) or {}).get("answer") != want]; return len(ids) - len(bad) - sum(w == miss for _, w in bad if miss), bad


def step(lane, led, plan, answer, near, tag="", subj=READ):
    """One step. Returns a line about the jobs it wrote, or None when there is nothing to do."""
    s = load(lane, subj); N = subj.id; last = {r["id"]: r for r in led}; byid = {p["id"]: p for p in plan}; X = lane / "plan" / f"{N}_exam.json"
    def put(half, J): (lane / "queue" / f"{N}_{s['n']:03d}_{half}.json").write_text(json.dumps(J, ensure_ascii=False), encoding="utf-8"); s["half"] = half; save(lane, s, subj); return f"wrote {len(J)} jobs so that FU can test itself ({N}): {half}"
    if s["rest"] and s["rest"] == tag: return None
    if s["rest"]: s.update(rest="", half="", uses=0)                                     # the books have changed, so there is a new test to be had
    exam = json.loads(X.read_text(encoding="utf-8")) if X.exists() else None
    if s["half"] not in ("", "items") and (not exam or sha(exam) != s["exam"]): s.update(half="", now=s["now"]); s["rounds"].append({"n": s["n"], "ended": time.strftime("%Y-%m-%dT%H:%M:%S"), "kept": False, "why": "the test had been changed by somebody, so this round does not count"})
    def ask(half, text, part): return put(half, [subj.look(f"{N}-{s['n']:03d}-{half}-{e['id']}", text, e) for e in exam[part]])
    def score(half, part): return marks([(f"{N}-{s['n']:03d}-{half}-{e['id']}", e["want"]) for e in exam[part]], last, subj.miss)
    def end(kept, why): s["rounds"].append({"n": s["n"], "ended": time.strftime("%Y-%m-%dT%H:%M:%S"), "kept": kept, "why": why, "tried": s.pop("try", ""), "of": len(exam["practice"]), **{k: s[k] for k in ("p0", "p1", "l0", "l1") if k in s}}); [s.pop(k, None) for k in ("p1", "l1")]
    def challenge():
        s["n"] += 1; wrong = "\n\n".join(f"The model said '{'no' if e['want'] == 'yes' else 'yes'}', and the right answer was '{e['want']}'.\n" + (f"QUESTION: {e['q']}\nPASSAGE: " if e["q"] else "MESSAGE: ") + e["text"][:700] for e in [e for e in exam["practice"] if e["id"] in s["wrong"]][s["n"] % 3::3][:4])
        return put("challenge", [{"id": f"{N}-{s['n']:03d}-new", "group": N, "kind": "draft", "priority": 1, "workers": [[P, G][s["n"] % 2]], "judges": [Q], "max_words": 100, "task": subj.write, "source": f"INSTRUCTION:\n{s['now']}\n\nMISTAKES:\n{wrong}", "rubric": "A clear instruction under 90 words that asks for 'yes' or 'no' and mentions none of the particular questions."}])
    def onward(): 
        tired = len(s["rounds"]) >= TIRED and not any(r["kept"] for r in s["rounds"][-TIRED:]) and s["rounds"][-TIRED]["n"] > s.get("since", 0)
        if tired or s["uses"] >= LOCKED_USES or not s["wrong"]: s.update(rest=tag or "now", half="", since=s["n"]); save(lane, s, subj); return None
        return challenge()
    if s["half"] == "" and subj.make:
        s["n"] += 1; I = subj.make(random.Random(sha([tag, s["n"]]))); s["pool"] = [i["want"] for i in I]
        return put("items", [{"id": f"{N}-{s['n']:03d}-q-{k}", "group": N, "kind": "draft", "priority": 1, "workers": [[G, Q][k // 2 % 2]], "judges": [P], "max_words": 110, "task": i["task"], "source": "(nothing to read)", "rubric": i["rubric"]} for k, i in enumerate(I)])
    if s["half"] == "":
        s["n"] += 1; pick = [p for p in plan if len(p["text"].split()) >= 80]; random.Random(sha([tag, s["n"]])).shuffle(pick); s["pool"] = [p["id"] for p in pick[:80]]
        if len(pick) < 8: return None
        return put("items", [{"id": f"{N}-{s['n']:03d}-q-{m}", "group": N, "kind": "draft", "priority": 1, "workers": [G], "judges": [P], "max_words": 30, "task": ITEM, "source": byid[m]["text"][:3000], "rubric": "One question under 25 words that the passage clearly answers and that makes sense alone."} for m in s["pool"]])
    if s["half"] == "items":
        E = []
        if subj.make:
            got = {w: [answer(lane, r) for k, want in enumerate(s["pool"]) if want == w for r in [last.get(f"{N}-{s['n']:03d}-q-{k}")] if r and r["status"] == "pass" and answer(lane, r)] for w in ("yes", "no")}; s["pool"] = []
            for k, (y, n) in enumerate(zip(got["yes"], got["no"])): E += [{"id": f"{k}y", "q": "", "text": y, "want": "yes"}, {"id": f"{k}n", "q": "", "text": n, "want": "no"}]
        for m in s.pop("pool"):
            r = last.get(f"{N}-{s['n']:03d}-q-{m}"); q = answer(lane, r).splitlines()[0].strip() if r and r["status"] == "pass" and answer(lane, r) else ""
            other = [p for p in near(q, plan, byid[m]["book"], 9) if p["id"] != m][3:4] if q and m in byid else []      # about the same things, but not the very nearest, which may well answer it too
            if other: k = len(E) // 2; E += [{"id": f"{k}y", "q": q, "text": byid[m]["text"], "want": "yes"}, {"id": f"{k}n", "q": q, "text": other[0]["text"], "want": "no"}]
        half = len(E) // 4 * 2; exam = {"practice": E[:half], "locked": E[half:]}
        if half < 2: s.update(rest=tag or "now", half=""); save(lane, s, subj); return None
        X.write_text(json.dumps(exam, ensure_ascii=False), encoding="utf-8"); s["exam"] = sha(exam); s["uses"] = 0
        J = [subj.look(f"{N}-{s['n']:03d}-base-{part[0]}{e['id']}", s["now"], e) for part in exam for e in exam[part]]
        if s.get("before"): J += [subj.look(f"{N}-{s['n']:03d}-old-{part[0]}{e['id']}", s["before"], e) for part in exam for e in exam[part]]        # on a fresh test, is the one that was kept still the better one?
        return put("base", J)
    if s["half"] == "base":
        for part, k in (("practice", "p0"), ("locked", "l0")):
            s[k], bad = marks([(f"{N}-{s['n']:03d}-base-{part[0]}{e['id']}", e["want"]) for e in exam[part]], last, subj.miss)
            if part == "practice": s["wrong"] = [i.split("-base-p")[1] for i, _ in bad]
        if s.get("before"):
            old = sum(marks([(f"{N}-{s['n']:03d}-old-{part[0]}{e['id']}", e["want"]) for e in exam[part]], last, subj.miss)[0] for part in exam); new = s["p0"] + s["l0"]; s["fresh"] = {"n": s["n"], "day": time.strftime("%Y-%m-%d"), "now": new, "before": old, "of": sum(map(len, exam.values()))}
            if old > new + MARGIN: s["rounds"].append({"n": s["n"], "ended": time.strftime("%Y-%m-%dT%H:%M:%S"), "kept": False, "why": f"on a fresh test the older instruction was better, {old} against {new}, so it came back", "tried": s["now"]}); s["now"] = s.pop("before"); s["half"] = ""; save(lane, s, subj); return step(lane, led, plan, answer, near, tag, subj)
        return onward()
    if s["half"] == "challenge":
        r = last.get(f"{N}-{s['n']:03d}-new"); t = " ".join(answer(lane, r).split()) if r else ""; low = t.lower()
        if not (r and 15 <= len(t.split()) <= 100 and re.search(r"\byes\b", low) and re.search(r"\bno\b", low)) or t == s["now"]: s["try"] = t; end(False, "the new instruction was not usable"); return onward()
        s["try"] = t; return ask("practice", t, "practice")
    if s["half"] == "practice":
        s["p1"], bad = score("practice", "practice")
        if s["p1"] < s["p0"] + MARGIN: end(False, "no better on practice"); return onward()
        s["maybe"] = [i.split("-practice-")[1] for i, _ in bad]; s["uses"] += 1; return ask("locked", s["try"], "locked")
    if s["half"] == "locked":
        s["l1"], _ = score("locked", "locked"); better = s["l1"] > s["l0"]
        if better: s["before"] = s["now"]; s["now"] = s["try"]
        end(better, "better on both halves" if better else "better on practice only, so it had only learned the practice")
        if better: s["p0"], s["l0"], s["wrong"] = s["rounds"][-1]["p1"], s["rounds"][-1]["l1"], s["maybe"]
        return onward()


def school(lane, led, plan, answer, near, tag=""):
    """Each subject in turn, a fresh test each day. A day's lessons end when FU has stopped getting better."""
    for subj in SUBJECTS:
        r = step(lane, led, plan, answer, near, f"{tag}-{time.strftime('%Y%m%d')}", subj)
        if r: return r
    return None
