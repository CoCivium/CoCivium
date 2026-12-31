"""The swap test. When one pattern is used for many subjects, most of the writing may be the same words with the name changed.
    python fu_swap.py FOLDER PREFIX...      reads PREFIX*.md, prints how much each says that no other one says
A phrase is five words running. It is common if at least a third of the group use it (and at least three). No model is asked: this only counts."""
import re, sys
from pathlib import Path

def words(t, name=""):
    t = re.sub(r"^#.*$|^\[LOCAL MODEL.*$", "", t, flags=re.M).lower()
    for n in re.findall(r"[a-z]{4,}", name.lower()): t = t.replace(n, "x")
    return re.findall(r"[a-z']+", t)

def swap(docs, n=5):
    """{name: text} -> {name: (share of its phrases that are common, its first common phrase)}"""
    g = {k: [" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))] for k, w in ((k, words(t, k)) for k, t in docs.items())}
    need = max(3, -(-len(docs) // 3)); seen = {}
    for v in g.values():
        for p in set(v): seen[p] = seen.get(p, 0) + 1
    return {k: (sum(seen[p] >= need for p in v) / len(v) if v else 0.0, next((p for p in v if seen[p] >= need), "")) for k, v in g.items()}

if __name__ == "__main__":
    d = Path(sys.argv[1])
    for pre in sys.argv[2:]:
        docs = {f.name[len(pre):].split(".")[0]: f.read_text(encoding="utf-8") for f in sorted(d.glob(pre + "*.md"))}; r = swap(docs)
        hit = sum(bool(p) for _, p in r.values()); print(f"{pre}: {len(docs)} pieces. {hit} share wording with at least a third of the others.")
        for k, (s, p) in sorted(r.items(), key=lambda x: -x[1][0]): print(f"  {s:4.0%} copied  {k}" + (f'   "{p} ..."' if p else ""))
