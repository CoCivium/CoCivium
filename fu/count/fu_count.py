"""Counting up to a shore that moves.   py fu_count.py <CoPIA folder> [--look]

A countdown hides something: when it stalls, nobody can tell whether the work stopped or the job grew. So FU keeps two numbers, what is done and what there is, and writes both down.
  drift = how fast the total grows / how fast the done grows.   Below 1 you arrive. At 1 it is a horizon. Above 1 the shore is leaving.
A date is given only when there is something to base it on, always as a span, and always stretched by how late FU has really been before. Otherwise it says why there is no date.
It writes count/*.jsonl and count/state.json, and changes nothing else."""
import json, os, statistics as st, sys, time
from pathlib import Path
DAY = 86400


def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError): return d
def rows(p):
    out = []
    try: L = p.read_text(encoding="utf-8").splitlines()
    except OSError: return out
    for l in L:
        try: out.append(json.loads(l))
        except ValueError: pass
    return out


def late(times):          # how many times longer than expected each finished job took
    return sorted(x["took_s"] / x["expect_s"] for x in times if x.get("took_s") and x.get("expect_s"))


def forecast(points, lateness=(), enough=3, now=None):
    """points: [{t, done, total}], oldest first. Returns what may honestly be said, and why."""
    if not points: return {"say": "Nothing has been counted yet."}
    a, b = points[0], points[-1]; left = b["total"] - b["done"]; out = {"done": b["done"], "total": b["total"]}
    if left <= 0: return {**out, "say": "Done, for now. The list can still grow."}
    moves = sum(q["done"] > p["done"] for p, q in zip(points, points[1:]))
    if moves < enough: return {**out, "say": f"No date yet. It needs {enough} separate steps forward to judge a pace, and has seen {moves}."}
    span = b["t"] - a["t"]; vd, vt = (b["done"] - a["done"]) / span, max(0, b["total"] - a["total"]) / span
    if vd <= 0: return {**out, "say": "No date. Lately the count has gone down as much as up."}
    out["drift"] = round(vt / vd, 2)
    if out["drift"] >= .95: return {**out, "say": f"The list grows about as fast as the work, or faster (drift {out['drift']}). At this pace it is a horizon, not a shore."}
    base = left / (vd - vt); L = list(lateness) or [1, 3]; lo, mid, hi = base * min(1, L[0]), base * st.median(L), base * L[-1]; now = now or b["t"]
    return {**out, "soon": round(now + lo), "likely": round(now + mid), "late": round(now + hi), "say": ""}


def main(P, look=False, now=None):
    now = now or time.time(); C = P / "count"; C.mkdir(exist_ok=True); T = rows(P / "lane" / "TIMES.jsonl"); L = late(T); S = {"t": round(now), "late": [round(x, 2) for x in L]}
    try: left = int((P / "lane" / "status.txt").read_text().split("|")[2]); done = sum(1 for _ in open(P / "lane" / "ledger.jsonl", "rb"))
    except (OSError, ValueError, IndexError): left = None
    if left is not None:
        f = C / "lane.jsonl"; R = rows(f)
        if not R or now - R[-1]["t"] > 600: R.append({"t": round(now), "done": done, "total": done + left}); look or f.open("a", encoding="utf-8").write(json.dumps(R[-1]) + "\n")
        S["lane"] = forecast([r for r in R if now - r["t"] < DAY], L)
    m = load(C / "moving_home.json", load(Path(__file__).with_name("moving_home.json"), None))
    if m:
        n = sum(k["where"] == "home" for k in m["kinds"]); f = C / "home.jsonl"; R = rows(f)
        if not R or (R[-1]["done"], R[-1]["total"]) != (n, len(m["kinds"])): R.append({"t": round(now), "done": n, "total": len(m["kinds"])}); look or f.open("a", encoding="utf-8").write(json.dumps(R[-1]) + "\n")
        S["home"] = {**forecast(R, L, now=now), "partly": sum(k["where"] == "partly" for k in m["kinds"]), "kinds": m["kinds"], "past": R[-60:]}
    if not look: t = C / "state.tmp"; t.write_text(json.dumps(S, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, C / "state.json")
    return S


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); s = main(Path(sys.argv[1]), "--look" in sys.argv)
    if "--look" in sys.argv: print(json.dumps({k: ({a: b for a, b in v.items() if a not in ("kinds", "past")} if isinstance(v, dict) else v) for k, v in s.items()}, ensure_ascii=False))
