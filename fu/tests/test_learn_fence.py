"""R21 fence check for fu_kernel.learn, with stubbed model calls (no Ollama, no real memory).
Run from the repository root: python fu/tests/test_learn_fence.py"""
import importlib.util, json, pathlib, sys, tempfile, threading, time

root = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("fu_kernel_under_test", root / "fu_kernel.py")
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
tmp = pathlib.Path(tempfile.mkdtemp(prefix="fu-fence-"))
k.MEM = tmp
k.embed = lambda text: __import__("numpy").ones(4, dtype="float32") / 2
k._git_commit = lambda msg: None
gate = {}
def fake_chat(model, messages, temperature=0.6, fmt=None):
    msg = messages[0]["content"].split("MESSAGE: ", 1)[1]
    ev = gate.get(msg)
    if ev: ev.wait(5)
    return json.dumps({"facts": [msg.replace("I like ", "likes ")]})
k.ollama_chat = fake_chat
def human(): return (tmp / "human.md").read_text(encoding="utf-8") if (tmp / "human.md").exists() else ""
def reset():
    for n in ("human.md", "archival.jsonl"):
        if (tmp / n).exists(): (tmp / n).unlink()
    k._LAST_LEARN_SIG = None
fails = []
def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: fails.append(name)

reset(); k.learn("I like green", "")
check("normal learning stores the fact", "likes green" in human())

reset(); gate["I like red"] = threading.Event()
t = threading.Thread(target=k.learn, args=("I like red", "")); t.start(); time.sleep(0.2)
(tmp / "human.md").write_text("- prefers blue (corrected by hand)\n", encoding="utf-8")
gate["I like red"].set(); t.join()
check("hand edit during extraction fences the stale fact", "likes red" not in human())
check("hand edit is kept", "prefers blue" in human())

reset(); gate["I like tea"] = threading.Event()
t = threading.Thread(target=k.learn, args=("I like tea", "")); t.start(); time.sleep(0.2)
k.learn("I like jazz", "")
gate["I like tea"].set(); t.join()
check("FU's own concurrent learning is not fenced", "likes jazz" in human() and "likes tea" in human())

print("RESULT", "OK" if not fails else "FAILED: " + ", ".join(fails))
sys.exit(1 if fails else 0)
