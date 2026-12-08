"""CoDora r0 - DORA delivery metrics from GitHub + receipts (read-only). Last 30 days, CoCivium/CoCivium + CoCivium/InSeed.
deploy frequency = merged PRs/day; lead time = PR open->merge median; change failure rate = share of merged PRs whose title says
revert/hotfix/rollback/fix-of-fix; MTTR = median of CHAOS receipts. Writes dora.json + receipt."""
import json, subprocess, statistics, datetime, collections
CS = r"D:\.RickOnLimits\CoSteward"; since = (datetime.datetime.utcnow() - datetime.timedelta(days=30)).strftime("%Y-%m-%d")
def gh(q):
    r = subprocess.run(["gh", "pr", "list", "--repo", q, "--state", "merged", "--limit", "1000", "--search", f"merged:>={since}", "--json", "number,title,createdAt,mergedAt,author"], capture_output=True, text=True)
    return json.loads(r.stdout or "[]")
P = lambda s: datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
out = {"window_days": 30, "since": since, "repos": {}}
for repo in ("CoCivium/CoCivium", "CoCivium/InSeed"):
    prs = gh(repo)
    lead = [(P(p["mergedAt"]) - P(p["createdAt"])).total_seconds() / 3600 for p in prs]
    fail = [p for p in prs if any(w in p["title"].lower() for w in ("revert", "hotfix", "rollback", "fix-of-fix", "regression"))]
    days = collections.Counter(P(p["mergedAt"]).date().isoformat() for p in prs)
    out["repos"][repo] = {"merged_prs": len(prs), "deploys_per_day": round(len(prs) / 30, 2), "active_days": len(days),
                          "lead_time_hours_median": round(statistics.median(lead), 2) if lead else None,
                          "lead_time_hours_p90": round(sorted(lead)[int(len(lead) * 0.9) - 1], 2) if len(lead) >= 10 else None,
                          "change_failure_rate": round(len(fail) / len(prs), 3) if prs else None}
mttr = []
for l in open(f"{CS}\\receipts.jsonl", encoding="utf-8"):
    try:
        o = json.loads(l)
        if str(o.get("job", "")).startswith("CHAOS-") and o.get("mttr_seconds") is not None: mttr.append(o["mttr_seconds"])
    except Exception: pass
out["mttr_seconds_median"] = statistics.median(mttr) if mttr else None; out["chaos_runs"] = len(mttr)
json.dump(out, open(f"{CS}\\dora.json", "w"), indent=1)
open(f"{CS}\\receipts.jsonl", "a", encoding="utf-8").write(json.dumps({"job": "DORA-" + datetime.datetime.now().strftime("%y%m%d-%H%M%S"), "ts": datetime.datetime.now().astimezone().isoformat(), **{k: v for k, v in out.items() if k != "repos"}, "repos": out["repos"]}) + "\n")
print(json.dumps(out, indent=1))
