"""One promise, five bodies: add two numbers from 0 to 15. All five run on an ordinary PC; the last three only pretend to be other machines.
    python five_bodies.py
What we count: right answers out of 256, whether it can also run backwards, and how many bits it forgets on the way (forgetting is what costs heat, in the end)."""
import itertools, math, random
N = 4; ALL = list(itertools.product(range(16), repeat=2))


def ones_and_zeros(a, b):                     # a chip of today: gates that forget
    c = s = 0
    for i in range(N):
        x, y = a >> i & 1, b >> i & 1; s |= (x ^ y ^ c) << i; c = x & y | c & (x ^ y)
    return s | c << N


def threes(a, b):                             # balanced ternary: each place is -1, 0 or 1. Moscow had such a computer in 1958
    def to(n):
        out = []
        while n: r = (n + 1) % 3 - 1; out.append(r); n = (n - r) // 3
        return out
    x, y, c, out = to(a), to(b), 0, []
    for p, q in itertools.zip_longest(x, y, fillvalue=0):
        t = p + q + c; r = (t + 1) % 3 - 1; out.append(r); c = (t - r) // 3
    return sum(d * 3 ** i for i, d in enumerate(out + [c]))


# reversible: every step can be undone, so nothing is forgotten. Bits: carry, b0 a0 b1 a1 ..., top
A, B, TOP = [2 + 2 * i for i in range(N)], [1 + 2 * i for i in range(N)], 2 * N + 1
def maj(x, y, z): return [("c", z, y), ("c", z, x), ("t", x, y, z)]
def uma(x, y, z): return [("t", x, y, z), ("c", z, x), ("c", x, y)]
LINE = [0] + A
STEPS = [g for i in range(N) for g in maj(LINE[i], B[i], A[i])] + [("c", A[-1], TOP)] + [g for i in reversed(range(N)) for g in uma(LINE[i], B[i], A[i])]       # Cuccaro's adder
def walk(bits, steps):
    for g in steps:
        if g[0] == "c": bits[g[2]] ^= bits[g[1]]
        else: bits[g[3]] ^= bits[g[1]] & bits[g[2]]
    return bits
def lay(a, b, top=0):
    w = [0] * (2 * N + 2); w[TOP] = top
    for i in range(N): w[A[i]], w[B[i]] = a >> i & 1, b >> i & 1
    return w
def read(w): return sum(w[B[i]] << i for i in range(N)) + (w[TOP] << N)
def undoable(a, b): return read(walk(lay(a, b), STEPS))
def undo(a, s): return read(walk(lay(a, s & 15, s >> N), STEPS[::-1]))          # the same steps, last to first: now it subtracts


def coins(a=None, b=None, s=None, seed=0, sweeps=1500):
    """p-bits: coins that lean. Each leans towards what its neighbours need, the cold comes slowly, and they settle. Fix any side, and the others find it."""
    r = random.Random(seed); n = {**{("a", i): a for i in range(N)}, **{("b", i): b for i in range(N)}}
    v, free = {("c", 0): 0}, []
    for k, name, val, m in [(("a", i), "a", a, i) for i in range(N)] + [(("b", i), "b", b, i) for i in range(N)] + [(("s", i), "s", s, i) for i in range(N)] + [(("c", N), "s", s, N)]:
        if val is None: v[k] = r.getrandbits(1); free.append(k)
        else: v[k] = val >> m & 1
    for i in range(1, N): v[("c", i)] = r.getrandbits(1); free.append(("c", i))
    place = lambda i: (v["a", i] + v["b", i] + v["c", i] - v["s", i] - 2 * v["c", i + 1]) ** 2
    near = {k: [i for i in ({k[1], k[1] - 1} if k[0] == "c" else {k[1]}) if 0 <= i < N] for k in free}
    for t in range(sweeps):
        cold = .3 + 5 * t / sweeps
        for k in free:
            v[k] = 1; up = sum(map(place, near[k])); v[k] = 0; d = (up - sum(map(place, near[k]))) * cold
            v[k] = int(r.random() < 1 / (1 + math.exp(max(-60, min(60, d)))))
        if t % 50 == 49 and not sum(map(place, range(N))): break
    g = lambda q: sum(v[q, i] << i for i in range(N)); return g("a"), g("b"), g("s") + (v["c", N] << N)


def quantum(seed=0):
    """All 256 questions at once, as amplitudes, through the same undoable steps. Then you look, and you get one answer, by chance."""
    amp = {}
    for a, b in ALL: amp[tuple(walk(lay(a, b), STEPS))] = 1 / 16
    k = random.Random(seed).choices(list(amp), [x * x for x in amp.values()])[0]; a = sum(k[A[i]] << i for i in range(N)); return a, read(k), len(amp)


if __name__ == "__main__":
    for name, f in (("ones and zeros", ones_and_zeros), ("threes", threes), ("undoable steps", undoable)): print(f"{name:16} right {sum(f(a, b) == a + b for a, b in ALL)} of 256")
    print("undoable, backwards: right", sum(undo(a, a + b) == b for a, b in ALL), "of 256, with the very same steps")
    once = sum(coins(a, b, None, 1)[2] == a + b for a, b in ALL)
    from collections import Counter
    many = sum(Counter(coins(a, b, None, k)[2] for k in range(5)).most_common(1)[0][0] == a + b for a, b in ALL); print("leaning coins    right", once, "of 256 at one try; most common of five tries:", many)
    back = [coins(None, None, s, k) for s in range(31) for k in range(8)]; print("leaning coins, backwards: given only the sum, a true pair in", sum(a + b == s for a, b, s in back), "of", len(back), "| for 9 they found:", sorted({(a, b) for k in range(60) for a, b, s in [coins(None, None, 9, k)] if a + b == 9}))
    q = [quantum(k) for k in range(200)]; print("quantum (pretend): all", q[0][2], "sums are made at once, and looking gives one of them, such as", q[0][:2], "|", len({x[:2] for x in q}), "different ones in 200 looks")
    st = Counter(tuple(walk(lay(a, b), STEPS)) for a, b in ALL); ones = Counter(a + b for a, b in ALL); H = -sum(n / 256 * math.log2(n / 256) for n in ones.values())
    print(f"forgotten: 8 bits go in. Keep only the sum, and {8 - H:.1f} of them are lost on average. With undoable steps: {8 - math.log2(len(st)):.1f}")
