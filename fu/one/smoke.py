"""Opens the built program on a machine that has never seen it, writes a line, takes everything, and stops it."""
import io, json, subprocess, sys, tempfile, time, urllib.request, zipfile
from pathlib import Path
d = Path(tempfile.mkdtemp()) / "wall"; p = subprocess.Popen([sys.argv[1], str(d), "--quiet"]); U = "http://127.0.0.1:8766"
def go(path, b=None): return urllib.request.urlopen(urllib.request.Request(U + path, None if b is None else json.dumps(b).encode(), {"Content-Type": "application/json", **({} if b is None else {"Origin": U})}), timeout=5).read()
for i in range(90):
    try: s = json.loads(go("/one")); break
    except OSError: time.sleep(1)
else: sys.exit("it did not start")
print("started after", i, "s:", s)
for x in ("/", "/wall", "/bar", "/bar.js", "/cloud.js", "/atkinson.woff2", "/state"): assert len(go(x)) > 100, x
go("/here", {}); go("/write", {"id": "first", "text": "I don't want to be here any more"}); time.sleep(4)
assert "116 123" in json.loads(go("/state"))["marks"][0]["text"], "the fixed words did not come"
assert "want to be here" in zipfile.ZipFile(io.BytesIO(go("/everything.zip"))).read("WALL.md").decode()
go("/stop", {}); print("stopped with", p.wait(20)); assert (d / "WALL.md").exists(); print("ALL WELL")
