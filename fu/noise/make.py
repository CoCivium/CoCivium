"""The noise, and each chat's own order.   python make.py FOLDER"""
import json, random, string, sys
from pathlib import Path
WORDS = ["sea", "fire", "tree", "machine", "animal", "city", "music", "sleep"]; CHATS = ["haiku-1", "haiku-2", "sonnet-1", "sonnet-2", "opus-1"]
def noise(n=48, k=16): r = random.Random(20270102); return ["".join(r.choice(string.ascii_lowercase) for _ in range(k)) for _ in range(n)]
def order(chat): L = noise(); w = WORDS[:]; r = random.Random(chat); r.shuffle(L); r.shuffle(w); return L, w
if __name__ == "__main__":
    for c in CHATS: L, w = order(c); (Path(sys.argv[1]) / f"{c}.txt").write_text(f"For each string of letters below, choose the ONE word from this list that it brings to mind: {', '.join(w)}.\nGo by your own first impression. There is no right answer. Do not use any tools or write any code. Choose for every string.\nReply with {len(L)} lines and nothing else, each line being the string, a space, and the word.\n\n" + "\n".join(L) + "\n")
