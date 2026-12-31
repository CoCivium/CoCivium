"""Three small tests for WP14, WP21 and WP22. Rules: PROTOCOL_20261231.md. Standard library only.
python three_tests.py run <folder> <FU queue folder> <brown.json>     then     python three_tests.py report <folder>"""
import collections, glob, hashlib, json, os, random, re, statistics, sys, time, urllib.request
MODELS = ["qwen3:14b", "gemma3:12b", "phi4:14b"]; URL = os.environ.get("FU_OLLAMA", "http://127.0.0.1:11434")
key = lambda *a: hashlib.sha256(json.dumps(a, sort_keys=True).encode()).hexdigest()[:20]

def ask(model, system, user, schema, seed, temp, ctx=8192):
    b = {"model": model, "stream": False, "format": schema, "options": {"temperature": temp, "seed": seed, "num_ctx": ctx, "num_predict": 900}, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    if model.startswith("qwen"): b["think"] = False
    r = json.loads(urllib.request.urlopen(urllib.request.Request(URL + "/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=600).read())
    return json.loads(r["message"]["content"])

class Store:
    def __init__(self, d): self.f = os.path.join(d, "answers.jsonl"); self.d = {r["k"]: r["a"] for r in map(json.loads, open(self.f, encoding="utf-8"))} if os.path.exists(self.f) else {}
    def get(self, k, make):
        if k not in self.d:
            try: a = make()
            except Exception as e: a = {"error": str(e)[:200]}
            self.d[k] = a; open(self.f, "a", encoding="utf-8").write(json.dumps({"k": k, "a": a}, ensure_ascii=False) + "\n")
        return self.d[k]

# ---------- test 1
def planted(queue):
    seen = {}
    for p in sorted(glob.glob(os.path.join(queue, "*.json"))):
        d = json.load(open(p, encoding="utf-8")); d = d if isinstance(d, list) else [d]
        for j in d:
            if j.get("kind") == "vote" and "expect" in j and "trap" not in j.get("group", "") and j.get("group") != "wave_judge": seen.setdefault(key(j["task"], j["source"], j["options"]), j)
    return list(seen.items())
def vote(s, k, j, m, n):
    sc = {"type": "object", "required": ["reason", "answer"], "properties": {"reason": {"type": "string"}, "answer": {"type": "string", "enum": j["options"]}}}
    return s.get(f"1|{k}|{m}|{n}", lambda: ask(m, "Judge only from the text given. Answer in JSON. Give the reason in one short sentence, then the answer.", j["task"] + "\n\n" + j["source"], sc, 100 + n, 0.7, 12288)).get("answer")

# ---------- test 2
def register():
    r = random.Random(20261231); A = "Bren Cald Dun Fen Garr Hal Isk Jor Kell Lorn Mav Ness Orr Pell Quin Rosk Scar Thorn Ulv Wick".split(); B = ["holm", "mouth", "ness", "stack"]
    names = [a + b for a in A for b in B]; r.shuffle(names); names = names[:40]; first = "Ada Bram Cora Dov Elin Finn Greta Hugo Ines Jonas".split(); last = "Marsh Tolland Reeve Skerry Ashdown Pike Lomas Varley Quill Stroud".split()
    keepers = [f"{a} {b}" for a in first for b in last]; r.shuffle(keepers); years = r.sample(range(1801, 1899), 40); steps = r.sample(range(90, 400), 40); things = "a brass telescope|a blue piano|nine clay pipes|a stuffed heron|a ship's bell|a cracked globe|a box of glass eyes|a silver whistle|a chess set with no queens|a map of the moon|a barrel of salt|a wooden leg|a cello|two left boots|a jar of amber|a printing press|a red kite|a violin case|a sundial|a rocking horse|a harpoon|a green lantern|a box of buttons|a weather vane|a tin crown|a stone cat|a loom|a pair of skates|a birdcage|a copper bath|a music box|a sealed letter|a goat bell|a walnut desk|a whale tooth|a paper fan|a wax seal|a set of scales|a pocket sextant|a hat of straw".split("|"); r.shuffle(things)
    colours = "white red black yellow grey green".split(); E = []
    for i, n in enumerate(names):
        f = {"year": years[i], "keeper": keepers[i], "steps": steps[i], "thing": things[i], "colour": r.choice(colours), "flash": r.randint(3, 30)}
        pad = [f"Stores came by boat on the {r.choice(['first','second','third','last'])} {r.choice(['Monday','Tuesday','Thursday','Saturday'])} of each month, when the sea allowed it." , f"The {r.choice(['north','south','east','west'])} wall was repaired {r.choice(['twice','three times','four times'])} after winter storms.", f"Visitors spoke of the {r.choice(['steep path','cold stair','thick fog','narrow landing'])} and of the {r.choice(['kind welcome','strong tea','long silence','good bread'])}.", f"The log for that period is {r.choice(['complete','water-stained','missing some pages','in two hands'])}, and the ink has {r.choice(['faded','held well','run in places'])}.", f"Boats passing at night were told to keep {r.randint(2,9)} cable lengths clear of the rocks.", f"A garden was kept in the shelter of the wall, mostly {r.choice(['kale','onions','potatoes','sea beet'])}.", "Nobody is known to have been lost there while the lamp was lit, though the records before the lamp are thin.", f"The oil was kept in {r.choice(['a cellar','an outhouse','a cave above the tide line'])}, away from the living quarters, after an early fire.", "The building passed from private hands to the harbour board, and later to a trust that still pays for its paint."]
        facts = [f"{n} light was first lit in {f['year']}.", f"Its first keeper was {f['keeper']}.", f"There are {f['steps']} steps to the lamp.", f"The tower is painted {f['colour']}.", f"The lamp flashes every {f['flash']} seconds.", f"The first keeper left behind {f['thing']}."]
        L = pad + facts[1:]; r.shuffle(L); L = [facts[0]] + L + [r.choice(pad), r.choice(pad), r.choice(pad), r.choice(pad), r.choice(pad), r.choice(pad)]
        E.append({"name": n, "f": f, "text": f"{i+1}. {n}\n" + " ".join(L), "line": f"{i+1}. {n}: first lit {f['year']}, painted {f['colour']}"})
    Q = []
    for e in E:
        k = r.choice(["keeper", "steps", "thing", "flash"]); w = {"keeper": "Who was the first keeper of", "steps": "How many steps are there to the lamp at", "thing": "What did the first keeper leave behind at", "flash": "How many seconds apart are the flashes at"}[k]
        Q.append({"kind": "named", "q": f"{w} {e['name']}?", "a": str(e["f"][k]), "e": e["name"]}); Q.append({"kind": "buried", "q": f"One first keeper left behind {e['f']['thing']}. How many steps are there to the lamp at that lighthouse?", "a": str(e["f"]["steps"]), "e": e["name"]})
    return E, Q
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", str(s).lower()); right = lambda a, q: re.search(r"\b" + re.escape(norm(q["a"])) + r"\b", norm(a or "")) is not None
S2 = "Answer only from the text given. Reply in JSON. If the text does not say, answer 'not found'."; AN = {"type": "object", "required": ["answer"], "properties": {"answer": {"type": "string"}}}
def two(s, m, E, Q):
    whole = "\n\n".join(e["text"] for e in E); idx = "\n".join(e["line"] for e in E); out = []
    for q in Q:
        a = s.get(f"2w|{m}|{q['q']}", lambda: ask(m, S2, f"{whole}\n\nQUESTION: {q['q']}", AN, 7, 0, 24576)); out.append((m, q["kind"], "whole", right(a.get("answer"), q), len(whole.split())))
    for q in Q:
        p = s.get(f"2p|{m}|{q['q']}", lambda: ask(m, "You see an index of a longer register. Choose up to three entry numbers whose full text you would need to answer the question. Reply in JSON.", f"INDEX\n{idx}\n\nQUESTION: {q['q']}", {"type": "object", "required": ["entries"], "properties": {"entries": {"type": "array", "maxItems": 3, "items": {"type": "integer"}}}}, 7, 0, 24576))
        got = [E[i - 1] for i in p.get("entries", []) if 0 < i <= len(E)][:3]; t = "\n\n".join(e["text"] for e in got)
        a = s.get(f"2i|{m}|{q['q']}", lambda: ask(m, S2, f"{t}\n\nQUESTION: {q['q']}", AN, 7, 0, 24576)); out.append((m, q["kind"], "index", right(a.get("answer"), q), len((idx + " " + t).split())))
    return out

# ---------- test 3
def mixes(s, brown):
    P = json.load(open(brown, encoding="utf-8"))[:45]; out = []
    for i, sents in enumerate(P):
        n = [0, 3, 5, 7, 10][i % 5]; m = MODELS[(i // 5) % 3]; r = random.Random(1000 + i); swap = sorted(r.sample(range(10), n)); out.append((i, m, n, swap, sents))
    return out
def mixed(s, x):
    i, m, n, swap, sents = x
    if not n: return " ".join(sents)
    a = s.get(f"3g|{i}", lambda: ask(m, "You are writing prose. Reply in JSON.", "Here is a passage with some sentences missing, shown as [1], [2] and so on. Write one new sentence for each gap, in your own words, so that the passage reads naturally.\n\n" + " ".join(f"[{swap.index(j)+1}]" if j in swap else t for j, t in enumerate(sents)), {"type": "object", "required": ["sentences"], "properties": {"sentences": {"type": "array", "minItems": n, "maxItems": n, "items": {"type": "string"}}}}, 7, 0.7))
    g = a.get("sentences") or []; return " ".join(g[swap.index(j)] if j in swap else t for j, t in enumerate(sents)) if len(g) == n else None

def run(d, queue, brown):
    os.makedirs(d, exist_ok=True); s = Store(d); items = planted(queue); json.dump([[k, j["expect"], j.get("group", ""), len(j["options"])] for k, j in items], open(os.path.join(d, "items1.json"), "w")); E, Q = register(); X = mixes(s, brown); print(len(items), "items;", len(" ".join(e["text"] for e in E).split()), "words", flush=True)
    for m in MODELS:
        for x in X:
            if x[1] == m: mixed(s, x)
    for m in MODELS:
        two(s, m, E, Q); print(m, "test 2 done", time.strftime("%H:%M"), flush=True)
        for x in X:
            t = mixed(s, x)
            if t: s.get(f"3j|{m}|{x[0]}", lambda: ask(m, "You judge who wrote a text. Reply in JSON.", f"A person wrote some of the ten sentences in this passage. An AI may have written the others. What percentage of the sentences did a person write, from 0 to 100?\n\n{t}", {"type": "object", "required": ["reason", "percent_human"], "properties": {"reason": {"type": "string"}, "percent_human": {"type": "integer", "minimum": 0, "maximum": 100}}}, 7, 0))
        print(m, "test 3 done", time.strftime("%H:%M"), flush=True)
        for k, j in items:
            for n in range(3): vote(s, k, j, m, n)
        print(m, "test 1 done", time.strftime("%H:%M"), flush=True)

def ci(a, b, n=4000):          # paired bootstrap, difference in accuracy, in points
    r = random.Random(5); N = len(a); D = sorted(100 * sum(a[i] - b[i] for i in (r.randrange(N) for _ in range(N))) / N for _ in range(n)); return D[int(n * .025)], D[int(n * .975)]
def report(d):
    s = Store(d).d; items = json.load(open(os.path.join(d, "items1.json"))); print("errors", sum("error" in a for a in s.values()), "of", len(s)); V = {(k, m, n): s.get(f"1|{k}|{m}|{n}", {}).get("answer") for k, *_ in items for m in MODELS for n in range(3)}
    maj = lambda v: (lambda c: c[0][0] if c[0][1] > len(v) / 2 else None)(collections.Counter(v).most_common()); print("\nTEST 1, items", len(items)); R = {}
    for m in MODELS: R[m] = [int(maj([V[k, m, n] for n in range(3)]) == e) for k, e, *_ in items]; print(f"  {m}: once {100*statistics.mean(int(V[k,m,0]==e) for k,e,*_ in items):.1f}%, three times {100*statistics.mean(R[m]):.1f}%")
    R["mix"] = [int(maj([V[k, m, 0] for m in MODELS]) == e) for k, e, *_ in items]; best = max(MODELS, key=lambda m: sum(R[m])); print(f"  mixed panel: {100*statistics.mean(R['mix']):.1f}%; best single asked three times: {best}; difference interval {ci(R['mix'], R[best])}")
    def same(p): w = [(a, b) for a, b, e in p if a and b and a != e and b != e]; return f"{sum(a==b for a,b in w)} of {len(w)} double errors were the same error"
    print("  within one model:", same([(V[k, m, 0], V[k, m, 1], e) for k, e, g, o in items if o > 2 for m in MODELS])); print("  between models:", same([(V[k, x, 0], V[k, y, 0], e) for k, e, g, o in items if o > 2 for x, y in ((MODELS[0], MODELS[1]), (MODELS[0], MODELS[2]), (MODELS[1], MODELS[2]))])); print("  both wrong, within:", sum(V[k,m,0]!=e and V[k,m,1]!=e for k,e,*_ in items for m in MODELS), "between:", sum(V[k,x,0]!=e and V[k,y,0]!=e for k,e,*_ in items for x,y in ((MODELS[0],MODELS[1]),(MODELS[0],MODELS[2]),(MODELS[1],MODELS[2]))), "of", 3*len(items))
    E, Q = register(); print("\nTEST 2"); T = collections.defaultdict(list); W = collections.defaultdict(list)
    class R0:            # read-only store
        def get(self, k, make): return s.get(k, {})
    for m in MODELS:
        for a, kind, way, ok, w in two(R0(), m, E, Q): T[m, kind, way].append(ok); T["all", kind, way].append(ok); T[m, "both", way].append(ok); T["all", "both", way].append(ok); W[way].append(w)
    for k in T: print("  ", *k, f"{100*statistics.mean(T[k]):.0f}%  (n={len(T[k])})")
    print("   words read:", {w: round(statistics.mean(v)) for w, v in W.items()}, " difference, index minus whole, all:", ci(T["all","both","index"], T["all","both","whole"]))
    print("\nTEST 3"); 
    for m in MODELS:
        p = [(100 - 10 * [0, 3, 5, 7, 10][i % 5], s[f"3j|{m}|{i}"]["percent_human"]) for i in range(45) if "percent_human" in s.get(f"3j|{m}|{i}", {})]
        print(f"   {m}: n={len(p)}, average error {statistics.mean(abs(a-b) for a,b in p):.1f}, always 50 gives {statistics.mean(abs(a-50) for a,b in p):.1f};", {t: round(statistics.mean(b for a, b in p if a == t)) for t in (100, 70, 50, 30, 0)})
if __name__ == "__main__": run(*sys.argv[2:5]) if sys.argv[1] == "run" else report(sys.argv[2])
