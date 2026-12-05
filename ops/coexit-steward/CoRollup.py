"""CoRollup r0 - LOSSLESS packing of high-frequency sample/run files older than KEEP_DAYS into one zip per day.
Per day: write <target>\\_rollup\\<YYYY-MM-DD>.zip (deflate) -> reopen and SHA-256 every member against its original ->
only if ALL match, delete the originals (+ empty dirs) -> manifest line. Resumable (skips days whose zip is verified).
Restore = unzip the day's zip into the target. Live feeds (CURRENT.json etc.) live outside targets and are never touched."""
import os, sys, zipfile, hashlib, json, datetime, collections
KEEP_DAYS = 7
TARGETS = [r"D:\CoCivium\CoFarm\CoEvoAll261002-S1\R0B_CoCurrentnessHead\20261002T1607010293545Z\samples",
           r"D:\CoCivium\CoFarm\CoPrime260903-S1\CoTidalSupervisor\v0_4\runs"]
MAN = r"D:\.RickOnLimits\CoSteward\rollup_manifest.jsonl"
cut = datetime.datetime.now() - datetime.timedelta(days=KEEP_DAYS); t0 = datetime.datetime.now()
sha = lambda b: hashlib.sha256(b).hexdigest()
tot_files = tot_days = fail_days = 0
for tgt in TARGETS:
    if not os.path.isdir(tgt): continue
    rd = os.path.join(tgt, "_rollup"); os.makedirs(rd, exist_ok=True)
    byday = collections.defaultdict(list)
    for dp, dns, fns in os.walk(tgt):
        dns[:] = [d for d in dns if d != "_rollup"]
        for fn in fns:
            p = os.path.join(dp, fn)
            try: m = datetime.datetime.fromtimestamp(os.path.getmtime(p))
            except OSError: continue
            if m < cut: byday[m.strftime("%Y-%m-%d")].append(p)
    for day, files in sorted(byday.items()):
        zp = os.path.join(rd, day + ".zip"); mode = "a" if os.path.exists(zp) else "w"
        want = {}
        with zipfile.ZipFile(zp, mode, zipfile.ZIP_DEFLATED, allowZip64=True) as z:
            have = set(z.namelist())
            for p in files:
                arc = os.path.relpath(p, tgt).replace("\\", "/")
                data = open(p, "rb").read(); want[arc] = (p, sha(data))
                if arc not in have: z.writestr(zipfile.ZipInfo(arc, date_time=datetime.datetime.fromtimestamp(os.path.getmtime(p)).timetuple()[:6]), data, zipfile.ZIP_DEFLATED)
        ok = True
        with zipfile.ZipFile(zp) as z:
            for arc, (p, h) in want.items():
                try:
                    if sha(z.read(arc)) != h: ok = False; break
                except KeyError: ok = False; break
        if not ok: fail_days += 1; continue
        for arc, (p, h) in want.items():
            try: os.remove(p)
            except OSError: pass
        for dp, dns, fns in os.walk(tgt, topdown=False):
            if dp != tgt and "_rollup" not in dp and not os.listdir(dp):
                try: os.rmdir(dp)
                except OSError: pass
        tot_files += len(want); tot_days += 1
        open(MAN, "a", encoding="utf-8").write(json.dumps({"ts": datetime.datetime.now().isoformat(), "target": tgt, "day": day, "zip": zp,
            "files": len(want), "zip_sha256": sha(open(zp, "rb").read()), "verified": True}) + "\n")
rc = {"job": "ROLLUP-" + t0.strftime("%y%m%d-%H%M%S"), "ts": t0.isoformat(), "keep_days": KEEP_DAYS, "days_packed": tot_days, "files_packed": tot_files,
      "days_failed_verification": fail_days, "content_lost": 0, "restore": "unzip <target>\\_rollup\\<day>.zip into <target>"}
open(r"D:\.RickOnLimits\CoSteward\receipts.jsonl", "a", encoding="utf-8").write(json.dumps(rc) + "\n"); print(json.dumps(rc))
