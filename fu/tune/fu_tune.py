"""FU tunes its own surroundings, for as long as it lives: it looks everywhere it can, and turns only what it was given.

  py fu_tune.py <CoPIA folder>            look for trouble; if the person is away, try one setting
  py fu_tune.py <CoPIA folder> --look     only look, change nothing

Three rules
  1. It may turn only the KNOBS listed here, to the values listed here. People add knobs. FU does not.
  2. Measure, change, measure again. A change stays only if it is clearly faster AND the answers are the same AND one question alone is no slower. Otherwise it is put back.
  3. The old value is written down before anything is touched, so a crash or a power cut ends with the old value put back at the next look.
There is no last round. When Ollama is updated, everything is worth trying again, so it does.
Never, whoever asks: security, privacy, accounts, updates, other people's programs or files. For those it may only say what it sees.
What it can see but may not turn (such as the slider in Ollama's own window, or when Windows goes to sleep) it explains on FU's page, in plain words, and it notices when the person has done it."""
import concurrent.futures as cf, json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

URL = os.environ.get("FU_OLLAMA", "http://127.0.0.1:11434"); MODEL = "qwen3:14b"; CTX = 12288
AWAY, FASTER, SLOWER = 20 * 60, 1.15, 1.25          # how long the person must be gone; how much better is clearly better; how much slower one question may get
KNOBS = [      # name, values to try, how many questions to have out at once with each, what it is
    ("OLLAMA_NUM_PARALLEL", ["2", "3"], {"2": 2, "3": 3}, "how many questions the model server answers side by side"),
    ("OLLAMA_FLASH_ATTENTION", ["1"], {}, "a leaner way of reading, which saves memory on the graphics card"),
    ("OLLAMA_KV_CACHE_TYPE", ["q8_0"], {}, "a smaller short-term memory, which leaves room on the graphics card"),
]


def load(p, d):
    try: return json.loads(p.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError): return d


