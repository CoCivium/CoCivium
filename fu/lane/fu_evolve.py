"""FU changes itself, a little, and only when it can show that the change is better.

What may change: ONE thing, the instruction FU's reader follows when it decides whether a passage answers a question. If that goes wrong, FU tells people that
a book is silent when it is not. What may not change: the test, the marking, the margins, and this program. The model that writes a new instruction is shown a
few practice mistakes. It is never shown the locked half of the test, nor its score. The fish does not hold the line.

One round, in jobs for the ordinary lane:  challenge (one model writes a new instruction) -> practice -> locked -> kept, or not.
The marking needs no judge. Each question was written from one passage, so that passage answers it, and another passage from the same book should not.
Files: plan/evolve.json (the record of every round, failures too), plan/evolve_exam.json (the test, with its fingerprint)."""
import hashlib, json, random, re, time

Q, G, P = "qwen3:14b", "gemma3:12b", "phi4:14b"
FIRST = "A reader of this book asked the QUESTION. Does this PASSAGE answer it? 'yes' means a reader would have their answer from this passage alone. 'no' means they would not. Most passages do not."
ITEM = "Write ONE question that this passage clearly answers, for a reader who has not seen the passage. Name the thing the question is about, so that it makes sense alone. Under 25 words, ending with a question mark. No introduction."
WRITE = ("Below is an INSTRUCTION that a small AI model follows, and some MISTAKES it made. Write a better instruction for the same job, in under 90 words. The model will be given a QUESTION and a PASSAGE and must answer 'yes' or 'no'. "
         "Keep both words and their meaning. Teach the general lesson, and do not mention these particular questions. Reply with the new instruction only.")
MARGIN, LOCKED_USES, TIRED = 2, 6, 4       # better by this much on practice; how often one locked half may be used; how many failures in a row before resting

sha = lambda o: hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def load(lane): f = lane / "plan" / "evolve.json"; return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"n": 0, "half": "", "now": FIRST, "rounds": [], "rest": "", "uses": 0, "exam": ""}
def save(lane, s): f = lane / "plan" / "evolve.json"; t = f.with_suffix(".tmp"); t.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8"); t.replace(f)
def current(lane): return load(lane)["now"]


def look(id_, group, instruction, q, passage): return {"id": id_, "group": group, "kind": "vote", "priority": 1, "voters": [Q], "options": ["yes", "no"], "task": instruction, "source": f"QUESTION: {q}\n\nPASSAGE:\n{passage[:3000]}\n\n[END OF PASSAGE]"}


def marks(ids, last):
    """How many were right, and which were wrong. An unreadable answer is wrong."""
    bad = [(i, want) for i, want in ids if (last.get(i) or {}).get("answer") != want]; return len(ids) - len(bad), bad


