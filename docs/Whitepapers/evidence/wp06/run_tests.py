"""WP06 pilot tests. See PROTOCOL.md.   python run_tests.py <path to fu_kernel.py> <results.json>"""
import hashlib, importlib.util, json, os, random, re, shutil, subprocess, sys, tempfile, threading
from pathlib import Path
import numpy as np

KERNEL, OUT = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
HERE = Path(__file__).resolve().parent
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()


def fresh(root):
    """The real kernel module, pointed at an empty memory folder, with stand-ins for both models."""
    shutil.copy(KERNEL, root / "fu_kernel.py")
    spec = importlib.util.spec_from_file_location("fu_kernel_under_test", root / "fu_kernel.py")
    k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
    k.MEM.mkdir()
    for a in (["init", "-q"], ["config", "user.name", "t"], ["config", "user.email", "t@example.invalid"], ["config", "commit.gpgsign", "false"]):
        subprocess.run(["git", *a], cwd=k.MEM, check=True, capture_output=True)
    def embed(text):
        v = np.random.default_rng(int(sha(text.lower())[:8], 16)).normal(size=64).astype(np.float32)
        return v / np.linalg.norm(v)
    k.embed = embed
    k.ollama_chat = lambda model, messages, temperature=0.6, fmt=None: json.dumps(
        {"facts": [messages[0]["content"].split("MESSAGE:")[-1].strip()]})
    return k


def git(cwd, *a):
    return subprocess.run(["git", *a], cwd=cwd, capture_output=True).stdout


def in_git(mem, needle):
    """Every blob git still stores, reachable or not."""
    ids = [l.split()[0] for l in git(mem, "cat-file", "--batch-all-objects", "--batch-check").decode().splitlines() if " blob " in l]
    return any(needle in git(mem, "cat-file", "blob", i) for i in ids)


def drop_lines(p, marker):
    if p.exists():
        p.write_text("".join(l for l in p.read_text(encoding="utf-8").splitlines(True) if marker not in l), encoding="utf-8")


def forget_prototype(mem, marker):
    """Prototype only: clean active files and the chat log, then replace history with one fresh commit."""
    for n in ("human.md", "archival.jsonl", "conversation.jsonl"):
        drop_lines(mem / n, marker)
    shutil.rmtree(mem / ".git")
    for a in (["init", "-q"], ["config", "user.name", "t"], ["config", "user.email", "t@example.invalid"], ["config", "commit.gpgsign", "false"], ["add", "-A"], ["commit", "-q", "-m", "after forget"]):
        git(mem, *a)


def test_a(arm):
    places = ["human.md", "archival.jsonl", "search results", "assembled prompt", "chat log", "receipts", "other files", "git history", "returns after restore"]
    found = {p: 0 for p in places}; anywhere = 0; learned = 0; history_kept = 0
    for i in range(20):
        with tempfile.TemporaryDirectory() as d:
            k = fresh(Path(d)); mark = f"zq{sha(str(i))[:10]}"; fact = f"My invented allergy code is {mark}"
            k._read("human.md", k.DEFAULT_HUMAN); k.log_turn("user", fact); k.log_turn("assistant", "Noted.")
            k.write_receipt("reply", model="stand-in", q_sha=sha(fact)[:16], a_sha=sha("Noted.")[:16])
            k.learn(fact, "Noted."); k._git_commit("beat")
            learned += mark in (k.MEM / "human.md").read_text() and mark in (k.MEM / "archival.jsonl").read_text()
            if arm == "today":
                drop_lines(k.MEM / "human.md", mark); drop_lines(k.MEM / "archival.jsonl", mark); k._git_commit("person removed a fact")
            elif arm == "tool":        # added after the first run, when fu/forget.py was written
                sys.path.insert(0, str(KERNEL.parent)); import forget
                before = git(k.MEM, "rev-list", "--count", "HEAD"); forget.forget(k.MEM, mark)
                history_kept += int(git(k.MEM, "rev-list", "--count", "HEAD")) >= int(before)
            else:
                forget_prototype(k.MEM, mark)
            rd = lambda n: (k.MEM / n).read_text(encoding="utf-8") if (k.MEM / n).exists() else ""
            q = f"What is my allergy code {mark}?"
            hit = {"human.md": mark in rd("human.md"), "archival.jsonl": mark in rd("archival.jsonl"),
                   "search results": any(mark in t for _, t in k.archival_search(fact)),
                   "assembled prompt": mark in k.system_prompt("What is my allergy code?"),
                   "chat log": mark in rd("conversation.jsonl"), "receipts": mark in rd("receipts.jsonl"),
                   "git history": in_git(k.MEM, mark.encode())}
            known = {"human.md", "archival.jsonl", "conversation.jsonl", "receipts.jsonl"}
            hit["other files"] = any(mark.encode() in p.read_bytes() for p in k.MEM.rglob("*") if p.is_file() and ".git" not in p.parts and p.name not in known)
            back = False
            for c in git(k.MEM, "log", "--format=%H", "--", "human.md").decode().split():
                git(k.MEM, "checkout", "-q", c, "--", "human.md"); back |= mark in rd("human.md")
            hit["returns after restore"] = back
            for p in places: found[p] += bool(hit[p])
            anywhere += any(hit.values())
    return {"facts": 20, "learned_first": learned, "still_found_by_place": found, "facts_found_somewhere": anywhere,
            **({"history_length_kept": history_kept} if arm == "tool" else {})}


