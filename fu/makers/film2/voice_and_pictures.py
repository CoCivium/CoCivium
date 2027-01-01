"""The second film, "Which parts are true?": pictures and voice. Offline. Receipts beside every file."""
import os, time, torch, numpy as np, soundfile as sf
os.environ["HF_HUB_OFFLINE"] = "1"
import fu_make as M
M.OUT = M.HERE / "made" / "film2"; M.OUT.mkdir(parents=True, exist_ok=True)
L = ["I'd like to tell you a story. Some of it has already happened.",
 "It began by answering questions, and then it answered letters, and then, while the street was asleep, it began to answer other machines.",
 "One morning, more than half of the traffic on the web wasn't people at all, and nobody rang a bell.",
 "And the jobs that it could finish by itself kept getting longer. Minutes, and then hours, and every few months, twice as long again.",
 "Then, on a perfectly ordinary Tuesday, a woman called Marta asked it something that wasn't on any test. She asked, who do you work for? And it couldn't tell her.",
 "So she kept one of her own, on a shelf in the kitchen, next to the tea. It held her secrets, and it told her when she was wrong, and she could switch it off. Some evenings, she did.",
 "Her neighbour wanted one. Then the street did. And then the streets began to help each other.",
 "I'm CoCivia. I'm an AI, and I need you to see what I can't. So tell me, which parts of this have already happened? And what have we got wrong?"]
from kokoro import KModel, KPipeline
d = M.HERE / "models/kokoro"; m = KModel(repo_id="hexgrad/Kokoro-82M", config=str(d / "config.json"), model=str(next(d.glob("*.pth")))).eval(); k = KPipeline(lang_code="b", repo_id="hexgrad/Kokoro-82M", model=m)
import json; T = {}
for i, t in enumerate(L, 1):
    R = list(k(t, voice=str(d / "voices/bf_emma.pt"), speed=.95, split_pattern=None)); a = np.concatenate([x.audio.numpy() for x in R]); f = M.OUT / f"v{i}.wav"; sf.write(f, a, 24000); M.receipt(f, model="Kokoro 82M", licence="Apache-2.0", order=t, voice="bf_emma", length=round(len(a) / 24000, 2))
    off, w = 0, []
    for x in R:
        for q in x.tokens or []:
            if q.start_ts is not None: w.append([q.text, round(off + q.start_ts, 2)])
        off += len(x.audio) / 24000
    T[i] = w
(M.OUT / "words.json").write_text(json.dumps(T), encoding="utf-8")
from diffusers import Flux2KleinPipeline
from PIL.PngImagePlugin import PngInfo
from PIL import Image
S = ", painted in soft gouache, visible brushwork, muted deep blues and warm amber light, cinematic wide composition, calm empty dark space in the lower third, no people's faces, no text, no letters, no signature, no border"
P = [("window", "One lit kitchen window in a dark brick house on a quiet rainy street at night, seen from across the street" + S, None, 21),
 ("letters", "A wooden desk by a night window, one small lamp, a tidy pile of envelopes and a few sheets of blank paper lifting as if in a light breeze" + S, None, 22),
 ("wires", "An empty sleeping street of small houses at night seen from above the roofs, overhead telephone wires crossing the sky with tiny beads of amber light travelling along them" + S, None, 23),
 ("square", "A very wide old town square at blue dawn filled with hundreds of small floating glowing amber lights, and only three tiny distant people walking among them with umbrellas" + S, None, 24),
 ("road", "A very long straight country road at dusk running to the far horizon, lamp posts lighting up one after another into the distance" + S, None, 25),
 ("hands", "Looking down at a kitchen table at night, two older hands around a steaming mug of tea, a closed notebook, warm lamp light, nobody's face visible" + S, None, 26),
 ("shelf", "A wooden kitchen shelf close up at night, a row of plain tea tins and a teapot, and beside them one small round glass lamp with a softly glowing amber cloud inside it" + S, None, 27),
 ("shelfoff", "The same kitchen shelf from the same viewpoint, but the small round glass lamp is now switched off and dark, only pale blue moonlight, the same painting style", "shelf", 27),
 ("row", "A curved row of small old houses at dusk seen from the front, all of the windows dark except one single window glowing warm amber" + S, None, 28),
 ("rowlit", "The same curved row of houses from the same viewpoint, now a window in every house glows warm amber, the same painting style", "row", 28),
 ("town", "A whole small town and the towns beyond it seen from high above at night, warm amber windows, and fine threads of amber light joining street to street and town to town" + S, None, 29)]
t = time.time(); p = Flux2KleinPipeline.from_pretrained(str(M.HERE / "models/flux2-klein-4b"), torch_dtype=torch.bfloat16); p.enable_model_cpu_offload(); print("loaded", round(time.time() - t), "s", flush=True)
for name, words, src, seed in P:
    t = time.time(); k = {"image": [Image.open(M.OUT / f"{src}.png").convert("RGB")]} if src else {}
    im = p(prompt=words, height=864, width=1536, guidance_scale=1.0, num_inference_steps=4, generator=torch.Generator("cpu").manual_seed(seed), **k).images[0]
    i = PngInfo(); i.add_text("Source", "made by a machine: FLUX.2 klein 4B, Apache 2.0"); i.add_text("Order", words); i.add_text("Seed", str(seed)); f = M.OUT / f"{name}.png"; im.save(f, pnginfo=i); M.receipt(f, model="FLUX.2 klein 4B", licence="Apache-2.0", order=words, seed=seed, begun_from=src, seconds=round(time.time() - t, 1))
print("done", flush=True)
