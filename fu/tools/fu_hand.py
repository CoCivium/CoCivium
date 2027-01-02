"""Which tool of this house fits this job?   python fu_hand.py "Keep a copy of this web page" [list.md]

An AI that has worked for a while forgets part of what it was told it has. So don't make it remember: give it the job's three nearest tools, at the job.
The list is one line a tool: "- name: what it is for | how to call it". Each house keeps its own, at home (FU_HANDS, or lane/HANDS.md under FU_HOME).
Nearness is by meaning, from a small AI at home. If that doesn't answer, it goes by shared words, and says so. It only reads and prints. Standard library only."""
import json, math, os, re, sys, urllib.request
from pathlib import Path
HOME = Path(os.environ.get("FU_HOME", Path.home() / "Documents" / "CoPIA"))
LIST = Path(os.environ.get("FU_HANDS", HOME / "lane" / "HANDS.md"))
SMALL = set("a an the and or of to in on for from is it its this that with as at by be i we you my our your want need please can what how does do any".split())


def read(text): return [m.groups(default="") for m in re.finditer(r"^- ([^:\n]+): ([^|\n]+?)(?: *\| *(.+))?$", text, re.M)]


def embed(texts):
    b = json.dumps({"model": "qwen3-embedding:0.6b", "input": texts}).encode()
    return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/embed", b, {"Content-Type": "application/json"}), timeout=60))["embeddings"]


def cos(a, b): return sum(x * y for x, y in zip(a, b)) / (math.sqrt(sum(x * x for x in a) * sum(y * y for y in b)) or 1)


def words(t): return {w[:5] for w in re.findall(r"[a-z]+", t.lower()) if w not in SMALL}


def nearest(job, tools, n=3, embed=embed):
    """[(tool, ...)], and how we chose."""
    say = [f"{a}: {b}" for a, b, _ in tools]
    try: v = embed(["Instruct: Given a job, find the tool that does it\nQuery: " + job] + say); score = [cos(v[0], x) for x in v[1:]]; how = "by meaning"
    except (OSError, ValueError, KeyError): score = [len(words(job) & words(s)) for s in say]; how = "by shared words only, because the small AI didn't answer"
    return [tools[i] for i in sorted(range(len(tools)), key=lambda i: -score[i])[:n]], how


def main(job, path=LIST):
    try: tools = read(Path(path).read_text(encoding="utf-8"))
    except OSError: return f"No list here yet ({path}). Ask fu_tools.py what is here, and write one line a tool."
    got, how = nearest(job, tools)
    return "\n".join([f"Nearest of {len(tools)} tools, {how}:"] + [f"- {a}: {b}" + (f"\n    {c}" if c else "") for a, b, c in got] + ["None of them? Then say which kind of no it is: not here; not switched on for me; didn't answer; or not allowed."])


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    print(main(sys.argv[1], *sys.argv[2:3]) if len(sys.argv) > 1 else __doc__)
