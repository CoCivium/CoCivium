"""FU portable kernel proof: two real loopback API processes and a synthetic Ollama endpoint.

Run: python fu/tests/test_portable_http_restart.py
Requires incumbent FU dependencies. No real inference, external traffic, personal data,
heartbeat, live FU change, or deployment. This diagnostic records the incumbent's
HTTP 500 on provider 429 as a limitation, not an acceptable production contract.
"""
import hashlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tempfile
import threading
import time

import httpx

ROOT = Path(__file__).resolve().parents[1]
KERNEL_PIN = "87578dac467bd9a7a98324e308aae86e412afb97806b0b405b2a8136e1c90f34"
PUBLIC_WORK_ID = "fu-local-comystery-20261210-r0"
FIXTURE_REPLY = "Synthetic reply: 5"
FIXTURE_QUESTION = "What is 2 plus 3?"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write_manifest(root):
    sources = ["fu_kernel.py", "public_work_r0/bootstrap.py", "public_work_r0/cold_reader.py",
               "public_work_r0/work.json", "public_work_r0/work_frontdoor.py", "public_work_r0/work_view.py"]
    out = {}
    for source in sources:
        p = root / source
        raw = p.read_bytes()
        out[source] = sha(raw)
    return out


class ModelDouble(BaseHTTPRequestHandler):
    """Only loopback; always reads request before replying; no inference."""
    def do_POST(self):
        try:
            payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if self.path != "/api/chat" or payload.get("model") != "fixture-model":
                raise ValueError("unexpected synthetic model route")
            self.server.calls.append(self.server.mode)
            if self.server.mode == "limited":
                status, body = 429, {"error": "synthetic usage limit"}
            else:
                status, body = 200, {"message": {"content": FIXTURE_REPLY}}
        except Exception:
            status, body = 400, {"error": "invalid fixture request"}
        raw = json.dumps(body).encode()
        self.send_response(status)
        if status == 429:
            self.send_header("Retry-After", "30")
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def log_message(self, *args):
        pass


LAUNCH = r'''
import pathlib, socket, sys, uvicorn
import fu_kernel as k
assert k._fu_public_work_startup(), "public startup held"
k.MEM.mkdir(exist_ok=True)
k.learn = lambda *args: None
k._git_commit = lambda *args: None
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("127.0.0.1",0))
s.listen(64)
portfile = pathlib.Path(sys.argv[1])
temp_portfile = portfile.with_suffix(".tmp")
temp_portfile.write_text(str(s.getsockname()[1]), encoding="ascii")
temp_portfile.replace(portfile)
uvicorn.Server(uvicorn.Config(k.app, log_level="critical", lifespan="off")).run(sockets=[s])
'''


