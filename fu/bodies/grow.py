"""FU writes the bodies and never runs them: this only saves the text.   python grow.py bodies.json    (Ollama at home)"""
import json, re, sys, time, urllib.request
from promises import LANG, P, words
MODELS, TIMES = ["qwen3:14b", "phi4:14b", "gemma3:12b"], 5
def ask(m, p, seed):
    b = {"model": m, "prompt": p, "stream": False, "keep_alive": "10m", "options": {"temperature": .7, "seed": seed, "num_predict": 700, "num_ctx": 4096}, **({"think": False} if "qwen3" in m else {})}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=600))["response"]
out = []; t0 = time.time()
for m in MODELS:
    for ex in (False, True):
        for name in P:
            for lang in LANG:
                for s in range(1, TIMES + 1): out.append({"model": m, "examples": ex, "promise": name, "lang": lang, "turn": s, "text": ask(m, words(name, lang, ex), s)})
        print(m, "with examples" if ex else "words only", len(out), round(time.time() - t0), "s", flush=True)
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
