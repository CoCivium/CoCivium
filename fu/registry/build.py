"""python build.py ledger.jsonl > models.json    Counts, per model, how often it gave the known right answer. No opinions."""
import collections, json, sys
KINDS = {"catch_planted_mistake": ("fake", "planted", "book_planted", "overclaim_planted", "full_scan2_planted"), "pass_honest_claim": ("clean",), "find_worst_of_four": ("mend_planted",), "weigh_request_with_page": ("weigh_with_page",)}
of = {g: k for k, gs in KINDS.items() for g in gs}; T = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0])); n = 0
for line in open(sys.argv[1], encoding="utf-8"):
    r = json.loads(line); n += 1
    if r.get("group") in of and r.get("expect") is not None:
        for m, v in r.get("votes", {}).items(): t = T[m][of[r["group"]]]; t[0] += v["answer"] == r["expect"]; t[1] += 1
print(json.dumps({"jobs_in_ledger": n, "models": {m: {k: {"right": a, "of": b} for k, (a, b) in d.items()} for m, d in T.items()}}, indent=1))
