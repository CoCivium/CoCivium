"""Startup hook check: the pinned public-work package attaches its read-only routes, and a tampered
package fails closed without breaking the kernel. No model, no memory, no server process.
Run from the repository root: python fu/tests/test_public_hook.py"""
import importlib.util, pathlib, shutil, sys, tempfile
from fastapi.testclient import TestClient
root = pathlib.Path(__file__).resolve().parents[1]
fails = []
def check(n, c):
    print(("PASS " if c else "FAIL ") + n)
    if not c: fails.append(n)
def load(fu_dir, tag):
    spec = importlib.util.spec_from_file_location("fu_kernel_" + tag, fu_dir / "fu_kernel.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

k = load(root, "ok")
check("pinned package attaches", k._fu_public_work_startup() is True)
c = TestClient(k.app)
r = c.get("/fu/work"); check("GET /fu/work is 200", r.status_code == 200)
check("work item is the pinned public one", "fu-local-comystery-20261210-r0" in r.text)
check("kernel health still 200", c.get("/fu/health").status_code == 200 or c.get("/health").status_code == 200)

_td = tempfile.TemporaryDirectory(prefix="fu-hook-"); tmp = pathlib.Path(_td.name); shutil.copytree(root, tmp / "fu", ignore=shutil.ignore_patterns("memory", "__pycache__"))
(tmp / "fu" / "public_work_r0" / "work.json").write_bytes(b'{"tampered": true}')
for mod in [m for m in sys.modules if m.startswith("_fu_public_work_r0_")]: sys.modules.pop(mod)
k2 = load(tmp / "fu", "tampered")
check("tampered package fails closed", k2._fu_public_work_startup() is False)
check("tampered: no /fu/work route", TestClient(k2.app).get("/fu/work").status_code == 404)
print("RESULT", "OK" if not fails else "FAILED: " + ", ".join(fails)); _td.cleanup(); sys.exit(1 if fails else 0)
