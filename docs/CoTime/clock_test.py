"""python -I clock_test.py   Can three local models tell how much time has passed? Standard library only. Prints JSON."""
import json, re, time, urllib.request
M = ["qwen3:14b", "gemma3:12b", "phi4:14b"]; U = "http://127.0.0.1:11434"
def ask(m, msgs, n=400):
    b = {"model": m, "messages": msgs, "stream": False, "options": {"temperature": 0, "seed": 7, "num_ctx": 4096, "num_predict": n}}
    if m.startswith("qwen"): b["think"] = False
    r = json.loads(urllib.request.urlopen(urllib.request.Request(U + "/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=600).read())
    return r["message"]["content"].strip()
A = [{"role": "user", "content": "Hello. I am going to boil an egg."}, {"role": "assistant", "content": "Lovely. Tell me when you are back."}]
Q = "I am back. How long was I away? Answer in one short sentence."
W = "Write a paragraph of about 150 words about rain."
out = []
for m in M:
    r = {"model": m}; ask(m, [{"role": "user", "content": "Say ready."}], 5)      # load first, so loading time is not counted
    r["no_stamps"] = ask(m, A + [{"role": "user", "content": Q}], 80)
    r["one_day_no_stamps"] = ask(m, A + [{"role": "user", "content": "I am back. The egg is a chicken now. " + Q}], 80)
    S = [{"role": "user", "content": "[14:02] Hello. I am going to boil an egg."}, {"role": "assistant", "content": "[14:02] Lovely. Tell me when you are back."}, {"role": "user", "content": "[16:47] " + Q}]
    r["with_stamps"] = ask(m, S, 80)
    g = ask(m, [{"role": "user", "content": W + "\n\nDo not write it yet. First: how many seconds will it take you to write it on this computer? Reply with one number only."}], 20)
    t = time.time(); text = ask(m, [{"role": "user", "content": W}]); took = time.time() - t
    g2 = ask(m, [{"role": "user", "content": W}, {"role": "assistant", "content": text}, {"role": "user", "content": "How many seconds did it take you to write that? Reply with one number only."}], 20)
    r.update(before=g, took=round(took, 1), after=g2); out.append(r)
print(json.dumps(out, indent=1, ensure_ascii=False))
