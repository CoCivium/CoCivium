"""What would have to be true for AI to outthink all of human history within a few years?   python few_years.py
Thinking is counted as what the steps are worth, so better recipes count too. Adds things one by one, kindest first."""
import numpy as np
import all_of_history as A, as_much_again as M
N, T, t, dt = A.N, A.T, M.t, .25
base = A.rate(False) / (A.brain * 2 / 3)
ROOM = 1e8        # how much less energy physics allows for a step than today's chips use: about a hundred million times
def recipes(r0):  # doublings of the recipe; each takes 2^(1/r-1) times as long as the one before. r0 > 1 runs away
    d0 = np.log(2) / np.log(M.recipe); q = 2 ** (1 / r0 - 1); x = t / d0
    k = np.where(np.abs(q - 1) < 1e-9, x, np.log(np.maximum(1 - x * (1 - q), 1e-12)) / np.log(q)) if r0 != 1 else x
    return np.minimum(2.0 ** np.minimum(k, 60), ROOM)
kind = [("chips only, like now", base), ("and better recipes, like now", base * recipes(1.0)), ("and recipes that improve themselves", base * recipes(1.2))]
low = A.brain < np.quantile(A.brain, .25)
def civ1(R): return np.cumsum(R * dt, 0) / A.life_years
if __name__ == "__main__":
    for n, R in kind:
        c = civ1(R); ys = {y: np.median(c[int((y - T[0]) / dt)]) for y in (2030, 2032, 2035, 2040)}
        for who, s in (("all guesses", slice(None)), ("if a brain does little", low)):
            f = lambda lvl: np.quantile(np.where((c[:, s] >= lvl).any(0), T[(c[:, s] >= lvl).argmax(0)], np.inf), [.1, .5, .9], method="nearest")
            print(f"{n:38} {who:24} 1 Civ1 {f(1)}  1,000 {f(1e3)}  a million {f(1e6)}")
        print("   Civ1s added by:", {k: f"{v:.2g}" for k, v in ys.items()}, " chance of 1 by end of 2031:", f"{(c[int((2032 - T[0]) / dt)] >= 1).mean():.0%}")
