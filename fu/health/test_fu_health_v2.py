"""python -m unittest fu/health/test_fu_health_v2.py   (no network, no real FU needed)"""
import json, os, subprocess, sys, tempfile, threading, time, unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import fu_health_v2 as h

ALL = list(h.REQUIRED)


class Fake:
    def __init__(self, routes):
        class H(BaseHTTPRequestHandler):
            def do_GET(s):
                code, body = routes.get(s.path, (404, {}))
                raw = body if isinstance(body, bytes) else json.dumps(body).encode()
                s.send_response(code); s.send_header("Content-Length", str(len(raw))); s.end_headers(); s.wfile.write(raw)
            def log_message(s, *a): pass
        self.s = ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.url = f"http://127.0.0.1:{self.s.server_port}"
        threading.Thread(target=self.s.serve_forever, daemon=True).start()
    def stop(self): self.s.shutdown(); self.s.server_close()


def g(cwd, *a):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *a], cwd=cwd, check=True, capture_output=True)


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); d = self.d = Path(self.tmp.name)
        self.up = d / "up"; self.up.mkdir(); g(self.up, "init", "-q", "-b", "main"); g(self.up, "commit", "-q", "--allow-empty", "-m", "a")
        subprocess.run(["git", "clone", "-q", str(self.up), str(d / "clone")], check=True, capture_output=True)
        self.k = {"/health": (200, {"ok": True}), "/ready": (200, {"ready": True, "required": ALL})}
        self.o = {"/api/tags": (200, {"models": [{"name": n} for n in ALL]})}
        self.c = {"/health": (200, {"status": True})}
        self.srv = [Fake(self.k), Fake(self.o), Fake(self.c)]
        self.now = time.time(); st = time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(self.now - 60))
        (d / "watch.log").write_text(f"{st} checked, new=0\n")
        (d / "events.jsonl").write_text(json.dumps({"t": st, "who": "FU-scheduler@X2"}) + "\n")
        (d / "log.csv").write_text("x\n")
        self.cfg = {"kernel": self.srv[0].url, "ollama": self.srv[1].url, "cochat": self.srv[2].url, "pause": d / "PAUSE",
                    "events": d / "events.jsonl", "watchlog": d / "watch.log", "evolog": d / "log.csv", "coinbox": d / "clone", "disks": [str(d)]}
        self.floor = h.check_disk.__defaults__; h.check_disk.__defaults__ = (0,)
    def tearDown(self):
        h.check_disk.__defaults__ = self.floor
        for s in self.srv:
            try: s.stop()
            except OSError: pass
        self.tmp.cleanup()
    def run_(self, state, *failing, prior=None, now=None):
        r = h.probe(self.cfg, prior, now or self.now)
        self.assertEqual(sorted(c["name"] for c in r["checks"] if not c["ok"]), sorted(failing), r["summary"])
        self.assertEqual(r["state"], state); return r
    def stamp(self, mins): return time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(self.now - mins * 60))

    def test_all_good(self): self.assertEqual(self.run_("GREEN")["summary"], "All checks passed")
    def test_the_28_dec_failure(self):
        """Ollama stopped while the kernel's /health still said ok."""
        self.srv[1].stop(); self.k["/ready"] = (503, {"ready": False, "required": ALL})
        self.assertIn("Ollama: not answering", self.run_("RED", "Ollama", "Models")["summary"])
    def test_missing_model(self):
        self.o["/api/tags"][1]["models"].pop(); self.assertIn("missing qwen3:4b", self.run_("RED", "Models")["summary"])
    def test_malformed_ollama_is_not_green(self):
        self.o["/api/tags"] = (200, b"<html>"); self.run_("RED", "Ollama", "Models")
    def test_kernel_down(self): self.srv[0].stop(); self.run_("RED", "FU kernel")
    def test_kernel_cannot_reach_ollama(self):
        self.k["/ready"] = (503, {"ready": False, "required": ALL}); self.run_("RED", "Kernel to Ollama")
    def test_cochat_down_is_amber(self): self.srv[2].stop(); self.run_("AMBER", "CoChat")
    def test_red_outranks_amber(self):
        self.srv[2].stop(); self.srv[0].stop(); r = self.run_("RED", "CoChat", "FU kernel"); self.assertNotIn("CoChat", r["summary"])
    def test_coinbox_unreachable(self):
        self.up.rename(self.d / "gone"); self.run_("RED", "CoInbox")
    def test_coinbox_no_clone(self): self.cfg["coinbox"] = self.d / "none"; self.run_("RED", "CoInbox")
    def test_coinbox_behind_only_red_after_grace(self):
        g(self.up, "commit", "-q", "--allow-empty", "-m", "b")
        r = self.run_("GREEN")
        (self.d / "watch.log").write_text(self.stamp(-41) + " checked, new=0\n"); (self.d / "events.jsonl").write_text(json.dumps({"t": self.stamp(-41), "who": "FU-scheduler@X2"}))
        self.assertIn("not being pulled", self.run_("RED", "CoInbox", prior=r, now=self.now + 41 * 60)["summary"])
    def test_coinbox_watch_silent(self):
        (self.d / "watch.log").write_text(self.stamp(60 * 7) + " checked, new=0\n"); self.run_("RED", "CoInbox")
    def test_github_asked_at_most_every_ten_minutes(self):
        r = self.run_("GREEN"); self.up.rename(self.d / "gone"); self.run_("GREEN", prior=r, now=self.now + 60)
        self.run_("RED", "CoInbox", prior=r, now=self.now + 601)
    def test_paused_is_not_a_fault(self):
        (self.d / "PAUSE").touch(); (self.d / "events.jsonl").write_text(""); (self.d / "watch.log").write_text(""); self.run_("GREEN")
    def test_scheduler_silent(self):
        (self.d / "events.jsonl").write_text(json.dumps({"t": self.stamp(61), "who": "FU-scheduler@X2"}) + "\n" + json.dumps({"t": self.stamp(0), "who": "rick@X2"})); self.run_("AMBER", "Scheduler")
    def test_autoevo_stale(self):
        t = self.now - 49 * 3600; os.utime(self.d / "log.csv", (t, t)); self.run_("AMBER", "AutoEvo")
    def test_queue_going_round_in_circles(self):
        """31 Dec 2026: one question failed for ever, the queue file kept being touched, and everything looked green."""
        ev = lambda d: json.dumps({"t": self.stamp(1), "who": "FU-scheduler@X2", "detail": d})
        bad = ev("lane: 0 checks finished, 2 waiting, 3 errors phi4:14b: HTTP Error 500"); away = ev("lane: 0 checks finished, 2 waiting, 0 errors the person is using qwen3:4b"); good = ev("lane: 5 checks finished, 2 waiting, 0 errors time is up")
        f = self.d / "events.jsonl"
        f.write_text("\n".join([bad, bad])); self.run_("GREEN"); f.write_text("\n".join([good, away, away, away])); self.run_("GREEN")
        f.write_text("\n".join([good, bad, away, bad, bad])); self.assertIn("nothing finished", self.run_("AMBER", "Queue")["summary"]); f.write_text("\n".join([bad, bad, bad, good])); self.run_("GREEN")
    def test_low_disk(self): h.check_disk.__defaults__ = (10**9,); self.run_("AMBER", "Disk")
    def test_write_is_whole(self):
        p = self.d / "o.json"; h.write(p, "one"); h.write(p, "two"); self.assertEqual(p.read_text(), "two")
        self.assertFalse(list(self.d.glob("*.tmp")))


if __name__ == "__main__":
    unittest.main()
