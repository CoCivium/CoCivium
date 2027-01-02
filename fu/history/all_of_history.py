"""When could machines do as much thinking as all of humanity ever has? And in how short a time, after that?   python all_of_history.py [OUT.png]
Counting only operations, which is not the same as accomplishing anything: see docs/Concepts/ALL_OF_HISTORY_AGAIN_R0.md.
Every number that nobody knows is a range, and 20,000 worlds are drawn from the ranges. Change one and run it again."""
import sys
import numpy as np
N, YEAR = 20000, 3.156e7; r = np.random.default_rng(20270101); logu = lambda a, b: np.exp(r.uniform(np.log(a), np.log(b), N))
life_years = logu(2.5e12, 3.7e12)                     # all the years that people have ever lived (Fabiano and Clare)
brain = 10 ** np.minimum(r.normal(15, 1.56, N), 21)   # what a brain does in a second. Carlsmith: 10^13 to 10^17 plausible, 10^21 unlikely
history = life_years * YEAR * 2 / 3 * brain           # awake two thirds of the time
chips = logu(27e6, 32e6); H100 = 2e15                 # AI chips in the world, mid-2026 (Epoch AI), and what one does in a second at its best, in small sums of 8 bits
used = r.uniform(.1, .6, N)                           # how much of that is really used. A guess of ours
g = r.uniform(2.0, 2.6, N)                            # times as much each year. Epoch AI: what is added grows about 2.5 times a year
half = logu(3, 20)                                    # if it slows: the years after which it grows only half as fast, in doublings a year. A guess of ours
T = np.arange(2026.5, 2126.6, .25); dt = .25


def rate(slows):
    t = (T - T[0])[:, None]; L = np.log(g); return chips * H100 * used * np.exp(L * (half / np.log(2)) * (1 - .5 ** (t / half)) if slows else L * t)


LEVELS = [("a year", YEAR), ("a day", 86400), ("a second", 1), ("a millionth of a second", 1e-6), ("a femtosecond", 1e-15)]
def first(ok): y = np.where(ok.any(0), T[ok.argmax(0)], np.inf); return np.quantile(y, [.1, .5, .9], method="nearest"), float(np.isfinite(y).mean()), float((y <= 2045).mean())


if __name__ == "__main__":
    q = np.quantile(history, [.1, .5, .9]); print("all of history, in operations:", *(f"{x:.1e}" for x in q)); curves = {}
    for slows in (False, True):
        R = rate(slows); again = history / R; curves[slows] = np.quantile(again, [.1, .5, .9], axis=1)
        print("\nIF IT", "SLOWS" if slows else "KEEPS GROWING AS NOW"); print("  today, all of history would take (years):", *(f"{x/YEAR:,.0f}" for x in curves[slows][:, 0]))
        y, p, p45 = first(np.cumsum(R * dt * YEAR, 0) >= history); print(f"  as much as all of history, in total: {y}  ever, by 2126: {p:.0%}  by 2045: {p45:.0%}")
        for n, s in LEVELS: y, p, _ = first(again <= s); print(f"  all of history again in {n}: {y}  by 2126: {p:.0%}")
    h = q[1]; print(f"\nENERGY for the middle guess ({h:.1e} operations)"); now = 1e9 / (1.4e6 * H100); least = 2.9e-21
    for n, s in (("a second", 1), ("a femtosecond", 1e-15)): print(f"  in {n}: {h*now/s:.1e} W with today's chips; {h*least/s:.1e} W at the least that physics allows for forgetting one bit each time. Sunlight on Earth 1.7e17 W, the whole Sun 3.8e26 W")
    print(f"  a kilogram turned wholly into computing (Lloyd, 5.4e50 a second): {h/5.4e50:.1e} s. Light goes {3e8*1e-15*1e6:.1f} millionths of a metre in a femtosecond")
    if len(sys.argv) > 1:
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 12}); f, a = plt.subplots(figsize=(10.5, 6.4), dpi=160); f.patch.set_facecolor("#fcfcfb"); a.set_facecolor("#fcfcfb"); ink, soft = "#0b0b0b", "#52514e"
        for slows, c, name in ((False, "#257de0", "If growth goes on as now"), (True, "#f47230", "If growth slows")):
            lo, m, hi = curves[slows]; a.fill_between(T, lo, hi, color=c, alpha=.13, lw=0); a.plot(T, m, color=c, lw=2.2); a.text(2124, m[-1] * 30, name, color=ink, ha="right", fontsize=12.5, weight="bold") if slows else a.text(2075, 1e-1, name, color=ink, ha="left", fontsize=12.5, weight="bold")
        a.set_yscale("log"); a.set_xlim(2026.5, 2126); a.set_ylim(1e-25, 1e16); marks = [("the age of our species", 2e5 * YEAR), ("a lifetime", 80 * YEAR), ("a day", 86400), ("a second", 1), ("a millionth of a second", 1e-6), ("a femtosecond", 1e-15)]
        a.set_yticks([v for _, v in marks], [n for n, _ in marks], color=soft); a.minorticks_off(); a.grid(axis="y", color="#e6e5e1", lw=1); a.set_axisbelow(True); a.tick_params(length=0, colors=soft)
        for s in a.spines.values(): s.set_visible(False)
        a.axhspan(1e-25, 1e-15, color="#0b0b0b", alpha=.05, lw=0); a.text(2028, 2e-20, "Below here, light itself can't cross a bacterium.\nNo part could tell another what it had found.", color=soft, fontsize=11, va="center")
        f.text(.02, .955, "How long would machines need, to do all of humanity's thinking again?", fontsize=15, weight="bold", color=ink); f.text(.02, .915, "Counting operations only, and not results. Line: the middle of 20,000 guesses. Shaded: 8 in 10 of them.", fontsize=11.5, color=soft)
        f.subplots_adjust(left=.215, right=.97, top=.87, bottom=.1); f.text(.02, .02, "CoCivium, 1 January 2027. Ranges from Epoch AI, Carlsmith, and Fabiano and Clare. How growth slows is our own guess.", fontsize=9.5, color=soft); f.savefig(sys.argv[1], facecolor=f.get_facecolor())
