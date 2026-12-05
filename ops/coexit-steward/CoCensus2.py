"""CoCensus2 - one read-only walk: (A) CoLex pass 2: concepts vs IDs, full term table saved; (B) file-flood measurement:
files/bytes per folder (depth 3), growth per day for the heaviest folders. Deletes nothing. $0, local.
Outputs D:\\.RickOnLimits\\CoSteward\\colex_census\\{terms_full.json, CENSUS2.md, flood.json} + receipt."""
import json, os, re, sys, datetime, collections
sys.path.insert(0, r"D:\.RickOnLimits\CoSteward"); from CoIndex import colex_terms, norm
ROOTS = [r"D:\CoCivium", r"D:\.RickOnLimits", r"C:\Users\Owner\Desktop\InSeed"]
SKIP = re.compile(r"^(\.git|node_modules|\.venv|__pycache__|\.pytest_cache|Cache|Cache_Data|ChatGPT-Carry)$|secret|credential|bitwarden|vault|\.ssh", re.I)
EXT = (".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".ps1", ".py", ".html", ".htm", ".csv", ".js")
TERM = re.compile(r"(?<![A-Za-z0-9])Co[A-Z][A-Za-z0-9]{2,40}\+?")
OUT = r"D:\.RickOnLimits\CoSteward\colex_census"; os.makedirs(OUT, exist_ok=True)
t0 = datetime.datetime.now(); today = t0.date()
freq = collections.Counter(); filesw = collections.Counter()
dirn = collections.Counter(); dirb = collections.Counter(); dir7 = collections.Counter(); dirday = collections.defaultdict(collections.Counter)
def key(dp):
    parts = dp.split(os.sep); return os.sep.join(parts[:4])  # e.g. D:\CoCivium\CoFarm\<lane>
for root in ROOTS:
    for dp, dns, fns in os.walk(root, onerror=lambda e: None):
        dns[:] = [d for d in dns if not SKIP.search(d)]
        k = key(dp)
        for fn in fns:
            p = os.path.join(dp, fn); lp = "\\\\?\\" + p if len(p) >= 250 else p
            try: st = os.stat(lp)
            except OSError: continue
            dirn[k] += 1; dirb[k] += st.st_size
            d = datetime.date.fromtimestamp(st.st_mtime); age = (today - d).days
            if age < 7: dir7[k] += 1
            if age < 30: dirday[k][d.isoformat()] += 1
            if not fn.lower().endswith(EXT) or st.st_size > 2_000_000: continue
            try: txt = open(lp, encoding="utf-8", errors="ignore").read()
            except OSError: continue
            found = set(m.rstrip("+") for m in TERM.findall(txt))
            for m in found: filesw[m] += 1
            for m in TERM.findall(txt): freq[m.rstrip("+")] += 1
lex = {norm(v["term"]) for v in colex_terms().values()}
def kind(t):
    segs = re.findall(r"[A-Z][a-z]*|\d+", t)
    if re.search(r"\d", t) or re.search(r"(Min|Hour|Daily|Watchdog|Sampler|Receipt|Canary|Probe|Task|Job)$", t): return "id"
    return "concept" if len(segs) <= 3 else "compound"
terms = [{"term": t, "files": filesw[t], "mentions": freq[t], "kind": kind(t), "in_colex": norm(t) in lex} for t in freq if filesw[t] >= 2]
terms.sort(key=lambda x: -x["files"])
json.dump(terms, open(os.path.join(OUT, "terms_full.json"), "w", encoding="utf-8"))
byk = collections.Counter(x["kind"] for x in terms); unl = [x for x in terms if x["kind"] == "concept" and not x["in_colex"]]
heavy = sorted(dirn, key=lambda k: -dirn[k])[:25]
flood = [{"dir": k, "files": dirn[k], "gb": round(dirb[k] / 1e9, 2), "files_last7d": dir7[k], "per_day_30d": round(sum(dirday[k].values()) / 30, 1)} for k in heavy]
json.dump({"built": t0.isoformat(), "total_files": sum(dirn.values()), "total_gb": round(sum(dirb.values()) / 1e9, 1), "heaviest": flood}, open(os.path.join(OUT, "flood.json"), "w"), indent=1)
md = [f"# CoCensus2 ({t0:%Y-%m-%d %H:%M}) - read-only", "", "## A. CoLex pass 2 (terms in 2+ files)",
      f"concepts (<=3 word-parts, no digits): {byk['concept']} | compounds (4+ parts): {byk['compound']} | ids (digits/job suffixes): {byk['id']}",
      f"concepts already in CoLex: {sum(1 for x in terms if x['kind']=='concept' and x['in_colex'])} | concepts NOT in CoLex: {len(unl)}", "",
      "### Top 50 concepts missing from CoLex (by files)"] + [f"- {x['term']} ({x['files']} files)" for x in unl[:50]] + [
      "", "## B. File flood (measure only; nothing deleted)", f"total files: {sum(dirn.values())} | total GB: {round(sum(dirb.values())/1e9,1)}", "",
      "| folder | files | GB | new last 7d | avg/day (30d) |", "|---|---|---|---|---|"] + [f"| {f['dir']} | {f['files']} | {f['gb']} | {f['files_last7d']} | {f['per_day_30d']} |" for f in flood]
open(os.path.join(OUT, "CENSUS2.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
rc = {"job": "CENSUS2-" + t0.strftime("%y%m%d-%H%M%S"), "ts": t0.isoformat(), "concepts": byk["concept"], "compounds": byk["compound"], "ids": byk["id"],
      "concepts_not_in_colex": len(unl), "total_files": sum(dirn.values()), "secs": round((datetime.datetime.now() - t0).total_seconds(), 1), "deleted": 0, "frontier_calls": 0}
open(r"D:\.RickOnLimits\CoSteward\receipts.jsonl", "a", encoding="utf-8").write(json.dumps(rc) + "\n"); print(json.dumps(rc)); print("\n".join(md))
