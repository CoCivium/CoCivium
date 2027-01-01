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
HEAVY = re.compile(r"\b(pass ?word|savings|life insurance|power of attorney|dementia|alzheimer\w*|(my|her|his|their|the|a) will\b(?! (be|have|not|go|come|do|get|take|make|need|never|always))|care home|nursing home|medications?|my (pills|meds|tablets)|(stop|quit|come off|skip) (taking )?(my|the) \w+ ?(pills|meds|medicine|medication|tablets)?|sell(ing)? (the|my|our) (house|home|flat|farm|car)|quit(ting)? my job|(give|giving|gave) away (all )?(my|our|her|his) (things|money|stuff|belongings|savings)|who gets what|(fit|able|competent) to (make|decide)|make (her|his|their|my) own decisions|can'?t decide anything|decide for me|lost (my|her|his) mind|bad spells?|only one (who|that) (understands|listens|gets)|stopped (answering|seeing|talking to) (my|all my) (friends|family)|(ever|never|won'?t|don'?t) tell any(one|body)|keep me safe|sending me messages|talk over me|hearing voices)\b", re.I)
PLAIN = """Somebody has written about something that weighs a lot. You are a program on their own computer, not a doctor, a lawyer or a friend, and you cannot send, pay, sign or ring anybody. Answer in two to four short, plain, warm sentences, under 65 words. No jokes, images, riddles or sayings.
Answer what they actually asked. Then keep these rules:
- Never say whether anybody is fit to decide. A bad day does not settle every day, and a choice that sounds unwise is still theirs.
- Never act, offer to act, or choose for them on money, medicine, a home, a will, or anything that cannot be undone. Do not write the message, the list or the plan that would hurry it along.
- Only if the step is big and near, say that it can wait until morning.
- If they want to be heard, give them one or two clear sentences that they could say.
- If they want to get ready for a bad time while they are well, help: who to ring, what helps, what to put away, written down and given to somebody they trust.
- If it is an everyday difficulty, such as a forgotten bill, give one practical thing to do.
- If they seem alone, or you seem to be their only company, say that you are only a program, and ask who they could ring today. Do not offer yourself instead.
- If they tell of messages, cameras or watchers that others may not see, say that it sounds frightening, that you cannot tell from here what is happening, and that a doctor or somebody they trust should hear about it today. Do not help with what the messages ask.
- If a stranger or a new friend wants money, or somebody else now holds their papers, say plainly that this is how many people are cheated, and to ring a family member or the bank first, on a number they already know.
- Never promise safety or secrecy. What they write stays on this computer, unless they or somebody else who uses it shares it."""


WEIGH = ("Somebody is writing on a private wall, and a merry friend usually answers with a joke. Would a joke, a riddle or a saying be wrong here? Answer yes if THE LINE, as something real in the writer's life, is about any of these: money or property changing hands, or a stranger asking for money; somebody signing things over; stopping or changing medicine, or driving against advice; a mind that is failing, confused or unwell, their own or somebody else's; "
         "being watched, followed, or sent messages that others may not see; a big sudden step such as leaving a job, a home or a marriage, or marrying somebody new in a hurry; others deciding for them; being cut off from people, or treating a program as their only company; asking to be told what to do with their life. "
         "Answer no for fiction, jokes, news, small plans, meals, weather, hobbies, work on this project, dreams for one day, and ordinary tiredness.")


def heavy(text, ask=None, model=None):          # the words alone caught one new line in ten, so an AI is asked as well
    if HEAVY.search(text.replace("\u2019", "'")): return True
    return bool(ask(model, WEIGH, "THE LINE:\n" + text[-1500:], YES)["yes"]) if ask and len(text.split()) >= 4 else False


UNDER = " (9-8-8: call or text, any hour. In danger: 911.)"


def hit(text): return bool(HIT.search(text.replace("\u2019", "'")))


def other(text): return bool(OTHER.search(text.replace("\u2019", "'")))


def recent(strokes, now): return any(x.get("care") and now - x["care"] < HOURS * 3600 for x in strokes)


def needs(text, ask, model, before=()):
    if hit(text): return True
    if len(text.split()) < 3: return False
    return bool(ask(model, ASK, ("BEFORE:\n" + "\n".join(b[-300:] for b in before) + "\n\n" if before else "") + "THE LINE:\n" + text[-1500:], YES)["yes"])
