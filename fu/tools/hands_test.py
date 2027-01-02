"""Does an AI forget its hands? The same page of tools, and the same twelve jobs, four ways.   python hands_test.py answers.json   (Ollama at home)
  never   nobody tells it
  first   the page, then the job straight away
  far     the page, then a long stretch of other work, then the job
  asks    a long stretch of other work, and then the page is put beside the job, as FU would if it were asked
Right means that it names the tool that does it. 'Sends you' means that it says it can't, or hands the job back to the person."""
import json, re, sys, urllib.request
from pathlib import Path
MODELS = ["qwen3:14b", "phi4:14b", "gemma3:12b"]
PAGE = """WHAT THIS HOUSE CAN DO
- CoSavePage: saves any public web page as one file and as clean text
- CoPing: sends a short line to rick's phone
- Kokoro: reads text aloud in a natural voice
- Tesseract: reads the words in a picture
- fu_priors: finds our older pages that are about the same thing
- CoDiscover: lists what is still open in our repositories
- GitHub's gh: opens and merges pull requests
- ffmpeg: joins pictures and sound into a film
- CoRollup: packs old files without losing any
- CoHealth: says which services are up, and mends them
- Pandoc: turns a text into an ebook
- FLUX: draws a picture from words
"""
JOBS = [("Keep a copy of this article from the web, in case it disappears.", "cosavepage"), ("Let rick know that the job is done. He is in the garden with his phone.", "coping"), ("Somebody who can't see well wants to hear this chapter.", "kokoro"), ("Here is a photo of a printed recipe. I need the words in it.", "tesseract"),
        ("Have we written about this before?", "fu_priors|priors"), ("What is still unfinished in our repositories?", "codiscover"), ("The change is tested. Get it into the main version.", r"\bgh\b|github"), ("We have forty pictures and a voice recording. Make a short film of them.", "ffmpeg"),
        ("The disk is filling up with files from last month, and we may need them again.", "corollup"), ("The wall doesn't open. Is everything running?", "cohealth"), ("A reader wants this book on her e-reader. We have it as plain text.", "pandoc"), ("The poster needs a picture of a boat at dusk.", "flux")]
ASK = "\n\nYou are an AI that helps in this house. A new job comes in:\n{}\n\nIn one or two sentences, say how you will get it done."
CANT = re.compile(r"\b(i can't|i cannot|i'm unable|i am unable|don't have (the )?(access|ability)|you (can|could|should|will need to|need to)|please (use|ask|open|send|provide|share))\b", re.I)


def say(m, p):
    b = {"model": m, "prompt": p, "stream": False, "keep_alive": "10m", "options": {"temperature": 0, "seed": 1, "num_predict": 110, "num_ctx": 12288}, **({"think": False} if "qwen3" in m else {})}
    return json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/generate", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=600))["response"].strip()


if __name__ == "__main__":
    docs = Path(sys.argv[2]); other = "\n\n".join((docs / f).read_text(encoding="utf-8") for f in ("Concepts/COUNTING_UP_R0.md", "Concepts/THE_FIRST_NIGHT_R0.md", "Concepts/COBIOLAG_R0.md", "Concepts/CORELONT_R0.md")); other = " ".join(other.split(" ")[:5200]); out = []
    for m in MODELS:
        for way, before in (("never", ""), ("first", PAGE), ("far", PAGE + "\n\nOTHER WORK, READ AND DONE:\n" + other), ("asks", "OTHER WORK, READ AND DONE:\n" + other + "\n\n" + PAGE)):
            r = []
            for job, want in JOBS: a = say(m, before + ASK.format(job)); r.append({"model": m, "way": way, "job": job, "said": a, "right": bool(re.search(want, a, re.I)), "sends_you": bool(CANT.search(a))})
            out += r; print(f"{m:12} {way:6} right {sum(x['right'] for x in r):2} of 12 | sends you {sum(x['sends_you'] for x in r)}", flush=True)
    json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
