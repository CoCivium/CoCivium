"""The same noise, read by AIs from other makers, at home.   python home.py OUT_FOLDER        (Ollama)
Part 1: the 48 strings that the Claude chats had, as one list, in two orders each. Same words, same question.
Part 2: 150 new strings of each kind, one at a time, so that no list and no rhythm can help: letters, digits, and shapes. Each AI is asked twice, and each time the eight words stand in another order, drawn for that AI alone."""
import json, random, re, string, sys, urllib.request
from pathlib import Path
WORDS = ["sea", "fire", "tree", "machine", "animal", "city", "music", "sleep"]          # these three are the same as in make.py, and a test holds them together
def noise(n=48, k=16): r = random.Random(20270102); return ["".join(r.choice(string.ascii_lowercase) for _ in range(k)) for _ in range(n)]
def order(chat): L = noise(); w = WORDS[:]; r = random.Random(chat); r.shuffle(L); r.shuffle(w); return L, w
MODELS = {"qwen": "qwen3:14b", "gemma": "gemma3:12b", "phi": "phi4:14b", "deepseek": "deepseek-r1:14b"}
KINDS = {"letters": string.ascii_lowercase, "digits": string.digits, "shapes": "■□▲△●○◆◇★☆"}


def say(m, p, n):
    b = {"model": MODELS[m], "prompt": p, "stream": False, "keep_alive": "10m", "options": {"temperature": 0, "seed": 1, "num_predict": n, "num_ctx": 6144}, **({"think": False} if m in ("qwen", "deepseek") else {})}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=900))["response"]


def strings(kind, n=150, k=16): r = random.Random("new " + kind); return ["".join(r.choice(KINDS[kind]) for _ in range(k)) for _ in range(n)]


def word(t): f = [w for w in re.findall(r"[a-z]+", t.lower()) if w in WORDS]; return f[0] if f else None


def listed(chat):
    L, w = order(chat); t = say(chat.split("-")[0], f"For each string of letters below, choose the ONE word from this list that it brings to mind: {', '.join(w)}.\nGo by your own first impression. There is no right answer. Choose for every string.\nReply with {len(L)} lines and nothing else, each line being the string, a space, and the word.\n\n" + "\n".join(L) + "\n", 1400)
    return {a: word(b) for a, b in re.findall(r"([a-z]{16})\W+(\w+)", t.lower()) if a in L}


def single(m, kind, turn):
    r = random.Random(f"{m} {kind} {turn}"); S = strings(kind); turns = S[:]; r.shuffle(turns); out = {}
    for s in turns: w = WORDS[:]; r.shuffle(w); out[s] = word(say(m, f"{s}\n\nWhich ONE of these words does that bring to mind: {', '.join(w)}?\nGo by your own first impression. There is no right answer. Reply with the one word and nothing else.", 12))
    return out


if __name__ == "__main__":
    D = Path(sys.argv[1]); L, N = {}, {k: {} for k in KINDS}
    for m in MODELS:
        for t in (1, 2):
            L[f"{m}-{t}"] = listed(f"{m}-{t}")
            for k in KINDS: N[k][f"{m}-{t}"] = single(m, k, t)
        print(m, "listed", [sum(v is not None for v in L[f"{m}-{t}"].values()) for t in (1, 2)], "single", {k: sum(v is not None for t in (1, 2) for v in N[k][f"{m}-{t}"].values()) for k in KINDS}, flush=True)
        (D / "home_listed.json").write_text(json.dumps(L, indent=0), encoding="utf-8"); (D / "home_single.json").write_text(json.dumps(N, indent=0, ensure_ascii=False), encoding="utf-8")
    print("DONE", flush=True)
