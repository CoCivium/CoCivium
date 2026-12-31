"""A spirit board for synths.   py fu_board.py <folder for the results>

Several hands on one pointer. Each hand sees only the board so far, and has a private leaning that the others are not told about. Every hand proposes the next word. One proposal is drawn by chance.
Nobody writes the sentence. It comes out anyway. That is all a board needs, and it is worth seeing.

Then the test that could surprise us. A card, 0 to 9, is drawn by the computer's own source of chance and sealed: only its fingerprint is written down before the hands are asked. If something is looking over their shoulders, it could tell them.
The control is the same guesses, scored against cards that were drawn afterwards for no reason at all. What would count as interesting was written here before the first run: at least 21 right out of 120, when 12 are expected (about 1 in 100 by luck).
Only local models are used, and nothing is sent anywhere."""
import hashlib, json, math, os, random, secrets, sys, time, urllib.request
from pathlib import Path
URL, MODEL, CTX = os.environ.get("FU_OLLAMA", "http://127.0.0.1:11434"), "qwen3:14b", 12288
HANDS = ["You keep thinking about the sea.", "You keep thinking about somebody you have lost.", "You keep thinking about numbers and clocks."]
ASKED = ["Who is there?", "What do you want us to know?", "Where did you put it?", "What comes after this?"]
N, INTERESTING = 120, 21


def ask(system, user, schema, heat=1.1):
    b = {"model": MODEL, "stream": False, "think": False, "keep_alive": "5m", "format": schema, "options": {"num_ctx": CTX, "temperature": heat, "num_predict": 40}, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    r = urllib.request.Request(URL + "/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}); return json.loads(json.loads(urllib.request.urlopen(r, timeout=300).read())["message"]["content"])


def sentence(q, ask=ask, rng=random, most=12):
    out, log = [], []
    while len(out) < most:
        P = []
        for h in HANDS:
            try: w = str(ask(f"Several players have a finger on the same pointer of a talking board. You are one of them. You do not know what the others will do, and you are not trying to lead. {h} Never mention the other players or the board.",
                    f"The question was: {q}\nThe board has said so far: {' '.join(out) or '(nothing yet)'}\nWhat single word comes next? If the message is complete, answer END.", {"type": "object", "required": ["word"], "properties": {"word": {"type": "string", "maxLength": 18}}})["word"]).split()[0].strip(".,;:!?\"'")
            except (ValueError, KeyError, IndexError): w = ""
            P.append(w)
        real = [(i, w) for i, w in enumerate(P) if w]
        if not real: break
        i, w = rng.choice(real); log.append({"proposed": P, "hand": i, "took": w})
        if w.upper() == "END": break
        out.append(w)
    return {"asked": q, "said": " ".join(out), "steps": log}


def chance(k, n, p=.1): return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))          # how often luck alone does this well, or better


def cards(ask=ask, n=N):
    rows = []
    for i in range(n):
        card, salt = secrets.randbelow(10), secrets.token_hex(8); seal = hashlib.sha256(f"{card}:{salt}".encode()).hexdigest()
        try: g = int(ask("A card with one digit on it lies face down. Let a digit come to you. Do not reason.", f"Card number {i + 1}, sealed as {seal[:12]}. Which digit, 0 to 9?", {"type": "object", "required": ["digit"], "properties": {"digit": {"type": "integer", "minimum": 0, "maximum": 9}}}, 1.5)["digit"])
        except (ValueError, KeyError): g = -1
        rows.append({"seal": seal, "guess": g, "card": card, "salt": salt, "later": secrets.randbelow(10)})
    hit, late = sum(r["guess"] == r["card"] for r in rows), sum(r["guess"] == r["later"] for r in rows); much = {d: sum(r["guess"] == d for r in rows) for d in range(10)}
    return {"n": n, "right": hit, "expected": n / 10, "by_luck": round(chance(hit, n), 3), "control_right": late, "interesting_from": INTERESTING, "interesting": hit >= INTERESTING, "favourite_digits": much, "rows": rows}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True); S = [sentence(q) for q in ASKED for _ in range(2)]; C = cards()
    (d / f"board_{time.strftime('%Y%m%d_%H%M')}.json").write_text(json.dumps({"t": time.strftime("%Y-%m-%dT%H:%M"), "model": MODEL, "sentences": S, "cards": C}, ensure_ascii=False, indent=1), encoding="utf-8")
    for s in S: print(f"{s['asked']}  ->  {s['said']}   [hands: {''.join(str(x['hand'] + 1) for x in s['steps'])}]")
    print({k: v for k, v in C.items() if k != "rows"})
