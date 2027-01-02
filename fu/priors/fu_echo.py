"""You've been here before.   python fu_echo.py "a note, or a question" FOLDER [FOLDER ...]   [--n 3] [--model qwen3-embedding:0.6b]
fu_priors.py compares words. This compares meanings, with a small free AI that runs at home (Ollama). It reads the folders once and keeps what it learned in a file, so after that an answer takes well under a second.
Everything stays on this computer. It shows where to look, and never rewrites what it found."""
import argparse, hashlib, json, math, re, urllib.request
from pathlib import Path
LISTS = re.compile(r"MASTER_LIST|PUBLICATIONS|census|PICK_ONE", re.I)


def embed(texts, model): return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/embed", json.dumps({"model": model, "input": texts, "truncate": True}).encode(), {"Content-Type": "application/json"}), timeout=600))["embeddings"]
def unit(v): n = math.sqrt(sum(x * x for x in v)) or 1; return [round(x / n, 5) for x in v]


def pieces(text, size=130):          # whole paragraphs, joined until they are about this many words
    out, now = [], ""
    for p in re.split(r"\n\s*\n", text):
        if now and len((now + p).split()) > size: out.append(now); now = ""
        now += p + "\n\n"
    return [x for x in out + [now] if len(x.split()) > 15]


class Echo:
    def __init__(self, folders, keep, model="qwen3-embedding:0.6b", ask=embed):
        self.ask, self.model, self.keep = ask, model, Path(keep); old = json.loads(self.keep.read_text(encoding="utf-8")) if self.keep.exists() else {}; new = {}; todo = []
        for d in folders:
            for f in sorted(Path(d).rglob("*")):
                if f.suffix in (".md", ".txt") and f.is_file() and not LISTS.search(f.name):
                    for x in pieces(f.read_text(encoding="utf-8", errors="replace")):
                        k = hashlib.sha256((model + str(f) + x).encode()).hexdigest()[:20]
                        if k in old: new[k] = old[k]          # a page that was changed or removed is forgotten here as well
                        elif k not in new: new[k] = {"where": str(f), "text": re.sub(r"\s+", " ", x)[:200]}; todo.append((k, x[:1500]))
        for i in range(0, len(todo), 64):
            for (k, _), v in zip(todo[i:i + 64], ask([x for _, x in todo[i:i + 64]], model)): new[k]["v"] = unit(v)
        self.all = new; self.read = len(todo); t = self.keep.with_suffix(".tmp"); t.write_text(json.dumps(new), encoding="utf-8"); t.replace(self.keep)

    def near(self, note, n=3):
        q = unit(self.ask(["Instruct: Given a note, find earlier passages about the same idea\nQuery: " + note], self.model)[0]); best = {}
        for x in self.all.values():
            s = sum(a * b for a, b in zip(q, x["v"]))
            if s > best.get(x["where"], (0,))[0]: best[x["where"]] = (s, x["text"])
        return sorted(((s, w, t) for w, (s, t) in best.items()), reverse=True)[:n]


if __name__ == "__main__":
    a = argparse.ArgumentParser(); a.add_argument("note"); a.add_argument("folders", nargs="+"); a.add_argument("--n", type=int, default=3); a.add_argument("--keep", default=str(Path.home() / ".fu_echo.json")); a.add_argument("--model", default="qwen3-embedding:0.6b"); a = a.parse_args()
    for s, w, t in Echo(a.folders, a.keep, a.model).near(a.note, a.n): print(f"{s:.2f}  {w}\n      {t}")
