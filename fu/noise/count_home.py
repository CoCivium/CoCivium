"""python count_home.py answers_2027-01-02.json home_listed.json home_single.json"""
import collections, itertools, json, random, sys
CL, L, N = (json.load(open(f, encoding="utf-8")) for f in sys.argv[1:4]); R = random.Random(1); kind = lambda c: c.split("-")[0]
CLAUDE = {"haiku", "sonnet", "opus"}


def agree(a, b): k = [s for s in a if a[s] and b.get(s)]; return sum(a[s] == b[s] for s in k) / max(1, len(k))


def habit(a, b):
    k = [s for s in a if a[s] and b.get(s)]; x, y = (collections.Counter(d[s] for s in k) for d in (a, b)); return sum(x[w] * y[w] for w in x) / max(1, len(k)) ** 2


def shuffled(d): k = list(d); v = list(d.values()); R.shuffle(v); return dict(zip(k, v))


def table(A, groups, n=2000):
    for g, P in groups.items():
        real = sum(agree(A[a], A[b]) for a, b in P) / len(P); hab = sum(habit(A[a], A[b]) for a, b in P) / len(P); hits = 0
        for _ in range(n): S = {c: shuffled(A[c]) for c in {x for p in P for x in p}}; hits += sum(agree(S[a], S[b]) for a, b in P) / len(P) >= real - 1e-12
        print(f"  {g:32} {100 * real:5.1f}%   by habit {100 * hab:5.1f}%   above habit {100 * (real - hab):5.1f}   chance did as well {hits} of {n}")


A = {**CL, **L}; P = list(itertools.combinations(A, 2)); cl = lambda c: kind(c) in CLAUDE
print("THE 48 STRINGS, AS LISTS"); [print(f"  {c:11} answered {sum(v is not None for v in d.values()):2}  {dict(collections.Counter(d.values()).most_common())}") for c, d in L.items()]
table(A, {"different Claudes": [p for p in P if cl(p[0]) and cl(p[1]) and kind(p[0]) != kind(p[1])], "different makers at home": [p for p in P if not cl(p[0]) and not cl(p[1]) and kind(p[0]) != kind(p[1])], "home with Claude": [p for p in P if cl(p[0]) != cl(p[1])], "the same one at home, twice": [p for p in P if not cl(p[0]) and kind(p[0]) == kind(p[1])]})
for k, D in N.items():
    print(f"\n150 NEW STRINGS, ONE AT A TIME: {k}"); P = list(itertools.combinations(D, 2)); [print(f"  {c:11} {dict(collections.Counter(d.values()).most_common())}") for c, d in D.items()]
    table(D, {"different makers": [p for p in P if kind(p[0]) != kind(p[1])], "the same one, twice": [p for p in P if kind(p[0]) == kind(p[1])]})
    for a, b in itertools.combinations(sorted({kind(c) for c in D}), 2): Q = [p for p in P if {kind(p[0]), kind(p[1])} == {a, b}]; print(f"    {a} with {b}: {100 * sum(agree(D[x], D[y]) for x, y in Q) / len(Q):.0f}%, habit {100 * sum(habit(D[x], D[y]) for x, y in Q) / len(Q):.0f}%")
D = N["letters"]; print("\nVOWELS AND 'MACHINE', new strings")
for name, ok in (("none or one", lambda n: n <= 1), ("two to four", lambda n: 2 <= n <= 4), ("five or more", lambda n: n >= 5)):
    S = [s for s in next(iter(D.values())) if ok(sum(ch in "aeiou" for ch in s))]; print(f"  {name:13} {len(S):3} strings:", "  ".join(f"{m} {100 * sum(D[f'{m}-{t}'][s] == 'machine' for s in S for t in (1, 2)) / max(1, 2 * len(S)):.0f}%" for m in sorted({kind(c) for c in D})), f"  all {100 * sum(d[s] == 'machine' for d in D.values() for s in S) / max(1, len(S) * len(D)):.0f}%")
for k, D in N.items():
    t = [(s, collections.Counter(d[s] for d in D.values()).most_common(1)[0]) for s in next(iter(D.values()))]; print(f"\nmost agreed, {k}:", sorted(t, key=lambda x: -x[1][1])[:6])
