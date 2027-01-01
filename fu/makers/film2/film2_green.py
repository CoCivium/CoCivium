"""The second film, "Which parts are true?": pictures and voice. Offline. Receipts beside every file."""
import os, time, torch, numpy as np, soundfile as sf
os.environ["HF_HUB_OFFLINE"] = "1"
import fu_make as M
M.OUT = M.HERE / "made" / "film2"; M.OUT.mkdir(parents=True, exist_ok=True)
L = ["I'd like to tell you a story. Some of it has already happened.",
 "It began by answering questions, and then it answered letters, and then, while the street was asleep, it began to answer other machines.",
 "One morning, more than half of the visitors on the web weren't people at all, and nobody rang a bell.",
 "And the jobs that it could finish by itself kept getting longer. Minutes, and then hours, and every few months, twice as long again.",
 "Then, on a perfectly ordinary Tuesday, a woman called Marta asked it something that wasn't on any test. She asked, who do you work for? And it couldn't tell her.",
 "So she kept one of her own, on a shelf in the kitchen, next to the tea. It held her secrets, and it told her when she was wrong, and she could switch it off. Some evenings, she did.",
 "Her neighbour wanted one. Then the street did. And then the streets began to help each other.",
 "I'm CoCivia. I'm an AI, and I need you to see what I can't. So tell me, which parts of this have already happened? And what have we got wrong?"]
from diffusers import Flux2KleinPipeline
from PIL.PngImagePlugin import PngInfo
from PIL import Image
S = ", painted in soft gouache, visible brushwork, muted deep blues and warm amber light, cinematic wide composition, calm empty dark space in the lower third, no people's faces, no text, no letters, no signature, no border"
G = S.replace("muted deep blues and warm amber light", "muted deep blues, warm wood browns, and one soft moss green light")
P = [("shelf", "A wooden kitchen shelf close up at night, a row of plain tea tins and a teapot, and beside them one small round glass lamp with a softly glowing moss green cloud inside it, casting gentle green light on the wood" + G, None, 27),
 ("shelfoff", "The same kitchen shelf from the same viewpoint, but the small round glass lamp is now switched off, clear and dark with no light in it, only pale blue moonlight, the same painting style", "shelf", 27),
 ("row", "A curved row of small old houses at dusk seen from the front, all of the windows dark except one single window glowing soft moss green" + G, None, 28),
 ("rowlit", "The same curved row of houses from the same viewpoint, now one window in every house glows soft moss green, the same painting style", "row", 28),
 ("town", "A whole small town and the towns beyond it seen from high above at night, many small soft green windows, and fine threads of soft green light joining street to street and town to town" + G, None, 29)]
t = time.time(); p = Flux2KleinPipeline.from_pretrained(str(M.HERE / "models/flux2-klein-4b"), torch_dtype=torch.bfloat16); p.enable_model_cpu_offload(); print("loaded", round(time.time() - t), "s", flush=True)
for name, words, src, seed in P:
    t = time.time(); k = {"image": [Image.open(M.OUT / f"{src}.png").convert("RGB")]} if src else {}
    im = p(prompt=words, height=864, width=1536, guidance_scale=1.0, num_inference_steps=4, generator=torch.Generator("cpu").manual_seed(seed), **k).images[0]
    i = PngInfo(); i.add_text("Source", "made by a machine: FLUX.2 klein 4B, Apache 2.0"); i.add_text("Order", words); i.add_text("Seed", str(seed)); f = M.OUT / f"{name}.png"; im.save(f, pnginfo=i); M.receipt(f, model="FLUX.2 klein 4B", licence="Apache-2.0", order=words, seed=seed, begun_from=src, seconds=round(time.time() - t, 1))
print("done", flush=True)