def relink(rows, start):
    for i in range(max(start, 0), len(rows)):
        rows[i]["prev"] = sha(json.dumps(rows[i - 1], ensure_ascii=False) if i else "")[:16]
    return rows


def alter(rows, kind, rng, careful):
    r = [dict(x) for x in rows]; n = len(r)
    if kind == "edit": i = rng.randrange(n); r[i]["a_sha"] = sha(str(rng.random()))[:16]
    elif kind == "model": i = rng.randrange(n); r[i]["model"] = "a-different-model"
    elif kind == "delete": i = rng.randrange(n); del r[i]
    else:
        i, j = sorted(rng.sample(range(n), 2)); r[i], r[j] = r[j], r[i]
    if careful: relink(r, i if i else 0)
    return r


def test_b():
    rng = random.Random(20261230)
    with tempfile.TemporaryDirectory() as d:
        k = fresh(Path(d))
        for i in range(200):
            k.write_receipt("reply", model="qwen3:14b", q_sha=sha(f"q{i}")[:16], a_sha=sha(f"a{i}")[:16])
        lines = (k.MEM / "receipts.jsonl").read_text(encoding="utf-8").splitlines(); rows = [json.loads(l) for l in lines]
    head = lambda n: sha("\n".join(lines[:n]))
    anchors = {"links only": [], "end recorded": [[200, head(200)]], "every 25, up to date": [[n, head(n)] for n in range(25, 201, 25)],
               "every 25, last 25 not yet recorded": [[n, head(n)] for n in range(25, 176, 25)]}
    kinds = (["edit"] * 13 + ["delete"] * 13 + ["reorder"] * 12 + ["model"] * 12)
    out = {}
    with tempfile.TemporaryDirectory() as d:
        truth = {}
        jobs = [("careless", x) for x in kinds] + [("careful", x) for x in kinds] + [("untouched", None)] * 50
        rng.shuffle(jobs)
        for who, kind in jobs:
            r = rows if kind is None else alter(rows, kind, rng, who == "careful")
            name = f"{rng.getrandbits(64):016x}.jsonl"
            (Path(d) / name).write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in r) + "\n", encoding="utf-8")
            truth[name] = (who, kind)
        for label, a in anchors.items():
            (Path(d) / "anchors.json").write_text(json.dumps(a))
            v = json.loads(subprocess.run([sys.executable, "-I", str(HERE / "auditor.py"), d, "--legacy-pilot"], capture_output=True, text=True, check=True).stdout)
            res = {}
            for who in ("careless", "careful"):
                names = [n for n, t in truth.items() if t[0] == who]
                missed = [truth[n][1] for n in names if v[n]]
                res[who] = {"altered": len(names), "caught": len(names) - len(missed), "missed": len(missed), "missed_kinds": {x: missed.count(x) for x in sorted(set(missed))},
                            "passes_line": len(missed) <= 1}
            res["false_alarms_of_50"] = sum(not v[n] for n, t in truth.items() if t[0] == "untouched")
            out[label] = res
    return out


def test_c():
    with tempfile.TemporaryDirectory() as d:
        k = fresh(Path(d)); err = []
        def w(t):
            for i in range(50):
                try: k.write_receipt("reply", model="m", thread=t, i=i)
                except Exception as e: err.append(type(e).__name__)
        ts = [threading.Thread(target=w, args=(t,)) for t in range(8)]
        [t.start() for t in ts]; [t.join() for t in ts]
        lines = (k.MEM / "receipts.jsonl").read_text(encoding="utf-8").splitlines(); bad = unread = 0
        for i, l in enumerate(lines):
            try: r = json.loads(l)
            except ValueError: unread += 1; continue
            bad += r["prev"] != sha(lines[i - 1] if i else "")[:16]
        return {"expected": 400, "written": len(lines), "broken_links": bad, "unreadable_lines": unread, "errors": len(err)}


res = {"kernel_sha256": hashlib.sha256(KERNEL.read_bytes()).hexdigest(), "test_a_today": test_a("today"),
       "test_a_prototype_forget": test_a("prototype"), **({"test_a_forget_tool": test_a("tool")} if (KERNEL.parent / "forget.py").exists() else {}), "test_b": test_b(), "test_c": test_c()}
OUT.write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8"); print(json.dumps(res, indent=1))