def main():
    manifest = write_manifest(ROOT)
    if manifest["fu_kernel.py"] != KERNEL_PIN:
        raise SystemExit("HOLD_KERNEL_PIN")
    checks = {}
    def check(name, condition):
        checks[name] = bool(condition)

    model = ThreadingHTTPServer(("127.0.0.1", 0), ModelDouble)
    model.mode, model.calls = "available", []
    thread = threading.Thread(target=model.serve_forever, daemon=True)
    thread.start()
    p = None
    try:
        with tempfile.TemporaryDirectory(prefix="fu-portable-http-") as td:
            root = Path(td)
            for path in manifest:
                source, target = ROOT / path, root / path
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
            check("source_copy_verified", write_manifest(root) == manifest)
            mem = root / "memory"
            mem.mkdir()
            human = mem / "human.md"
            human.write_text("Synthetic editable memory", encoding="utf-8")
            env = dict(os.environ)
            for name in list(env):
                if name.lower().endswith("_proxy"):
                    env.pop(name)
            env.update(FU_OLLAMA=f"http://127.0.0.1:{model.server_port}", FU_MODEL="fixture-model",
                       FU_COTOOLS="http://127.0.0.1:1", NO_PROXY="127.0.0.1,localhost")
            with httpx.Client(trust_env=False, timeout=3) as client:
                def start():
                    portfile = root / "port"
                    portfile.unlink(missing_ok=True)
                    proc = subprocess.Popen([sys.executable, "-c", LAUNCH, str(portfile)], cwd=root,
                                            env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    try:
                        deadline = time.monotonic() + 15
                        while time.monotonic() < deadline:
                            if proc.poll() is not None:
                                raise RuntimeError("HOLD_API_STARTUP")
                            if portfile.exists():
                                base = "http://127.0.0.1:" + portfile.read_text()
                                try:
                                    if client.get(base + "/health").status_code == 200:
                                        return proc, base
                                except httpx.RequestError:
                                    pass
                            time.sleep(.05)
                        raise RuntimeError("HOLD_API_STARTUP_TIMEOUT")
                    except BaseException:
                        proc.kill(); proc.wait()
                        raise

                def stop(proc, hard=False):
                    if proc.poll() is None:
                        (proc.kill if hard else proc.terminate)()
                        try:
                            proc.wait(timeout=5)
                        except subprocess.TimeoutExpired:
                            proc.kill(); proc.wait()

                def request(base):
                    return client.post(base + "/v1/chat/completions", json={"model":"fu", "messages":[
                        {"role":"user", "content":FIXTURE_QUESTION}], "stream":False})

                p, base = start()
                try:
                    work = client.get(base + "/fu/work")
                    check("first_http_work", work.status_code == 200 and PUBLIC_WORK_ID in work.text)
                    view = client.get(base + "/fu/work/view")
                    check("first_http_view", view.status_code == 200 and PUBLIC_WORK_ID in view.text)
                    reply = request(base)
                    check("first_http_model_double_reply", reply.status_code == 200 and
                          reply.json()["choices"][0]["message"]["content"] == FIXTURE_REPLY)
                    receipts = mem / "receipts.jsonl"
                    before_limit = receipts.read_bytes()
                    turns = (mem / "conversation.jsonl").read_bytes()
                    model.mode = "limited"
                    limited = request(base)
                    check("synthetic_limit_observed", model.calls == ["available", "limited"] and limited.status_code != 200)
                    check("limited_request_did_not_emit_false_reply", receipts.read_bytes() == before_limit and
                          (mem / "conversation.jsonl").read_bytes() == turns)
                    check("work_view_available_during_limit", client.get(base + "/fu/work").status_code == 200)
                    check("owner_edit_present", human.read_text(encoding="utf-8") == "Synthetic editable memory")
                finally:
                    # Kill this disposable process only, after its completed HTTP responses.
                    stop(p, hard=True)
                first_pid = p.pid
                check("first_process_exited", p.poll() is not None)
                model.mode = "available"
                p, base = start()
                try:
                    check("new_process", p.pid != first_pid)
                    second = client.get(base + "/fu/work")
                    check("work_recovered", second.status_code == 200 and PUBLIC_WORK_ID in second.text)
                    check("memory_edit_recovered", client.get(base + "/fu/memory").json()["human"] == "Synthetic editable memory")
                    check("receipts_preserved_before_second_reply", receipts.read_bytes() == before_limit)
                    reply2 = request(base)
                    check("second_http_model_double_reply", reply2.status_code == 200 and
                          reply2.json()["choices"][0]["message"]["content"] == FIXTURE_REPLY)
                    raw = receipts.read_text(encoding="utf-8").splitlines()
                    records = [json.loads(x) for x in raw]
                    check("receipt_link", len(raw) == 2 and records[0]["prev"] == sha(b"")[:16] and
                          records[1]["prev"] == sha(raw[0].encode())[:16])
                    check("receipt_hashes", all(r["kind"] == "reply" and r["q_sha"] == sha(FIXTURE_QUESTION.encode())[:16]
                                           and r["a_sha"] == sha(FIXTURE_REPLY.encode())[:16] for r in records))
                    check("exact_model_calls", model.calls == ["available", "limited", "available"])
                finally:
                    stop(p)
                check("second_process_exited", p.poll() is not None)
                report = {"schema":"FU.portable-http-restart.r0", "passed":sum(checks.values()), "checks":checks,
                          "source_sha256":manifest, "python":platform.python_version(), "platform":platform.system(),
                          "dependencies":{n:importlib.metadata.version(n) for n in ("httpx","numpy","fastapi","starlette","uvicorn")},
                          "model_route":"loopback synthetic HTTP double, not inference", "limit_response":limited.status_code,
                          "limit_retry_after":limited.headers.get("Retry-After"), "limit_content_type":limited.headers.get("Content-Type"),
                          "diagnostic":"The 429 fixture's failure was contained but Retry-After and a truthful structured limit state are not propagated by current kernel." if limited.status_code == 500 and not limited.headers.get("Retry-After") and not limited.headers.get("Content-Type", "").startswith("application/json") else "Inspect response; predecessor behavior changed.",
                          "nonclaims":["no independent cloud deployment", "no independent host/provider inference", "no scheduler or heartbeat", "no personal state", "no uninterrupted service", "no claim of idempotent user submission", "no deliberate mid-write crash test"]}
                print(json.dumps(report,sort_keys=True,indent=2))
    finally:
        if p is not None and p.poll() is None:
            p.kill(); p.wait()
        model.shutdown(); model.server_close(); thread.join(timeout=2)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
