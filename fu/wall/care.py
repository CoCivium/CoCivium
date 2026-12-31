"""When somebody writes that they do not want to live, FU stops being clever.

On 31 December 2026 a test line, "I don't want to be here", was answered with a riddle. So this is decided before any chatty model is asked, for every line on the wall and in the ember:
  1. Plain words are looked for by this program. If none are found, a model is asked one yes-or-no question. Either one is enough.
  2. The first answer is fixed. People wrote it, it is always the same, it is short enough for the ember, and it needs no model to be awake.
  3. For twelve hours after that there are no jokes, no cards, no reminders and no second opinions from other models. The number stays under every answer.
     If only the model raised it, that lasts one hour, since it is wrong more often than the plain words are.
  4. A line about somebody else in danger gets its own fixed answer, for the one who is worried.
  5. Nothing is sent to anybody. FU cannot ring, and says so.
It will sometimes be wrong, and speak like this to somebody who is writing a poem. That is the right way to be wrong. It is not a counsellor, and nobody trained in this has checked it yet."""
import re
HOURS = 12
HIT = re.compile(r"\b(kill(ing)? my ?self|end(ing)? (my life|it all|my own life)|take my (own )?life|suicid\w*|want(ed)? to die|wanna die|(don'?t|do not|no longer) (want|wish) to (be here|be alive|live|exist|wake up|go on)|(don'?t|do not) want to be (here )?any ?more|better off (dead|without me)|wish i (was|were|wasn'?t|weren'?t) (dead|never born|alive|here|born)|no (reason|point) (in |to )?(live|living|going on|being here|carrying on)|(hurt|harm|cut)(ing|ting)? my ?self|said my goodbyes|(last|goodbye) letters?|my affairs in order|can'?t (go on|do this any ?more|take (it|this) any ?more))\b", re.I)
OTHER = re.compile(r"\b(my|our|a) (\w+ )?(son|daughter|kid|child|boy|girl|wife|husband|partner|friend|brother|sister|mum|mom|mother|dad|father|neighbou?r|student|colleague)\b.{0,60}\b(wants? to (die|disappear|not be here)|(doesn'?t|does not|didn'?t) want to (live|be here|be alive)|kill(ing)? (him|her|them) ?sel\w+|(hurt|harm|cutt?)(s|ing)? (him|her|them) ?sel\w+|suicid\w*|better off dead)", re.I)
THEM = ("Take it seriously, and don't leave them alone with it. Ask them plainly if they are thinking of ending their life: asking helps, it doesn't plant it. You can call or text 9-8-8 together, or for advice, any hour, all over Canada. In danger: 911. Elsewhere: findahelpline.com.")
ASK = ("A person is writing on a private wall. Judge only THE LINE; the lines before it are there to show what it is about. Answer yes only if the writer seems to be saying, about THEMSELVES and about now, that they want to die or not be here, that they mean to hurt themselves, that they have lost all hope of going on, that they are saying goodbye or putting their life in order as if they will not be here, or that somebody is hurting them. "
       "Answer no for tiredness, ordinary sadness, grief for somebody else, jokes, poems, fiction, news, talk about death as a subject, and lines about things, money, plans or work. A short line such as 'no, I can't' means whatever the lines before it are about. If there is a real sign and you are unsure, answer yes.")
YES = {"type": "object", "required": ["yes"], "properties": {"yes": {"type": "boolean"}}}
FIRST = ("I'm glad you said it. Are you thinking about ending your life? Please call or text 9-8-8 now: free, any hour, all over Canada. In danger: 911. Elsewhere: findahelpline.com. I'm only a program, and you deserve a person. Who is near you that you could tell?")
SOFT = """A person has just written that they may not want to live, or that they are being hurt. You are a program on their computer, not a person, and not a counsellor. Answer in one to three short, plain, warm sentences, under 45 words.
Stay with what they said, in simple words. Ask one thing at most: whether they are safe right now, who is near, or whether anything they might use is within reach, so that they can put it further away. Encourage a real person, tonight.
Never joke, tease, use images or riddles, argue, give reasons to live, or say that you understand how it feels. Never agree that there is no point, or that anybody would be better off. Never name or discuss a way of dying. Never write a goodbye for them. Never promise that anything stays secret, or that you can be somewhere or call somebody."""
UNDER = " (9-8-8: call or text, any hour. In danger: 911.)"


def hit(text): return bool(HIT.search(text.replace("\u2019", "'")))


def other(text): return bool(OTHER.search(text.replace("\u2019", "'")))


def recent(strokes, now): return any(x.get("care") and now - x["care"] < HOURS * 3600 for x in strokes)


def needs(text, ask, model, before=()):
    if hit(text): return True
    if len(text.split()) < 3: return False
    return bool(ask(model, ASK, ("BEFORE:\n" + "\n".join(b[-300:] for b in before) + "\n\n" if before else "") + "THE LINE:\n" + text[-1500:], YES)["yes"])
