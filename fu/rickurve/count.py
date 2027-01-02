"""Count our master list at every saved version.   python count.py [repo folder]   The rules are in README.md, and were written first."""
import re, subprocess, sys
LIST = "docs/Handoffs/MASTER_LIST_R0.md"; ITEM = re.compile(r"^\s*(?:~~)?(\d+)\.\s+(.*)$"); LEFT = re.compile(r"\b(NEXT|NEEDS|WAITING|HOLD|TODO)\b|\b[Ii]n part\b")


def count(text):
    """(asked for, feels done, is done)"""
    items, now = {}, None
    for l in text.splitlines():
        m = ITEM.match(l)
        if m: now = int(m[1]); items[now] = l
        elif l.startswith("#") or not l.strip(): now = None
        elif now: items[now] += " " + l          # an item can run on
    felt = [t for t in items.values() if re.search(r"\bDONE\b", t) or re.match(r"^\s*(~~|\d+\.\s+~~)", t)]
    return len(items), len(felt), sum(not LEFT.search(t) for t in felt)


def history(repo="."):
    git = lambda *a: subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return [(d, *count(git("show", f"{h}:{LIST}"))) for h, d in (l.split(" ", 1) for l in git("log", "--reverse", "--format=%h %ad", "--date=format:%Y-%m-%d %H:%M", "--", LIST).splitlines())]


def days(H): return [(d, *v) for d, v in {h[0][:10]: h[1:] for h in H}.items()]


if __name__ == "__main__":
    H = history(*sys.argv[1:2]); print(len(H), "versions\n\nday          asked  feels  is    feels%  is%   gap")
    for d, s, f, r in days(H): print(f"{d}  {s:5}  {f:5}  {r:4}  {100*f/s:5.0f}  {100*r/s:4.0f}  {100*(f-r)/s:4.0f}")
