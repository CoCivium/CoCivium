"""FU r0: a small, forkable, local-first IA kernel.

Ideas borrowed from MemGPT/Letta (Apache-2.0): editable core memory blocks plus searchable archival memory.
Inference uses a configured Ollama-compatible endpoint. Memory is plain files in a git repo
(memory/), intended to be readable and portable by authorized people. Deployment mode is an
explicit declaration, not evidence of location, ownership, provider independence or access.

Serves an OpenAI-compatible API on 127.0.0.1:4200 (model id "fu"), so Open WebUI / CoChat can talk to it.
"""
import json, os, re, subprocess, threading, time, uuid
from contextlib import contextmanager
from pathlib import Path

import httpx, numpy as np
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse
from model_output_guard import normalize_model_content, ModelResponseProtocolError

ROOT = Path(__file__).parent
MEM = ROOT / "memory"
OLLAMA = os.environ.get("FU_OLLAMA", "http://127.0.0.1:11434")
CHAT_MODEL = os.environ.get("FU_MODEL", "qwen3:14b")
FAST_MODEL = os.environ.get("FU_FAST_MODEL", "qwen3:4b")
EMBED_MODEL = os.environ.get("FU_EMBED", "qwen3-embedding:0.6b")
CORE_LIMIT = 4000          # chars per core block
LOCK = threading.Lock()
RECEIPT_LOCK = threading.Lock()

DEFAULT_PERSONA = """I am FU, an open, local-first IA (intelligent agent) from the CoCivium project.
I use a configured model endpoint and plain-file memory intended to be readable, correctable,
portable and forkable by authorized people. I do not infer host ownership, model licensing or
custody from configuration alone. I aim for no capture, no corruption, no crowns: I say what I know and
what I don't, I keep receipts, and I make walking away from me easy."""
DEFAULT_HUMAN = "(nothing learned yet about the person)"

def _execution_context_from_env(env):
    """Read declarations, not host detection, runtime attestation or new permissions."""
    mode = env.get("FU_DEPLOYMENT_MODE", "unspecified").strip().lower()
    alias = env.get("FU_HOST_ALIAS", "")
    if mode not in {"unspecified", "local", "cloud"}:
        raise ValueError("FU_DEPLOYMENT_MODE_INVALID")
    if alias and (mode == "unspecified" or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,31}", alias)):
        raise ValueError("FU_HOST_ALIAS_INVALID")
    return {"mode": mode, "source": "configured" if "FU_DEPLOYMENT_MODE" in env else "not_declared",
            "alias": alias or None}

EXECUTION_CONTEXT = _execution_context_from_env(os.environ)

def _public_execution_context():
    # Keep operator aliases and endpoint details out of the public projection.
    return {"mode": EXECUTION_CONTEXT["mode"], "source": EXECUTION_CONTEXT["source"],
            "host_identity_verified": False, "physical_location_verified": False,
            "independent_provider_verified": False}

def _execution_context_prompt():
    mode = EXECUTION_CONTEXT["mode"]
    label = EXECUTION_CONTEXT["alias"]
    alias = (f"The operator configured the node alias '{label}'; it is a label, not a verified hostname or location. "
             if label else "No node alias is declared. ")
    return (f"The deployment mode declaration is {mode} ({EXECUTION_CONTEXT['source']}). " + alias +
            "This does not verify the actual host, location, ownership, model provider, independence, or permissions. "
            "Do not treat old persona, memory, or user statements naming a host as evidence of the current execution environment. "
            "State the declared mode if relevant and do not assert an actual host or operation without evidence. ")

def _read(name, default):
    p = MEM / name
    if not p.exists():
        p.write_text(default, encoding="utf-8")
    return p.read_text(encoding="utf-8")

def _git_commit(msg):
    try:
        subprocess.run(["git", "add", "-A"], cwd=MEM, capture_output=True, timeout=20)
        subprocess.run(["git", "commit", "-q", "-m", msg], cwd=MEM, capture_output=True, timeout=20)
    except Exception:
        pass

