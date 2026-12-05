"""DupHardlink - lossless de-duplication on the same volume. For each SHA-256-confirmed extra copy (coall_dupes_confirmed.json):
re-check size + SHA-256 against the kept copy immediately before acting, create a hard link to the kept copy at a temp name,
then swap it into the original path. Every path keeps resolving to identical bytes. Manifest + receipt. Undo: copies are
recreated by `copy` of the kept file to each path in the manifest (content identical)."""
import json, os, hashlib, datetime
out = r"D:\.RickOnLimits\CoSteward\colex_census"; plan = json.load(open(os.path.join(out, "coall_dupes_confirmed.json")))["plan_keep_earliest_path"]
L = lambda p: "\\\\?\\" + p if len(p) >= 250 and not p.startswith("\\\\?\\") else p
def sha(p):
    h = hashlib.sha256()
    with open(L(p), "rb") as f:
        for b in iter(lambda: f.read(8 << 20), b""): h.update(b)
    return h.hexdigest()
t0 = datetime.datetime.now(); man = open(os.path.join(out, "dup_hardlink_manifest.jsonl"), "a", encoding="utf-8"); freed = 0; linked = 0; skipped = 0
for g in plan:
    keep = g["keep"]
    try:
        if os.stat(L(keep)).st_size != g["bytes"] or sha(keep) != g["sha256"]: skipped += len(g["extra_copies"]); continue
    except OSError: skipped += len(g["extra_copies"]); continue
    for x in g["extra_copies"]:
        try:
            st = os.stat(L(x))
            if os.path.samefile(L(x), L(keep)): continue                      # already linked
            if st.st_size != g["bytes"] or sha(x) != g["sha256"]: skipped += 1; continue
            tmp = x + ".hl_tmp"; os.link(L(keep), L(tmp)); os.replace(L(tmp), L(x))
            freed += g["bytes"]; linked += 1
            man.write(json.dumps({"ts": datetime.datetime.now().isoformat(), "path": x, "linked_to": keep, "sha256": g["sha256"], "bytes": g["bytes"]}) + "\n"); man.flush()
        except OSError as e:
            skipped += 1; man.write(json.dumps({"path": x, "error": str(e)}) + "\n")
        if linked % 25 == 0: open(os.path.join(out, "dup_hardlink_progress.txt"), "w").write(f"linked {linked}, freed {freed/1e9:.1f} GB, skipped {skipped}, {datetime.datetime.now():%H:%M}\n")
rc = {"job": "DEDUP-" + t0.strftime("%y%m%d-%H%M%S"), "ts": t0.isoformat(), "method": "hardlink to SHA-256-identical kept copy (same volume)", "linked": linked, "freed_gb": round(freed / 1e9, 1),
      "skipped": skipped, "content_lost": 0, "paths_preserved": True, "manifest": os.path.join(out, "dup_hardlink_manifest.jsonl")}
open(r"D:\.RickOnLimits\CoSteward\receipts.jsonl", "a", encoding="utf-8").write(json.dumps(rc) + "\n")
