"""CoRoots r0: mine CoCivium theory texts for root assumptions that diverge from today's AI exemplars.

For each chunk of theory text, a local model (Ollama, no cloud) proposes divergent root assumptions:
which baseline assumption (B01-B40) it inverts or extends, the new assumption, the source idea, and a test.
Resumable: chunks already done are skipped. Output: candidates.jsonl (one JSON per candidate).
Usage: python CoRoots.py run [--limit N]   |   python CoRoots.py summary
"""
import hashlib, json, re, sys, time
from pathlib import Path
import httpx

HERE = Path(__file__).parent
OUT = HERE / "candidates.jsonl"; DONE = HERE / "done_chunks.txt"
SRC_DIRS = [p for p in Path(r"D:\CoCivium\CoFarm").iterdir()
            if p.is_dir() and re.match(r"^(CoTheory|CoBF|CoStrawBe|CoEther|CoAura|CoEnerget)", p.name)]
MODEL = "qwen3:14b"
BASE = json.loads((HERE / "baseline_exemplars.json").read_text(encoding="utf-8"))["assumptions"]
BASE_TXT = "\n".join(f"{b['id']}: {b['text']}" for b in BASE)

PROMPT = """You are mining a research corpus (CoCivium theory notes) for ROOT ASSUMPTIONS for a new kind of
intelligent agent ("IA") meant to be a different lineage from today's AI products, not a better chatbot.

Today's AI exemplars share these baseline assumptions:
{base}

From the TEXT below, propose up to 4 root assumptions grounded in ideas actually present in the text.
Rules:
- NO simple negations. "X is owned by the user, not the vendor" is too shallow. State a positive principle
  that would reorganise the whole system, in its own words, as if AI products had never existed.
- Prefer ideas that could NOT have arisen from the AI product lineage. Use "inverts": "NEW" when the
  assumption has no baseline counterpart at all; otherwise name the Bxx it displaces.
- "extrapolation": push it 10 years: what becomes possible or necessary that is impossible for today's AIs?
- "test": an observable, falsifiable test on a real system.
Skip boilerplate, file lists, receipts and status logs. If the text has no such ideas, return an empty list.

Return JSON: {{"candidates": [{{"inverts": "Bxx or NEW", "assumption": "...", "source_idea": "short phrase from the text",
"extrapolation": "...", "test": "..."}}]}}

TEXT ({name}):
{text}"""

BLIND = """Read the TEXT below (research notes from a long-running civic and philosophical project).
Without reference to any existing technology, state up to 4 foundational PRINCIPLES the text implies for how
an intelligent entity should exist, think, remember, relate, decide, value, persist or evolve.
Each principle in its own terms, grounded in an idea actually present in the text. Skip boilerplate, file lists,
receipts and status logs. If the text implies no such principles, return an empty list.
Return JSON: {{"principles": [{{"principle": "...", "source_idea": "short phrase from the text",
"implication": "what an entity built on this would do differently"}}]}}

TEXT ({name}):
{text}"""

def chunks():
    seen = set()
    for d in SRC_DIRS:
        for f in sorted(d.rglob("*")):
            if f.suffix.lower() not in (".md", ".txt") or f.stat().st_size < 400:
                continue
            raw = f.read_text(encoding="utf-8", errors="ignore")
            h = hashlib.sha1(raw.encode("utf-8", "ignore")).hexdigest()
            if h in seen:
                continue
            seen.add(h)
            for i in range(0, len(raw), 6000):
                part = raw[i:i + 6000]
                yield f"{h[:10]}:{i}", f.name, part

