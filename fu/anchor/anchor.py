"""Keep a second record of FU's logs somewhere else, so that a rewritten log shows.

  python anchor.py <folder on another machine> <log.jsonl> [<log.jsonl> ...]

For each log it writes one line: how many lines there were, and a fingerprint of all of them. No text leaves this machine.
Every run first checks the log against every earlier line. Exit 0 = all agree. Exit 2 = a log no longer matches its past.

Honest limit: this protects lines up to the latest record, and only as far as the other place is out of reach of whoever
rewrites the log. If this machine can also rewrite that folder, turn on snapshots there, or the protection is only partial.
"""
import hashlib, json, os, sys, time
from pathlib import Path


def lines_of(p):
    raw = Path(p).read_bytes()
    return raw[:raw.rfind(b"\n") + 1].split(b"\n")[:-1]                    # ignore a line still being written


def digests(lines, wanted):
    h, out = hashlib.sha256(), {0: hashlib.sha256().hexdigest()}
    for i, l in enumerate(lines, 1):
        h.update(l.rstrip(b"\r") + b"\n")
        if i in wanted: out[i] = h.hexdigest()
    return out


def anchor(folder, log, host=None, now=None):
    log, folder = Path(log), Path(folder); host = host or os.environ.get("COMPUTERNAME") or "host"
    name = f"{host}__{log.resolve().parent.name}__{log.stem}.anchors.jsonl"; store = folder / name
    old = [json.loads(l) for l in store.read_text(encoding="utf-8").splitlines() if l.strip()] if store.exists() else []
    lines = lines_of(log); d = digests(lines, {a["n"] for a in old} | {len(lines)})
    bad = [a for a in old if d.get(a["n"]) != a["sha256"]]                  # also catches a log that got shorter
    if bad: return {"log": name, "ok": False, "first_mismatch": bad[0]["ts"], "lines": len(lines), "recorded": bad[0]["n"]}
    if not old or old[-1]["n"] != len(lines):
        folder.mkdir(parents=True, exist_ok=True)
        with store.open("a", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps({"ts": now or time.strftime("%Y-%m-%dT%H:%M:%S"), "n": len(lines), "sha256": d[len(lines)]}) + "\n"); f.flush(); os.fsync(f.fileno())
    return {"log": name, "ok": True, "lines": len(lines), "records_checked": len(old)}


if __name__ == "__main__":
    res = [anchor(sys.argv[1], p) for p in sys.argv[2:]]; print(json.dumps(res)); sys.exit(0 if all(r["ok"] for r in res) else 2)
