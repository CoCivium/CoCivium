"""CoHealth r0 - X2 self-measurement, SRE style. `probe` (every 5 min): one line to health.jsonl with each SLI.
`report`: SLO table over the last 7 days (availability %, freshness, error budget left). Single append-only file; $0; local.
SLIs: services listening (ollama, open-webui, rickbar, gateway), gateway answers a local triage call, last backup / discovery /
rollup receipt age, Synology client process, free disk. SLOs are targets, not claims."""
import json, os, socket, sys, datetime, urllib.request, subprocess
CS = r"D:\.RickOnLimits\CoSteward"; H = os.path.join(CS, "health.jsonl"); R = os.path.join(CS, "receipts.jsonl")
SLO = {"ollama": 0.99, "open-webui": 0.99, "rickbar": 0.95, "gateway": 0.99, "gateway_triage": 0.98,
       "backup_fresh": 0.99, "discovery_fresh": 0.99, "rollup_fresh": 0.99, "disk_ok": 0.999, "cotools": 0.95}
FRESH_H = {"backup_fresh": ("BACKUP-ROL-", 26), "discovery_fresh": ("DISC-", 26), "rollup_fresh": ("ROLLUP-", 26)}
def port(p):
    s = socket.socket(); s.settimeout(1.5)
    try: s.connect(("127.0.0.1", p)); return True
    except OSError: return False
    finally: s.close()
def triage():
    k = os.environ.get("LITELLM_MASTER_KEY") or subprocess.run(["pwsh", "-NoProfile", "-Command", "[Environment]::GetEnvironmentVariable('LITELLM_MASTER_KEY','User')"], capture_output=True, text=True).stdout.strip()
    body = json.dumps({"model": "steward", "max_tokens": 8, "messages": [{"role": "user", "content": "Triage only. Reply with exactly one word: LOCAL, ESCALATE or INDETERMINATE. Task: rename fooBar to snake_case"}]}).encode()
    try:
        req = urllib.request.Request("http://127.0.0.1:4000/v1/chat/completions", body, {"Authorization": "Bearer " + k, "Content-Type": "application/json"})
        return "LOCAL" in json.load(urllib.request.urlopen(req, timeout=30))["choices"][0]["message"]["content"]
    except Exception: return False
def last_receipt_age_h(prefix):
    last = None
    for l in open(R, encoding="utf-8"):
        try:
            o = json.loads(l)
            if str(o.get("job", "")).startswith(prefix): last = o["ts"]
        except Exception: pass
    if not last: return None
    t = datetime.datetime.fromisoformat(last); t = t if t.tzinfo else t.astimezone()
    return (datetime.datetime.now().astimezone() - t).total_seconds() / 3600
def probe():
    now = datetime.datetime.now().astimezone()
    sli = {"ollama": port(11434), "open-webui": port(8080), "rickbar": port(8767), "gateway": port(4000)}
    sli["gateway_triage"] = sli["gateway"] and triage()
    ages = {}
    for k, (pre, lim) in FRESH_H.items(): a = last_receipt_age_h(pre); ages[k] = None if a is None else round(a, 1); sli[k] = a is not None and a <= lim
    st = os.statvfs if hasattr(os, "statvfs") else None
    import shutil; free_gb = shutil.disk_usage("D:\\").free / 1e9; sli["disk_ok"] = free_gb > 200
    healed = []  # HEAL r1: restart our own services if down (W09 alone is a 15-min worst case)
    if not sli["gateway"]:
        subprocess.Popen(["pwsh", "-NoProfile", "-WindowStyle", "Hidden", "-File", CS + r"\gateway\Start-CoGateway.ps1"], creationflags=0x08000000 | 0x00000200, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); healed.append("gateway")
    if not port(4100) and os.path.exists(CS + r"\cotools\CoToolServer.py"):
        subprocess.Popen([os.path.expandvars(r"%APPDATA%\uv\tools\litellm\Scripts\python.exe"), CS + r"\cotools\CoToolServer.py"], creationflags=0x08000000 | 0x00000200, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL); healed.append("cotools")
    sli["cotools"] = port(4100)
    rec = {"ts": now.isoformat(), "sli": sli, "ages_h": ages, "free_gb_D": round(free_gb), "healed": healed}
    open(H, "a", encoding="utf-8").write(json.dumps(rec) + "\n"); print(json.dumps(rec))
def report(days=7):
    cut = datetime.datetime.now().astimezone() - datetime.timedelta(days=days); rows = []
    for l in open(H, encoding="utf-8"):
        o = json.loads(l)
        if datetime.datetime.fromisoformat(o["ts"]) >= cut: rows.append(o)
    out = [f"CoHealth SLO report: last {days}d, {len(rows)} probes"]
    for k, target in SLO.items():
        vals = [r["sli"].get(k) for r in rows if k in r["sli"]]
        if not vals: continue
        a = sum(1 for v in vals if v) / len(vals); budget = 1 - target; used = (1 - a) / budget if budget else 0
        out.append(f"  {k:16} {a*100:6.2f}%  target {target*100:.1f}%  error budget used {min(used,9.99)*100:5.0f}%  {'OK' if a >= target else 'BREACH'}")
    print("\n".join(out)); return out
if __name__ == "__main__":
    report() if len(sys.argv) > 1 and sys.argv[1] == "report" else probe()
