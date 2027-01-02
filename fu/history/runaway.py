"""If each doubling takes a little less time than the last.   python runaway.py"""
for r in (.8, 1, 1.2):
    shrink = 2 ** (1 / r - 1); d = [8 / 12 * shrink ** k for k in range(80)]
    print(f"{r} doublings out for each one in: ten take {sum(d[:10]):.0f} years, eighty take {sum(d):,.0f}")