def step(lane, led, plan, answer, near, tag=""):
    """One step. Returns a line about the jobs it wrote, or None when there is nothing to do."""
    s = load(lane); last = {r["id"]: r for r in led}; byid = {p["id"]: p for p in plan}; X = lane / "plan" / "evolve_exam.json"
    def put(half, J): (lane / "queue" / f"evolve_{s['n']:03d}_{half}.json").write_text(json.dumps(J, ensure_ascii=False), encoding="utf-8"); s["half"] = half; save(lane, s); return f"wrote {len(J)} jobs so that FU can test itself: {half}"
    if s["rest"] and s["rest"] == tag: return None
    if s["rest"]: s.update(rest="", half="", uses=0)                                     # the books have changed, so there is a new test to be had
    exam = json.loads(X.read_text(encoding="utf-8")) if X.exists() else None
    if s["half"] not in ("", "items") and (not exam or sha(exam) != s["exam"]): s.update(half="", now=s["now"]); s["rounds"].append({"n": s["n"], "ended": time.strftime("%Y-%m-%dT%H:%M:%S"), "kept": False, "why": "the test had been changed by somebody, so this round does not count"})
    def ask(half, text, part): return put(half, [look(f"evolve-{s['n']:03d}-{half}-{e['id']}", "evolve", text, e["q"], e["text"]) for e in exam[part]])
    def score(half, part): return marks([(f"evolve-{s['n']:03d}-{half}-{e['id']}", e["want"]) for e in exam[part]], last)
    def end(kept, why): s["rounds"].append({"n": s["n"], "ended": time.strftime("%Y-%m-%dT%H:%M:%S"), "kept": kept, "why": why, "tried": s.pop("try", ""), "of": len(exam["practice"]), **{k: s[k] for k in ("p0", "p1", "l0", "l1") if k in s}}); [s.pop(k, None) for k in ("p1", "l1")]
    def challenge():
        s["n"] += 1; wrong = "\n\n".join(f"The model said '{'no' if e['want'] == 'yes' else 'yes'}', and the right answer was '{e['want']}'.\nQUESTION: {e['q']}\nPASSAGE: {e['text'][:700]}" for e in [e for e in exam["practice"] if e["id"] in s["wrong"]][s["n"] % 3::3][:4])
        return put("challenge", [{"id": f"evolve-{s['n']:03d}-new", "group": "evolve", "kind": "draft", "priority": 1, "workers": [[P, G][s["n"] % 2]], "judges": [Q], "max_words": 100, "task": WRITE, "source": f"INSTRUCTION:\n{s['now']}\n\nMISTAKES:\n{wrong}", "rubric": "A clear instruction under 90 words that asks for 'yes' or 'no' and mentions none of the particular questions."}])
    def onward(): 
        tired = len(s["rounds"]) >= TIRED and not any(r["kept"] for r in s["rounds"][-TIRED:]) and s["rounds"][-TIRED]["n"] > s.get("since", 0)
        if tired or s["uses"] >= LOCKED_USES or not s["wrong"]: s.update(rest=tag or "now", half="", since=s["n"]); save(lane, s); return None
        return challenge()
    if s["half"] == "":
        s["n"] += 1; pick = [p for p in plan if len(p["text"].split()) >= 80]; random.Random(sha([tag, s["n"]])).shuffle(pick); s["pool"] = [p["id"] for p in pick[:80]]
        if len(pick) < 8: return None
        return put("items", [{"id": f"evolve-{s['n']:03d}-q-{m}", "group": "evolve", "kind": "draft", "priority": 1, "workers": [G], "judges": [P], "max_words": 30, "task": ITEM, "source": byid[m]["text"][:3000], "rubric": "One question under 25 words that the passage clearly answers and that makes sense alone."} for m in s["pool"]])
    if s["half"] == "items":
        E = []
        for m in s.pop("pool"):
            r = last.get(f"evolve-{s['n']:03d}-q-{m}"); q = answer(lane, r).splitlines()[0].strip() if r and r["status"] == "pass" and answer(lane, r) else ""
            other = [p for p in near(q, plan, byid[m]["book"], 9) if p["id"] != m][3:4] if q and m in byid else []      # about the same things, but not the very nearest, which may well answer it too
            if other: k = len(E) // 2; E += [{"id": f"{k}y", "q": q, "text": byid[m]["text"], "want": "yes"}, {"id": f"{k}n", "q": q, "text": other[0]["text"], "want": "no"}]
        half = len(E) // 4 * 2; exam = {"practice": E[:half], "locked": E[half:]}
        if half < 2: s.update(rest=tag or "now", half=""); save(lane, s); return None
        X.write_text(json.dumps(exam, ensure_ascii=False), encoding="utf-8"); s["exam"] = sha(exam); s["uses"] = 0
        J = [look(f"evolve-{s['n']:03d}-base-{part[0]}{e['id']}", "evolve", s["now"], e["q"], e["text"]) for part in exam for e in exam[part]]; return put("base", J)
    if s["half"] == "base":
        for part, k in (("practice", "p0"), ("locked", "l0")):
            s[k], bad = marks([(f"evolve-{s['n']:03d}-base-{part[0]}{e['id']}", e["want"]) for e in exam[part]], last)
            if part == "practice": s["wrong"] = [i.split("-base-p")[1] for i, _ in bad]
        return onward()
    if s["half"] == "challenge":
        r = last.get(f"evolve-{s['n']:03d}-new"); t = " ".join(answer(lane, r).split()) if r else ""; low = t.lower()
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
