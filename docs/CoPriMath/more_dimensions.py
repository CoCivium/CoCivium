"""python -I more_dimensions.py [ledger.jsonl]   The numbers behind MORE_THAN_TWO_R0.md. Standard library only.
With a FU lane ledger, also shows what a second and third reader added on jobs with a known answer."""
import itertools, json, math, random, sys
from collections import Counter
print("How opposed can n+1 equal opposites be, in n dimensions? cosine = -1/n:", [(n, round(math.degrees(math.acos(-1 / n)), 1)) for n in (1, 2, 3, 10, 100)])
print("Error in the k-th rate of change, for an error of 1 in each reading:", [(k, round(math.sqrt(math.comb(2 * k, k)), 1)) for k in range(1, 7)])
for n in (2, 3, 4, 5):
    s = [n]
    for _ in range(5): s.append(s[-1] * (s[-1] - 1) // 2)
    print("things, pairs, pairs of pairs, ...", s)
random.seed(7)
for n in (1, 2, 3, 10, 100, 1000):
    ang = []
    for _ in range(2000):
        a, b = ([random.gauss(0, 1) for _ in range(n)] for _ in "ab")
        ang.append(math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(a, b)) / math.sqrt(sum(x * x for x in a) * sum(y * y for y in b)))))))
    print(f"{n} dimensions: strongly opposed (over 120 degrees) {sum(x > 120 for x in ang) / 2000:.0%}, near a right angle (80 to 100) {sum(80 < x < 100 for x in ang) / 2000:.0%}")
if len(sys.argv) > 1:
    R = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
    for g in ("clean", "fake"):
        J = [r for r in R if r.get("votes") and r.get("expect") and r["group"] == g]; V = [{m: v["answer"] == r["expect"] for m, v in r["votes"].items()} for r in J]
        print(g, len(J), {m: sum(v[m] for v in V) for m in V[0]}, "majority right", sum(sum(v.values()) >= 2 for v in V), "all right", sum(all(v.values()) for v in V), "none right", sum(not any(v.values()) for v in V))
