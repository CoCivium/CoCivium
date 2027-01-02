"""Runs the grown programs against the promise.   python judge.py bodies.json result.json     (Linux, as root, somewhere that you can throw away)
Code written by an AI is a stranger's code. So: no imports or files in the text, another user, no network, no memory of ours, a few seconds."""
import collections, itertools, json, re, subprocess, sys, tempfile
from pathlib import Path
from promises import P
BAD = re.compile(r"\bimport\b|__|\bopen\s*\(|\beval\b|\bexec\b|\bcompile\b|\bglobals\b|\bprocess\b|\brequire\b|\bFunction\b|constructor|\bglobalThis\b|\bfetch\b|\bgetattr\b")
PY = "import json,sys\n{code}\nfor a in json.loads({cases!r}):\n    try: r=json.dumps({name}(*a),ensure_ascii=False)\n    except BaseException as e: r='ERROR'\n    sys.stdout.buffer.write((r+chr(10)).encode())\n"
JS = "{code}\nfor(const a of JSON.parse({cases})){{let r;try{{r=JSON.stringify({name}(...a));if(r===undefined)r='null'}}catch(e){{r='ERROR'}}console.log(r)}}\n"


def code(t): m = re.search(r"```[a-zA-Z]*\n(.*?)```", t, re.S); return (m[1] if m else t).strip()


def run(b):
    c = code(b["text"]); _, kept, silent = P[b["promise"]]; cases = json.dumps([a for a, _ in kept] + silent, ensure_ascii=False)
    if BAD.search(c): return None
    py = b["lang"] == "Python"; src = (PY.replace("{code}", c).replace("{cases!r}", repr(cases)).replace("{name}", b["promise"]) if py else JS.replace("{{", "{").replace("}}", "}").replace("{code}", c).replace("{cases}", json.dumps(cases)).replace("{name}", b["promise"]))
    with tempfile.TemporaryDirectory() as d:
        Path(d).chmod(0o755); f = Path(d) / ("x.py" if py else "x.js"); f.write_text(src, encoding="utf-8"); f.chmod(0o644)
        try: r = subprocess.run(["unshare", "-n", "setpriv", "--reuid=65534", "--regid=65534", "--clear-groups", "env", "-i", "PATH=/usr/bin:/bin:/usr/local/bin", "prlimit", "--cpu=5", *(["python3", "-I"] if py else [NODE]), str(f)], capture_output=True, timeout=15)
        except subprocess.TimeoutExpired: return None
    o = r.stdout.decode("utf-8", "replace").splitlines(); return o if len(o) == len(kept) + len(silent) else None


NODE = subprocess.run("readlink -f $(which node)", shell=True, capture_output=True, text=True).stdout.strip()
norm = lambda s: s if s == "ERROR" else json.dumps(json.loads(s), ensure_ascii=False)
if __name__ == "__main__":
    B = json.load(open(sys.argv[1], encoding="utf-8")); T = collections.defaultdict(lambda: [0, 0]); right = collections.defaultdict(list)
    for b in B:
        o = run(b); kept = P[b["promise"]][1]; ok = [bool(o) and o[i] != "ERROR" and json.loads(o[i]) == want for i, (_, want) in enumerate(kept)]; b["ran"] = bool(o); b["kept"] = sum(ok); b["fair"] = all(ok[3:]); b["all"] = all(ok); b["silent"] = [norm(x) for x in o[len(kept):]] if o else []
        for k in ((b["model"], b["examples"]), ("all", b["examples"]), ("promise", b["promise"], b["examples"]), ("lang", b["lang"], b["examples"])): T[k][0] += b["fair"]; T[k][1] += 1
        if b["all"]: right[b["promise"]].append(b)
    for k, (a, n) in sorted(T.items(), key=str): print(*k, f"{a} of {n} = {a / n:.0%}")
    print("never ran:", sum(not b["ran"] for b in B), "| kept every case, examples too:", sum(b["all"] for b in B))
    split = 0
    for name, L in right.items():
        for i, case in enumerate(P[name][2]):
            c = collections.Counter(b["silent"][i] for b in L); split += len(c) > 1; print(f"  {name}{tuple(case)}:", dict(c.most_common(5)), "" if len(c) > 1 else "  <- all agree")
    print("silent cases where good programs disagree:", split, "of", sum(len(P[n][2]) for n in right))
    json.dump([{k: v for k, v in b.items()} for b in B], open(sys.argv[2], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
