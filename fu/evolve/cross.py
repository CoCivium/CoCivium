"""Does joining rival drafts beat polishing one's own?   python -I cross.py <whitepapers folder> <result.json>

Three models from different families each write a plain opening for every white paper (from its abstract only). Then each model writes twice more:
  joined   it sees all three drafts and joins the best of them      (a merge of rival lines)
  polished it sees only its own draft and improves it               (the control: the same number of extra turns, no crossing)
The other two models compare joined with polished without being told which is which, once in each order.
A preference counts only when a judge picks the same text in both orders. Standard library only. Answers are kept, so a stop loses nothing.
"""
import hashlib, json, re, sys, time, urllib.request
from collections import Counter
from pathlib import Path
M = ["qwen3:14b", "gemma3:12b", "phi4:14b"]
RULE = "Write 60 to 90 words for a curious reader who has never heard of us. Plain words. Say what is claimed, why it matters, and what would show it is wrong. Use only the abstract. Add no facts. Reply with the text only."
PICK = {"type": "object", "properties": {"reason": {"type": "string"}, "better": {"type": "string", "enum": ["A", "B"]}}, "required": ["reason", "better"]}

def load(p): return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
def ask(kept, path, model, user, schema=None):
    k = hashlib.sha256(json.dumps([model, user, schema]).encode()).hexdigest()
    if k not in kept:
        b = {"model": model, "stream": False, "options": {"temperature": 0.3, "seed": 7, "num_ctx": 8192, "num_predict": 600}, "messages": [{"role": "user", "content": user}]}
        if schema: b["format"] = schema
        if model.startswith("qwen"): b["think"] = False
        r = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"})
        kept[k] = json.loads(urllib.request.urlopen(r, timeout=300).read())["message"]["content"].strip(); path.write_text(json.dumps(kept, ensure_ascii=False), encoding="utf-8")
    return kept[k]

def abstract(t): return re.search(r"^## Abstract\s+(.+?)(?=\n#|\n---)", t, re.S | re.M).group(1).strip()
def decide(first, swapped):
    """first: joined shown as A. swapped: joined shown as B. Returns joined, polished or unsteady."""
    a, b = first == "A", swapped == "B"
    return "joined" if a and b else "polished" if not a and not b else "unsteady"

def main(folder, out, ask=ask):
    out = Path(out); kp = out.with_suffix(".kept.json"); kept = load(kp); go = lambda m, u, s=None: ask(kept, kp, m, u, s)
    ab = {p.name[:4]: abstract(p.read_text(encoding="utf-8")) for p in sorted(Path(folder).glob("WP[0-9][0-9]_*.md"))}
    d = {(w, m): go(m, f"{RULE}\n\nABSTRACT:\n{a}") for m in M for w, a in ab.items()}
    joined, polished = {}, {}
    for m in M:
        for w, a in ab.items():
            joined[w, m] = go(m, f"{RULE}\n\nABSTRACT:\n{a}\n\nThree drafts by different writers follow. Join their strongest parts into one better text.\n\n" + "\n\n".join(f"DRAFT {i+1}:\n{d[w, x]}" for i, x in enumerate(M)))
            polished[w, m] = go(m, f"{RULE}\n\nABSTRACT:\n{a}\n\nYour first draft follows. Improve it.\n\nDRAFT:\n{d[w, m]}")
    votes = []
    for j in M:
        for m in M:
            if m == j: continue
            for w, a in ab.items():
                q = lambda x, y: json.loads(go(j, f"Two texts answer the same request. Pick the better one for the reader described. A longer text is not better for being longer.\n\nREQUEST:\n{RULE}\n\nABSTRACT:\n{a}\n\nTEXT A:\n{x}\n\nTEXT B:\n{y}", PICK))["better"]
                votes.append({"paper": w, "writer": m, "judge": j, "pick": decide(q(joined[w, m], polished[w, m]), q(polished[w, m], joined[w, m]))})
    n = lambda t: len(t.split()); mean = lambda v: round(sum(map(n, v)) / len(v), 1)
    r = {"when": time.strftime("%Y-%m-%d %H:%M"), "papers": len(ab), "votes": dict(Counter(v["pick"] for v in votes)), "by_judge": {j: dict(Counter(v["pick"] for v in votes if v["judge"] == j)) for j in M},
         "by_writer": {m: dict(Counter(v["pick"] for v in votes if v["writer"] == m)) for m in M}, "mean_words": {"first": mean(d.values()), "joined": mean(joined.values()), "polished": mean(polished.values())},
         "both_judges_agree": dict(Counter(a["pick"] for a in votes for b in votes if (a["paper"], a["writer"]) == (b["paper"], b["writer"]) and a["judge"] < b["judge"] and a["pick"] == b["pick"])),
         "all": votes, "texts": {f"{w} {m}": {"joined": joined[w, m], "polished": polished[w, m]} for w, m in joined}}
    out.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8"); return r

if __name__ == "__main__":
    r = main(*sys.argv[1:3]); print(json.dumps({k: v for k, v in r.items() if k not in ("all", "texts")}))