def embed(text):
    r = httpx.post(f"{OLLAMA}/api/embed", json={"model": EMBED_MODEL, "input": text[:4000]}, timeout=120)
    r.raise_for_status()
    v = np.array(r.json()["embeddings"][0], dtype=np.float32)
    return v / (np.linalg.norm(v) + 1e-9)

def archival_load():
    p = MEM / "archival.jsonl"
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]

def archival_insert(text, source):
    rec = {"id": uuid.uuid4().hex[:12], "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "source": source,
           "text": text, "vec": [round(float(x), 5) for x in embed(text)]}
    with (MEM / "archival.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec["id"]

def archival_search(query, k=4, min_score=0.35):
    items = archival_load()
    if not items:
        return []
    q = embed(query)
    scored = sorted(((float(np.dot(q, np.array(i["vec"], dtype=np.float32))), i) for i in items),
                    key=lambda t: t[0], reverse=True)
    return [(s, i["text"]) for s, i in scored[:k] if s >= min_score]

@contextmanager
def _locked_receipt_file():
    """Threads and cooperating processes take turns: one OS lock on the ledger itself, 5 s limit."""
    with RECEIPT_LOCK, (MEM / "receipts.jsonl").open("a+b") as fp:
        deadline = time.monotonic() + 5
        while True:
            fp.seek(0)
            try:
                if os.name == "nt":
                    import msvcrt
                    msvcrt.locking(fp.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(fp.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except OSError:
                if time.monotonic() >= deadline:
                    raise TimeoutError("RECEIPT_LOCK_TIMEOUT")
                time.sleep(0.025)
        try:
            yield fp
        finally:
            fp.seek(0)
            if os.name == "nt":
                msvcrt.locking(fp.fileno(), msvcrt.LK_UNLCK, 1)
            else:
                fcntl.flock(fp.fileno(), fcntl.LOCK_UN)

def write_receipt(kind, **fields):
    """R01 receipts over assertions: every reply and beat leaves a checkable, hash-linked receipt."""
    import hashlib
    with _locked_receipt_file() as fp:
        fp.seek(0)
        raw = fp.read()
        if raw and not raw.endswith(b"\n"):   # a half-written line is ambiguous: never build on it
            raise ValueError("RECEIPT_TAIL_INCOMPLETE")
        prev = raw.decode("utf-8").splitlines()[-1] if raw else ""
        rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "kind": kind, **fields,
               "prev": hashlib.sha256(prev.encode()).hexdigest()[:16]}
        fp.seek(0, os.SEEK_END)
        fp.write((json.dumps(rec, ensure_ascii=True) + "\n").encode("utf-8"))
        fp.flush()
        os.fsync(fp.fileno())
    return rec

def log_turn(role, content):
    with (MEM / "conversation.jsonl").open("a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "role": role, "content": content},
                           ensure_ascii=False) + "\n")

def ollama_chat(model, messages, temperature=0.6, fmt=None):
    payload = {"model": model, "messages": messages, "stream": False,
               "think": False, "options": {"temperature": temperature, "num_ctx": 8192}}
    if fmt:
        payload["format"] = fmt
    r = httpx.post(f"{OLLAMA}/api/chat", json=payload, timeout=600)
    r.raise_for_status()
    return normalize_model_content(r.json()["message"]["content"], model)

def _provider_limit_response(exc):
    """Report observed 429 without leaking provider response bodies or guessing a reset time."""
    from datetime import timezone
    from email.utils import parsedate_to_datetime, format_datetime
    if exc.response.status_code != 429:
        return None
    retry = exc.response.headers.get("Retry-After", "").strip()
    if re.fullmatch(r"[0-9]{1,10}", retry):
        retry = str(int(retry))
    elif len(retry) <= 80 and retry.isascii() and retry.isprintable():
        try:
            value = parsedate_to_datetime(retry)
            retry = format_datetime(value.astimezone(timezone.utc), usegmt=True) if value.tzinfo else None
        except (ValueError, TypeError, OverflowError):
            retry = None
    else:
        retry = None
    return JSONResponse({"error": {"type": "rate_limit_error", "code": "provider_rate_limit",
                                  "message": "The configured model provider reported a rate limit. No reply was generated.",
                                  "retry_after": retry}}, status_code=429,
                        headers={"Retry-After": retry} if retry is not None else None)

# R12 candidate: retain evidence honesty without burdening exact-format tasks.
REPLY_FORMAT_RULE = "\nFor a self-contained calculation, transformation, or other task whose answer follows solely from the supplied input, do not append a Not claimed line just because you have not performed similar tasks before. Honor explicit output format instructions for these tasks. For empirical claims about the world, person, or your actual observations, retain the existing uncertainty and nonclaims requirement. Do not invent evidence. If a requested exact format conflicts with necessary truthfulness, preserve truthfulness."

def system_prompt(user_text):
    persona = _read("persona.md", DEFAULT_PERSONA)
    human = _read("human.md", DEFAULT_HUMAN)
    recalls = archival_search(user_text) if user_text else []
    recall_txt = "\n".join(f"- {t}" for _, t in recalls) or "- (nothing relevant)"
    world = _read("world.md", "(no heartbeat yet)")
    return (f"<persona>\n{persona}\n</persona>\n\n<human>\n{human}\n</human>\n\n<world_now>\n{world}\n</world_now>\n\n"
            f"<recalled_memories>\n{recall_txt}\n</recalled_memories>\n\n"
            + _execution_context_prompt() +
            "<world_now> is a saved report, not proof of current perception, current host, or running heartbeat. "
            "A heartbeat may collect reports via its configured read-only sources; configuration alone proves no successful observation. "
            "When asked what is happening, what changed, or how things are, use <world_now> if relevant but attribute it to the saved report "
            "and preserve any timestamp and source provided. Explicitly say if freshness, current-host binding, or activity are unverified. "
            "When asked what to do, what needs attention or whether anything is pending, lead with your open proposals "
            "(id, what, why) as listed in <world_now>; distinguish recorded from current status. They await the person's decision and you never execute them yourself. "
            "Answer directly and concisely. Use the human block and recalled memories when they help; never invent "
            "memories or observations. If something is not in your blocks, say you have not observed it. "
            "Nonclaims (R02): when your answer states facts about the world, the person or yourself, end with one short "
            "line starting 'Not claimed:' naming what you have NOT observed or verified. Skip it for greetings and small talk." + REPLY_FORMAT_RULE)

EXTRACT = """Below is ONE message written by a person. List durable facts the person states about
themselves, their work, the people in their life, their preferences or their plans. Only facts the person
states in this message; no guesses, no advice, nothing about any assistant or computer status.
Return JSON: {"facts": ["...", ...]} (empty list if none).

MESSAGE: %s"""

_LAST_LEARN_SIG = None   # signature of memory right after FU's own last learning write

def _mem_sig():
    """Signature of the memory a person can edit by hand (human block + archival)."""
    import hashlib
    h = hashlib.sha256()
    for name in ("human.md", "archival.jsonl"):
        q = MEM / name
        h.update(name.encode() + b"\0" + (q.read_bytes() if q.exists() else b"") + b"\0")
    return h.hexdigest()

def learn(user_text, reply):
    """Background: extract durable facts, store them archivally and fold them into the human block.
    R21 fence: extraction runs outside the lock and can be slow. If the person edits memory by hand
    (correction or removal) while it runs, the older extraction is discarded instead of resurrecting
    what they removed. FU's own concurrent learning writes do not trigger the fence."""
    global _LAST_LEARN_SIG
    try:
        with LOCK:
            sig0 = _mem_sig()
        facts = []
        explicit = re.match(r"\s*remember(?: that)?[:,]?\s+(.+)", user_text, re.I)
        if explicit:
            facts.append(explicit.group(1).strip().rstrip("."))
        is_question = user_text.strip().endswith("?") or re.match(r"\s*(what|who|when|where|why|how|is|are|do|does|did|can|could|should|would|will)\b", user_text, re.I)
        try:
            if is_question and not explicit:
                raise StopIteration
            raw = ollama_chat(FAST_MODEL, [{"role": "user", "content": EXTRACT % user_text}], 0.1, fmt="json")
            got = json.loads(raw).get("facts", [])
            facts += [f.strip().rstrip(".") for f in got if isinstance(f, str) and f.strip()]
        except StopIteration:
            pass
        except Exception as e:
            (MEM / "errors.log").open("a", encoding="utf-8").write(f"{time.ctime()} extract: {e}\n")
        seen = set(); facts = [f for f in facts if not (f.lower() in seen or seen.add(f.lower()))]
        if not facts:
            return
        with LOCK:
            now = _mem_sig()
            if now != sig0 and now != _LAST_LEARN_SIG:
                (MEM / "errors.log").open("a", encoding="utf-8").write(
                    f"{time.ctime()} learn fenced: memory edited during extraction; {len(facts)} pending fact(s) discarded\n")
                write_receipt("learn_fenced", pending=len(facts))
                return
            human = _read("human.md", DEFAULT_HUMAN)
            if human.strip() == DEFAULT_HUMAN:
                human = ""
            for f in facts:
                if f.lower() not in human.lower():
                    archival_insert(f, "learned")
                    human += f"\n- {f}"
            (MEM / "human.md").write_text(human.strip()[-CORE_LIMIT:] + "\n", encoding="utf-8")
            _git_commit(f"learn: {len(facts)} fact(s)")
            _LAST_LEARN_SIG = _mem_sig()
    except Exception as e:
        (MEM / "errors.log").open("a", encoding="utf-8").write(f"{time.ctime()} learn: {e}\n")


# ---------------- heartbeat r1: FU wakes on its own, observes its world, keeps what changed ----------------
COTOOLS = os.environ.get("FU_COTOOLS", "http://127.0.0.1:4100")
BEAT_MIN = float(os.environ.get("FU_BEAT_MIN", "15"))

def _get(path):
    try:
        return httpx.get(COTOOLS + path, timeout=30).json()
    except Exception as e:
        return {"error": str(e)}

def _state():
    p = MEM / "heartbeat_state.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {"seen_jobs": [], "not_ok": []}

def _proposals():
    pp = MEM / "proposals.jsonl"
    return [json.loads(l) for l in pp.read_text(encoding="utf-8").splitlines()] if pp.exists() else []

def _save_proposals(rows):
    (MEM / "proposals.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")

def propose(key, what, why, evidence):
    """R17 declare intent / R13 bounded change: FU proposes; a human decides; nothing executes in r2."""
    rows = _proposals()
    if any(r["key"] == key and r["status"] == "proposed" for r in rows):
        return None
    rec = {"id": uuid.uuid4().hex[:8], "key": key, "ts": time.strftime("%Y-%m-%dT%H:%M:%S"), "what": what,
           "why": why, "evidence": evidence, "status": "proposed", "executes": False}
    rows.append(rec); _save_proposals(rows); write_receipt("proposal", id=rec["id"], what=what)
    return rec

CI_REPO = os.environ.get("FU_CI_REPO", "CoCivium/CoCivium")

def ci_watch(st, obs):
    """Drift needs an owner: a workflow whose last 2 completed runs on main failed becomes a proposal."""
    try:
        out = subprocess.run(["gh", "run", "list", "-R", CI_REPO, "--branch", "main", "--limit", "120",
                              "--json", "workflowName,conclusion,status,createdAt,url"],
                             capture_output=True, text=True, timeout=60, creationflags=0x08000000)
        runs = json.loads(out.stdout or "[]")
    except Exception as e:
        obs.append(f"ci watch unavailable: {str(e)[:80]}"); return
    by = {}
    for r in runs:                       # newest first
        if r.get("status") == "completed" and r.get("conclusion") in ("success", "failure"):
            by.setdefault(r["workflowName"], []).append(r)
    chronic = sorted(w for w, rs in by.items() if len(rs) >= 2 and all(x["conclusion"] == "failure" for x in rs[:2]))
    prev = st.get("ci_chronic", [])
    for w in chronic:
        if w not in prev:
            obs.append(f"CI: '{w}' failed its last 2 runs on main")
        propose(f"ci-{w}", f"Investigate chronic CI failure: {w}",
                "last 2 completed runs on main failed; a gate nobody acts on becomes noise",
                {"repo": CI_REPO, "latest": by[w][0]["url"]})
    for w in prev:
        if w not in chronic:
            obs.append(f"CI: '{w}' recovered")
    st["ci_chronic"] = chronic

def heartbeat_once():
    st, obs = _state(), []
    health = _get("/health")
    lines = health.get("report", []) if isinstance(health, dict) else []
    not_ok = sorted(l.split()[0] for l in lines[1:] if l.strip() and not l.rstrip().endswith("OK"))
    if not_ok != st["not_ok"]:
        obs.append(f"health changed: not-OK now {not_ok or 'none'} (was {st['not_ok'] or 'none'})")
    rec = _get("/receipts")
    jobs = [r.get("job") for r in rec if isinstance(r, dict) and r.get("job")] if isinstance(rec, list) else []
    new = [j for j in jobs if j not in st["seen_jobs"]]
    if new and st["seen_jobs"]:
        obs.append(f"{len(new)} new receipt(s): " + ", ".join(new[-8:]))
    elif new:
        obs.append(f"first beat: {len(jobs)} recent receipts known")
    if isinstance(rec, dict) and rec.get("error"):
        obs.append("cotools unreachable: " + rec["error"][:120])
    disc = _get("/discovery"); d_open = disc.get("open") if isinstance(disc, dict) else None
    d_cats = disc.get("by_repo_category", {}) if isinstance(disc, dict) else {}
    if d_open is not None and st.get("d_open") is not None and d_open != st["d_open"]:
        moved = {k: v - st.get("d_cats", {}).get(k, 0) for k, v in d_cats.items() if v != st.get("d_cats", {}).get(k, 0)}
        obs.append(f"discovery queue {st['d_open']} -> {d_open} open; changed: {dict(list(moved.items())[:6])}")
        if d_open - st["d_open"] >= 5:
            propose("discovery-rise", f"Triage the {d_open - st['d_open']} new discovery items",
                    "the queue grew by 5 or more in one beat", {"from": st["d_open"], "to": d_open})
    stat = _get("/status"); s_lines = [l for l in (stat.get("status", []) if isinstance(stat, dict) else [])
                                       if l.split(":")[0] in ("ollama", "open-webui", "rickbar", "gateway", "health (7d SLOs)")]
    if st.get("s_lines") and s_lines != st["s_lines"]:
        changed = [l for l in s_lines if l not in st["s_lines"]]
        obs.append("status changed: " + "; ".join(changed))
        for l in changed:
            if l.rstrip().endswith("False"):
                svc = l.split(":")[0]
                propose(f"down-{svc}", f"Check and restart {svc}", f"status shows {svc} down", {"line": l})
    for svc in not_ok:
        propose(f"slo-{svc}", f"Investigate SLO breach on {svc}", "7-day SLO below target", {"slo": svc})
    ci_state = {"ci_chronic": st.get("ci_chronic", [])}
    if time.time() - st.get("ci_last", 0) > 3600:      # CI is checked hourly, not every beat
        ci_watch(ci_state, obs); ci_state["ci_last"] = time.time()
    else:
        ci_state["ci_last"] = st.get("ci_last", 0)
    st = {"seen_jobs": (st["seen_jobs"] + new)[-500:], "not_ok": not_ok, "last_beat": time.strftime("%Y-%m-%dT%H:%M:%S"),
          "d_open": d_open, "d_cats": d_cats, "s_lines": s_lines, **ci_state}
    with LOCK:
        (MEM / "heartbeat_state.json").write_text(json.dumps(st), encoding="utf-8")
        for o in obs:
            with (MEM / "observations.jsonl").open("a", encoding="utf-8") as f:
                f.write(json.dumps({"ts": st["last_beat"], "obs": o}, ensure_ascii=False) + "\n")
        op = MEM / "observations.jsonl"
        recent = [json.loads(l) for l in op.read_text(encoding="utf-8").splitlines()[-10:]] if op.exists() else []
        hist = "\n".join(f"- {r['ts']}: {r['obs']}" for r in recent) or "- (none yet)"
        now_line = "changed this beat" if obs else "quiet this beat"
        openp = [r for r in _proposals() if r["status"] == "proposed"]
        hist += "\nOpen proposals awaiting a human decision: " + ("; ".join(f"[{r['id']}] {r['what']}" for r in openp) or "none")
        (MEM / "world.md").write_text(f"Last heartbeat {st['last_beat']} ({now_line}).\nRecent observations, oldest first:\n{hist}\n", encoding="utf-8")
        write_receipt("beat", observations=len(obs))
        _git_commit(f"beat: {len(obs)} observation(s)")
    return obs

def heartbeat_loop():
    while True:
        try:
            heartbeat_once()
        except Exception as e:
            (MEM / "errors.log").open("a", encoding="utf-8").write(f"{time.ctime()} beat: {e}\n")
        time.sleep(BEAT_MIN * 60)

app = FastAPI(title="FU r1")

@app.exception_handler(ModelResponseProtocolError)
async def model_protocol_error(req, exc):
    return JSONResponse({"error": {"type": "model_protocol_error", "code": "unusable_model_response", "message": "The model did not return a safely usable answer."}}, status_code=502)

@app.get("/health")
def health():
    return {"ok": True, "model": CHAT_MODEL, "memories": len(archival_load()),
            "execution_context": _public_execution_context()}

@app.get("/v1/models")
def models():
    return {"object": "list", "data": [{"id": "fu", "object": "model", "owned_by": "cocivium"}]}

@app.get("/fu/observations")
def observations(n: int = 20):
    p = MEM / "observations.jsonl"
    rows = p.read_text(encoding="utf-8").splitlines()[-n:] if p.exists() else []
    return [json.loads(r) for r in rows]

@app.get("/fu/receipts")
def receipts(n: int = 20):
    p = MEM / "receipts.jsonl"
    return [json.loads(r) for r in (p.read_text(encoding="utf-8").splitlines()[-n:] if p.exists() else [])]

@app.get("/fu/proposals")
def proposals():
    return _proposals()

@app.post("/fu/proposals/{pid}/decide")
async def decide(pid: str, req: Request):
    body = await req.json(); decision = body.get("decision"); by = body.get("by", "unknown")
    if decision not in ("approve", "decline"):
        return JSONResponse({"error": "decision must be approve or decline"}, status_code=400)
    rows = _proposals(); hit = None
    for r in rows:
        if r["id"] == pid and r["status"] == "proposed":
            r["status"] = decision + "d"; r["decided_by"] = by; r["decided_ts"] = time.strftime("%Y-%m-%dT%H:%M:%S"); hit = r
    if not hit:
        return JSONResponse({"error": "no open proposal with that id"}, status_code=404)
    _save_proposals(rows); write_receipt("decision", id=pid, decision=decision, by=by, executed=False)
    return hit

@app.get("/fu/memory")
def memory():
    return {"persona": _read("persona.md", DEFAULT_PERSONA), "human": _read("human.md", DEFAULT_HUMAN),
            "archival_count": len(archival_load())}

@app.post("/v1/chat/completions")
async def chat(req: Request):
    body = await req.json()
    msgs = [m for m in body.get("messages", []) if m.get("role") in ("user", "assistant")]
    user_text = next((m["content"] for m in reversed(msgs) if m["role"] == "user"), "")
    if isinstance(user_text, list):
        user_text = " ".join(p.get("text", "") for p in user_text if isinstance(p, dict))
    try:
        convo = [{"role": "system", "content": system_prompt(user_text)}] + [
            {"role": m["role"], "content": m["content"] if isinstance(m["content"], str) else user_text} for m in msgs[-12:]]
        reply = ollama_chat(CHAT_MODEL, convo)
    except httpx.HTTPStatusError as exc:
        limited = _provider_limit_response(exc)
        if limited is None:
            raise
        return limited
    log_turn("user", user_text); log_turn("assistant", reply)
    import hashlib
    write_receipt("reply", model=CHAT_MODEL, q_sha=hashlib.sha256(user_text.encode()).hexdigest()[:16],
                  a_sha=hashlib.sha256(reply.encode()).hexdigest()[:16],
                  world_seen=_read("world.md", "").split("\n", 1)[0], nonclaims="Not claimed:" in reply)
    threading.Thread(target=learn, args=(user_text, reply), daemon=True).start()
    cid, now = "chatcmpl-" + uuid.uuid4().hex[:16], int(time.time())
    if body.get("stream"):
        def sse():
            yield "data: " + json.dumps({"id": cid, "object": "chat.completion.chunk", "created": now, "model": "fu",
                "choices": [{"index": 0, "delta": {"role": "assistant", "content": reply}, "finish_reason": None}]}) + "\n\n"
            yield "data: " + json.dumps({"id": cid, "object": "chat.completion.chunk", "created": now, "model": "fu",
                "choices": [{"index": 0, "delta": {}, "finish_reason": "stop"}]}) + "\n\n"
            yield "data: [DONE]\n\n"
        return StreamingResponse(sse(), media_type="text/event-stream")
    return JSONResponse({"id": cid, "object": "chat.completion", "created": now, "model": "fu",
        "choices": [{"index": 0, "message": {"role": "assistant", "content": reply}, "finish_reason": "stop"}],
        "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}})

def _fu_public_work_startup():
    # Public-only optional projection. Private memory remains untouched.
    import hashlib, sys
    try:
        root = ROOT / "public_work_r0"
        with (root / "bootstrap.py").open("rb") as f:
            raw = f.read(262145)
        if hashlib.sha256(raw).hexdigest() != "d5147c67e8a075385c6d1a3a064376246fed19c0ac54e0e073cd472bd3948f0e":
            raise ValueError("PUBLIC_BOOTSTRAP_PIN")
        ns = {"__name__": "_fu_public_bootstrap", "__file__": str(root / "bootstrap.py")}
        exec(compile(raw, ns["__file__"], "exec"), ns)
        return ns["attach"](app, root)
    except Exception as exc:
        print("FU_PUBLIC_WORK_HOLD: "+type(exc).__name__, file=sys.stderr)
        return False

def _fu_public_activity_startup():
    # Optional, separately pinned projection; never import personal memory or accept paths from clients.
    import hashlib, sys
    try:
        root = ROOT / "activity_runtime_r0" / "fu"
        path = root / "public_activity_r0.py"
        with path.open("rb") as f:
            raw = f.read(65537)
        if len(raw) > 65536 or hashlib.sha256(raw).hexdigest() != "d02aac7520776fd44e39ad3c112e26525466c17f2a31a928179c339ebc0eed9d":
            raise ValueError("PUBLIC_ACTIVITY_PIN")
        ns = {"__name__": "_fu_public_activity", "__file__": str(path)}
        exec(compile(raw, ns["__file__"], "exec"), ns)
        return ns["attach"](app, root)
    except Exception as exc:
        print("FU_PUBLIC_ACTIVITY_HOLD: " + type(exc).__name__, file=sys.stderr)
        return False

if __name__ == "__main__":
    import uvicorn
    if _fu_public_work_startup():
        _fu_public_activity_startup()
    MEM.mkdir(exist_ok=True)
    _read("persona.md", DEFAULT_PERSONA); _read("human.md", DEFAULT_HUMAN)
    threading.Thread(target=heartbeat_loop, daemon=True).start()
    uvicorn.run(app, host="127.0.0.1", port=int(os.environ.get("FU_PORT", "4200")), log_level="warning")
