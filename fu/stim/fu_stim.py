"""FU's nudge (CoStim). FU never sleeps but judges poorly. Larger minds judge better but sleep until something wakes them.
So FU leaves ONE note, with a reason, in a private shared folder. Whoever wakes reads the note, answers beside it, and FU brings the answer home.

  py fu_stim.py <CoPIA folder> <a clone of the private shared repository, used by nothing else> [--look]

Rules: no reason, no note. One open note at a time, and one new note a day, however much there is to say. From the lists on FU's page, only
lines in the list a person made for this (its name starts with ASK), and from the wall only paragraphs a person sent, ever leave the PC. An answer is a file to read: nothing in it is ever run."""
import hashlib, json, subprocess, sys, time
from pathlib import Path

ASK, MANY, FROM = "Ask a bigger AI", 12, 13 * 60 + 15          # the note goes after 13:15, so that it holds the whole morning, and the sleeper wakes at 13:43


def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError): return d


def key(t): return hashlib.sha256(t.encode()).hexdigest()[:12]


def drafts(P):
    return [{"id": key(i["q"] + i["answer"]), "book": i["book"], "q": i["q"], "answer": i["answer"]} for w in load(P / "lane" / "plan" / "waves.json", {}).get("waves", []) for i in w["items"] if i.get("good") and not i.get("trap") and i.get("answer")]


def reasons(P, seen, now):
    """What is worth waking somebody for. Facts only, each with the place it came from."""
    asks = [{"id": i["id"], "text": i["text"]} for l in load(P / "wall" / "lists.json", []) if l["name"].startswith(ASK) for i in l["items"] if not i["done"] and i["id"] not in seen]
    asks += [{"id": s["id"], "text": s["text"]} for s in load(P / "wall" / "wall.json", {}).get("strokes", []) if s.get("go") and s["text"].strip() and s["id"] not in seen]          # paragraphs a person sent from the wall
    new = [d for d in drafts(P) if d["id"] not in seen]; h = load(P / "fu_sched" / "health_v2.json", {}); bad = [f"{c['name']}: {c['detail']}" for c in h.get("checks", []) if c.get("ok") is False]
    if now - h.get("observed_epoch", 0) > 3600: bad.append("Health: nothing has been checked for over an hour")
    ill = "ill:" + key("|".join(b.split(":")[0] for b in bad)) + time.strftime(":%Y-%m-%d", time.localtime(now))
    R = []
    if asks: R.append(f"a person has asked {len(asks)} thing(s)")
    if bad and ill not in seen: R.append(f"{len(bad)} part(s) of FU are not well")
    if len(new) >= MANY: R.append(f"{len(new)} drafts have not been judged")
    return R, asks, bad, new[:24], ill


def note(n, R, asks, bad, new, when):
    """The same headings every time: a sleeper can only start again from facts that are written down."""
    L = [f"# Nudge {n}", "", f"Written by a program on X2, {when}. **Why:** {'; '.join(R)}.", "", "This is a list of facts and requests, not orders. Whoever reads it keeps their own rules and their own judgement.", ""]
    L += ["## What a person asked", ""] + (sum([[f"### `{a['id']}`", "", a["text"], ""] for a in asks], []) or ["Nothing new."]) + ["", "## What is not well", ""] + ([f"- {b}" for b in bad] or ["Nothing."])
    L += ["", "## Drafts to judge", ""] + (["Written and passed by small local models, which are easily pleased. For each: *true and useful*, *true but the book does not say*, or *wrong*, with one line why.", ""] if new else ["None this time."])
    for d in new: L += [f"### `{d['id']}` {d['book']}", "", f"**{d['q']}**", "", d["answer"], ""]
    return "\n".join(L + ["", "## How to answer", "", f"Put one file at `stim/answers/{n}.md`. Start each answer to a person with its own line, ### and the same id in backticks, so that it lands beside their words. Say what was done, **what was not done or not checked**, and what comes next. Then FU may write again.", ""])


def git(C, *a): return subprocess.run(["git", "-C", str(C), *a], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90)


def main(P, C, look=False, now=None):
    now = now or time.time(); S = P / "stim"; S.mkdir(exist_ok=True); f = S / "state.json"; s = load(f, {"seen": [], "open": "", "last": "", "n": 0}); said = []
    if git(C, "pull", "-q", "--ff-only").returncode: return "stim: could not reach the shared folder"
    save = lambda: f.write_text(json.dumps(s, indent=1), encoding="utf-8")
    if s["open"]:
        a = C / "stim" / "answers" / f"{s['open']}.md"
        if not a.exists(): return f"stim: note {s['open']} is waiting for an answer"
        if look: return f"stim: would bring home the answer to {s['open']}"
        (S / "answers").mkdir(exist_ok=True); (S / "answers" / a.name).write_bytes(a.read_bytes()); said.append(f"an answer came back to note {s['open']}"); s["open"] = ""; save()
    day = time.strftime("%Y-%m-%d", time.localtime(now)); R, asks, bad, new, ill = reasons(P, set(s["seen"]), now)
    if not R or s["last"] == day: return "stim: " + ("; ".join(said) or ("nothing worth waking anybody for" if not R else "one note a day is enough"))
    at = time.localtime(now)
    if at.tm_hour * 60 + at.tm_min < FROM: return "stim: " + "; ".join(said + ["the note goes after 13:15"])
    n = f"{day}-{s['n'] + 1}"; t = note(n, R, asks, bad, new, time.strftime("%d %B %Y, %H:%M", time.localtime(now)))
    if look: return f"stim: would write note {n}: " + "; ".join(R)
    (C / "stim" / "notes").mkdir(parents=True, exist_ok=True); (C / "stim" / "answers").mkdir(exist_ok=True); p = C / "stim" / "notes" / f"{n}.md"; p.write_text(t, encoding="utf-8")
    git(C, "add", "--", f"stim/notes/{n}.md"); git(C, "-c", "user.name=FU", "-c", "user.email=noreply@cocivium.org", "commit", "-qm", f"Nudge {n}")
    if git(C, "push", "-q").returncode: git(C, "reset", "-q", "--hard", "@{u}"); return "stim: could not leave the note; will try again"
    s.update(open=n, last=day, n=s["n"] + 1, seen=(s["seen"] + [a["id"] for a in asks] + [d["id"] for d in new] + ([ill] if bad else []))[-4000:]); save()
    return "stim: " + "; ".join(said + [f"left note {n}, because " + " and ".join(R)])


if __name__ == "__main__": print(main(Path(sys.argv[1]), Path(sys.argv[2]), "--look" in sys.argv))
