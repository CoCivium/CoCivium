"""FU health check v2 (master list items 136 and 151.1).

One bounded, read-only look at what FU depends on, written to one small JSON file the tray reads.
It never starts, stops, loads or repairs anything, and "up" is never a claim that a model answered well.

  RED    FU cannot do its job: kernel, Ollama, a required model, or CoInbox is down.
  AMBER  something beside FU needs a look: CoChat, scheduler, AutoEvo, disk.
  GREEN  every check passed at the time shown.

The tray runs this itself, so it still reports when the scheduler is dead or paused.
Standard library only. Prior art used: the kernel's own /health (alive) and /ready (dependencies) split,
and the candidate FU_Health_Lock_Client_Carry_R0 (stale or malformed evidence is never green).
"""
import argparse, datetime as dt, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path

SCHEMA = "CoCivium.FU.Health.v2"
REQUIRED = ("qwen3-embedding:0.6b", "qwen3:14b", "qwen3:4b")   # used only if the kernel cannot tell us
MAX_BODY = 2 * 1024 * 1024
NO_WINDOW = 0x08000000 if os.name == "nt" else 0


def get(url, timeout=4):
    """(status, parsed JSON or None). status None means nothing answered."""
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    try:
        with opener.open(url, timeout=timeout) as r:
            code, raw = r.status, r.read(MAX_BODY)
    except urllib.error.HTTPError as e:
        code, raw = e.code, e.read(MAX_BODY)
    except Exception:
        return None, None
    try:
        return code, json.loads(raw)
    except ValueError:
        return code, None


def row(name, level, ok, detail):
    return {"name": name, "level": level, "ok": bool(ok), "detail": detail}


def minutes_since(stamp, now):
    """Age of a local-time ISO stamp in minutes; None if unreadable or in the future."""
    try:
        t = dt.datetime.fromisoformat(stamp)
        age = (now - (t.timestamp())) / 60
    except (ValueError, TypeError, OverflowError):
        return None
    return age if age >= -2 else None


def tail(path, size=65536):
    try:
        with open(path, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - size))
            return f.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return []


def check_kernel(base):
    code, body = get(base + "/health")
    alive = code == 200 and isinstance(body, dict) and body.get("ok") is True
    if not alive:
        return row("FU kernel", "red", False, "not answering" if code is None else f"bad answer ({code})"), None
    _, ready = get(base + "/ready", timeout=6)
    return row("FU kernel", "red", True, "alive"), ready if isinstance(ready, dict) else None


def check_models(base, ready):
    code, body = get(base + "/api/tags")
    models = body.get("models") if isinstance(body, dict) else None
    if code != 200 or not isinstance(models, list):
        why = "not answering" if code is None else f"bad answer ({code})"
        return [row("Ollama", "red", False, why), row("Models", "red", False, "unknown while Ollama is down")]
    names = {m.get("name") or m.get("model") for m in models if isinstance(m, dict)}
    need = (ready or {}).get("required")
    need = need if isinstance(need, list) and need else list(REQUIRED)
    missing = [n for n in need if n not in names]
    rows = [row("Ollama", "red", True, f"{len(names)} models installed"),
            row("Models", "red", not missing, "missing " + ", ".join(missing) if missing else f"all {len(need)} FU models present")]
    if ready is not None and ready.get("ready") is not True and not missing:
        rows.append(row("Kernel to Ollama", "red", False, "kernel reports not ready although Ollama answers"))
    return rows


def git(clone, *args, timeout=15):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="never")
    try:
        p = subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, timeout=timeout,
                           env=env, creationflags=NO_WINDOW)
        return p.stdout.strip() if p.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def check_coinbox(clone, log, paused, prior, now, every=600):
    """Reachable, and actually being pulled. The watcher itself ignores failed pulls, so compare heads."""
    local = git(clone, "rev-parse", "HEAD") if Path(clone, ".git").exists() else None
    if not local:
        return row("CoInbox", "red", False, "local copy missing"), {}
    memo = prior if isinstance(prior, dict) else {}
    # GitHub is asked at most every ten minutes, or at once if the last answer was bad or our copy moved.
    if not (memo.get("remote") and memo.get("local") == local and 0 <= now - memo.get("asked", 0) < every):
        out = git(clone, "ls-remote", "origin", "refs/heads/main")
        remote = out.split()[0] if out else None
        behind = remote and remote != local
        since = memo.get("behind_since") if behind and memo.get("behind_since") else (now if behind else None)
        memo = {"asked": now, "local": local, "remote": remote, "behind_since": since}
    if not memo["remote"]:
        return row("CoInbox", "red", False, "GitHub not reachable"), memo
    if paused:
        return row("CoInbox", "red", True, "reachable; pickups paused by steward"), memo
    age = next((a for a in (minutes_since(l.split(" ")[0], now) for l in reversed(tail(log)) if " checked, " in l)
                if a is not None), None)
    if memo["behind_since"] and now - memo["behind_since"] > 40 * 60:
        return row("CoInbox", "red", False, "new packets on GitHub are not being pulled"), memo
    if age is None:
        return row("CoInbox", "red", False, "no pickup check on record"), memo
    if age > 60 * 6:
        return row("CoInbox", "red", False, f"last pickup check {age/60:.0f} h ago"), memo
    return row("CoInbox", "red", True, f"last pickup check {age:.0f} min ago"), memo


def check_scheduler(events, paused, now):
    if paused:
        return row("Scheduler", "amber", True, "paused by steward")
    last = None
    for line in reversed(tail(events)):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if isinstance(e, dict) and str(e.get("who", "")).startswith(("FU-scheduler", "FU-autoevo")):
            last = minutes_since(e.get("t"), now)
            break
    ok = last is not None and last <= 60
    return row("Scheduler", "amber", ok, "no activity on record" if last is None else f"last active {last:.0f} min ago")


