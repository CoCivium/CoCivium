"""CoIndex r0 - local-only map from CoInventory topics (ChatGPT drain) to real paths on X2 and in the repo.
Matches NAMES only (never reads file contents). Skips unreadable and secret/credential-named folders.
Output stays on X2 (inventory holds personal topics): ChatGPT-Carry\\drained\\coindex.json + COINDEX.md + receipt.
Usage: python CoIndex.py            (build)     python CoIndex.py find <words>   (query topics + paths)"""
import json, os, re, subprocess, sys, datetime, collections
DR = r"D:\.RickOnLimits\ChatGPT-Carry\drained"; LEDGER = os.path.join(DR, "ledger.jsonl"); OUT = os.path.join(DR, "coindex.json")
ROOTS = [r"D:\CoCivium", r"D:\.RickOnLimits", r"C:\Users\Owner\Desktop\InSeed"]
SKIPDIR = re.compile(r"^(\.git|node_modules|\.venv|__pycache__|\.pytest_cache)$|secret|credential|bitwarden|vault|\.ssh|keys?$", re.I)
norm = lambda s: re.sub(r"[^a-z0-9]+", "", s.lower())

def topics():
    seen, out = set(), []
    for l in open(LEDGER, encoding="utf-8"):
        r = json.loads(l)
        if r["kind"] != "inventory" or r["section"] == "limit": continue
        parts = [p.strip() for p in r["text"].split("|")]
        name = re.sub(r"\s*\(unsure\)", "", parts[0]).strip()
        if norm(name) in seen or len(norm(name)) < 4: continue
        seen.add(norm(name)); out.append({"topic": name, "desc": parts[1] if len(parts) > 1 else "", "period": parts[2] if len(parts) > 2 else ""})
    return out

def names():
    for root in ROOTS:
        for dp, dns, fns in os.walk(root, onerror=lambda e: None):
            dns[:] = [d for d in dns if not SKIPDIR.search(d)]
            for n in dns: yield ("dir", os.path.join(dp, n), n)
            for n in fns: yield ("file", os.path.join(dp, n), n)
    tree = subprocess.run(["git", "-C", r"C:\Users\Owner\CoCivium", "ls-tree", "-r", "--name-only", "origin/main"], capture_output=True, text=True).stdout.splitlines()
    for p in tree: yield ("repo", "CoCivium@origin/main:" + p, os.path.basename(p))

COLEX_SRC = [r"D:\CoCivium\CoFarm\COLEX\coterm_candidates", r"D:\CoCivium\CoLex", r"D:\CoCivium\CoFarm\advisories\CoAllReBind"]

def colex_terms():
    """Read-only: collect 'term' values from CoLex json/jsonl (bind to priors, do not duplicate)."""
    terms = {}
    def walk(o, src):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("term", "coterm", "name") and isinstance(v, str) and v.startswith("Co") and 4 <= len(v) <= 60:
                    terms.setdefault(norm(v), {"term": v, "src": src})
                else: walk(v, src)
        elif isinstance(o, list): [walk(x, src) for x in o]
    for root in COLEX_SRC:
        for dp, dns, fns in os.walk(root, onerror=lambda e: None):
            for fn in fns:
                p = os.path.join(dp, fn)
                if len(p) >= 250: p = "\\\\?\\" + p
                try:
                    if not fn.lower().endswith((".json", ".jsonl")) or os.path.getsize(p) > 5_000_000: continue
                except OSError: continue
                try:
                    if fn.endswith(".jsonl"): [walk(json.loads(l), p) for l in open(p, encoding="utf-8-sig") if l.strip()]
                    else: walk(json.load(open(p, encoding="utf-8-sig")), p)
                except Exception: pass
    return terms

