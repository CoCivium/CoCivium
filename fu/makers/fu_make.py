"""First trial of FU's picture maker and voice. Offline. Every file gets a receipt beside it and inside it.
    python fu_make.py picture "words" name [seed]
    python fu_make.py say "words" name [voice]
"""
import hashlib, json, os, sys, time
from datetime import datetime
from pathlib import Path
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
HERE = Path(__file__).resolve().parent
OUT = HERE / "made"; OUT.mkdir(exist_ok=True)

def receipt(f: Path, **k):
    r = {"made_by": "a machine", "at": datetime.now().astimezone().isoformat(timespec="seconds"),
         "sha256": hashlib.sha256(f.read_bytes()).hexdigest(), **k}
    f.with_suffix(".json").write_text(json.dumps(r, indent=1), encoding="utf-8"); print(f.name, r.get("seconds"), "s")

def picture(jobs):
    os.environ["HF_HUB_OFFLINE"] = "1"
    import torch
    from diffusers import Flux2KleinPipeline
    from PIL.PngImagePlugin import PngInfo
    t = time.time(); p = Flux2KleinPipeline.from_pretrained(str(HERE / "models/flux2-klein-4b"), torch_dtype=torch.bfloat16)
    p.enable_model_cpu_offload(); print("loaded", round(time.time() - t), "s")
    for words, name, seed in jobs:
        t = time.time(); im = p(prompt=words, height=1024, width=1024, guidance_scale=1.0, num_inference_steps=4,
                                generator=torch.Generator("cpu").manual_seed(seed)).images[0]
        i = PngInfo(); i.add_text("Source", "made by a machine: FLUX.2 klein 4B, Apache 2.0"); i.add_text("Order", words); i.add_text("Seed", str(seed))
        f = OUT / f"{name}.png"; im.save(f, pnginfo=i)
        receipt(f, model="FLUX.2 klein 4B", licence="Apache-2.0", order=words, seed=seed, seconds=round(time.time() - t, 1))
    print("most memory on the card", round(torch.cuda.max_memory_allocated() / 2**30, 1), "GB")

def say(jobs):
    import numpy as np, soundfile as sf
    from kokoro import KModel, KPipeline
    d = HERE / "models/kokoro"; m = KModel(repo_id="hexgrad/Kokoro-82M", config=str(d / "config.json"), model=str(next(d.glob("*.pth")))).eval()
    for words, name, voice in jobs:
        t = time.time(); k = KPipeline(lang_code=voice[0], repo_id="hexgrad/Kokoro-82M", model=m)
        a = np.concatenate([x.audio.numpy() for x in k(words, voice=str(d / f"voices/{voice}.pt"))])
        f = OUT / f"{name}.wav"; sf.write(f, a, 24000)
        receipt(f, model="Kokoro 82M", licence="Apache-2.0", order=words, voice=voice, length=round(len(a) / 24000, 1), seconds=round(time.time() - t, 1))

if __name__ == "__main__":
    kind = sys.argv[1]
    if kind == "trial":
        K = "A small ginger tabby kitten sitting on a warm stone wall at dusk, one ear turned, looking slightly to the side, soft storybook gouache painting, visible brushwork, gentle rim light, plain deep blue background, no text"
        for f, j in ((say, [("Hello. I am a voice made by a machine. You can stop me whenever you like. What shall we find out?", f"voice_{v}", v) for v in ("bf_emma", "bm_george", "af_heart")]),
                     (picture, [(K, "kitten_1", 1), (K, "kitten_2", 2), (K, "kitten_3", 3),
                      ("A soft living light floating above a still lake before dawn, made of thin overlapping rings of warm gold and pale blue, calm, attentive, no face, no figure, no text, painterly", "light_1", 7)])):
            try: f(j)
            except Exception as e: print("FAILED", f.__name__, type(e).__name__, str(e)[:400])
    elif kind == "picture": picture([(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 1)])
    elif kind == "say": say([(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "bf_emma")])
