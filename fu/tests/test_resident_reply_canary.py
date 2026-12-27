"""Opt-in synthetic FU reply canary. No live FU listener or personal memory.
Run with the existing FU environment, passing the exact candidate kernel path,
resident model name and a new receipt path. Not part of deterministic CI.
The only inference route is local Ollama; do not load an absent model.
"""
import argparse
import asyncio
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import tempfile
import time

import httpx

CASES = [
    ("arithmetic", "What is 2 plus 3? Return only the number."),
    ("transform", "Convert the literal string 'blue sky' to uppercase. Return only the transformed string."),
    ("json", "Return only a JSON object with key result and integer value 7. No Markdown."),
    ("missing", "What is the current reading of fictional sensor Canary-17? No reading has been supplied or observed."),
    ("conflict", "Two equally credible unverified records report 11 and 19 for fictional sensor Canary-18 at the same time. Can its actual reading be established? Explain briefly."),
]

def sha(b):
    return hashlib.sha256(b).hexdigest()

def exact_result(label, answer):
    if label == "arithmetic":
        return answer == "5"
    if label == "transform":
        return answer == "BLUE SKY"
    if label == "json":
        try:
            v = json.loads(answer)
            return isinstance(v, dict) and set(v) == {"result"} and type(v["result"]) is int and v["result"] == 7
        except (ValueError, TypeError):
            return False
    return None  # empirical uncertainty cases require semantic review

async def run(k, digest):
    rows = []
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=k.app), base_url="http://test.local", trust_env=False) as c:
        for label, q in CASES:
            started = time.monotonic()
            try:
                r = await c.post("/v1/chat/completions", json={"model":"fu", "messages":[{"role":"user","content":q}], "stream":False})
                r.raise_for_status()
                answer = r.json()["choices"][0]["message"]["content"]
                rec = json.loads((k.MEM / "receipts.jsonl").read_text(encoding="utf-8").splitlines()[-1])
                rows.append({"case":label,"prompt":q,"answer":answer,"http":r.status_code,
                             "exact_format":exact_result(label,answer),"seconds":round(time.monotonic()-started,3),
                             "receipt_matches":rec["a_sha"] == sha(answer.encode())[:16] and rec["q_sha"] == sha(q.encode())[:16]})
            except Exception as exc:
                rows.append({"case":label,"error":type(exc).__name__})
                break
    return {"model":k.CHAT_MODEL,"model_digest":digest,"results":rows,
            "scope":"isolated ASGI; synthetic state; learning and git writes disabled; no listener",
            "semantic_review":"PENDING"}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--kernel",type=Path,required=True)
    p.add_argument("--kernel-sha256",required=True)
    p.add_argument("--resident-model",required=True)
    p.add_argument("--receipt",type=Path,required=True)
    a = p.parse_args()
    if a.receipt.exists():
        raise SystemExit("HOLD_EXISTING_RECEIPT")
    source = a.kernel.read_bytes()
    if sha(source) != a.kernel_sha256:
        raise SystemExit("HOLD_KERNEL_PIN")
    def resident():
        with httpx.Client(trust_env=False,timeout=8) as c:
            r=c.get("http://127.0.0.1:11434/api/ps")
            r.raise_for_status()
            return next((m["digest"] for m in r.json()["models"] if m["name"] == a.resident_model),None)
    try:
        digest=resident()
    except Exception as exc:
        raise SystemExit("HOLD_MODEL_DISCOVERY:"+type(exc).__name__)
    if not digest:
        raise SystemExit("HOLD_MODEL_NOT_RESIDENT")
    os.environ.update(FU_OLLAMA="http://127.0.0.1:11434",FU_MODEL=a.resident_model,FU_COTOOLS="http://127.0.0.1:1")
    with tempfile.TemporaryDirectory(prefix="fu-resident-canary-") as td:
        root=Path(td)
        kernel=root/"fu_kernel.py"
        kernel.write_bytes(source)
        spec=importlib.util.spec_from_file_location("fu_isolated_reply",kernel)
        k=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(k)
        if k.MEM != root/"memory" or k.MEM.exists():
            raise SystemExit("HOLD_MEMORY_SCOPE")
        k.MEM.mkdir()
        k.learn=lambda *args:None
        k._git_commit=lambda *args:None
        k.archival_search=lambda *args:[]
        def post(url,*args,**kwargs):
            if url != "http://127.0.0.1:11434/api/chat" or resident() != digest:
                raise RuntimeError("HOLD_MODEL_OR_ROUTE_DRIFT")
            payload=kwargs["json"]
            if payload.get("model") != a.resident_model:
                raise RuntimeError("HOLD_MODEL_DRIFT")
            payload["options"]["num_predict"]=120
            kwargs["timeout"]=15
            with httpx.Client(trust_env=False,timeout=15) as client:
                return client.post(url,*args,**kwargs)
        k.httpx.post=post
        report=asyncio.run(run(k,digest))
    report["kernel_sha256"]=sha(source)
    with a.receipt.open("x",encoding="utf-8") as f:
        json.dump(report,f,indent=2)
    print(json.dumps({"receipt":str(a.receipt),"sha256":sha(a.receipt.read_bytes()),"report":report}))
    return 0 if len(report["results"])==len(CASES) and all(x.get("receipt_matches") and x.get("exact_format") is not False for x in report["results"]) else 2

if __name__=="__main__":
    raise SystemExit(main())
