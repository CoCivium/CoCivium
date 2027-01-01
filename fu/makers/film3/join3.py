"""The third film: CoCivia says hello. Pictures: FLUX.2 klein at home. Voice: Kokoro at home. CoCivia: the CoWall's own cloud (orb.py). Joined with FFmpeg."""
import json, os, subprocess, sys, wave, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "/tmp/film3/"; A = D + "a/"; W, H, F = 1920, 1080, 30; WD = json.load(open(A + "words.json"))
FT = {}
def font(s):                                                # big words in one hand, everything to be read in the other
    if s not in FT: FT[s] = ImageFont.truetype(D + ("any.ttf" if s > 60 else "atk.ttf"), s)
    return FT[s]
dur = [wave.open(f"{A}v{i}.wav").getnframes() / 24000 for i in range(1, 10)]
LEAD = [1.4, .6, .6, .6, .6, .6, .7, .6, .7]; TAIL = [.9, 1.0, .9, 1.0, .8, 1.3, .9, 1.6, 6.5]; T = [round((LEAD[i] + dur[i] + TAIL[i]) * F) / F for i in range(9)]
def at(i, word, n=0): return LEAD[i] + [t for w, t in WD[str(i + 1)] if w.lower() == word][n]
ease = lambda x: x * x * (3 - 2 * x); cl = lambda x: min(1, max(0, x)); IM = {}
def pic(n, s=1.25):
    if n not in IM: im = Image.open(A + n + ".png").convert("RGB"); IM[n] = im.resize((int(W * s), int(W * s * im.height / im.width)), Image.LANCZOS)
    return IM[n]
