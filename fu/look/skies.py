"""A piece of sky for each page: the page itself, the pages it is joined to, and the words that join them. It is drawn by a program from CoMap's own data, so nothing in it is decoration: take a link away, and a light goes out.
  python skies.py <map.json> <deep.json> <clone> [folder ...]       draws docs/<folder>/img/sky/<page>.svg, and puts the picture under the page's title
Run it again after the map has been made again. Only pages whose sky has changed are written."""
import colorsys, hashlib, html, json, math, os, random, re, sys
from pathlib import Path

W, H = 1200, 300; FLY = "https://cocivium.github.io/CoAcademy/comap/#"


def colour(i, l=.74): r, g, b = colorsys.hls_to_rgb((.03 + i * .381966) % 1, l, .82); return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


def cut(s, n): return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "\u2026"


def sky(M, D, i):
    N = M["nodes"]; hue = {c["k"]: k for k, c in enumerate(M["clouds"])}; n = N[i]; near = {}
    for a, b, *r in M["links"]:
        if i in (a, b) and a != b: near.setdefault(b if a == i else a, ("link", (r[1] if len(r) > 1 else [])))
    for a, b, w, *r in M.get("words", []):
        if i in (a, b): near.setdefault(b if a == i else a, ("word", (r[0] if r else []) or ([] if w.startswith("http") else [w])))
    K = sorted(near, key=lambda j: (near[j][0] != "link", -N[j]["d"], j))[:6]; rnd = random.Random(n["f"]); o = []; e = lambda s: html.escape(s, quote=True)
    c = (W / 2, H * .5); P = {}
    for s, side in enumerate((-1, 1)):          # names need room, so the neighbours stand in two gentle arcs, left and right
        S = K[s::2]
        for k, j in enumerate(S): y = H * (.5 if len(S) == 1 else .17 + .66 * k / (len(S) - 1)); x = c[0] + side * (196 + 66 * math.cos((y / H - .5) * 2.6) + rnd.uniform(-16, 16)); P[j] = (x, y)
    used = sorted({hue[n['c']]} | {hue[N[j]['c']] for j in K}); glows = ''.join(f'<radialGradient id="g{k}"><stop offset="0" stop-color="#fffaf0"/><stop offset=".16" stop-color="{colour(k, .8)}" stop-opacity=".75"/><stop offset="1" stop-color="{colour(k)}" stop-opacity="0"/></radialGradient>' for k in used)
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{e(alt(M, i, K))}"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1236"/><stop offset=".52" stop-color="#341d48"/><stop offset="1" stop-color="#663a3c"/></linearGradient>{glows}</defs><rect width="{W}" height="{H}" fill="url(#s)"/>')
    far = sorted((x for x in range(len(N)) if x != i and x not in P), key=lambda x: sum((a - b) ** 2 for a, b in zip(N[x]["p"], n["p"])))[:90]          # the real neighbourhood, faint, as it stands in the map
    for x in far: q = N[x]["p"]; X, Y = c[0] + (q[0] - n["p"][0]) * 17, c[1] - (q[1] - n["p"][1]) * 6; o.append(f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{.8 + math.sqrt(N[x]["d"]) * .3:.1f}" fill="{colour(hue[N[x]["c"]])}" opacity=".4"/>') if 0 < X < W and 0 < Y < H else None
    for j in K:
        kind, words = near[j]; x, y = P[j]; a, b = colour(hue[n["c"]]), colour(hue[N[j]["c"]]); m = max(1, min(6, len(words))); L = math.hypot(x - c[0], y - c[1]); ux, uy = (x - c[0]) / L, (y - c[1]) / L
        for s in range(m):          # a strand for each word that both pages use
            pts = []
            for k in range(41): t = k / 40; r = (0 if m == 1 else 3.2 + 1.5 * m) * math.sin(math.pi * t) ** .6; w = math.sin(t * L / 34 + s * 2 * math.pi / m) * r; pts.append(f"{c[0] + ux * L * t - uy * w:.0f},{c[1] + uy * L * t + ux * w:.0f}")
            o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{b if s % 2 else a}" stroke-width="{1.5 if kind == "link" else 1}" opacity="{.8 if kind == "link" else .5}"{"" if kind == "link" else " stroke-dasharray=" + chr(34) + "5 5" + chr(34)}/>')
    for j in K:
        x, y = P[j]; z = 9 + math.sqrt(N[j]["d"]) * 2.4; side = 1 if x > c[0] else -1; o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{z * 2:.0f}" fill="url(#g{hue[N[j]["c"]]})"/><text x="{x + side * (z + 8):.0f}" y="{y + 5:.0f}" text-anchor="{"start" if side > 0 else "end"}" font-size="22" fill="#fff1dc">{e(cut(N[j]["t"], 27))}</text>')
    parts = D[i][1:]; z = 24 + min(26, math.sqrt(n["d"] + 1) * 5); o.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="{z * 2.6:.0f}" fill="url(#g{hue[n["c"]]})"/>'); ring = [(c[0] + math.cos(q) * z * f, c[1] + math.sin(q) * z * 1.15 * f) for q in [k * math.pi / 3.5 + rnd.uniform(-.2, .2) for k in range(7)] for f in [rnd.uniform(.82, 1.1)]]; mid = (c[0] + rnd.uniform(-7, 7), c[1] + rnd.uniform(-7, 7)); h = hue[n["c"]]
    o += [f'<path d="M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}L{mid[0]:.0f} {mid[1]:.0f}Z" fill="{colour(h, .42 + .09 * (k % 4))}" fill-opacity=".82" stroke="#fff4e2" stroke-width="1.3" stroke-opacity=".8"/>' for k, (a, b) in enumerate(zip(ring, ring[1:] + ring[:1]))]
    for k, (t, s) in enumerate(parts[:60]):          # its parts go round it, and every sentence is a grain
        a = k * 2 * math.pi / min(60, len(parts)) - 1.57; X, Y = c[0] + math.cos(a) * 96, c[1] + math.sin(a) * 84; o.append(f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="3" fill="#ffe3b5"/>'); o.append("".join(f'<circle cx="{X + math.cos(q) * r:.0f}" cy="{Y + math.sin(q) * r * .7:.0f}" r=".9" fill="#fff1dc" opacity=".75"/>' for q, r in ((rnd.uniform(0, 6.283), rnd.uniform(5, 16)) for _ in range(min(s, 40))))) if s else None
    return ("\n".join(x for x in o if x) + "\n</svg>\n").replace("<text ", '<text font-family="Atkinson Hyperlegible Next, Segoe UI, Helvetica, Arial, sans-serif" ')


def alt(M, i, K): N = M["nodes"]; T = [cut(N[j]["t"], 50) for j in K[:4]]; return f"A small map of this page's place in our library. " + ("It stands near: " + "; ".join(T) + "." if T else "Nothing is joined to it yet.")


def put(text, picture, words, page):
    """The picture goes under the title, once. An older one is changed in its place."""
    line = f"[![{words}]({picture})]({FLY}{page})"; old = re.search(r"^\[!\[A small map of this page's place.*\]\(img/sky/[^)]+\)\]\([^)]+\)$", text, re.M)
    if old: return text[:old.start()] + line + text[old.end():]
    h = re.search(r"^# .+$", text, re.M); return text if not h else text[:h.end()] + "\n\n" + line + text[h.end():]


def main(a):
    M, D = (json.load(open(f, encoding="utf-8")) for f in a[:2]); root = Path(a[2]); n = 0
    for i, x in enumerate(M["nodes"]):
        p = Path(x["f"])
        if p.parts[1] not in (a[3:] or ["Concepts"]) or len(p.parts) != 3 or not (root / p).exists(): continue
        s = sky(M, D, i); f = root / p.parent / "img" / "sky" / (p.stem + ".svg"); f.parent.mkdir(parents=True, exist_ok=True)
        if not f.exists() or f.read_text(encoding="utf-8") != s: f.write_text(s, encoding="utf-8", newline="\n"); n += 1
        K = re.search(r'aria-label="([^"]*)"', s)[1]; t = (root / p).read_text(encoding="utf-8"); u = put(t, f"img/sky/{p.stem}.svg", html.unescape(K).replace("[", "(").replace("]", ")"), x["f"])
        if u != t: (root / p).write_text(u, encoding="utf-8", newline="\n")
    print(n, "skies drawn")


if __name__ == "__main__": main(sys.argv[1:])
