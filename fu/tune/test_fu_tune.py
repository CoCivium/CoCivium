import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent)); import fu_tune as T

class Pretend:
    """A PC whose speed depends on its settings. Time is real but tiny."""
    def __init__(self, speed, same=True, fits=True, dies=False): self.env, self.speed, self.same, self.fits, self.dies, self.sets, self.models = {"OLLAMA_FLASH_ATTENTION": None}, speed, same, fits, dies, [], None
    def get(self, n): return self.env.get(n)
    def set(self, n, v): self.sets.append((n, v)); self.env[n] = v; return not (self.dies and v is not None)
    def ask(self, q): time.sleep(self.speed(self.env)); return q[-60:] if self.same or not any(self.env.values()) else "different" + q[-9:]
    def loaded(self): return self.models or [{"name": T.MODEL, "size": 10, "size_vram": 10 if self.fits or not any(self.env.values()) else 5, "context_length": 12288}]
    def idle(self): return 0
    def version(self): return getattr(self, "v", "1")
    def windows(self): return getattr(self, "w", {})

def go(tmp, m, away=True, **k):
    (tmp / "lane").mkdir(exist_ok=True); r = T.main(tmp, m=m, away=lambda: away, tail=k.get("tail", ""), only_look=k.get("only_look", False)); return r, json.loads((tmp / "tune/tune.json").read_text())

def test_keeps_a_real_gain(tmp_path):
    m = Pretend(lambda e: .02); r, s = go(tmp_path, m); assert "times as fast" in r and m.env["OLLAMA_NUM_PARALLEL"] == "2" and s["at_once"] == 2 and s["tried"][0]["kept"] and not s["trying"]
def test_puts_back_what_does_not_help(tmp_path):
    m = Pretend(lambda e: .02 * int(e.get("OLLAMA_NUM_PARALLEL") or 1) ); r, s = go(tmp_path, m); assert m.env["OLLAMA_NUM_PARALLEL"] is None and not s["tried"][0]["kept"] and s["at_once"] == 1
def test_puts_back_when_answers_change_or_it_does_not_fit_or_dies(tmp_path):
    for i, (k, w) in enumerate([({"same": False}, "differently"), ({"fits": False}, "graphics card"), ({"dies": True}, "went wrong")]):
        d = tmp_path / str(i); d.mkdir(); m = Pretend(lambda e: .005, **k); r, s = go(d, m); assert w in s["tried"][0]["why"] and m.env["OLLAMA_NUM_PARALLEL"] is None and m.sets[-1] == ("OLLAMA_NUM_PARALLEL", None), r
def test_power_cut_puts_the_old_value_back(tmp_path):
    (tmp_path / "tune").mkdir(); (tmp_path / "tune/tune.json").write_text(json.dumps({"tried": [], "trying": {"knob": "OLLAMA_NUM_PARALLEL", "new": "3", "old": "1"}, "found": {}, "at_once": 1})); m = Pretend(lambda e: 0); m.env["OLLAMA_NUM_PARALLEL"] = "3"
    r, s = go(tmp_path, m, away=False); assert m.env["OLLAMA_NUM_PARALLEL"] == "1" and not s["trying"] and "unfinished" in r
def test_never_while_somebody_is_there_and_never_twice(tmp_path):
    m = Pretend(lambda e: .001); go(tmp_path, m, away=False); go(tmp_path, m, only_look=True); assert not m.sets
    for _ in range(6): go(tmp_path, m)
    n = len(m.sets); go(tmp_path, m); assert len(m.sets) == n and {k for k, _ in m.sets} <= {k[0] for k in T.KNOBS}
def test_it_would_have_found_this_mornings_trouble(tmp_path):
    m = Pretend(lambda e: 0); m.models = [{"name": "qwen3:4b", "size": 43, "size_vram": 14, "context_length": 262144}]; r, s = go(tmp_path, m, away=False); f = s["found"]["spill:qwen3:4b"]; assert "262,144" in f["say"] and "32%" in f["say"] and "found" in r and not m.sets
    m.models = [{"name": "qwen3:4b", "size": 4, "size_vram": 4, "context_length": 16384}]; r, s = go(tmp_path, m, away=False); assert s["found"]["spill:qwen3:4b"]["gone"] and "mended" in r
def test_an_update_starts_the_tuning_again(tmp_path):
    m = Pretend(lambda e: .001); [go(tmp_path, m) for _ in range(6)]; n = len(json.loads((tmp_path / "tune/tune.json").read_text())["tried"]); m.v = "2"; go(tmp_path, m); assert len(json.loads((tmp_path / "tune/tune.json").read_text())["tried"]) == n + 1
def test_windows_is_only_explained(tmp_path):
    m = Pretend(lambda e: 0); m.w = {"sleep": 30, "restart": True, "starts": {"FU page": False, "FU tray": True}}; r, s = go(tmp_path, m, away=False); assert not m.sets and set(s["found"]) == {"win:sleep", "win:restart", "win:FU page"} and "30 minutes" in s["found"]["win:sleep"]["say"]
def test_no_knob_touches_security(): assert all(n.startswith("OLLAMA_") and n not in ("OLLAMA_HOST", "OLLAMA_ORIGINS", "OLLAMA_MODELS") for n, *_ in T.KNOBS)
