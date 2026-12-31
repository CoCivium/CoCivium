"""FU reads the public books and papers again when they have changed.   python -I fu_reread.py <lane folder> [--days 7]

Without this, FU would go on for ever about the books as they were on the day somebody last gave them to it. Once a week at most it fetches the public
texts, cuts them into passages, and, if anything is different, puts them in plan/passages.json. fu_refill.py then sees new books and starts its stages again.
A passage is named after its own words, so a passage that has not changed keeps its name, and nothing is asked about it twice.
If any text cannot be fetched, or the result looks far too small, nothing is changed. Only the standard library is used. It reads public pages and sends nothing."""
import argparse, hashlib, json, os, re, sys, time, urllib.request
from pathlib import Path
RAW = "https://raw.githubusercontent.com/CoCivium/"; W = "CoCivium/main/docs/Whitepapers/"
BOOKS = {b: [f"{r}/main/manuscript/BOOK.md"] for b, r in {"CoTheoryAll": "CoTheoryAll", "CollapsingNorms": "CollapsingNorms", "AliensAwake": "AliensAwake", "ReThinkThinking": "ReThinkThinking", "SynthLetters": "SynthLetters", "SynthLetters2": "SynthLetters2"}.items()}
BOOKS["CognocartaConsenti"] = [f"CognocartaConsenti/main/manuscript/PART_{n}.md" for n in ("I_THE_CHARTER", "II_FOUNDATIONS", "III_FIELD_GUIDE")]
BOOKS["CoPip"] = ["CoPip/main/LIFE_BY_GRUMPS_OPENING_R0.md"]
INDEX = "CoCivium/main/docs/PUBLICATIONS.md"          # the papers are whatever this page links to


def get(path):
    for n in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(RAW + path, headers={"User-Agent": "FU"}), timeout=60).read().decode("utf-8")
        except Exception:
            if n == 2: raise
            time.sleep(5 * (n + 1))


def cut(book, text, most=2600, least=350):
    """Whole paragraphs, up to about 400 words, starting afresh at each main heading. Lists of sources, tables of terms and notation are left out."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text.replace("\r\n", "\n"), flags=re.S); out, now, skip = [], "", False
    def end():
        nonlocal now
        if len(now.strip()) >= least: out.append(now.strip())
        now = ""
    for para in re.split(r"\n\s*\n", text):
        h = re.match(r"(#{1,3}) +(.*)", para)
        if h:
            end(); skip = bool(re.search(r"\b(references|sources|glossary|register|cotermable|coterm map|notation|contents|how this book was made|how to assess|who made it|where to go next)\b", h[2], re.I)) if len(h[1]) < 3 or not skip else skip
        if skip or para.lstrip().startswith(("|", "```", "⊂", "![", ":::")): continue
        if len(now) + len(para) > most: end()
        now += "\n\n" + para
    end(); return [{"id": f"{book}-{hashlib.sha256(p.encode()).hexdigest()[:10]}", "book": book, "text": p} for p in out]


def read(get=get):
    plan = [p for b, files in BOOKS.items() for p in cut(b, "\n\n".join(get(f) for f in files))]
    for f in sorted(set(re.findall(r"\(Whitepapers/((?:short/)?WP\d+_[\w-]+\.md)\)", get(INDEX)))): plan += cut(re.search(r"WP\d+", f)[0], get(W + f))
    return list({p["id"]: p for p in plan}.values())


def main(lane, days=7, get=get, now=None):
    lane = Path(lane); f, mark, now = lane / "plan" / "passages.json", lane / "plan" / "reread.json", now or time.time()
    last = json.loads(mark.read_text()) if mark.exists() else {"looked": 0, "changed": 0}
    if now - last["changed"] < days * 86400 or now - last["looked"] < 6 * 3600: return "not yet"
    last["looked"] = now
    try: new = read(get)
    except Exception as e: mark.write_text(json.dumps(last)); return f"could not fetch the books: {str(e)[:80]}"
    old = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []; same = {p["id"] for p in old} & {p["id"] for p in new}
    if len(new) < 50 or (old and len(new) < len(old) / 3): mark.write_text(json.dumps(last)); return f"only {len(new)} passages came back; kept the old ones"
    if len(same) == len(old) == len(new): mark.write_text(json.dumps(last)); return "nothing has changed"
    if f.exists(): (lane / "plan" / "passages_before.json").write_bytes(f.read_bytes())
    t = f.with_suffix(".tmp"); t.write_text(json.dumps(new, ensure_ascii=False), encoding="utf-8"); os.replace(t, f); last["changed"] = now; mark.write_text(json.dumps(last))
    return f"wrote {len(new)} passages to read, {len(new) - len(same)} of them new"


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8"); a = argparse.ArgumentParser(); a.add_argument("lane"); a.add_argument("--days", type=float, default=7); o = a.parse_args(); print(json.dumps({"reread": main(o.lane, o.days)}))
