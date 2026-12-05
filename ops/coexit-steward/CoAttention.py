"""CoAttention r0 - measures waves vs human time vs human attention. Ledger: attention_turns.jsonl (one line per human turn:
ts, relay = turn where the human had to DO something other than decide (paste, click, copy), gate = genuine decision).
Agent work = receipts.jsonl jobs. Reports per day: human turns, relay turns, jobs, jobs per human turn, relay share,
median minutes between turns (attention cadence). Sessions append their human turns here; this seed is the CoSteward session."""
import json, datetime, collections, statistics, os
CS = r"D:\.RickOnLimits\CoSteward"; L = os.path.join(CS, "attention_turns.jsonl")
SEED = {"2026-12-02": [("19:36",0),("19:38",0),("19:42",0),("19:48",1),("19:55",1),("19:57",1),("20:36",0)],
        "2026-12-03": [("14:44",0),("14:46",0),("15:00",1),("15:04",1),("15:07",1),("15:09",0),("15:17",0),("15:18",0),("15:39",1),("16:11",1),("16:13",0),("16:14",0),("16:16",0)],
        "2026-12-05": [("12:23",0),("12:26",1),("12:31",1),("12:34",1),("12:37",1),("12:40",1),("12:43",0),("12:45",0),("12:51",0),("15:05",0),("15:14",0),("15:26",0),("15:40",0),("15:48",0),("15:59",0),("16:52",0),("17:00",0),("17:05",0)]}
if not os.path.exists(L):
    with open(L, "w", encoding="utf-8") as f:
        for d, ts in SEED.items():
            for t, r in ts: f.write(json.dumps({"ts": f"{d}T{t}:00-05:00", "session": "CoSteward handoff resume", "relay": bool(r)}) + "\n")
turns = [json.loads(l) for l in open(L, encoding="utf-8")]
jobs = collections.Counter()
for l in open(os.path.join(CS, "receipts.jsonl"), encoding="utf-8"):
    try: jobs[json.loads(l)["ts"][:10]] += 1
    except Exception: pass
byday = collections.defaultdict(list)
for t in turns: byday[t["ts"][:10]].append(t)
rows = []
for d in sorted(byday):
    ts = sorted(datetime.datetime.fromisoformat(t["ts"]) for t in byday[d]); gaps = [(b - a).total_seconds() / 60 for a, b in zip(ts, ts[1:])]
    n = len(ts); r = sum(t["relay"] for t in byday[d])
    rows.append({"day": d, "human_turns": n, "relay_turns": r, "relay_share": round(r / n, 2), "jobs": jobs[d], "jobs_per_turn": round(jobs[d] / n, 1),
                 "median_gap_min": round(statistics.median(gaps), 1) if gaps else None})
for x in rows: print(json.dumps(x))
tot_t = sum(x["human_turns"] for x in rows); tot_r = sum(x["relay_turns"] for x in rows); tot_j = sum(x["jobs"] for x in rows)
print(json.dumps({"total_turns": tot_t, "relay_turns": tot_r, "relay_share": round(tot_r / tot_t, 2), "jobs": tot_j, "jobs_per_turn": round(tot_j / tot_t, 1)}))
