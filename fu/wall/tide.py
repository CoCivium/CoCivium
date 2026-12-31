"""The tide (CoTideReview): twice a month, at new and full moon, a person looks at a few pieces of work that no person has seen.
The person judges first, and only then sees what the machines thought. Agreeing with everything is not a pass: it is a sign that nobody looked."""
import hashlib, json, math, os, time

OPEN = 4 * 86400; SAY = ("yes", "no", "unsure")


def moon(h):
    """Time of the h-th half-month since the year 2000: even is new, odd is full. After Meeus, main terms only: right to within about half an hour."""
    k = h / 2; T = k / 1236.85; r = math.radians; M, m, F = r(2.5534 + 29.10535670 * k), r(201.5643 + 385.81693528 * k), r(160.7108 + 390.67050284 * k); full = h % 2
    J = 2451550.09766 + 29.530588861 * k + .00015437 * T * T - (.40614 if full else .4072) * math.sin(m) + (.17302 if full else .17241) * math.sin(M) + .0161 * math.sin(2 * m) + .0104 * math.sin(2 * F) + .0074 * math.sin(m - M)
    return (J - 2440587.5) * 86400


def when(now):
    """The tide that is in, or the next one: (number, start of its day, is it in?)"""
    h = int((now - 947182440) / (29.530588861 * 43200)) - 2
    while True:
        t = time.localtime(moon(h)); a = time.mktime((t.tm_year, t.tm_mon, t.tm_mday, 0, 0, 0, 0, 0, -1))
        if now < a + OPEN: return h, a, now >= a
        h += 1


def sheet(waves, h, used=()):
    """Three pieces the machines kept and two they threw out, in an order that gives nothing away."""
    key = lambda i: hashlib.sha256(f"{h}|{i['q']}".encode()).hexdigest(); A = sorted((i for w in waves for i in w["items"] if not i.get("trap") and i.get("answer")), key=key); A = [a for a in A if key({"q": a["q"]}) and hashlib.sha256(a["q"].encode()).hexdigest()[:12] not in used]
    P = [a for a in A if a["good"]][:3] + [a for a in A if not a["good"]][:2]
    return [{"id": hashlib.sha256(a["q"].encode()).hexdigest()[:12], "q": a["q"], "book": a["book"], "answer": a["answer"], "good": bool(a["good"])} for a in sorted(P, key=lambda i: key({"q": i["q"] + "order"}))]


class Tide:
    def __init__(self, root): self.f = root / "wall" / "tides.json"; self.d = json.loads(self.f.read_text(encoding="utf-8")) if self.f.exists() else {}
    def save(self): t = self.f.with_suffix(".tmp"); t.write_text(json.dumps(self.d, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, self.f)

    def look(self, waves, now=None):
        h, a, isin = when(now or time.time()); k = str(h); day = f"{time.localtime(a).tm_mday} {time.strftime('%B', time.localtime(a))}"; out = {"moon": "full" if h % 2 else "new", "day": day, "in": isin, "items": [], "done": False, "kept": sum(all(i.get("say") for i in t["items"]) for t in self.d.values() if t["items"])}
        if not isin: return out
        if k not in self.d: self.d[k] = {"day": day, "items": sheet(waves, h, {i["id"] for t in self.d.values() for i in t["items"]}), "wrong": ""}; self.save()
        T = self.d[k]; done = bool(T["items"]) and all(i.get("say") for i in T["items"]); out.update(done=done, wrong=T["wrong"], items=[{**{x: i.get(x, "") for x in ("id", "q", "book", "answer", "say")}, **({"good": i["good"]} if done else {})} for i in T["items"]])      # the machines' verdict stays hidden until the person has finished
        return out

    def say(self, b, now=None):
        h, _, isin = when(now or time.time()); T = self.d.get(str(h))
        if not isin or not T: return
        if "wrong" in b: T["wrong"] = " ".join(str(b["wrong"]).split())[:600]
        else:
            if b["say"] not in SAY or all(i.get("say") for i in T["items"]): return                       # no changing your mind once the answers are showing
            next(i for i in T["items"] if i["id"] == b["id"])["say"] = b["say"]
        self.save()
