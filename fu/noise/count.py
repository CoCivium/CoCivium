"""How often do two chats pick the same word for the same noise, and how often would they by habit alone?   python count.py answers_2027-01-02.json"""
import collections, itertools, json, random, sys
A = json.load(open(sys.argv[1], encoding="utf-8")); S = sorted(next(iter(A.values()))); R = random.Random(1); N = 20000
same = lambda a, b: sum(x == y for x, y in zip(a, b)) / len(a)
V = {c: [A[c][s] for s in S] for c in A}; kind = lambda c: c.split("-")[0]; P = list(itertools.combinations(V, 2)); groups = {"different AIs": [p for p in P if kind(p[0]) != kind(p[1])], "the same AI, twice": [p for p in P if kind(p[0]) == kind(p[1])]}
for c in V: print(f"{c:9}", dict(collections.Counter(V[c]).most_common()))
print()
for a, b in P: y = V[b][:]; print(f"{a:9} {b:9} agree {100 * same(V[a], V[b]):3.0f}%   by habit {100 * sum(V[a].count(w) * V[b].count(w) for w in set(V[a])) / len(S) ** 2:3.0f}%")
def means(V): return {g: sum(same(V[a], V[b]) for a, b in L) / len(L) for g, L in groups.items()}
real, hits, tot = means(V), collections.Counter(), collections.Counter()
for _ in range(N):          # each chat keeps its own habits, and loses only which string got which word
    m = means({c: R.sample(v, len(v)) for c, v in V.items()})
    for g in groups: hits[g] += m[g] >= real[g] - 1e-12; tot[g] += m[g]
print()
for g in groups: print(f"{g}: {100 * real[g]:.1f}%, by habit alone {100 * tot[g] / N:.1f}%, as high as that by chance {hits[g]} times in {N}")
print("\nall five agree on:", [(s, A["haiku-1"][s]) for s in S if len({A[c][s] for c in A}) == 1]); print("four or more:", [(s, collections.Counter(A[c][s] for c in A).most_common(1)[0]) for s in S if collections.Counter(A[c][s] for c in A).most_common(1)[0][1] >= 4])
