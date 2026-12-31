"""CoCivia's voice. rick chose voice A (Kokoro's bf_emma) on 31 December 2026.
A small helper that the wall starts when somebody first asks to hear something, and that stays warm. Works offline, on the processor, so it never takes the graphics card.
It reads one JSON line {"text", "to"} at a time and answers {"ok"}. It speaks only what the wall gives it."""
import json, os, sys
from pathlib import Path
os.environ["HF_HUB_OFFLINE"] = "1"; os.environ["CUDA_VISIBLE_DEVICES"] = ""
VOICE = "bf_emma"

def main():
    real = sys.stdout; sys.stdout = sys.stderr                                  # libraries chat; the answers must stay clean
    import numpy as np, soundfile as sf
    from kokoro import KModel, KPipeline
    d = Path(__file__).resolve().parent / "models" / "kokoro"
    m = KModel(repo_id="hexgrad/Kokoro-82M", config=str(d / "config.json"), model=str(next(d.glob("*.pth")))).eval()
    k = KPipeline(lang_code=VOICE[0], repo_id="hexgrad/Kokoro-82M", model=m)
    for line in sys.stdin:
        try:
            b = json.loads(line); to = Path(b["to"]); tmp = to.with_suffix(".part")
            a = np.concatenate([x.audio.numpy() for x in k(b["text"], voice=str(d / f"voices/{VOICE}.pt"))])
            sf.write(tmp, a, 24000, format="WAV"); os.replace(tmp, to); ok = True
        except Exception as e: print("voice:", type(e).__name__, e, file=sys.stderr); ok = False
        real.write(json.dumps({"ok": ok}) + "\n"); real.flush()

if __name__ == "__main__": main()
