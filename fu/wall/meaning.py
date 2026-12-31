"""What each choice in the garden means. A short phrase leaves too much room: one of the AI voters read "A stranger installs it, uses it, and leaves with everything" as a warning about thieves.
So every choice says three things beside its name: what KIND of thing it is, what it means in one plain line, and how far it is today. The shape of the plant shows the kind, so it can be seen before it is read.
Choices that people add get a guess from a local model, marked as a guess, until somebody says yes or puts it right. The person's own words are never changed."""
import hashlib, json, os, time
from pathlib import Path
KINDS = {"make": "Something to make", "test": "A test to pass", "keep": "Something to keep up", "be": "A way to be"}
STATE = {"works": "Works today. A petal means: make it better.", "partly": "Partly there.", "not": "Not yet."}
KNOWN = {      # words: kind, meaning, state, is it a guess about what a person meant?
    "Works day and night by itself": ("keep", "It finds its own next job and carries on, with nobody telling it to.", "works", 0),
    "Keeps its own clock": ("keep", "It says how long a job will take, then checks how wrong it was.", "partly", 0),
    "Finds the questions our books do not answer": ("keep", "It reads our books and lists what a reader would still want to know.", "works", 0),
    "A wall you can write on": ("make", "One place to say anything, and get an answer in seconds.", "works", 0),
    "Ten careful waves without a slip": ("test", "Ten rounds of answers in a row, with no made-up answer to a trick question.", "partly", 0),
    "One useful job with the internet cable out": ("test", "Pull the plug on the internet. It still does something that you are glad of.", "not", 0),
    "Starts again on a second machine": ("test", "Move it to another computer. It carries on, and remembers.", "not", 0),
    "CoChat knows what FU is": ("make", "Ask FU's other window who it is, and it gives a true answer.", "not", 0),
    "Its memory switched back on, safely": ("make", "It remembers you from week to week, and you can see and delete what it keeps.", "not", 0),
    "A stranger installs it, uses it, and leaves with everything": ("test", "Somebody we never met sets it up without help. If they stop, all their own data goes with them.", "not", 0),
    "CoCivia's voice": ("make", "The voice you chose reads a mark on the wall aloud, when you ask it to.", "partly", 0),
    "CoGaurdian/CoGaurd, typically for kids and non tech users": ("make", "A guard that keeps children, and people who dislike computers, out of trouble.", "not", 1),
    "Continuity, ever running and federated and scaling and ever evolving, globally": ("keep", "Many FUs, in many homes, that help each other and never all stop at once.", "not", 1)}
ASK = ("A person added a wish to the list of what FU, a small home-made AI helper, should do next. Say what kind of wish it is, and what it most likely means.\n"
       "kind: make = a thing that can be finished. test = something with a clear pass or fail. keep = something that goes on for ever. be = a quality, such as fun or safe.\n"
       "meaning: one plain sentence, 8 to 20 words, saying what somebody would SEE if it were true. No praise. If the wish holds many wishes, name the one they share.")
FORM = {"type": "object", "required": ["kind", "meaning"], "properties": {"kind": {"type": "string", "enum": list(KINDS)}, "meaning": {"type": "string"}}}


class Meaning:
    def __init__(self, root): self.f = Path(root) / "wall" / "meanings.json"

    def load(self):
        try: return json.loads(self.f.read_text(encoding="utf-8"))
        except (OSError, ValueError): return {}

    def of(self, text, own=None):
        own = self.load() if own is None else own; m = own.get(text)
        if m: return {"kind": m["kind"], "means": m["means"], "state": m.get("state", "not"), "guess": m.get("by") != "you"}
        if text in KNOWN: k, w, s, g = KNOWN[text]; return {"kind": k, "means": w, "state": s, "guess": bool(g)}
        return {"kind": "", "means": "", "state": "", "guess": False}

    def keep(self, d): t = self.f.with_suffix(".tmp"); t.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, self.f)

    def say(self, text, means=None):          # a person says yes to a guess, or puts it right
        own = self.load(); now = self.of(text, own); w = " ".join(str(means if means is not None else now["means"]).split())[:200]
        if w: own[text] = {"kind": now["kind"] or "make", "means": w, "state": now["state"] or "not", "by": "you", "t": time.strftime("%Y-%m-%d")}; self.keep(own)

    def guess(self, texts, ask, model):          # one at a time, when FU has a quiet moment
        own = self.load(); x = next((t for t in texts if not self.of(t, own)["means"]), None)
        if not x: return False
        try: a = ask(model, ASK, "THE WISH:\n" + x[:600], FORM); k, w = a["kind"], " ".join(str(a["meaning"]).split())[:200]
        except Exception: return False
        if k in KINDS and w: own[x] = {"kind": k, "means": w, "state": "not", "by": model, "t": time.strftime("%Y-%m-%d")}; self.keep(own); return True
        return False

    def sign(self, texts): own = self.load(); return hashlib.sha256("|".join(self.of(t, own)["means"] for t in texts).encode()).hexdigest()[:8]
