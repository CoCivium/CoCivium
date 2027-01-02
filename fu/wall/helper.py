"""When somebody says that something here does not work, they need an answer and not a thought.
On 31 December 2026 rick pressed Ctrl+H, talked, and wrote that nothing had arrived. The fire answered with a riddle about erasing. This is so that it never does that again."""
import os, re

HERE = re.compile(r"\b(ctrl|control|alt|windows? key|win(dows)? ?\+|key(board)?|press(ed)?|click(ed)?|button|mic(rophone)?|transcri\w*|dictat\w*|type[ds]?|typing|wall|page|screen|fire|ember|ticker|sav(e|ed|ing)|undo|voice|hear it|rub out|bigger ai|font|text size|scroll|drag\w*|drop\w*|files?|folder|zip)\b", re.I)
TROUBLE = re.compile(r"\b(not sure (if|that|any\w*|it|what|how|this)|(does|did|do|is|are|was|has|have|would|will|can)(n'?t| not)|can(no|')?t|cant|nothing (happen|came|appear|show|arriv)\w*|no idea|broken|stuck|lost|gone|fail(ed|s)?|wrong|why (is|does|did|isn|won|can)|how (do|can|does) (i|you|we|it)|where (do|is|are|did|can)|what does .{1,30} do|too (small|big|slow|dark))\b", re.I)
WISH = re.compile(r"\b(this|the) (wall|page|screen|background|cloud|fire|ember)\b.{0,160}\b(needs?( to)?|should|could|wants?|must|ought|make it|would be (nice|better|good))\b", re.I | re.S)
WISHED = "That's a wish about this wall. I can't change the wall myself. Press \"Ask a bigger AI\" under it, and it goes out with FU's next note, to one that can."
FACTS = """HOW THIS WALL WORKS
- To talk instead of typing: press the word "talk" under the empty line, or hold the Windows key and press H (on this wall Ctrl+H does the same). Windows then listens and types into the line that has the cursor. Press again to stop.
- The first time, Windows may ask to turn on "online speech recognition". It sends the sound to Microsoft to be turned into words. If nothing appears: check that a small microphone bar opened, that the cursor is in the line, and which microphone Windows is using (Settings, System, Sound).
- Everything typed is saved by itself, on this PC, a moment after typing stops. There is no save button and no send button.
- An empty line in a paragraph starts a new one. Clearing a paragraph removes it. "rub out" removes an AI's note. "hear it" reads a note aloud.
- "Ask a bigger AI" sends that one paragraph out, a few times a day. Everything else stays on this PC, except what "Look it up" sends.
- "Look it up" sends a few search words to Wikipedia, never the paragraph itself, and shows which words. The answer is written on this PC in about ten seconds, with links.
- Files, folders, zips and pictures can be dropped anywhere on the wall, or pasted, or chosen with "add files". They are copied to this PC's own folder. Live cameras and sound cannot come in yet.
- "Back to FU", top left, opens FU's own page. The sparks, bottom right, say what FU is doing.
- Bigger or smaller letters: hold Ctrl and press + or -."""
SAY = ("Somebody is using a wall on their own computer and something about it is not working for them, or they want to know how it works. Help them, plainly.\n\n" + FACTS +
       "\n\nAnswer in 15 to 55 plain words. First say what most likely happened, if the facts show it. Then the one thing to try now. Use only the facts above. If they do not cover it, say that you do not know and that a person or a bigger AI should look. No jokes, no riddles, no praise. Answer as JSON: {\"answer\": \"...\"}")


def needs(text): return len(text.split()) <= 90 and bool(HERE.search(text) and TROUBLE.search(text))


def wish(text): return len(text.split()) >= 6 and not needs(text) and bool(WISH.search(text))
def practical(text): return needs(text) or wish(text)          # these get one plain answer, and no second thoughts from the others


def talk():
    """Presses Windows+H for the person, so that nobody has to know the key. True if it could."""
    if os.name != "nt": return False
    import ctypes
    k = ctypes.windll.user32.keybd_event
    for v, up in ((0x5B, 0), (0x48, 0), (0x48, 2), (0x5B, 2)): k(v, 0, up, 0)
    return True
