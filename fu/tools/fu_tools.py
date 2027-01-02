"""What can this house do? FU looks, and doesn't rely on memory.   python fu_tools.py [out.md]

For each tool: is it here, and did it answer just now? Then which chains of tools are whole, and what each broken one is missing.
On 1 January 2027 a larger AI told rick that a mailbox could not be read and that he must switch something on. It had been connected all along. Nobody had looked.
It only asks. It installs nothing, sends nothing, and starts nothing. Names and versions only: no passwords, no account names. Standard library only."""
import json, os, shutil, socket, subprocess, sys, time, urllib.request
from pathlib import Path
HOME = Path(os.environ.get("FU_HOME", Path.home() / "Documents" / "CoPIA"))
# name: (what it is for, how to ask it something harmless)
PROGRAMS = {"python": ("runs FU's own programs", ["--version"]), "node": ("runs web tools", ["--version"]), "git": ("keeps every version", ["--version"]), "gh": ("talks to GitHub", ["--version"]), "pwsh": ("runs Windows jobs", ["--version"]),
    "ffmpeg": ("joins pictures and sound into film", ["-version"]), "ollama": ("runs the AIs at home", ["--version"]), "pandoc": ("turns documents into other kinds", ["--version"]), "tesseract": ("reads words in pictures", ["--version"]), "blender": ("tidies and draws 3D shapes", ["--version"]), "nvidia-smi": ("says how busy the graphics card is", ["--query-gpu=name,memory.total", "--format=csv,noheader"])}
DOORS = {"the CoWall": 8765, "CoChat": 8080, "the AIs at home": 11434}
FOLDERS = {"picture maker": "makers/models/flux2-klein-4b", "voice maker": "makers/models/kokoro", "picture to 3D shape": "makers/models/trellis"}
CHAINS = {"A film": ["ffmpeg", "picture maker", "voice maker"], "A cute thing to print": ["picture maker", "picture to 3D shape", "blender"], "Reading a photo of a page": ["a model that sees"], "A judge from another family": ["three families of AI"], "Night work": ["python", "the AIs at home"], "An ebook from one text": ["pandoc"]}


def ask(name, args):
    exe = shutil.which(name)
    if not exe: return None
    try: r = subprocess.run([exe, *args], capture_output=True, text=True, timeout=20, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0)); return ((r.stdout or r.stderr).strip().split("\n")[0][:70] or "answered") if r.returncode == 0 else False
    except (OSError, subprocess.TimeoutExpired): return False


def door(port):
    with socket.socket() as s: s.settimeout(1); return s.connect_ex(("127.0.0.1", port)) == 0


def models(url="http://127.0.0.1:11434/api/tags"):
    try: return sorted(m["name"] for m in json.load(urllib.request.urlopen(url, timeout=5))["models"])
    except (OSError, ValueError, KeyError): return []


def family(m): return next((f for f in ("qwen", "gemma", "phi", "deepseek", "llama", "mistral", "gpt-oss") if m.startswith(f)), None)


def look():
    got = {n: ask(n, a) for n, (_, a) in PROGRAMS.items()}; got.update({n: "open" if door(p) else None for n, p in DOORS.items()}); got.update({n: "here, not tried" if (HOME / p).exists() else None for n, p in FOLDERS.items()})
    ms = models(); fam = sorted({f for m in ms if "embed" not in m and (f := family(m))}); got["a model that sees"] = next((m for m in ms if "-vl" in m or "vision" in m), None); got["three families of AI"] = ", ".join(fam) if len(fam) >= 3 else None
    return got, ms


def page(got, ms):
    L = [f"# What this house can do\n\n*Looked at {time.strftime('%d %B %Y, %H:%M')}. Older than a week? Look again before you believe it.*\n", "## Chains\n"]
    for c, need in CHAINS.items():
        miss = [n for n in need if not got.get(n)]; L.append(f"- **{c}:** " + ("ready" if not miss else "missing " + ", ".join(miss)))
    L.append("\n## Tools\n\n| Tool | For | Just now |\n|---|---|---|")
    for n, v in got.items(): L.append(f"| {n} | {PROGRAMS.get(n, ('',))[0]} | {'not here' if v is None else 'here, but it did not answer' if v is False else v.replace('|', '/')} |")
    return "\n".join(L + [f"\n## AIs at home ({len(ms)})\n\n" + (", ".join(ms) or "none answered"), "\n*Here is not the same as good. Good is what a test said last.*\n"])


if __name__ == "__main__":
    t = page(*look()); Path(sys.argv[1]).write_text(t, encoding="utf-8") if len(sys.argv) > 1 else print(t)
