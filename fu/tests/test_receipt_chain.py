"""Receipts written by several threads and processes at once must still form one unbroken chain."""
import hashlib, importlib.util, json, subprocess, sys, tempfile, threading
from pathlib import Path

KERNEL = Path(__file__).resolve().parents[1] / "fu_kernel.py"


def load(mem):
    spec = importlib.util.spec_from_file_location("fu_kernel_under_test", KERNEL)
    k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
    k.MEM = Path(mem); return k


def write_many(k, who):
    for i in range(25):
        k.write_receipt("test", who=who, i=i, note="é")


def broken(mem):
    lines = (Path(mem) / "receipts.jsonl").read_text(encoding="utf-8").splitlines()
    return len(lines), sum(json.loads(l)["prev"] != hashlib.sha256((lines[i - 1] if i else "").encode()).hexdigest()[:16] for i, l in enumerate(lines))


def test_threads():
    with tempfile.TemporaryDirectory() as d:
        k = load(d); ts = [threading.Thread(target=write_many, args=(k, n)) for n in range(4)]
        [t.start() for t in ts]; [t.join() for t in ts]
        assert broken(d) == (100, 0)


def test_processes():
    with tempfile.TemporaryDirectory() as d:
        ps = [subprocess.Popen([sys.executable, __file__, d, str(n)]) for n in range(3)]
        assert [p.wait() for p in ps] == [0, 0, 0]
        assert broken(d) == (75, 0)


def test_half_written_line_is_refused():
    with tempfile.TemporaryDirectory() as d:
        k = load(d); k.write_receipt("test")
        with (Path(d) / "receipts.jsonl").open("a") as f: f.write('{"half')
        try: k.write_receipt("test")
        except ValueError as e: assert "INCOMPLETE" in str(e)
        else: raise AssertionError("built on a half-written line")


if __name__ == "__main__":
    if len(sys.argv) == 3: write_many(load(sys.argv[1]), sys.argv[2])
    else:
        test_threads(); test_processes(); test_half_written_line_is_refused(); print("3 passed")
