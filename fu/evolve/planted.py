"""Can FU's own minds find a fault in FU's own code? One small fault is planted in each of 30 pieces, and 30 pieces are left sound. They must name the line.
    python planted.py <code folder> <unused> <queue file>"""
import ast, json, random, re, sys, time, urllib.request
from pathlib import Path
rng = random.Random(20270101); C = Path(sys.argv[1]); END = time.time() + 60 * float(sys.argv[2])
SW = [(" < ", " >= "), (" > ", " <= "), (" == ", " != "), (" and ", " or "), (" not in ", " in "), (" + 1", " - 1"), (" is None", " is not None"), ("max(", "min("), ("return True", "return False"), (" - ", " + ")]
P = []
for f in sorted(C.glob("*.py")):
    if f.name.startswith("test_"): continue
    src = f.read_text(encoding="utf-8-sig"); L = src.splitlines()
    for n in ast.walk(ast.parse(src)):
        if isinstance(n, ast.FunctionDef) and 4 <= n.end_lineno - n.lineno <= 30 and max(map(len, L[n.lineno - 1:n.end_lineno])) < 240: P.append((f.name, n.name, L[n.lineno - 1:n.end_lineno]))
rng.shuffle(P); T = []
for f, name, L in P:
    if sum(t["want"] > 0 for t in T) >= 30: break
    o = [(i, a, b) for i, l in enumerate(L) for a, b in SW if a in l and not l.strip().startswith(("#", '"'))]
    if not o: continue
    i, a, b = rng.choice(o); M = list(L); M[i] = M[i].replace(a, b, 1); T += [{"f": f, "name": name, "L": M, "want": i + 1, "was": L[i]}, {"f": f, "name": name, "L": L, "want": 0}]
J = []
for k, t in enumerate(T):
    for m in ("qwen3:14b", "phi4:14b", "gemma3:12b"):
        J.append({"id": f"planted-{k:03d}-{m.split(':')[0]}-w{t['want']}", "group": "planted", "kind": "vote", "priority": 1, "voters": [m], "options": ["sound"] + [str(i) for i in range(1, len(t["L"]) + 1)],
                  "task": "Here is one Python function from a working program. It may have had ONE small fault planted in it, on one line, or it may be sound. About half are sound. Think about what the function is for. Answer 'sound', or the number of the faulty line.", "source": "\n".join(f"{i:3d}| {l}" for i, l in enumerate(t["L"], 1))})
Path(sys.argv[3]).write_text(json.dumps(J, ensure_ascii=False), encoding="utf-8"); print(len(T), "pieces,", sum(t["want"] > 0 for t in T), "planted,", len(J), "jobs")
