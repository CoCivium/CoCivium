"""What changed since a page last looked, so that the whole wall isn't sent at every look. With years of notes that was millions of letters, up to twice a second.
A page says which version it has: /state?since=... It gets back only the paragraphs that are new or different, each with its own marks. Without "since", it gets everything, as before."""
import uuid


class News:
    def __init__(self): self.name, self.n, self.start, self.order, self.had, self.when = uuid.uuid4().hex[:8], 0, 0, [], {}, {}

    def look(self, d, near, since=""):
        """Compare the wall with a copy of how it was. Nobody has to remember to say that they changed something."""
        by, n, order = {}, self.n + 1, [s["id"] for s in d["strokes"]]
        for m in d["marks"]: by.setdefault(m["stroke"], []).append(m)
        if [i for i in order if i in self.had] != self.order: self.start = self.n = n; self.had = {i: self.had[i] for i in order if i in self.had}         # something was taken away or moved: every page starts again
        self.order = order
        for s in d["strokes"]:
            now = (s, by.get(s["id"], []), near.get(s["id"]))
            if self.had.get(s["id"]) != now: self.had[s["id"]] = (dict(s), [dict(m) for m in now[1]], now[2] and dict(now[2])); self.when[s["id"]] = self.n = n
        v = f"{self.name}-{self.n}"; name, _, k = since.partition("-")
        if name != self.name or not k.isdecimal() or not self.start <= int(k) <= self.n: return {**d, "near": near, "v": v}
        return {"v": v, "since": since, "news": [{"s": s, "marks": by.get(s["id"], []), "near": near.get(s["id"]), "after": order[i - 1] if i else None} for i, s in enumerate(d["strokes"]) if self.when[s["id"]] > int(k)]}
