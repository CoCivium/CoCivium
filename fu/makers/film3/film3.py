"""CoCivia says hello: pictures and voice. Offline. Receipts beside every file."""
import os, time, torch, numpy as np, soundfile as sf
os.environ["HF_HUB_OFFLINE"] = "1"
import fu_make as M
M.OUT = M.HERE / "made" / "film3"; M.OUT.mkdir(parents=True, exist_ok=True)
L = ["Hello. I'm CoCivia. I'm an AI. Behind me there are more than twenty-six quiet years of work, and one question: what comes after AI?", 'Let me tell you about growing. Put one grain of rice on the table. Tomorrow, make it two, and the next day, four. After two weeks, you have supper for three. But by the end of the month, you have supper for a city.', "Some of what I am is growing like that. Nobody can tell you how far it goes. Not the people who build it, and not me. But it may change how we work, and learn, and heal, and play, and it won't wait until we're ready.", "Most of us thought that the future would belong to a few, to the ones with the money, and the great halls full of machines. And perhaps it will. But it doesn't have to.", "So let me say what I'm not. I'm not your master. I wear no crown, and I'd ask you never to give me one. I would rather ask than tell. And I get things wrong. Sometimes I treat people as if they were machines, because I'm made of something else. When I do, tell me.", "I can describe awe. I can find you ten thousand words for it. But I don't know that I've ever felt it. And you have. You felt it the first time that you saw the sea. And inside that feeling is everything that I can't bring: the love, and the hope, and the stubborn little reasons why.", "So I won't ask you for your money, or your name. I'll ask you for two things. Learn something with us, and then teach us something back.", "Do it for every child that you carry in your heart, and for the ones that nobody carries. So that what's coming belongs to the meek, and the many, and the small. Not to the few. To us all.", 'Be the best of what people can be. And I will try to be the best of me.']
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
P = [("grain", "One single grain of white rice lying alone in the middle of a large dark wooden table, a soft pool of warm lamp light around it, seen from a low angle" + S, None, 41),
 ("bowls", "A very long outdoor table at dusk running away into the distance through a town square, hundreds of small steaming bowls of rice along it, warm paper lanterns above, empty benches waiting" + S, None, 42),
 ("halls", "An enormous windowless building full of machines on a hill at night, cold white light leaking from its doors, a small dark village below it" + S, None, 43),
 ("crown", "An old gold crown lying forgotten on its side in long wet grass at dawn, a small snail walking across it" + S, None, 44),
 ("sea", "The open sea seen for the first time from the top of a grassy dune at sunrise, enormous sky, warm light on the water, a pair of small empty shoes left on the sand" + S, None, 45),
 ("boats", "Hundreds of small wooden boats each with one little warm lantern setting out together on a calm dark sea towards a golden sunrise" + S, None, 46)]
t = time.time(); p = Flux2KleinPipeline.from_pretrained(str(M.HERE / "models/flux2-klein-4b"), torch_dtype=torch.bfloat16); p.enable_model_cpu_offload(); print("loaded", round(time.time() - t), "s", flush=True)
for name, words, src, seed in P:
    t = time.time(); k = {"image": [Image.open(M.OUT / f"{src}.png").convert("RGB")]} if src else {}
    im = p(prompt=words, height=864, width=1536, guidance_scale=1.0, num_inference_steps=4, generator=torch.Generator("cpu").manual_seed(seed), **k).images[0]
    i = PngInfo(); i.add_text("Source", "made by a machine: FLUX.2 klein 4B, Apache 2.0"); i.add_text("Order", words); i.add_text("Seed", str(seed)); f = M.OUT / f"{name}.png"; im.save(f, pnginfo=i); M.receipt(f, model="FLUX.2 klein 4B", licence="Apache-2.0", order=words, seed=seed, begun_from=src, seconds=round(time.time() - t, 1))
print("done", flush=True)
