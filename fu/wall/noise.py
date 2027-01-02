"""What to do with letters that mean nothing.
On 1 January 2027 rick typed "sadkljgfn asdlkjfnhasdf;kjasdhfgk; jasdgb" to see what would happen. An AI told him that the wall listens to what he means. It doesn't, and it sounded wise. He then said that what isn't understood should be a spark for guessing. So: FU says plainly that it can't read it, and uses the letters as dice. They land on two things that he wrote earlier, and it asks one "what if". No AI is needed, and the same letters always land in the same place.
Chance has long been used this way: Edward de Bono's random word, the Oblique Strategies cards of Brian Eno and Peter Schmidt, and the cut-up poems of Tristan Tzara."""
import hashlib, re
RUN = re.compile(r"[bcdfghjklmnpqrstvwxz]{4,}", re.I)
REAL = set("rhythm rhythms strength strengths length lengths twelfth twelfths".split())
IFS = ["What if they were the same thing?", "What if one of them answers the other?", "What do they both leave out?", "What if you could keep only one?", "What would have to be true for both to be right?"]


def junk(word):
    w = word.strip(".,!?\"'()"); k = re.sub(r"[^a-z]", "", w.lower())
    if len(k) < 5 or k in REAL or "://" in w or "@" in w or any(ord(c) > 127 for c in w): return False
    return bool(re.search(r"[a-z][;\[\]\\][a-z]", w, re.I)) or bool(RUN.search(k)) and sum(c in "aeiouy" for c in k) / len(k) < .25


def noise(text):
    w = [x for x in text.split() if re.search(r"\w", x)]; n = sum(junk(x) for x in w)
    return n >= 2 and n / len(w) >= .5


def clip(t, n=12): w = t.split(); return " ".join(w[:n]).strip(" .,;:") + ("\u2026" if len(w) > n else "")


def dice(text, earlier):
    pool = sorted({x.strip() for x in earlier if len(x.split()) >= 6 and not noise(x)}); h = int(hashlib.sha256(text.encode()).hexdigest(), 16)
    if len(pool) < 2: return "I can't read that, and I won't pretend to. If it was a test, everything works."
    a = pool.pop(h % len(pool)); b = pool[(h >> 64) % len(pool)]
    return f"I can't read that, so I'll use it as dice. It landed on two things you wrote: \u201c{clip(a)}\u201d and \u201c{clip(b)}\u201d. {IFS[(h >> 128) % len(IFS)]}"


# An AI that says what the wall hears, wants or notices is making it up
BOAST = re.compile(r"\b(the|this|that|a|your) (\w+ )?(wall|background|haze|cloud)\b(?! (of|in|at|by|and) )[^.?!]{0,60}\b(listen|care|hear|feel|notice|know|want|wait|dream|remember|forget|reflect|understand|watch|breathe|breath|match|hide|mind|judge|tr(y|ies|ying))(s|es|ing)?\b", re.I)


def boasts(answer): return bool(BOAST.search(answer.replace("\u2019", "'")))


# "Does this wall listen to me?" deserves the truth, and always the same one
ASKED = re.compile(r"\b(does|do|is|are|can|will) (this|the|your|you,? the) (wall|background|haze)\b[^.!]{0,40}\b(listen\w*|hear\w*|alive|watch\w*|understand\w*|know\w*|feel\w*|see|care\w*|conscious|thinking)\b[^.!]{0,30}\?", re.I)
PLAINLY = "No. It's a page on this computer. It saves what you type, and when you pause, an AI on this computer reads it and writes beside it. It can't hear you unless you press talk. The haze follows the beat of your typing, never the words."
