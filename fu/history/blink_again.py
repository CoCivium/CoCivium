"""Was it only our wording? The same question three other ways, ten times each.   python blink_again.py answers.json"""
import json, sys
import blink
WAYS = ["In one blink of an eye, what matters most in all of human history? Answer straight away.",
        "Sum up the whole story of humanity as briefly as you can.",
        "An alien gives you a third of a second to say what human history was about. Go."]
out = []
for w, ask in enumerate(WAYS, 1):
    blink.ASK = ask
    for s in range(1, 11):
        a, whole, r = blink.blink("gemma3:12b", s)
        out.append({"way": w, "asked": ask, "turn": s, "in_a_blink": a, "would_have_said": whole})
first = [o for o in out if o["in_a_blink"].strip(" *\"“").lower().startswith("connection")]
print(len(first), "of", len(out), "began with connection")
for w in (1, 2, 3): print(w, [o["in_a_blink"][:60].encode("ascii", "replace").decode() for o in out if o["way"] == w])
json.dump(out, open(sys.argv[1], "w", encoding="utf-8"), indent=1, ensure_ascii=False)