def check_queue(events, paused, runs=3):
    """The queue file is touched on every run, so its age cannot show a queue that goes round in circles. The run records can."""
    if paused:
        return row("Queue", "amber", True, "paused by steward")
    said = []
    for line in reversed(tail(events)):
        try:
            d = str(json.loads(line).get("detail", ""))
        except (ValueError, AttributeError):
            continue
        m = re.match(r"lane: (\d+) checks finished, (\d+) waiting, (\d+) errors ?(.*)", d)
        if m and not m[4].startswith("the person is using"):        # stepping aside for a person is not being stuck
            said.append(m)
        if len(said) == runs:
            break
    stuck = len(said) == runs and all(m[1] == "0" and m[2] != "0" and m[3] != "0" for m in said)
    return row("Queue", "amber", not stuck, f"nothing finished in the last {runs} runs, {said[0][4]}" if stuck else "moving")


def check_autoevo(log, paused, now, limit_h=48):
    if paused:
        return row("AutoEvo", "amber", True, "paused by steward")
    try:
        age = (now - os.path.getmtime(log)) / 3600
    except OSError:
        return row("AutoEvo", "amber", False, "no run on record")
    return row("AutoEvo", "amber", age <= limit_h, f"last graded job {age:.0f} h ago")


def check_disk(paths, floor_gb=25):
    low, seen = [], []
    for p in paths:
        try:
            free = shutil.disk_usage(p).free / 1e9
        except OSError:
            low.append(f"{p} unreadable")
            continue
        seen.append(f"{p} {free:.0f} GB free")
        if free < floor_gb:
            low.append(f"{p} {free:.0f} GB free")
    return row("Disk", "amber", not low, "; ".join(low or seen))


def judge(rows):
    bad = [r for r in rows if not r["ok"]]
    if any(r["level"] == "red" for r in bad):
        return "RED"
    return "AMBER" if bad else "GREEN"


def summary(state, rows):
    if state == "GREEN":
        return "All checks passed"
    first = [r for r in rows if not r["ok"] and r["level"] == "red"] or [r for r in rows if not r["ok"]]
    return "; ".join(f"{r['name']}: {r['detail']}" for r in first)


def probe(cfg, prior=None, now=None):
    now = time.time() if now is None else now
    paused = Path(cfg["pause"]).exists()
    kernel, ready = check_kernel(cfg["kernel"])
    rows = [kernel, *check_models(cfg["ollama"], ready)]
    inbox, memo = check_coinbox(cfg["coinbox"], cfg["watchlog"], paused, (prior or {}).get("coinbox_memo"), now)
    code, _ = get(cfg["cochat"] + "/health")
    rows += [inbox, row("CoChat", "amber", code == 200, "answering" if code == 200 else "not answering"),
             check_scheduler(cfg["events"], paused, now), check_autoevo(cfg["evolog"], paused, now),
             check_queue(cfg["events"], paused),
             check_disk(cfg["disks"])]
    state = judge(rows)
    return {"schema": SCHEMA, "observed_epoch": int(now), "observed": dt.datetime.fromtimestamp(now).isoformat(timespec="seconds"),
            "state": state, "summary": summary(state, rows), "paused": paused, "checks": rows,
            "inference_verified": False, "coinbox_memo": memo}


def as_text(d):
    head = [f"FU health: {d['state']} at {d['observed']}", d["summary"], ""]
    return "\n".join(head + [f"[{'ok' if r['ok'] else r['level'].upper()}] {r['name']}: {r['detail']}" for r in d["checks"]]
                     + ["", "Read-only check. It does not prove a model gives good answers."]) + "\n"


def write(path, text):
    """Replace in one step, so the tray never reads half a file."""
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(os.path.abspath(path)), suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    for i in range(5):
        try:
            return os.replace(tmp, path)
        except PermissionError:      # Windows: a reader has it open for a moment
            time.sleep(0.2 * (i + 1))
    os.unlink(tmp)
    raise PermissionError(path)


def config():
    home = Path.home() / "Documents" / "CoPIA"
    temp = Path(tempfile.gettempdir())
    return {"kernel": os.environ.get("FU_KERNEL", "http://127.0.0.1:4200"),
            "ollama": os.environ.get("FU_OLLAMA", "http://127.0.0.1:11434"),
            "cochat": os.environ.get("FU_COCHAT", "http://127.0.0.1:8080"),
            "pause": home / "fu_sched" / "PAUSE", "events": home / "fu_sched" / "events.jsonl",
            "watchlog": home / "coinbox_watch" / "watch.log", "evolog": home / "lane" / "status.txt",
            "coinbox": temp / "CoInbox", "disks": ["C:\\", "D:\\"] if os.name == "nt" else ["/"]}


def main():
    ap = argparse.ArgumentParser(description="FU health check v2")
    ap.add_argument("--out", help="write JSON here, and a plain-text copy beside it (.txt)")
    a = ap.parse_args()
    prior = None
    if a.out:
        try:
            prior = json.loads(Path(a.out).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            pass
    d = probe(config(), prior if isinstance(prior, dict) else None)
    if a.out:
        write(a.out, json.dumps(d, indent=1))
        write(str(Path(a.out).with_suffix(".txt")), as_text(d))
    if sys.stdout:
        print(as_text(d), end="")
    return {"GREEN": 0, "AMBER": 1, "RED": 2}[d["state"]]


if __name__ == "__main__":
    sys.exit(main())