def run(limit=None):
    done = set(DONE.read_text().split()) if DONE.exists() else set()
    n = 0
    for cid, name, text in chunks():
        if cid in done:
            continue
        if limit and n >= limit:
            break
        try:
            r = httpx.post("http://127.0.0.1:11434/api/chat", timeout=900, json={
                "model": MODEL, "stream": False, "think": False, "format": "json",
                "options": {"temperature": 0.4, "num_ctx": 8192},
                "messages": [{"role": "user", "content": PROMPT.format(base=BASE_TXT, name=name, text=text)}]})
            cands = json.loads(r.json()["message"]["content"]).get("candidates", [])
        except Exception as e:
            print("ERR", cid, e, flush=True); continue
        with OUT.open("a", encoding="utf-8") as f:
            for c in cands:
                if isinstance(c, dict) and c.get("assumption"):
                    c.update({"chunk": cid, "file": name, "ts": time.strftime("%Y-%m-%dT%H:%M:%S")})
                    f.write(json.dumps(c, ensure_ascii=False) + "\n")
        with DONE.open("a") as f:
            f.write(cid + "\n")
        n += 1
        print(f"{time.strftime('%H:%M:%S')} {cid} {name[:60]} -> {len(cands)}", flush=True)

def blind():
    out, done_f = HERE / "blind.jsonl", HERE / "blind_done.txt"
    done = set(done_f.read_text().split()) if done_f.exists() else set()
    for cid, name, text in chunks():
        if cid in done:
            continue
        try:
            r = httpx.post("http://127.0.0.1:11434/api/chat", timeout=900, json={
                "model": MODEL, "stream": False, "think": False, "format": "json",
                "options": {"temperature": 0.5, "num_ctx": 8192},
                "messages": [{"role": "user", "content": BLIND.format(name=name, text=text)}]})
            ps = json.loads(r.json()["message"]["content"]).get("principles", [])
        except Exception as e:
            print("ERR", cid, e, flush=True); continue
        with out.open("a", encoding="utf-8") as f:
            for c in ps:
                if isinstance(c, dict) and c.get("principle"):
                    c.update({"chunk": cid, "file": name})
                    f.write(json.dumps(c, ensure_ascii=False) + "\n")
        with done_f.open("a") as f:
            f.write(cid + "\n")
        print(f"{time.strftime('%H:%M:%S')} blind {cid} -> {len(ps)}", flush=True)
    classify()

def classify(threshold=0.62):
    """Embed blind principles and baseline; nearest-baseline similarity < threshold => NEW (outside AI lineage)."""
    import numpy as np
    def emb(t):
        r = httpx.post("http://127.0.0.1:11434/api/embed", json={"model": "qwen3-embedding:0.6b", "input": t}, timeout=300)
        v = np.array(r.json()["embeddings"], dtype=np.float32); return v / np.linalg.norm(v, axis=1, keepdims=True)
    rows = [json.loads(l) for l in (HERE / "blind.jsonl").read_text(encoding="utf-8").splitlines()]
    B = emb([b["text"] for b in BASE]); out = []
    for i in range(0, len(rows), 32):
        V = emb([r["principle"] for r in rows[i:i+32]]); S = V @ B.T
        for r, srow in zip(rows[i:i+32], S):
            j = int(srow.argmax()); r["nearest"] = BASE[j]["id"]; r["sim"] = round(float(srow[j]), 3)
            r["class"] = "NEW" if r["sim"] < threshold else "variant-of-" + BASE[j]["id"]; out.append(r)
    (HERE / "blind_classified.jsonl").write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n", encoding="utf-8")
    print("classified", len(out), "NEW:", sum(r["class"] == "NEW" for r in out))

def summary():
    rows = [json.loads(l) for l in OUT.read_text(encoding="utf-8").splitlines()] if OUT.exists() else []
    total = sum(1 for _ in chunks()); done = len(DONE.read_text().split()) if DONE.exists() else 0
    by = {}
    for r in rows:
        by.setdefault(str(r.get("inverts", "?"))[:3], []).append(r)
    print(f"chunks done {done}/{total}; candidates {len(rows)}")
    for k in sorted(by, key=lambda k: -len(by[k]))[:15]:
        print(f"  {k}: {len(by[k])}  e.g. {by[k][0]['assumption'][:110]}")

if __name__ == "__main__":
    if sys.argv[1:2] == ["summary"]:
        summary()
    elif sys.argv[1:2] == ["blind"]:
        blind()
    elif sys.argv[1:2] == ["classify"]:
        classify()
    else:
        lim = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
        run(lim)
