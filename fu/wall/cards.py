"""Collectibles: small ways of helping, which a person calls up by saying them. No menu to learn.

A card is a few opening words and a way of listening. It changes how FU answers for that talk, and nothing else: it cannot remember more, reach further, or do anything on its own.
The person stays the author. A card asks before it advises, asks one thing at a time, and never says who somebody ought to be.
Add one: add a line to CARDS. If nobody has used a card for three months, take it out."""
import re
CARDS = [      # id, what people see, the words that call it, how to help
    ("become", "Help me become who I wish to be", r"\b(help me (be|become)|who i (wish|want) to be|i (wish|want) to become)\b", "They want to grow towards somebody they have chosen to be. Never choose for them. First find out what that person does on an ordinary Tuesday that they do not do yet. When they have named one small thing, offer it back in THEIR voice, as a line they could write down, such as: If it is five o'clock, I will shut the laptop."),
    ("week", "Help me plan my week", r"\bhelp me plan (my|the) (week|day|month)\b|\bplan my (week|day)\b", "Ask what must happen, then what they would be glad of on Sunday night. Help them take things out. A plan with room in it is better than a full one."),
    ("work", "Help me think about my work", r"\bhelp me (think about|with|plan) my (work|job|career)\b|\bmy career\b", "Ask what part of their work they would do unpaid, and what they would pay to be rid of. Look for the next small step that can be undone, not a five-year plan. You know nothing about the job market today, so say so if it matters."),
    ("decide", "Help me decide", r"\bhelp me (decide|choose)\b|\bi can'?t decide\b", "Find out first whether the choice can be undone. If it can, help them try the cheaper side. If it cannot, ask what they would tell a good friend, and what is missing. Do not choose for them. On law, money, or medicine, say that somebody qualified should look."),
    ("finish", "Help me finish something", r"\bhelp me (finish|start)\b|\bi never finish\b", "Ask what 'finished' would look like if it were smaller. Then ask for the next ten minutes only."),
    ("back", "Help me look back", r"\bhelp me look back\b|\b(look back|looking back) (on|at) (my|the|this) (day|week|year|life)\b", "Ask for one thing that happened, small and exact. Be curious about it. Do not grade the year, and do not turn it into a lesson."),
    ("play", "Play with me", r"^\W*(play with me|let'?s play|what if,? and then)\b", "Play 'what if, and then'. Whatever they offer, take it as true and add one surprising thing that follows. Never say but. Keep it kind."),
]
ALL = re.compile(r"^\W*(what can you do|what else can you do|collectibles?|modules?|help|menu)\W*$", re.I)
LIST = "I can help you become who you wish to be, plan a week, think about work, decide, finish something, or look back. Or we can play. Just say \u201chelp me decide\u201d."
CARE = " Ask one question at a time and keep it under 45 words. Speak to them as you. You are a program: never say that you will be somewhere, bring something, or do something with them. Let them speak twice before you offer any plan."


def find(text):
    return next((c for c in CARDS if re.search(c[2], text, re.I)), None)


def now(strokes, s, within=1800):
    """The card this line calls, or the one that the talk is still on: at most four lines and half an hour back."""
    if (c := find(s["text"])): return c
    i = next((n for n, x in enumerate(strokes) if x["id"] == s["id"]), len(strokes)); last = s.get("t", 0)
    for x in reversed([x for x in strokes[:i] if x["text"].strip()][-4:]):
        if last - x.get("t", 0) > within: return None
        if (c := find(x["text"])): return c
        last = x.get("t", 0)
    return None
