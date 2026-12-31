"""The first film, home version: pictures and voice only. Offline. Receipts beside every file."""
import os, time, torch
from pathlib import Path
os.environ["HF_HUB_OFFLINE"] = "1"
import fu_make as M
M.OUT = M.HERE / "made" / "film1"; M.OUT.mkdir(parents=True, exist_ok=True)
SAY = [("Take thirty steps. You have crossed the street.", "v1"),
       ("Now make each step twice as long as the one before. Where are you?", "v2"),
       ("Twenty times round the Earth. And the very last step was half of the journey.", "v3"),
       ("That is how the big things come. Nothing. Nothing. Nothing. Then, everything.", "v4"),
       ("So don't ask how fast it is growing. Ask how long it takes to double.", "v5")]
M.say([(w, n, "bf_emma") for w, n in SAY])
from diffusers import Flux2KleinPipeline
from PIL.PngImagePlugin import PngInfo
from PIL import Image
S = ", painted in soft gouache, visible brushwork, muted deep blues and warm amber light, dusk, cinematic wide composition with calm empty space at the top, no text, no letters, no signature, no border"
P = [("street", "A small empty city street crossing seen from high above, wet cobbles reflecting warm lamps, one tiny pair of footprints crossing it" + S, None, 11),
     ("city", "A whole city seen from very high in the air at dusk, thousands of small warm windows, a dark river winding through it" + S, None, 12),
     ("coast", "A long coastline seen from the edge of space at dusk, tiny clusters of city lights along the shore, thin clouds, dark sea" + S, None, 13),
     ("earth", "The whole planet Earth hanging alone in dark space, half in warm sunset light, half in night, small in the lower middle of the frame" + S, None, 14),
     ("pond1", "A large round still dark pond seen from directly above, almost empty, with only three small green lily pads near one edge, soft grass around the rim" + S, None, 15),
     ("pond2", "The same pond from the same viewpoint, now about a quarter of the water is covered with green lily pads, the same painting style", "pond1", 15),
     ("pond3", "The same pond from the same viewpoint, now the whole surface is completely covered with crowded green lily pads and a few pale flowers, no water visible, the same painting style", "pond1", 15)]
t = time.time(); p = Flux2KleinPipeline.from_pretrained(str(M.HERE / "models/flux2-klein-4b"), torch_dtype=torch.bfloat16); p.enable_model_cpu_offload()
print("loaded", round(time.time() - t), "s", flush=True)
for name, words, src, seed in P:
    t = time.time(); k = {"image": [Image.open(M.OUT / f"{src}.png").convert("RGB")]} if src else {}
    im = p(prompt=words, height=1344, width=768, guidance_scale=1.0, num_inference_steps=4, generator=torch.Generator("cpu").manual_seed(seed), **k).images[0]
    i = PngInfo(); i.add_text("Source", "made by a machine: FLUX.2 klein 4B, Apache 2.0"); i.add_text("Order", words); i.add_text("Seed", str(seed))
    f = M.OUT / f"{name}.png"; im.save(f, pnginfo=i); M.receipt(f, model="FLUX.2 klein 4B", licence="Apache-2.0", order=words, seed=seed, begun_from=src, seconds=round(time.time() - t, 1))
print("done", flush=True)
