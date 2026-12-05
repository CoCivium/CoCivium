import os, collections, json
root = r"D:\CoCivium\CoFarm\CoAll"; groups = collections.defaultdict(list); total = 0
for dp, dns, fns in os.walk(root, onerror=lambda e: None):
    for fn in fns:
        p = os.path.join(dp, fn); lp = "\\\\?\\" + p if len(p) >= 250 else p
        try: s = os.stat(lp).st_size
        except OSError: continue
        total += s
        if s >= 10_000_000: groups[(fn, s)].append(p)
dup_bytes = sum(s * (len(v) - 1) for (fn, s), v in groups.items() if len(v) > 1)
big = sum(s * len(v) for (fn, s), v in groups.items())
by_sweep = collections.Counter()
for (fn, s), v in groups.items():
    if len(v) > 1:
        for p in v[1:]: by_sweep[os.sep.join(p.split(os.sep)[4:6])] += s
res = {"total_gb": round(total/1e9,1), "files_10mb_plus_gb": round(big/1e9,1), "duplicate_copies_gb_by_name_size": round(dup_bytes/1e9,1),
       "top_dup_locations": [(k, round(v/1e9,1)) for k, v in by_sweep.most_common(8)]}
json.dump(res, open(r"D:\.RickOnLimits\CoSteward\colex_census\coall_dupes.json", "w"), indent=1); print(json.dumps(res, indent=1))
