"""python braid_null.py   When strands of a braid tug on one another, what can bend the braid's middle line?
Strands are points in a plane, moving through time. Seeded, no data, a toy. Known maths: see BRAID_NULL_R0.md."""
import numpy as np

N, STEPS, DT, K, RUNS = 7, 4000, 0.01, 0.6, 200


def run(rng, tug, outside=0.0, noise=0.0):
    x = rng.normal(size=(N, 2)) * 3; c0 = x.mean(0); w = rng.random((N, N)); np.fill_diagonal(w, 0)
    if tug == "mutual": w = (w + w.T) / 2          # each pull is answered by an equal pull
    w *= K / w.sum(1).mean(); start = np.sqrt(((x - c0) ** 2).sum(1).mean()); s = []
    for t in range(STEPS):
        pull = (w[:, :, None] * (x[None] - x[:, None])).sum(1)
        x = x + DT * (pull + np.array([outside, 0])) + noise * np.sqrt(DT) * rng.normal(size=x.shape)
        if t > STEPS // 2: s.append(((x - x.mean(0)) ** 2).sum(1).mean())
    return np.linalg.norm(x.mean(0) - c0), start, np.sqrt(np.mean(s))


if __name__ == "__main__":
    print(f"{N} strands, {RUNS} braids each. How far the middle line moved; how wide the braid was at first and later.")
    for name, a in (("mutual tugs only", ("mutual",)), ("one-sided tugs", ("one-sided",)), ("mutual, and an outside pull", ("mutual", 0.05)),
                    ("mutual, and small surprises", ("mutual", 0, 0.3)), ("one-sided, and small surprises", ("one-sided", 0, 0.3))):
        r = np.array([run(np.random.default_rng(i), *a) for i in range(RUNS)])
        print(f"{name:32s} middle moved {np.median(r[:,0]):8.4f}   width {r[:,1].mean():.2f} -> {r[:,2].mean():.4f}")
    print(f"chance alone moves the middle about {0.3*np.sqrt(STEPS*DT/N)*np.sqrt(2*np.log(2)):.3f} (median, by formula)")
