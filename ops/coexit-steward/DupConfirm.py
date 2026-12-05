"""DupConfirm - read-only SHA-256 confirmation of repeat copies in CoFarm\\CoAll (files >= 10 MB sharing name+size).
Writes colex_census\\coall_dupes_confirmed.json (+ progress file) and a receipt. Deletes and moves NOTHING."""
import os, collections, json, hashlib, datetime
root = r"D:\CoCivium\CoFarm\CoAll"; out = r"D:\.RickOnLimits\CoSteward\colex_census"; t0 = datetime.datetime.now()
groups = collections.defaultdict(list)
for dp, dns, fns in os.walk(root, onerror=lambda e: None):
    for fn in fns:
        p = os.path.join(dp, fn); lp = "\\\\?\\" + p if len(p) >= 250 else p
        try: s = os.stat(lp).st_size
        except OSError: continue
        if s >= 10_000_000: groups[(fn, s)].append(lp)
cands = {k: v for k, v in groups.items() if len(v) > 1}
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(8 << 20), b""): h.update(b)
    return h.hexdigest()
confirmed, mismatched, done, keep_plan = 0, 0, 0, []
for (fn, s), paths in sorted(cands.items(), key=lambda kv: -kv[0][1]):
    hs = collections.defaultdict(list)
    for p in paths:
        try: hs[sha(p)].append(p)
        except OSError: pass
    for h, ps in hs.items():
        if len(ps) > 1:
            ps.sort(); confirmed += s * (len(ps) - 1)
            keep_plan.append({"sha256": h, "bytes": s, "keep": ps[0].replace("\\\\?\\", ""), "extra_copies": [x.replace("\\\\?\\", "") for x in ps[1:]]})
    if len(hs) > 1: mismatched += 1
    done += 1
    if done % 20 == 0: open(os.path.join(out, "dupconfirm_progress.txt"), "w").write(f"{done}/{len(cands)} groups, confirmed {confirmed/1e9:.1f} GB, {datetime.datetime.now():%H:%M}\n")
res = {"built": t0.isoformat(), "finished": datetime.datetime.now().isoformat(), "groups": len(cands), "confirmed_extra_copies_gb": round(confirmed / 1e9, 1),
       "groups_with_differing_content": mismatched, "plan_keep_earliest_path": keep_plan}
json.dump(res, open(os.path.join(out, "coall_dupes_confirmed.json"), "w"), indent=1)
rc = {"job": "DUPCONFIRM-" + t0.strftime("%y%m%d-%H%M%S"), "ts": t0.isoformat(), "groups": len(cands), "confirmed_extra_copies_gb": res["confirmed_extra_copies_gb"],
      "groups_with_differing_content": mismatched, "moved": 0, "deleted": 0}
open(r"D:\.RickOnLimits\CoSteward\receipts.jsonl", "a", encoding="utf-8").write(json.dumps(rc) + "\n")
