"""What have we already thought about this?   python fu_priors.py PAGE.md [more pages]   [--root docs] [--n 5]
Before a page goes out, this lists the older pages that are closest to it and that it doesn't mention. Then the writer links them, or says why not.
No AI and no network: it compares words, and rare words count for more. So it also works on a private folder of old chats, and nothing leaves the computer.
Made on 1 January 2027, when Claude wrote a page called CoTime without opening the folder called CoTime."""
import argparse, math, re, sys
from collections import Counter
from pathlib import Path
LISTS = re.compile(r"(MASTER_LIST|PUBLICATIONS|NOW|TRUST_LEDGER|OUR_GUESSES|README|CONTENTS|INDEX|census|glossar)", re.I)          # lists mention everything, so they are close to everything
COMMON = set("the and that this with from for are was were not but you your our their they them then than what when which who how why can could would should will has have had one two into about there here its it's out all any more most other only also just been being some such these those very because while where whether each both does did done make made may might much many must new old say says said see way".split())


def words(t):
    t = re.sub(r"```.*?```|https?://\S+|\]\([^)]*\)|<[^>]+>", " ", t, flags=re.S); return [w.lower().strip("'") for w in re.findall(r"[A-Za-z][A-Za-z'\u2019+-]{2,}", t) if w.lower() not in COMMON and "'" not in w and "\u2019" not in w]


class Shelf:
    def __init__(self, files, root):
        self.root = Path(root).resolve(); self.text = {}
        for f in files:
            try: self.text[f.resolve()] = f.read_text(encoding="utf-8", errors="replace")
            except OSError: pass
        self.cowords = {w.lower() for t in self.text.values() for w in re.findall(r"\bCo[A-Z][A-Za-z]+", t)}
        count = {f: self.subject(f, t) for f, t in self.text.items()}; seen = Counter(w for c in count.values() for w in c); n = len(count)
        self.idf = {w: math.log(n / k) for w, k in seen.items() if k > 1}; self.vec = {f: self.weigh(c) for f, c in count.items()}

    def subject(self, f, t):
        """What a page is about shows in its name, its folder, its headings, what it puts in bold, and our own Co-words. How it's written doesn't count."""
        names = re.sub(r"_|R\d+|\d{6,}", " ", f.stem) + " " + (f.parent.name if f.parent != self.root else ""); heads = " ".join(re.findall(r"^#+ (.*)$", t, re.M)) + " " + " ".join(re.findall(r"\*\*(.+?)\*\*", t))
        c = Counter(words(t))
        for w in words(names): c[w] += 12
        for w in words(heads): c[w] += 3
        return c

    def weigh(self, c):
        v = {w: (1 + math.log(k)) * self.idf.get(w, 0) * (2 if re.match(r"co[a-z]{3,}\+?$", w) and w in self.cowords else 1) for w, k in c.items()}; v = dict(sorted(v.items(), key=lambda x: -x[1])[:60]); s = math.sqrt(sum(x * x for x in v.values())) or 1; return {w: x / s for w, x in v.items()}

    def near(self, page):
        page = Path(page).resolve(); a = self.vec[page]; out = []
        for f, b in self.vec.items():
            if f == page or LISTS.search(f.name): continue
            both = {w: a[w] * b[w] for w in a.keys() & b.keys()}; out.append((sum(both.values()), f, sorted(both, key=both.get, reverse=True)[:5]))
        return sorted(out, key=lambda x: -x[0])

    def mentions(self, page, other): return Path(other).name in self.text[Path(page).resolve()] or Path(other).parent.name + ")" in self.text[Path(page).resolve()]

    def dropped(self, page, n=5): return [x for x in self.near(page)[:n * 2] if not self.mentions(page, x[1])][:n]


def shelf(root): root = Path(root); return Shelf([f for f in root.rglob("*") if f.suffix in (".md", ".txt") and f.is_file()], root)


def how_good(s, n=5):
    """Where writers did link an older page of ours, would this have shown it to them among the first n? And would the same number of pages picked blindly?"""
    hit = all_ = 0
    for p in s.vec:
        if LISTS.search(p.name): continue
        linked = {q for q in s.vec if q != p and not LISTS.search(q.name) and f"{q.name}" in s.text[p]}
        if linked: top = {f for _, f, _ in s.near(p)[:n]}; hit += len(linked & top); all_ += len(linked)
    return hit, all_, n / max(1, len(s.vec) - 1)


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("pages", nargs="*"); a.add_argument("--root", default="docs"); a.add_argument("--n", type=int, default=5); a.add_argument("--how-good", action="store_true"); a = a.parse_args(); s = shelf(a.root)
    if a.how_good: h, t, b = how_good(s, a.n); print(f"{h} of {t} links between our pages would have been among the first {a.n}: {h/max(1,t):.0%}. Picked blindly: {b:.0%}.")
    for p in a.pages:
        print(f"\n{p}\n  Older pages that it doesn't mention:")
        for score, f, why in s.dropped(p, a.n): print(f"  {score:.2f}  {f.relative_to(s.root)}   ({', '.join(why)})")
