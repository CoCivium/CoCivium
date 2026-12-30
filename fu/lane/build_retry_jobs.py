"""Give the old lane's stuck jobs one fair chance here: two writers, graders from other families, then parked for good.
python -I build_retry_jobs.py <old autoevo folder> <lane folder>"""
import csv, json, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")      # Windows logs choke on other alphabets otherwise
old, lane = Path(sys.argv[1]), Path(sys.argv[2])
rows = list(csv.DictReader((old / "log.csv").open(encoding="utf-8-sig"))); ok = {re.sub(r"-try\d$", "", r["job"]) for r in rows if r["pass"] == "True"}
jobs = []
for p in sorted((old / "jobs").glob("*.json")):
    j = json.loads(p.read_text(encoding="utf-8-sig"))
    if p.stem in ok or j.get("repeat") or j.get("enabled") is False: continue
    src = (old / "inputs" / j["input"]).read_text(encoding="utf-8-sig") if j.get("input") else ""
    url = re.search(r"https?://\S+", src[:600]) if p.stem.startswith("essay_") else None
    jobs.append({"id": "retry-" + p.stem, "group": "retry", "kind": "draft", "priority": 3, "task": j["prompt"], "source": src[:24000], "rubric": j["rubric"],
                 "workers": ["gemma3:12b", "cocivium-steward:r2e"], "judges": ["phi4:14b", "qwen3:14b", "gemma3:12b"], **({"must_contain": [url[0].rstrip(".,)")]} if url else {})})
(lane / "queue").mkdir(parents=True, exist_ok=True); (lane / "queue" / "retry.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"retry_jobs": [j["id"] for j in jobs]}))
