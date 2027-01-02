"""Find or go: one place to look through everything that is yours, whichever AI it was said to. Words only, no AI, and nothing leaves this computer.
It looks at the wall itself, and in the folders named in wall/pages.txt: pages, and chats that you've brought home.
And it packs one paragraph to take to another AI. You see all of it first, you copy it yourself, and you bring the answer back yourself."""
import re, time
from pathlib import Path
import echo
plain = lambda s: " ".join(s.split())


class Find:
    def __init__(self, near): self.near, self.kept, self.at = near, {}, 0

    def files(self):          # read again only what has changed
        if time.time() - self.at > 60 or not self.kept:
            new = {}
            for d in self.near.folders():
                for f in d.rglob("*"):
                    if f.suffix not in (".md", ".txt") or not f.is_file() or (z := f.stat()).st_size > 2_000_000: continue
                    k, old = str(f), self.kept.get(str(f))
                    if old and old[0] == z.st_mtime: new[k] = old; continue
                    t = f.read_text(encoding="utf-8", errors="replace"); new[k] = (z.st_mtime, *echo.about(t, f), t, t.lower())
            self.kept, self.at = new, time.time()
        return self.kept

    def look(self, q, strokes, marks, most=12):
        W = [w for w in re.findall(r"[\w'’-]+", q.lower()) if len(w) > 1][:8]
        if not W: return []
        R = [re.compile(r"(?<!\w)" + re.escape(w)) for w in W]; has = lambda t: all(x.search(t) for x in R); out = []; beside = {}
        for m in marks: beside.setdefault(m["stroke"], []).append(m["text"])
        for s in strokes:
            t = s["text"] + "\n" + "\n".join(beside.get(s["id"], [])); low = t.lower()
            if s["text"].strip() and has(low): out.append((3 + sum(w in s["text"].lower() for w in W), s.get("t", 0), {"kind": "wall", "id": s["id"], "title": plain(s["text"])[:90], "day": time.strftime("%d %B %Y", time.localtime(s.get("t", 0))).lstrip("0"), "bit": bit(t, W)}))
        for f, (mt, title, day, text, low) in self.files().items():
            if has(low): out.append((sum(3 * bool(x.search(title.lower())) + min(len(x.findall(low)), 5) / 5 for x in R), mt, {"kind": "page", "page": f, "title": title, "day": day, "bit": bit(text, W), "link": echo.link(Path(f))}))
        return [x for *_, x in sorted(out, key=lambda x: (-x[0], -x[1]))[:most]]

    def page(self, f):          # only a page that it already knows, never any other file
        x = self.files().get(f); return {"title": x[1], "day": x[2], "text": x[3]} if x else None


def bit(text, W):
    low = text.lower(); m = re.search(r"(?<!\w)" + re.escape(W[0]), low); i = max(0, (m.start() if m else 0) - 60); return ("… " if i else "") + plain(text[i:i + 190]) + " …"


def pack(strokes, marks, sid, more):
    """One paragraph to take along, and three before it only if the person asks. Nothing that was heavy, ever, unless it is the paragraph itself."""
    i = next(i for i, s in enumerate(strokes) if s["id"] == sid); s = strokes[i]
    before = [x["text"].strip() for x in strokes[:i] if x["text"].strip() and not x.get("care")][-3:] if more else []
    notes = [f"- {m.get('from') or m['who']}: {plain(m['text'])[:600]}" for m in marks if m["stroke"] == sid] if more else []
    return ("Earlier I wrote:\n\n" + "\n\n".join(before) + "\n\n---\n\n" if before else "") + s["text"].strip() + ("\n\n---\n\nOthers have said:\n" + "\n".join(notes) if notes else "") + "\n\n---\n\nPlease answer in plain words. Tell me where I'm wrong, and what you don't know."
