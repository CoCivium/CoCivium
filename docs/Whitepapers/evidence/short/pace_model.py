"""WP19. How much finished work do N helpers give when one person must check each piece? Exact mean-value analysis (closed queue, one checker).
Every helper works alone for `make` minutes on average, then waits for the person, who takes `check` minutes on average."""
def table(make=60.0, check=6.0, upto=(1, 2, 5, 8, 11, 15, 20, 30)):
    q, rows = 0.0, []
    for n in range(1, max(upto) + 1):
        wait = check * (1 + q); rate = n / (make + wait); q = rate * wait
        if n in upto: rows.append((n, rate * 60, n * 60 / (make + check), wait - check, 100 * rate * check))
    return rows
if __name__ == "__main__":
    for c in (6.0, 15.0):
        print(f"\nmaking 60 min, checking {c:.0f} min; bend near {(60 + c) / c:.0f} helpers\nhelpers | checked pieces an hour | if nobody ever queued | minutes each piece waits | person busy")
        for n, r, ideal, w, b in table(check=c): print(f"{n:7} | {r:22.1f} | {ideal:21.1f} | {w:24.0f} | {b:.0f}%")