def build():
    t0 = datetime.datetime.now(); tps = topics(); lex = colex_terms()
    for t in tps:
        e = lex.get(norm(t["topic"]))
        t["colex"] = bool(e); t["colex_src"] = e["src"] if e else None
    inv = {norm(t["topic"]) for t in tps}
    lex_only = sorted(v["term"] for k, v in lex.items() if k not in inv)
    keys = {norm(t["topic"]): t for t in tps}
    # also match the topic name with its trailing "+" dropped and multiword names without spaces
    hits = collections.defaultdict(list); n_entries = 0
    for kind, path, name in names():
        n_entries += 1; nn = norm(name)
        if len(nn) < 4: continue
        for k in keys:
            if k in nn and (len(k) >= 6 or nn.startswith(k)):
                if len(hits[k]) < 25: hits[k].append({"kind": kind, "path": path})
    idx = [{**t, "hits": hits.get(norm(t["topic"]), []), "hit_count": len(hits.get(norm(t["topic"]), []))} for t in tps]
    json.dump({"built": t0.isoformat(), "entries_scanned": n_entries, "colex_terms": len(lex), "colex_only_terms": lex_only, "topics": idx}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    found = [i for i in idx if i["hit_count"]]; missing = [i for i in idx if not i["hit_count"]]
    md = [f"# CoIndex ({t0:%Y-%m-%d %H:%M}) - inventory topics -> real paths (names only, local)", "",
          f"Topics: {len(idx)} | with local/repo evidence: {len(found)} ({100*len(found)//max(1,len(idx))}%) | no match by name: {len(missing)} | entries scanned: {n_entries}",
          f"CoLex (read-only, sandbox/not canon): {len(lex)} terms | inventory topics already in CoLex: {sum(1 for i in idx if i['colex'])} | CoLex terms ChatGPT never recalled: {len(lex_only)}", "",
          "## Best-evidenced topics (most matches)"] + [f"- **{i['topic']}** ({i['hit_count']}): " + "; ".join(h["path"] for h in i["hits"][:3]) for i in sorted(found, key=lambda x: -x["hit_count"])[:40]] + [
          "", "## Topics with no name match (chat-only, renamed, or never built)"] + [f"- {i['topic']} | {i['desc']}" + (" | in CoLex" if i["colex"] else "") for i in missing] + ["", "## CoLex terms absent from the ChatGPT inventory (first 60)"] + [f"- {x}" for x in lex_only[:60]]
    open(os.path.join(DR, "COINDEX.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    rc = {"job": "INDEX-" + t0.strftime("%y%m%d-%H%M%S"), "ts": t0.isoformat(), "topics": len(idx), "with_evidence": len(found), "no_match": len(missing),
          "entries_scanned": n_entries, "colex_terms": len(lex), "topics_in_colex": sum(1 for i in idx if i["colex"]), "colex_only": len(lex_only), "secs": round((datetime.datetime.now() - t0).total_seconds(), 1), "content_read": False, "frontier_calls": 0}
    open(r"D:\.RickOnLimits\CoSteward\receipts.jsonl", "a", encoding="utf-8").write(json.dumps(rc) + "\n"); print(json.dumps(rc))

def find(q):
    words = [norm(w) for w in q if norm(w)]; idx = json.load(open(OUT, encoding="utf-8"))["topics"]
    for i in idx:
        blob = norm(i["topic"] + " " + i["desc"])
        if all(w in blob for w in words):
            print(f"== {i['topic']} | {i['desc']} | {i['period']}" + (" | CoLex" if i.get("colex") else ""))
            for h in i["hits"][:8]: print(f"   {h['kind']:5} {h['path']}")
    for l in open(LEDGER, encoding="utf-8"):
        r = json.loads(l)
        if r["kind"] != "inventory" and all(w in norm(r["text"]) for w in words): print(f"   [{r['kind']}/{r['section']}] {r['text'][:160]}")

if __name__ == "__main__":
    find(sys.argv[2:]) if len(sys.argv) > 1 and sys.argv[1] == "find" else build()
