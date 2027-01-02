"""One 'Earth' is all the thinking done on this planet up to the end of 2026. How many blinks to do one for every rocky planet
that we could in principle see?   python universe.py      (pure sums: physics would stop every fast one)"""
import math
PLANETS = 5.1e20      # Zackrisson and others, 2016
BLINK = 1 / 3
WORDS = [("years", 3.156e7), ("days", 86400), ("hours", 3600), ("minutes", 60), ("seconds", 1)]


def say(s):
    for w, n in WORDS:
        if s >= 1.5 * n: return f"{s / n:,.0f} {w}"


rows = [(n, (PLANETS * math.factorial(k)) ** (1 / k)) for k, n in enumerate("speed acceleration jerk snap crackle pop".split(), 1)]
rows.append(("doubling", math.log2(PLANETS)))
q = 2 ** (1 / 1.2 - 1); rows.append(("doublings that get shorter", (1 - q ** math.log2(PLANETS)) / (1 - q)))

if __name__ == "__main__":
    for n, b in rows: print(f"{n:28} {b:12.3g} blinks   {say(b * BLINK)}")
    print("doublings needed:", round(math.log2(PLANETS), 1), " Sunlight (all of it) at the least energy:", round(PLANETS * 6.5e34 * 2.9e-21 / 3.8e26 / 3.156e7, 1), "years")
    print("FU in one day, in Earths:", f"{4.5e14 * .35 * 86400 / 6.5e34:.0e}")
