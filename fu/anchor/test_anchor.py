import sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from anchor import anchor

def make(n=10):
    d = Path(tempfile.mkdtemp()); (d / "far").mkdir(); (d / "a.jsonl").write_bytes(b"".join(b'{"i": %d}\n' % i for i in range(n))); return d, d / "a.jsonl", lambda: anchor(d / "far", d / "a.jsonl", "h")
def store(d): return next((d / "far").iterdir()).read_text().splitlines()

def test_growth_is_fine():
    d, a, go = make(); go(); a.write_bytes(a.read_bytes() + b"new\n"); r = go(); assert r["ok"] and r["records_checked"] == 1 and len(store(d)) == 2
def test_no_growth_adds_nothing(): d, a, go = make(); go(); go(); assert len(store(d)) == 1
def test_edit_delete_shorten_reorder():
    for f in (lambda L: [L[0], b"x"] + L[2:], lambda L: L[1:], lambda L: L[:-1], lambda L: [L[1], L[0]] + L[2:], lambda L: []):
        d, a, go = make(); go(); L = a.read_bytes().split(b"\n")[:-1]; a.write_bytes(b"".join(l + b"\n" for l in f(L))); r = go(); assert not r["ok"] and len(store(d)) == 1
def test_change_after_the_last_record_is_missed_and_we_say_so():
    d, a, go = make(); go(); a.write_bytes(a.read_bytes() + b"one\n"); a.write_bytes(a.read_bytes().replace(b"one", b"two")); assert go()["ok"]
def test_half_written_line_ignored():
    d, a, go = make(); a.write_bytes(a.read_bytes() + b'{"half'); assert go()["lines"] == 10; a.write_bytes(a.read_bytes() + b'"}\n'); assert go()["ok"]
def test_line_endings_do_not_matter(): d, a, go = make(); go(); a.write_bytes(a.read_bytes().replace(b"\n", b"\r\n")); assert go()["ok"]
def test_no_text_leaves(): d, a, go = make(); a.write_bytes(b"secret pear\n"); go(); assert "pear" not in "".join(store(d))

if __name__ == "__main__":
    t = [v for k, v in list(globals().items()) if k.startswith("test_")]; [f() for f in t]; print(f"{len(t)} of {len(t)} passed")
