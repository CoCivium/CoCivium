"""Share one lane's work between several computers, then bring it home.   Standard library only.

  python -I federate.py split <home lane> <share folder> <node> <node> ... [--both 0.1]
  python -I fu_lane.py <share folder>/<node>          (run this on each computer; a share is an ordinary lane)
  python -I federate.py merge <home lane> <share folder>/<node> ...

split   gives each unfinished job to one node, and about one in ten (--both) to two nodes, to be compared.
merge   checks every receipt and file a node sends back. A share that does not check out is refused whole.
        New results join the home ledger with the node's name. Where two nodes did the same job, it reports agreement.
A receipt chain shows that a record is unbroken, not that the node was honest. Doing some work twice is what tests that.
Use only computers whose owner has agreed, and put nothing private in a job that leaves home.
"""
import argparse, importlib.util, json, re, sys
from pathlib import Path
_s = importlib.util.spec_from_file_location("fu_lane", Path(__file__).with_name("fu_lane.py")); L = importlib.util.module_from_spec(_s); _s.loader.exec_module(L)


def jobs_of(root):
    out = {}
    for p in sorted((Path(root) / "queue").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        for j in d if isinstance(d, list) else [d]: out.setdefault(L.sha(json.dumps(j, sort_keys=True, ensure_ascii=False)), j)
    return out


def split(home, share, nodes, both=0.1):
    if len(set(nodes)) < len(nodes) or not all(re.fullmatch(r"[A-Za-z0-9_-]{1,30}", n) for n in nodes): raise ValueError("node names must be different, and only letters, digits, _ or -")
    done = L.Lane(home, None).done; give = {n: [] for n in nodes}; twice = 0
    for i, (k, j) in enumerate((k, j) for k, j in jobs_of(home).items() if k not in done):
        give[nodes[i % len(nodes)]].append(j)
        if len(nodes) > 1 and int(k[:8], 16) / 2 ** 32 < both: give[nodes[(i + 1) % len(nodes)]].append(j); twice += 1      # chosen by the job's own hash, so nobody picks
    for n, js in give.items():
        q = Path(share) / n / "queue"; q.mkdir(parents=True, exist_ok=True)
        (q / "share.json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"given": {n: len(j) for n, j in give.items()}, "done_twice": twice}


def check(root):
    """Return (receipts, None) or (None, why this share is refused)."""
    root = Path(root); f = root / "ledger.jsonl"; prev, out = "", []
    if not f.exists(): return [], None
    for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
        try: r = json.loads(line)
        except ValueError: return None, f"line {i} cannot be read"
        if r["prev"] != L.sha(prev): return None, f"the chain breaks at line {i}"
        if Path(r["file"]).name != r["file"] or "\\" in r["file"]: return None, f"line {i} names a file outside its folder"
        p = root / "out" / r["file"]
        if not p.is_file() or L.sha(p.read_bytes().decode("utf-8", "replace")) != r["file_sha256"]: return None, f"line {i}: the file does not match its receipt"
        out.append(r); prev = line
    return out, None


def merge(home, shares):
    h = L.Lane(home, None); known = jobs_of(home); rep = {"added": 0, "already_here": 0, "not_our_job": 0, "refused": {}, "same_job_twice": 0, "agreed": 0, "differed": []}
    have = {r["job"]: r for r in h._read(h.ledgerf)}
    for s in map(Path, shares):
        recs, why = check(s)
        if why: rep["refused"][s.name] = why; continue
        for r in recs:
            k = r["job"]
            if k not in known: rep["not_our_job"] += 1; continue
            if k in have:
                old = have[k]
                if old.get("node", "home") == s.name: rep["already_here"] += 1; continue
                rep["same_job_twice"] += 1; same = (old["status"], old.get("answer")) == (r["status"], r.get("answer")); rep["agreed"] += same
                if not same: rep["differed"].append(r["id"])
                continue
            text = (s / "out" / r["file"]).read_bytes(); (h.root / "out" / r["file"]).write_bytes(text)
            last = h.ledgerf.read_text(encoding="utf-8").splitlines()[-1] if h.ledgerf.exists() and h.ledgerf.stat().st_size else ""
            new = {**r, "node": s.name, "prev": L.sha(last)}; h._append(h.ledgerf, new); have[k] = new; rep["added"] += 1
    return rep


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    a = argparse.ArgumentParser(); a.add_argument("do", choices=["split", "merge"]); a.add_argument("home"); a.add_argument("rest", nargs="+"); a.add_argument("--both", type=float, default=0.1); o = a.parse_args()
    print(json.dumps(split(o.home, o.rest[0], o.rest[1:], o.both) if o.do == "split" else merge(o.home, o.rest), indent=1))
