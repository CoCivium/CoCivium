"""CoRegistry r0 - private account + session registry (metadata only; never secrets).
python CoRegistry.py list [kind|status]      python CoRegistry.py find <words>
python CoRegistry.py set <id> <field> <value>   (e.g. set chatgpt-mira status retire ; set chatgpt-main identity "personal Gmail account"
Every change appends to registry_changes.jsonl. Refuses values that look like secrets."""
import json, os, re, sys, datetime
D = os.path.dirname(os.path.abspath(__file__)); A = os.path.join(D, "accounts.json"); S = os.path.join(D, "sessions.json")
SECRET = re.compile(r"sk-[A-Za-z0-9_\-]{12,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|\b\d{13,19}\b|password|passwd|-----BEGIN", re.I)
def load(p): return json.load(open(p, encoding="utf-8"))
def show(x): print(f"{x['id']:22} {x.get('provider',''):26} {x.get('status',''):14} {x.get('plan',''):14} {x.get('identity','')}")
cmd = sys.argv[1] if len(sys.argv) > 1 else "list"; a = load(A)
if cmd == "list":
    f = sys.argv[2] if len(sys.argv) > 2 else ""
    for x in a["accounts"]:
        if not f or f in (x.get("kind",""), x.get("status","")) or f.lower() in x.get("provider","").lower(): show(x)
    print("--- sessions"); [print(f"{s['id']:50} {s['status']}") for s in load(S)["sessions"]]
elif cmd == "find":
    w = " ".join(sys.argv[2:]).lower()
    for x in a["accounts"] + load(S)["sessions"]:
        if w in json.dumps(x).lower(): print(json.dumps(x, ensure_ascii=False))
elif cmd == "set":
    i, field, val = sys.argv[2], sys.argv[3], " ".join(sys.argv[4:])
    if SECRET.search(val): sys.exit("refused: value looks like a secret (registry is metadata only)")
    for x in a["accounts"]:
        if x["id"] == i:
            old = x.get(field); x[field] = val
            if field != "verification": x["verification"] = f"set by Rick/agent {datetime.date.today()}"
            json.dump(a, open(A, "w", encoding="utf-8"), indent=1)
            open(os.path.join(D, "registry_changes.jsonl"), "a", encoding="utf-8").write(json.dumps({"ts": datetime.datetime.now().isoformat(), "id": i, "field": field, "old": old, "new": val}) + "\n")
            print("ok"); break
    else: sys.exit("no such id")
