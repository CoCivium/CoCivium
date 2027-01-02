"""History comes as a gift: nobody has to do it again. So when is AS MUCH AGAIN added on top?   python as_much_again.py
Four sums, each with one more thing in it that we know about. 20,000 worlds each. Ranges marked GUESS are ours."""
import numpy as np
import all_of_history as H
N = H.N; r = np.random.default_rng(20270103); u = lambda a, b: np.exp(r.uniform(np.log(a), np.log(b), N))
# people alive, in millions: the usual rough figures from historians
POP = np.array([(-10000, 4), (-5000, 15), (-3000, 40), (-1000, 100), (1, 210), (1000, 300), (1500, 460), (1700, 600), (1800, 985), (1900, 1650), (1950, 2500), (1975, 4070), (2000, 6150), (2027, 8250)], float)
Y = np.arange(-10000, 2027); PEOPLE = np.exp(np.interp(Y, POP[:, 0], np.log(POP[:, 1]))) * 1e6

T, dt = H.T, .25
chips = H.rate(False) / (H.brain * 2 / 3)          # in brains that never sleep less than we do: how many people's thinking that is
slow = H.rate(True) / (H.brain * 2 / 3)
people = 8.25e9
t = (T - T[0])[:, None]
recipe = u(2, 4); fade = u(3, 20)                  # better recipes: about 3 times less work for the same result each year (Ho and others), and that fades too (GUESS)
better = np.exp(np.log(recipe) * fade / np.log(2) * (1 - .5 ** (t / fade)))
beta = u(1, 5)                                     # ideas get harder: 3.1 for a whole economy (Bloom and others), less for some fields
lam = r.uniform(.5, 1, N)                          # many at once get in each other's way: twice the workers, less than twice the work (GUESS)
lived = u(1e-6, .3)                                # the part that only goes at the pace of people, seasons and trust (GUESS)


def when(R, harder=False, with_life=False):
    """the year in which as much again has been added"""
    R = R + people
    if with_life: R = 1 / ((1 - lived) / R + lived / people)
    if not harder: past = H.life_years; now = np.cumsum(R * dt, 0); need = past
    else:
        early = np.maximum(H.life_years - PEOPLE.sum(), 1e11); n0 = early / 190000          # the long time before 10,000 BC
        past = 190000 * n0 ** lam + np.array([(PEOPLE[::10] ** l).sum() * 10 for l in lam])
        now = np.cumsum(R ** lam * dt, 0); need = past * (2 ** beta - 1)                    # what is known, to the power beta, grows with the work put in
    ok = now >= need; y = np.where(ok.any(0), T[ok.argmax(0)], np.inf)
    return np.quantile(y, [.1, .5, .9], method="nearest"), (y <= 2045).mean(), (y <= 2126).mean()


if __name__ == "__main__":
    c = np.cumsum(PEOPLE); tot = 3.0e12; before = tot - c[-1]; print(f"life-years since 10,000 BC {c[-1]:.2e}; before {before:.1e}")
    left = tot
    for k in range(5):
        left /= 2; i = np.searchsorted(c + before, left); print("  half of all living so far, by year", Y[i] if i > 0 else "before 10,000 BC")
    for name, base in (("AS NOW", chips), ("GROWTH IN CHIPS SLOWS", slow)):
        print(name)
        for n, a in (("1 chips only", (base,)), ("2 and better recipes", (base * better,)), ("3 and ideas get harder, and crowds get in the way", (base * better, True)), ("4 and some of it has to be lived", (base * better, True, True))):
            q, a45, ever = when(*a); print(f"  {n:52} {q}  by 2045 {a45:.0%}  by 2126 {ever:.0%}")
    print("  people alone, no machines, as much thinking again: year", 2027 + int(np.median(H.life_years) / people))
