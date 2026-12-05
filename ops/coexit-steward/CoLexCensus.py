"""CoLex census r0 - read-only. Counts distinct coined Co-terms IN USE across text files (CoCivium tree, repo snapshot,
.RickOnLimits) vs terms LISTED in CoLex (term/coterm/name fields). Skips secret-named and unreadable folders, files >2MB.
Writes D:\\.RickOnLimits\\CoSteward\\colex_census\\{census.json, CENSUS.md} + receipt. $0, local."""
import json, os, re, sys, datetime, collections, subprocess
sys.path.insert(0, r"D:\.RickOnLimits\CoSteward"); from CoIndex import colex_terms, norm
ROOTS = [r"D:\CoCivium", r"D:\.RickOnLimits", r"C:\Users\Owner\Desktop\InSeed"]
SKIP = re.compile(r"^(\.git|node_modules|\.venv|__pycache__|\.pytest_cache|Cache|Cache_Data|ChatGPT-Carry)$|secret|credential|bitwarden|vault|\.ssh", re.I)
EXT = (".md", ".txt", ".json", ".jsonl", ".yaml", ".yml", ".ps1", ".py", ".html", ".htm", ".csv", ".js")
TERM = re.compile(r"(?<![A-Za-z0-9])Co[A-Z][A-Za-z0-9]{2,40}\+?")
OUT = r"D:\.RickOnLimits\CoSteward\colex_census"; os.makedirs(OUT, exist_ok=True)
t0 = datetime.datetime.now(); freq = collections.Counter(); files_with = collections.Counter(); nfiles = nbytes = 0
for root in ROOTS:
    for dp, dns, fns in os.walk(root, onerror=lambda e: None):
        dns[:] = [d for d in dns if not SKIP.search(d)]
        for fn in fns:
            if not fn.lower().endswith(EXT): continue
            p = os.path.join(dp, fn)
            if len(p) >= 250: p = "\\\\?\\" + p
            try:
                if os.path.getsize(p) > 2_000_000: continue
                txt = open(p, encoding="utf-8", errors="ignore").read()
            except OSError: continue
            nfiles += 1; nbytes += len(txt); found = set()
            for m in TERM.findall(txt): freq[m.rstrip("+")] += 1; found.add(m.rstrip("+"))
            for k in found: files_with[k] += 1
    # also term names inside filenames are already covered by file contents in most lanes; skip
lex = colex_terms(); lexn = {norm(v["term"]) for v in lex.values()}
inuse = {k: v for k, v in freq.items() if files_with[k] >= 2}          # used in >= 2 files = a real term, not a one-off
listed = [k for k in inuse if norm(k) in lexn]
top_unlisted = sorted((k for k in inuse if norm(k) not in lexn), key=lambda k: -files_with[k])[:200]
res = {"built": t0.isoformat(), "files_scanned": nfiles, "mb_scanned": round(nbytes / 1e6, 1), "distinct_any": len(freq),
       "distinct_in_2plus_files": len(inuse), "colex_listed_terms": len(lex), "in_use_and_listed": len(listed),
       "top_unlisted": [{"term": k, "files": files_with[k], "mentions": freq[k]} for k in top_unlisted]}
json.dump(res, open(os.path.join(OUT, "census.json"), "w", encoding="utf-8"), indent=1)
md = [f"# CoLex census ({t0:%Y-%m-%d %H:%M}) - read-only, local", "",
      f"Files scanned: {nfiles} ({res['mb_scanned']} MB of text)",
      f"Distinct Co-terms (any use): {len(freq)} | used in 2+ files: {len(inuse)}",
      f"Listed in CoLex (term/coterm/name fields): {len(lex)} | in use AND listed: {len(listed)} | in use, NOT listed: {len(inuse)-len(listed)}", "",
      "## Most-used terms CoLex does not list (top 60, by files)"] + [f"- {x['term']}  ({x['files']} files, {x['mentions']} mentions)" for x in res["top_unlisted"][:60]]
open(os.path.join(OUT, "CENSUS.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
rc = {"job": "LEX-" + t0.strftime("%y%m%d-%H%M%S"), "ts": t0.isoformat(), **{k: res[k] for k in ("files_scanned","mb_scanned","distinct_any","distinct_in_2plus_files","colex_listed_terms","in_use_and_listed")},
      "secs": round((datetime.datetime.now() - t0).total_seconds(), 1), "frontier_calls": 0}
open(r"D:\.RickOnLimits\CoSteward\receipts.jsonl", "a", encoding="utf-8").write(json.dumps(rc) + "\n"); print(json.dumps(rc)); print("\n".join(md[:20]))
