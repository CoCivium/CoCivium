"""CoDrain ingest r0 - local only, $0. Reads CoCarry Catcher notes (### CoMemory / CoInventory / CoCarry),
splits them into items, marks every item UNVERIFIED (self-report), flags never_send items with the gateway's egress
rules (kept locally, boundary=private), dedupes by normalized text, measures topic coverage, writes ledger + status + receipt.
Run with the litellm tool python (it can import the guard):  python CoDrainIngest.py [carry_dir]"""
import hashlib, json, os, re, sys, datetime, glob
sys.path.insert(0, r"D:\.RickOnLimits\CoSteward\gateway")
from co_egress_guard import check  # same rules as the live gateway filter

CARRY = sys.argv[1] if len(sys.argv) > 1 else r"D:\.RickOnLimits\ChatGPT-Carry"
OUT = os.path.join(CARRY, "drained"); os.makedirs(OUT, exist_ok=True)
LEDGER = os.path.join(OUT, "ledger.jsonl"); STATUS = os.path.join(OUT, "DRAIN_STATUS.md")
now = datetime.datetime.now().astimezone().isoformat()
norm = lambda s: re.sub(r"\W+", " ", s.lower()).strip()

seen = set()
if os.path.exists(LEDGER):
    for line in open(LEDGER, encoding="utf-8"):
        try: seen.add(json.loads(line)["item_sha"])
        except Exception: pass

new, notes, sessions, topics, mem_tags = [], 0, set(), [], {}
for path in sorted(glob.glob(os.path.join(CARRY, "*.md"))):
    if os.path.basename(path).startswith("CoDrain-"): continue
    text = open(path, encoding="utf-8").read()
    m = re.search(r"^\s*(?:###\s*)?Co(Memory|Inventory|Carry)\s*$", text, re.M)
    if not m: continue
    kind = m.group(1).lower(); notes += 1
    note_sha = hashlib.sha256(text.encode()).hexdigest()
    sess = (re.search(r"^Session:\s*(.+)$", text, re.M) or [None, None])[1]
    if sess: sessions.add(sess.strip())
    section = {"memory": "memory", "inventory": "inventory", "carry": "carry"}[kind]
    for raw in text.splitlines():
        h = re.match(r"^##\s+(\w[\w ]*)", raw) or (kind == "carry" and re.match(r"^(Decisions|Facts|Open loops|Artifacts|Terms|Stale)\b", raw))
        if h: section = h.group(1).strip().split()[0].lower(); continue
        b = re.match(r"^\s*-\s+(.*\S)", raw)
        if not b: continue
        item = b.group(1)
        if item.lower() in ("none", "- none"): continue
        tag = None
        t = re.match(r"^\[(saved|instructions|history|limit)\]\s*(.*)", item)
        if t: tag, item = t.group(1), t.group(2)
        if kind == "inventory" and tag != "limit": topics.append(item.split("|")[0].strip())
        if kind == "memory" and tag: mem_tags[tag] = mem_tags.get(tag, 0) + 1
        sha = hashlib.sha256(norm(item).encode()).hexdigest()[:20]
        if sha in seen: continue
        seen.add(sha)
        hits = check(item)
        new.append({"item_sha": sha, "ts": now, "source_file": os.path.basename(path), "note_sha256": note_sha,
                    "kind": kind, "section": tag or section, "session": sess, "text": item,
                    "unsure": "(unsure)" in item, "verification": "UNVERIFIED (provider self-report)",
                    "boundary": "private", "boundary_rules": hits or ["default: provider drain is personal until reviewed"],
                    "status": "stale" if section == "stale" else "candidate"})

with open(LEDGER, "a", encoding="utf-8") as f:
    for r in new: f.write(json.dumps(r, ensure_ascii=False) + "\n")
allrows = [json.loads(l) for l in open(LEDGER, encoding="utf-8")] if os.path.exists(LEDGER) else []
carried = " ".join(norm((r.get("session") or "") + " " + r["text"]) for r in allrows if r["kind"] == "carry")
covered = [t for t in topics if norm(t) and norm(t) in carried]
by = lambda k: {v: sum(1 for r in allrows if r.get(k) == v) for v in sorted({r.get(k) for r in allrows if r.get(k) is not None}, key=str)}
lines = [f"# CoDrain status ({now})", "",
         f"Notes read: {notes} | new items this run: {len(new)} | ledger items: {len(allrows)}",
         f"Sessions carried: {len(sessions)} | inventory topics: {len(topics)} | topics with a carry: {len(covered)}"
         + (f" ({100*len(covered)//len(topics)}%)" if topics else ""),
         f"Memory items by tag: {mem_tags}", f"Items by kind: {by('kind')}", f"Items by section: {by('section')}",
         f"Boundary: {by('boundary')} (ALL drained items private by default; never_send rule hits: {sum(1 for r in allrows if not str(r['boundary_rules'][0]).startswith('default'))})",
         f"Unsure items: {sum(1 for r in allrows if r.get('unsure'))} | stale: {sum(1 for r in allrows if r['status']=='stale')}",
         "", "## Topics not yet carried"] + [f"- {t}" for t in topics if t not in covered] + [
         "", "## Deletion gate (CoGuardian)",
         "Account deletion stays HOLD until: CoMemory captured, CoInventory captured, every inventory topic you care about",
         "has a carry, and Rick decides. Every item is UNVERIFIED until checked against repo / receipts."]
open(STATUS, "w", encoding="utf-8").write("\n".join(lines) + "\n")
rc = {"job": "DRAIN-" + datetime.datetime.now().strftime("%y%m%d-%H%M%S"), "ts": now, "carry_dir": CARRY, "notes": notes,
      "new_items": len(new), "ledger_items": len(allrows), "sessions": len(sessions), "topics": len(topics),
      "topics_covered": len(covered), "private_items": sum(1 for r in allrows if r["boundary"] == "private"), "rule_hits": sum(1 for r in allrows if not str(r["boundary_rules"][0]).startswith("default")), "frontier_calls": 0}
with open(os.path.join(OUT, "receipts.jsonl"), "a", encoding="utf-8") as f: f.write(json.dumps(rc) + "\n")
print(json.dumps(rc)); print(open(STATUS, encoding="utf-8").read())
