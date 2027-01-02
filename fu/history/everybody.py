"""The same race with no data centres: every phone, PC and console that people own, lent for the nights.   python everybody.py
'Steps' are small sums of 8 bits at a chip's best, as in all_of_history.py. The averages for each kind of device are OUR GUESSES,
and we found nobody who has counted them. Change one and run it again."""
import numpy as np
import all_of_history as A
N, YEAR = A.N, A.YEAR; r = np.random.default_rng(20270102); u = lambda a, b: np.exp(r.uniform(np.log(a), np.log(b), N))
# how many, and how many steps a second the average one does at its best (the newest do far more than the average)
phones = 7.4e9 * u(2e12, 1e13)                    # 7.4 billion in use (DataReportal). The best new ones claim some 40e12
plain = u(1.1e9, 1.5e9) * u(1e12, 5e12) + 4e21    # PCs without a big graphics card, and Intel's own count for its AI PCs
cards = u(1.8e8, 3.5e8) * u(4e13, 1.5e14)         # PCs with one. FU's card does 4.5e14
consoles = u(2e8, 3e8) * u(5e12, 2e13)
home = phones + plain + cards + consoles
lent = r.uniform(.05, .3, N)                      # nights, on the charger, and never at full speed
g = r.uniform(1.2, 1.35, N)                       # times as much each year: one paper says 1.28 for devices like these
q = lambda x: [float(f"{v:.2g}") for v in np.quantile(x, [.1, .5, .9])]
JOIN = 1 / 2000                                   # Folding@home's best, spring 2020: some 700,000 PCs, of about 1.4 billion

if __name__ == "__main__":
    centres = A.chips * A.H100
    for n, x in (("phones", phones), ("PCs", plain), ("PCs with a big card", cards), ("consoles", consoles), ("all of it", home), ("all data centre AI chips", centres)): print(f"{n:26} {q(x)}")
    print("homes / data centres, on paper", q(home / centres), f" homes ahead in {(home > centres).mean():.0%}")
    print("homes / data centres, as really used", q(home * lent / (centres * A.used)))
    t = A.history / (home * lent); print("all of history, everybody joins, years:", q(t / YEAR)); print("    if 1 in 2,000 joins:", q(t / YEAR / JOIN))
    for n, s in (("a lifetime", 80 * YEAR), ("a year", YEAR), ("a day", 86400), ("an hour", 3600), ("a blink", 1 / 3)): print(f"  everybody joins, {n}: {np.floor(np.quantile(2027 + np.log(t / s) / np.log(g), [.1, .5, .9])).astype(int)}")
    print("one person's minute, done by FU alone, seconds:", q(60 * A.brain / (4.5e14 * A.used)))
