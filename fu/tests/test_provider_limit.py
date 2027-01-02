"""Deterministic provider-limit response contract, no real model or network."""
import asyncio
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile

import httpx

KERNEL = Path(__file__).resolve().parents[1] / "fu_kernel.py"
PIN = "0805f1b03db6dc800b1e5717d100cdfa1f23abeaffbce6a59dd43e4ef9393417"
assert hashlib.sha256(KERNEL.read_bytes()).hexdigest() == PIN, "HOLD_KERNEL_PIN"
spec = importlib.util.spec_from_file_location("fu_provider_limit", KERNEL)
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)


def error(status, header):
    response = httpx.Response(status, headers={"Retry-After":header} if header is not None else {},
                              request=httpx.Request("POST", "http://fixture.invalid/model"),
                              json={"error":"PRIVATE_FIXTURE_BODY"})
    return httpx.HTTPStatusError("PRIVATE_FIXTURE_MESSAGE", request=response.request, response=response)


async def main():
    checks = {}
    def check(label, ok):
        checks[label] = bool(ok)
    for label, header, expected in [("seconds", "0030", "30"), ("date", "Wed, 16 Dec 2026 14:10:00 GMT", "Wed, 16 Dec 2026 14:10:00 GMT"),
                                     ("zero", "0", "0"), ("missing", None, None), ("invalid", "dont-guess", None),
                                     ("negative", "-1", None), ("large", "9"*90, None)]:
        r = k._provider_limit_response(error(429,header))
        body = json.loads(r.body)
        check(label, r.status_code == 429 and r.headers.get("Retry-After") == expected and
              body["error"]["retry_after"] == expected and body["error"]["code"] == "provider_rate_limit" and
              b"PRIVATE_FIXTURE" not in r.body)
    check("other_status_not_relabelled", k._provider_limit_response(error(503,"30")) is None)
    with tempfile.TemporaryDirectory(prefix="fu-rate-limit-") as td:
        k.MEM = Path(td)
        orig = k.httpx.post
        calls = []
        def limited(url,*a,**kw):
            calls.append(url.rsplit("/",1)[-1])
            return error(429,"30").response
        try:
            k.httpx.post = limited
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=k.app),base_url="http://fixture.local",trust_env=False) as c:
                q = {"model":"fu","messages":[{"role":"user","content":"Synthetic question?"}],"stream":True}
                reply = await c.post("/v1/chat/completions",json=q)
                check("chat_429_even_for_stream", reply.status_code==429 and reply.headers.get("Retry-After")=="30" and
                      reply.json()["error"]["code"]=="provider_rate_limit" and calls==["chat"])
                # A preexisting synthetic archival entry exercises the embedding limit before model chat.
                (k.MEM/"archival.jsonl").write_text(json.dumps({"text":"Synthetic archival row","vec":[1.0]})+"\n",encoding="utf-8")
                reply = await c.post("/v1/chat/completions",json=q)
                check("embedding_429_prevents_chat", reply.status_code==429 and calls==["chat","embed"])
                check("no_false_reply_or_turn", not (k.MEM/"receipts.jsonl").exists() and not (k.MEM/"conversation.jsonl").exists())
        finally:
            k.httpx.post = orig
    print(json.dumps({"checks":checks,"passed":sum(checks.values()),"kernel_sha256":PIN,"scope":"synthetic, in-process fixture"},sort_keys=True,indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
