"""Will FU fit here? Reads this machine, changes nothing, sends nothing. Run it before you install anything.

    python fu_fits.py            in words
    python fu_fits.py --json     for other programs

Only a machine like the one FU was really run on gets "tested". Everything else is a guess, and says so.
"""
from __future__ import annotations
import json, os, platform, shutil, subprocess, sys

TESTED = "one PC: Windows, 16 GB graphics card (NVIDIA RTX 5080), 126 GB memory, Python 3.12, Ollama"


def _run(cmd: list[str]) -> str:
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=15).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def _memory_gb() -> float | None:
    try:
        if os.name == "nt":
            import ctypes

            class S(ctypes.Structure):
                _fields_ = [("n", ctypes.c_ulong), ("load", ctypes.c_ulong)] + [(f"q{i}", ctypes.c_ulonglong) for i in range(7)]
            s = S(); s.n = ctypes.sizeof(S)
            return s.q0 / 2**30 if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(s)) else None
        return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30
    except (OSError, ValueError, AttributeError):
        return None


def look() -> dict:
    gpu = _run(["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"]).splitlines()
    card = max((int(x) for x in gpu if x.strip().isdigit()), default=0) / 1024
    return {"system": platform.system(), "python": list(sys.version_info[:2]), "memory_gb": _memory_gb(),
            "card_gb": round(card, 1), "disk_gb": shutil.disk_usage(os.path.expanduser("~")).free / 2**30,
            "ollama": bool(shutil.which("ollama"))}


def judge(m: dict) -> dict:
    """verdict: tested | likely | small | no. Blockers first; a thing we could not read is said, never guessed."""
    why, no, small = [], [], []
    windows = m["system"] == "Windows"
    if not windows:
        no.append(f"FU's keeper and ember are written for Windows. This is {m['system'] or 'something we cannot name'}. "
                  "The wall itself is plain Python and may start, but nobody has tried.")
    if tuple(m["python"]) < (3, 10):
        no.append("Python is older than 3.10.")
    if m["disk_gb"] < 15:
        no.append(f"Only {m['disk_gb']:.0f} GB of disk is free. One model alone is about 9.")
    ram = m["memory_gb"]
    if ram is None:
        why.append("We could not read how much memory there is.")
    elif ram < 8:
        no.append(f"{ram:.0f} GB of memory is too little for any model that we use.")
    if m["card_gb"] < 11:
        small.append("No graphics card with room for our usual models was found. Smaller ones, about 2.5 GB, may run, slower and less wise."
                     if m["card_gb"] < 1 else f"The graphics card has {m['card_gb']:.0f} GB. Our usual models want about 11, so smaller ones.")
    if not m["ollama"]:
        why.append("Ollama, which runs the models, is not here yet. It is free.")
    if no:
        v = "no"
    elif small:
        v = "small"
    elif m["card_gb"] >= 15.5 and ram and ram >= 100:
        v = "tested"
    else:
        v = "likely"
    return {"verdict": v, "why": no + small + why}


WORDS = {"tested": "Yes. It is like the machine that FU lives on.",
         "likely": "Probably. Nobody has tried one like this, so please tell us.",
         "small": "A smaller FU might. Nobody has tried.", "no": "Not today."}


def main() -> None:
    m = look(); j = judge(m)
    if "--json" in sys.argv:
        print(json.dumps({"machine": m, **j, "tested_on": TESTED}, indent=1)); return
    print("Will FU fit here?  " + WORDS[j["verdict"]])
    for w in j["why"]:
        print(" - " + w)
    print("Tested so far on " + TESTED + ".\nNothing was changed, and nothing was sent.")


if __name__ == "__main__":
    main()