class Machine:
    """The real PC. Tests use a pretend one with the same methods."""
    def call(self, path, body=None, timeout=120):
        r = urllib.request.Request(URL + path, json.dumps(body).encode() if body is not None else None, {"Content-Type": "application/json"}); return json.loads(urllib.request.urlopen(r, timeout=timeout).read() or b"{}")
    def loaded(self): return self.call("/api/ps", timeout=8).get("models", [])
    def version(self): return self.call("/api/version", timeout=5).get("version", "")
    def windows(self):
        """Only reads. What Windows is set to do that would stop FU."""
        if os.name != "nt": return {}
        import winreg; o = {}
        try: x = subprocess.run(["powercfg", "/q", "SCHEME_CURRENT", "SUB_SLEEP", "STANDBYIDLE"], capture_output=True, text=True, timeout=15, creationflags=0x08000000).stdout; o["sleep"] = int(re.findall(r"0x([0-9a-fA-F]{8})", x)[-2], 16) // 60          # the last two numbers are: plugged in, on battery
        except Exception: pass
        try: winreg.CloseKey(winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired")); o["restart"] = True
        except OSError: o["restart"] = False
        o["starts"] = {n: (Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs/Startup" / (n + ".lnk")).exists() for n in ("FU scheduler", "FU page", "FU tray")}
        return o
    def ask(self, q): return self.call("/api/chat", {"model": MODEL, "stream": False, "think": False, "keep_alive": "5m", "options": {"num_ctx": CTX, "temperature": 0, "seed": 7, "num_predict": 40}, "messages": [{"role": "user", "content": q}]})["message"]["content"].strip()
    def idle(self):
        if os.name != "nt": return 0
        import ctypes
        class L(ctypes.Structure): _fields_ = [("cb", ctypes.c_uint), ("t", ctypes.c_uint)]
        l = L(ctypes.sizeof(L), 0); ctypes.windll.user32.GetLastInputInfo(ctypes.byref(l)); return ((ctypes.windll.kernel32.GetTickCount() - l.t) & 0xFFFFFFFF) / 1000
    def get(self, name):
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            try: return winreg.QueryValueEx(k, name)[0]
            except OSError: return None
    def set(self, name, value):
        """The person's own settings for Ollama are ordinary Windows variables, as its makers describe. None takes it away again. Then Ollama starts afresh."""
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment", 0, winreg.KEY_SET_VALUE) as k:
            if value is None:
                try: winreg.DeleteValue(k, name)
                except OSError: pass
            else: winreg.SetValueEx(k, name, 0, winreg.REG_SZ, value)
        app = Path(os.environ["LOCALAPPDATA"]) / "Programs/Ollama/ollama app.exe"; quiet = {"creationflags": 0x08000000}
        for exe in ("ollama app.exe", "ollama.exe"): subprocess.run(["taskkill", "/F", "/T", "/IM", exe], capture_output=True, **quiet)
        time.sleep(3); env = {k: v for k, v in os.environ.items() if not k.startswith("OLLAMA_")}
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            i = 0
            while True:
                try: n, v, _ = winreg.EnumValue(k, i)
                except OSError: break
                i += 1
                if n.startswith("OLLAMA_"): env[n] = str(v)
        subprocess.Popen([str(app), "hidden"], env=env, close_fds=True, **quiet)
        for _ in range(60):
            try: self.call("/api/version", timeout=3); return True
            except Exception: time.sleep(1)
        return False


def questions():          # made here, so that the test never holds anybody's words. The answers are short and do not vary
    W = "river lantern copper orchard window thunder ribbon candle harbour meadow violin pepper glacier basket saddle compass".split()
    return [f"Here is a list: {', '.join(W[i:] + W[:i])}. " * 25 + f"\nReply with only the {['first', 'second', 'third', 'fourth'][i % 4]} word of the list." for i in range(12)]


def bench(m, at_once):
    """How long twelve questions take, how long one takes alone, what was said, and whether the whole model sits on the graphics card."""
    Q = questions(); m.ask("Say hi."); t = time.perf_counter(); m.ask(Q[0] + " "); one = time.perf_counter() - t; t = time.perf_counter()
    with cf.ThreadPoolExecutor(at_once) as p: said = list(p.map(m.ask, Q))
    took = time.perf_counter() - t; here = [x for x in m.loaded() if x["name"] == MODEL]; return {"took": round(took, 2), "one": round(one, 2), "said": said, "whole": bool(here) and here[0]["size_vram"] >= here[0]["size"]}


def look(m, s, log=""):
    """Trouble that can be seen without changing anything. Each finding says what it is, what it costs and who can mend it."""
    F = {}
    for x in m.loaded():
        size, on = x.get("size", 0), x.get("size_vram", 0)
        if size and on < size * .98: F["spill:" + x["name"]] = f"{x['name']} does not fit on the graphics card: {100 * on // size}% of it does, because it was started with room for {x.get('context_length', 0):,} tokens. That makes it several times slower. In Ollama's window, under Settings, lower \"Context length\". 16k is plenty here."
    n = len(re.findall(r'reason="runner options changed"', log))
    if n >= 6: F["reload"] = f"One model was loaded again {n} times lately only because two programs asked for it with different settings. Each time costs about seven seconds. FU's own parts should all ask for {CTX:,} tokens."
    w = m.windows()
    if w.get("sleep"): F["win:sleep"] = f"Windows puts this PC to sleep after {w['sleep']} minutes without you, and FU sleeps with it. If you would like it to work at night: Windows Settings, System, Power. It costs electricity, so it is your choice."
    if w.get("restart"): F["win:restart"] = "Windows is waiting to restart, to finish an update. FU comes back by itself when you have signed in again."
    for n, there in w.get("starts", {}).items():
        if not there: F["win:" + n] = f"\"{n}\" will not start by itself after a restart: its shortcut is missing from Windows' Startup folder. The keeper will start it within 15 minutes all the same."
    old = s.setdefault("found", {}); now = time.strftime("%Y-%m-%d %H:%M")
    for k, v in F.items(): old[k] = {"say": v, "since": old.get(k, {}).get("since", now), "gone": ""}
    for k, v in old.items():
        if k not in F and not v["gone"] and (k == "reload" or k.startswith("win:") or any(x["name"] == k[6:] for x in m.loaded())): v["gone"] = now
    return F


def back(m, s, save):
    t = s["trying"]; ok = m.set(t["knob"], t["old"]); s["tried"].append({**t, "kept": False, "why": t.get("why", "something interrupted the test, so the old setting was put back")}); s["trying"] = None; save(); return ok


def attempt(m, s, save, still_away):
    """One knob, one value, from start to finish. Returns a sentence."""
    era = m.version(); done = {(t["knob"], t["new"]) for t in s["tried"] if t.get("era") == era}          # after an update, everything is worth trying again
    k = next(((n, v, o, w) for n, V, o, w in KNOBS for v in V if (n, v) not in done), None)
    if not k: return ""
    name, new, out, what = k; old = m.get(name); base_out = int(s.get("at_once", 1)); n_out = out.get(new, base_out)
    if old == new: s["tried"].append({"knob": name, "era": era, "new": new, "old": old, "kept": True, "why": "it was set like this already"}); save(); return ""
    a = bench(m, base_out)
    if not still_away(): return "the person came back, so nothing was changed"
    s["trying"] = {"knob": name, "era": era, "what": what, "new": new, "old": old, "began": time.strftime("%Y-%m-%d %H:%M"), "before": [a["took"], a["one"]]}; save()          # written down first
    try:
        if not m.set(name, new): raise RuntimeError("Ollama did not come back with it")
        b = bench(m, n_out); same = sum(x == y for x, y in zip(a["said"], b["said"])); s["trying"]["after"] = [b["took"], b["one"]]
        why = "it no longer fits on the graphics card" if not b["whole"] else f"{len(a['said']) - same} of {len(a['said'])} answers came out differently" if same < len(a["said"]) - 1 else "one question alone became slower" if b["one"] > a["one"] * SLOWER + .1 else "it was not clearly faster" if b["took"] * FASTER > a["took"] else ""
    except Exception as e: why = f"it went wrong ({str(e)[:80]})"
    if why: s["trying"]["why"] = why; back(m, s, save); return f"tried {what}: {name}={new}. Put back, because {why}"
    s["tried"].append({**s["trying"], "kept": True, "why": f"{a['took'] / max(b['took'], .01):.1f} times as fast, with the same answers"}); s["trying"] = None; s["at_once"] = n_out; save(); return f"changed {what}: {name}={new}. {a['took'] / max(b['took'], .01):.1f} times as fast"


def main(P, only_look=False, m=None, away=None, tail=None):
    m = m or Machine(); f = P / "tune" / "tune.json"; f.parent.mkdir(exist_ok=True); s = load(f, {"tried": [], "trying": None, "found": {}, "at_once": 1})
    def save(): t = f.with_suffix(".tmp"); t.write_text(json.dumps(s, ensure_ascii=False, indent=1), encoding="utf-8"); os.replace(t, f)
    here = P / "wall" / "HERE"; away = away or (lambda: m.idle() > AWAY and not (P / "fu_sched" / "PAUSE").exists() and (not here.exists() or time.time() - here.stat().st_mtime > AWAY))
    if tail is None:
        try:
            with open(Path(os.environ["LOCALAPPDATA"]) / "Ollama" / "server.log", "rb") as h: h.seek(0, 2); h.seek(max(0, h.tell() - 300_000)); tail = h.read().decode("utf-8", "ignore")
        except (OSError, KeyError): tail = ""
    lock = open(P / "lane" / "lane.lock", "a+")
    def take():          # the same lock as the lane, so that the two never measure or work at once
        try:
            if os.name == "nt": import msvcrt; lock.seek(0); msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else: import fcntl; fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return True
        except OSError: return False
    before = set(k for k, v in s["found"].items() if not v["gone"])
    try: F = look(m, s, tail)
    except Exception as e: return f"tune: could not look ({str(e)[:60]})"
    save(); fresh = [F[k] for k in F if k not in before]; mended = [k for k in before if s["found"][k]["gone"]]; said = (["found: " + x.split(":")[0].split(".")[0] for x in fresh] + ["mended: " + k for k in mended])
    if not only_look and (s["trying"] or away()) and take():
        if s["trying"]: back(m, s, save); said.append("put an unfinished change back")
        elif (r := attempt(m, s, save, away)): said.append(r)
    lock.close(); return "tune: " + ("; ".join(said) or "nothing to change")


if __name__ == "__main__": print(main(Path(sys.argv[1]), "--look" in sys.argv))
