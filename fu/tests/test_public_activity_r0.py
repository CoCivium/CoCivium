"""Run from root: python fu/tests/test_public_activity_r0.py"""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
import socket
import threading
import time
import urllib.request
import unittest
import uvicorn

from fastapi import FastAPI
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import public_activity_r0 as a

BOOTSTRAP_SHA256 = "d5147c67e8a075385c6d1a3a064376246fed19c0ac54e0e073cd472bd3948f0e"


def setup_app(root):
    boot = root / "public_work_r0" / "bootstrap.py"
    raw = boot.read_bytes()
    if hashlib.sha256(raw).hexdigest() != BOOTSTRAP_SHA256:
        raise RuntimeError("BOOTSTRAP_PIN")
    ns = {"__name__": "_isolated_public_work_bootstrap", "__file__": str(boot)}
    exec(compile(raw, str(boot), "exec"), ns)
    app = FastAPI()
    assert ns["attach"](app, root / "public_work_r0") is True
    assert a.attach(app, root) is True
    return app


class ActivityProof(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix="fu-activity-proof-")
        cls.root = Path(cls.temp.name) / "fu"
        cls.root.mkdir()
        shutil.copytree(ROOT / "public_work_r0", cls.root / "public_work_r0")
        shutil.copyfile(ROOT / "progress_events.py", cls.root / "progress_events.py")
        cls.receipt = cls.root.parent / a.RECEIPT
        cls.receipt.parent.mkdir(parents=True)
        cls.raw = (ROOT.parent / a.RECEIPT).read_bytes()
        cls.receipt.write_bytes(cls.raw)
        cls.app = setup_app(cls.root)
        cls.client = TestClient(cls.app)
        cls.factory = staticmethod(a.load_event_factory(cls.root))

    @classmethod
    def tearDownClass(cls):
        cls.client.close()
        cls.temp.cleanup()
        for name in [name for name in sys.modules if name.startswith("_fu_public_work_r0_")]:
            sys.modules.pop(name, None)

    def tearDown(self):
        self.receipt.write_bytes(self.raw)

    def valid_event(self):
        return self.factory(a.WORK_ID, "verified", a.ACTION, a.BINDING)

    def test_exact_receipt_and_actual_execution_scope(self):
        j = self.client.get("/fu/activity").json()
        self.assertEqual(j["state"], "RECEIPT_MATCH")
        self.assertEqual(len(j["events"]), 1)
        ev = j["events"][0]
        self.assertEqual(ev["state"], "verified")
        self.assertEqual(ev["proof"], {"receipt_date":"2026-12-16","test_count":11,"failed":0,"exit_code":0})
        self.assertEqual(ev["receipt_sha256"], hashlib.sha256(self.raw).hexdigest())
        self.assertNotIn("utc", ev)
        self.assertIn("not execution time", ev["event_time_meaning"])
        self.assertFalse(j["runtime_currentness_verified"])
        self.assertFalse(j["receipt_authorship_authenticated"])
        self.assertFalse(j["independently_reexecuted"])
        self.assertEqual(j["authority"], "NONE")

    def test_existing_public_work_unchanged(self):
        j = self.client.get("/fu/work").json()
        self.assertEqual(j["state"], "SOURCE_MATCH")
        self.assertEqual(j["work"][0]["work_id"], "fu-local-comystery-20261210-r0")
        self.assertEqual(j["authority"], "NONE")
        self.assertEqual(self.client.get("/fu/work/view").status_code, 200)

    def test_activity_view_read_only_security_headers(self):
        r = self.client.get("/fu/activity/view")
        self.assertEqual(r.status_code, 200)
        self.assertIn("11 tests passed", r.text)
        self.assertIn("not live worker", r.text)
        self.assertIn('/fu/work/view', r.text)
        self.assertIn("default-src 'none'", r.headers["content-security-policy"])
        self.assertEqual(r.headers["cache-control"], "no-store")
        self.assertNotIn("<script", r.text)
        self.assertEqual(self.client.get("/fu/activity").headers["cache-control"], "no-store")

    def test_missing_receipt_is_hold(self):
        self.receipt.unlink()
        j = self.client.get("/fu/activity").json()
        self.assertEqual(j["state"], "HOLD")
        self.assertEqual(j["reason"], "RECEIPT_MISSING")
        self.assertEqual(j["events"], [])
        self.assertIn("No completion is being asserted", self.client.get("/fu/activity/view").text)

    def test_tampered_receipt_is_hold_no_leak(self):
        for altered in (self.raw+b" ", b'{"secret":"PRIVATE_SENTINEL"}', b"{"*70000):
            with self.subTest(size=len(altered)):
                self.receipt.write_bytes(altered)
                r = self.client.get("/fu/activity")
                self.assertEqual(r.json()["state"], "HOLD")
                self.assertEqual(r.json()["events"], [])
                self.assertNotIn("PRIVATE_SENTINEL", r.text)
                self.assertNotIn("PRIVATE_SENTINEL", self.client.get("/fu/activity/view").text)

    def test_fake_verified_event_rejected(self):
        for key, val in (("receipt","sha256:"+"0"*64), ("work_id","fabricated"),
                         ("action","unreported production deployment"),
                         ("state","active"), ("state","waiting"), ("state","failed")):
            ev = self.valid_event()
            ev[key] = val
            with self.subTest(key=key,val=val), self.assertRaises(ValueError):
                a.validate_event(ev, self.raw)

    def test_malformed_events_rejected(self):
        for ev in (None, {}, {"state":"verified"},
                   dict(self.valid_event(), ignored=True),
                   dict(self.valid_event(), utc="yesterday"),
                   dict(self.valid_event(), utc="2026-12-16T08:00:00-05:00")):
            with self.subTest(ev=ev), self.assertRaises(ValueError):
                a.validate_event(ev, self.raw)

    def test_self_asserted_receipt_does_not_admit_fake_verified_event(self):
        forged = json.dumps({"schema":"CoAllAccess.adapter-proof.r0",
                  "state":"ISOLATED_EXECUTION_VERIFIED","execution":{"exit_code":0,
                  "repo_relative_exit_code":0,"test_count":11,"failed":0}}).encode()
        with self.assertRaises(ValueError):
            a.validate_event(self.valid_event(), forged)

    def test_no_request_controlled_files_or_event_submission(self):
        private = self.root / "PRIVATE_SENTINEL.txt"
        private.write_text("NEVER_DISCLOSE_ME")
        r = self.client.get("/fu/activity", params={"path": str(private), "receipt": str(private)})
        self.assertEqual(r.json()["state"], "RECEIPT_MATCH")
        self.assertNotIn("NEVER_DISCLOSE_ME", r.text)
        for verb in (self.client.post, self.client.put, self.client.delete):
            self.assertEqual(verb("/fu/activity", json={}) .status_code
                             if verb != self.client.delete else verb("/fu/activity").status_code, 405)

    def test_duplicate_route_attachment_keeps_incumbent(self):
        before = len(self.app.routes)
        with self.assertRaises(ValueError):
            a.attach(self.app, self.root)
        self.assertEqual(len(self.app.routes), before)

    def test_requires_public_work_routes(self):
        app = FastAPI()
        before = len(app.routes)
        with self.assertRaises(ValueError):
            a.attach(app, self.root)
        self.assertEqual(len(app.routes), before)

    def test_changed_event_code_fails_before_registration(self):
        app = FastAPI()
        app.add_api_route("/fu/work", lambda: {}, methods=["GET"])
        app.add_api_route("/fu/work/view", lambda: {}, methods=["GET"])
        path = self.root / "progress_events.py"
        raw = path.read_bytes()
        before = len(app.routes)
        try:
            path.write_bytes(raw+b" ")
            with self.assertRaises(ValueError):
                a.attach(app, self.root)
            self.assertEqual(len(app.routes), before)
        finally:
            path.write_bytes(raw)

    def test_real_loopback_http_server(self):
        # Live HTTP on a temporary OS-selected loopback port, then shut down.
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        server = uvicorn.Server(uvicorn.Config(self.app, host="127.0.0.1",
                                                log_level="warning", access_log=False))
        thread = threading.Thread(target=server.run, kwargs={"sockets":[sock]}, daemon=True)
        thread.start()
        try:
            deadline = time.monotonic() + 5
            while not server.started and thread.is_alive() and time.monotonic() < deadline:
                time.sleep(.02)
            self.assertTrue(server.started)
            base = f"http://127.0.0.1:{port}"
            with urllib.request.urlopen(base+"/fu/activity", timeout=3) as response:
                self.assertEqual(response.status, 200)
                event = json.loads(response.read())["events"][0]
            with urllib.request.urlopen(base+"/fu/activity/view", timeout=3) as response:
                self.assertEqual(response.status, 200)
                self.assertIn(b"11 tests passed", response.read())
            with urllib.request.urlopen(base+"/fu/work", timeout=3) as response:
                self.assertEqual(json.loads(response.read())["state"], "SOURCE_MATCH")
            print("loopback HTTP: activity=200, activity/view=200, work=200; "
                  + "receipt=" + event["receipt_sha256"])
        finally:
            server.should_exit = True
            thread.join(5)
            sock.close()
        self.assertFalse(thread.is_alive())

    def test_receipt_validation_is_not_event_submission(self):
        self.assertEqual(a.validate_event(self.valid_event(), self.raw)["test_count"], 11)
        self.assertEqual(self.client.get("/fu/activity").json()["state"], "RECEIPT_MATCH")


if __name__ == "__main__":
    unittest.main(verbosity=2)
