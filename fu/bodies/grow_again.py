"""The same again for JavaScript, without the word 'promise', and without calling a list 'new'.   python grow_again.py bodies2.json"""
import json, sys
from promises import P, words
def ask_words(name): return words(name, "JavaScript", False).replace("that keeps this promise", "that does exactly what is described here").replace("changed(old, new)", "changed(before, after)").replace("in new and not in old, in the order of new", "in after and not in before, in the order of after").replace("in old and not in new, in the order of old", "in before and not in after, in the order of before")
if __name__ == "__main__":
    path = sys.argv[1]; sys.argv[1] = "nul" if sys.platform == "win32" else "/dev/null"
    src = open("grow.py", encoding="utf-8").read().split("out = []")[0]; exec(src)          # only its first half: how to ask
    out = [{"model": m, "examples": False, "promise": n, "lang": "JavaScript", "turn": s, "text": ask(m, ask_words(n), s)} for m in MODELS for n in P for s in range(1, 6)]
    json.dump(out, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