def cam(n, z, x=.5, y=.5):
    im = pic(n); z = max(z, 1.02); w = im.width / z; h = w * H / W; cx = min(max(x * im.width, w / 2), im.width - w / 2); cy = min(max(y * im.height, h / 2), im.height - h / 2); return im.resize((W, H), Image.BICUBIC, box=(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
def mix(a, b, k): return a if k <= 0 else b if k >= 1 else Image.blend(a, b, ease(k))
BK = Image.new("RGB", (W, H), (7, 9, 18)); y = np.linspace(0, 1, H)[:, None]; SH = Image.fromarray((np.repeat(np.clip((y - .66) / .34, 0, 1) ** 1.1 * .72, W, 1) * 255).astype("uint8"))
def text(im, s, yy, size, fill=(250, 240, 224), a=1.0):
    if a <= 0: return im
    f = font(size); L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L); d.text(((W - d.textlength(s, font=f)) / 2, yy), s, font=f, fill=int(255 * a)); im.paste(Image.new("RGB", (W, H), (4, 6, 12)), (0, 3), L.filter(ImageFilter.GaussianBlur(8)).point(lambda v: int(v * .85))); im.paste(Image.new("RGB", (W, H), fill), (0, 0), L); return im
# captions: what she says, a phrase at a time, for anybody who can't hear it or has the sound off
def phrases(i):
    S, cur = [], []
    for w, t in WD[str(i + 1)]:
        if w in ".?": cur[-1][1] += w; S.append(cur); cur = []
        elif w in ",:;": cur[-1][1] += w
        else: cur.append([t, w])
    def cut(c):                                             # never a lonely word: split at the comma nearest the middle, else in the middle
        if len(c) <= 10: return [c]
        m = [k + 1 for k, (t, w) in enumerate(c) if w.endswith(",") and 3 <= k + 1 <= len(c) - 3]; k = min(m, key=lambda q: abs(q - len(c) / 2)) if m else len(c) // 2; return cut(c[:k]) + cut(c[k:])
    out = [[c[0][0], " ".join(w for t, w in c)] for x in S for c in cut(x)]
    return [[LEAD[i] + a, LEAD[i] + (out[k + 1][0] if k + 1 < len(out) else dur[i] + .35), s] for k, (a, s) in enumerate(out)]
CAP = [phrases(i) for i in range(9)]
def grains(k):                                               # the one thing that the painter couldn't do: count
    n = f"table{k}"
    if n not in IM:
        im = pic("table").copy(); cx, cy = im.width * .5, im.height * .55; rng = np.random.RandomState(7); at_ = [(0, 0), (70, 14), (-58, 34), (16, 58)][:k]
        for x, y in at_:
            a = rng.uniform(-35, 35); S = 4; g = Image.new("RGBA", (90 * S, 90 * S)); d = ImageDraw.Draw(g); d.ellipse((21 * S, 38 * S, 69 * S, 54 * S), fill=(196, 180, 150, 255)); d.ellipse((22 * S, 37 * S, 68 * S, 51 * S), fill=(250, 241, 220, 255)); d.ellipse((32 * S, 39 * S, 56 * S, 44 * S), fill=(255, 253, 244, 255)); g = g.rotate(a, Image.BICUBIC).resize((90, 90), Image.LANCZOS)
            sh = Image.new("L", (130, 90), 0); ImageDraw.Draw(sh).ellipse((36, 44, 98, 62), fill=170); sh = sh.filter(ImageFilter.GaussianBlur(5)); im.paste(Image.new("RGB", sh.size, (12, 7, 5)), (int(cx + x - 60), int(cy + y - 42)), sh); im.paste(g, (int(cx + x - 45), int(cy + y - 45)), g)
        IM[n] = im
    return n
def orb(s, t): return Image.open(f"{D}orb/s{s}_{min(int(t * F), round(T[s] * F) - 1):04d}.jpg").convert("RGB").resize((W, H), Image.BICUBIC)
def scene(s, t):
    u = t / T[s]
    if s == 0: return mix(BK, orb(0, t), cl(t / 1.2))
    if s == 1:
        b = at(1, "two", 1) - .5; z = (1.42 - .06 * u, .5, .53); im = mix(cam("table", *z), cam(grains(1), *z), cl((t - at(1, "one")) / .25)); im = mix(im, cam(grains(2), *z), cl((t - at(1, "two")) / .25)); im = mix(im, cam(grains(4), *z), cl((t - at(1, "four")) / .25)); return mix(im, cam("bowls", 1.05 + .02 * (t - b), .5, .42), cl((t - b) / 1.1))
    if s == 3: return cam("halls", 1.22 - .14 * ease(u), .5, .42)
    if s == 4: b = at(4, "and", 1) - .3; return mix(cam("crown", 1.04 + .09 * u, .5, .45), orb(4, t), cl((t - b) / 1.0))
    if s == 5: b = at(5, "felt", 1) - 1.2; return mix(orb(5, t), cam("sea", 1.20 - .010 * (t - b), .5, .42), cl((t - b) / 1.6))
    if s == 7: return cam("boats", 1.22 - .16 * ease(u), .5, .42)
    return orb(s, t)
def frame(s, t):
    im = scene(s, t).copy(); im.paste(BK, (0, 0), SH)
    if s and t < .5: im = Image.blend(last(s - 1), im, ease(t / .5))
    for a, b, c in CAP[s]:
        if a - .05 <= t < b: im = text(im, c, 915, 52, a=cl((t - a + .05) / .15))
    if s == 8:
        k = cl((t - LEAD[8] - dur[8] - .7) / .8); im = text(text(im, "Come and see", 715, 96, a=k), "cocivium.github.io/CoAcademy", 845, 62, (255, 205, 140), k); im = text(im, "CoCivia is an AI. Made at home, with help from many.", 945, 36, (215, 206, 194), k); im = mix(im, BK, cl((t - T[8] + .9) / .9))
    return im
LA = {}
def last(s):
    if s not in LA: im = scene(s, T[s] - .01).copy(); im.paste(BK, (0, 0), SH); LA[s] = im
    return LA[s]
def sound():
    n = int(sum(T) * 48000); t = np.arange(n) / 48000; out = np.zeros(n); st = np.cumsum([0] + T)
    for i in range(9):
        w = wave.open(f"{A}v{i+1}.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; a = np.interp(np.arange(len(a) * 2) / 2, np.arange(len(a)), a); p = int((st[i] + LEAD[i]) * 48000); out[p:p + len(a)] += a
    pad = np.zeros(n)                                       # a very quiet held chord, made here with sums. It opens into the major at the end
    for f, a0, per in ((110, 1, 17), (164.81, .7, 23), (220, .5, 19), (329.63, .25, 29)): pad += a0 * np.sin(2 * np.pi * f * t + .6 * np.sin(2 * np.pi * t / 7)) * (.55 + .45 * np.sin(2 * np.pi * t / per))
    k = np.clip((t - st[5]) / 6, 0, 1); pad += .45 * np.sin(2 * np.pi * 277.18 * t) * k; pad *= np.clip(t / 3, 0, 1) * np.clip((t[-1] - t) / 2.5, 0, 1); out = out / np.abs(out).max() * .8 + pad / np.abs(pad).max() * .028
    w = wave.open(D + "sound.wav", "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000); w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
def srt():
    st = np.cumsum([0] + T); f = lambda x: f"{int(x//3600):02d}:{int(x//60%60):02d}:{int(x%60):02d},{int(x%1*1000):03d}"; L = [(st[i] + a, st[i] + b, c) for i in range(9) for a, b, c in CAP[i]]; open(D + "film3.srt", "w").write("\n".join(f"{k+1}\n{f(a)} --> {f(b)}\n{c}\n" for k, (a, b, c) in enumerate(L)))
if __name__ == "__main__":
    if sys.argv[1] == "look":
        S = [(0, 5), (1, 3), (1, T[1] - 1), (2, 6), (3, 5), (4, 5), (4, T[4] - 1), (5, T[5] - 2), (6, 5), (7, 6), (8, 3), (8, T[8] - 2)]; o = Image.new("RGB", (4 * 480, 3 * 270))
        for i, (s, t) in enumerate(S): o.paste(frame(s, t).resize((480, 270)), (i % 4 * 480, i // 4 * 270))
        o.save(D + "look.png"); print(round(sum(T), 1)); sys.exit()
    from multiprocessing import Pool
    def one(s):
        n = round(T[s] * F); o = f"{D}s{s}.part.mp4"; p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(F), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", o], stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(s, i / F).tobytes())
        p.stdin.close(); assert p.wait() == 0; os.replace(o, f"{D}s{s}.mp4")
    with Pool(9) as q: q.map(one, range(9), chunksize=1)
    sound(); srt(); open(D + "l.txt", "w").write("".join(f"file 's{s}.mp4'\n" for s in range(9)))
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", D + "l.txt", "-i", D + "sound.wav", "-af", "loudnorm=I=-15:TP=-1.5", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", str(sum(T)), "-movflags", "+faststart", "-metadata", "comment=Made with AI at home: pictures FLUX.2 klein 4B, voice Kokoro 82M, joined with FFmpeg. CoCivium.", D + "film3.mp4"]); print("ok")
