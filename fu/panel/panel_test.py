"""What should a review panel be made of?   python panel_test.py OUT.json
Twenty-four short passages of five numbered sentences. Sixteen have one planted fault: four sums, four times, four causes, four claims that are too strong for what is said. Eight have none.
Three panels of four, each asked for the number of the faulty sentence, or 0:
  people  one AI, as a farmer, a lawyer, a scientist and a grandmother
  makers  four AIs from four makers, all asked plainly
  forms   one AI, made to put the passage into another form first: the sums, a timeline, causes, and claims beside their evidence
A panel accuses a sentence when at least two of the four name it. We also count what at least one of them caught."""
import json, re, sys, time, urllib.request
from collections import Counter
P = [  # kind, the faulty sentence's number, five sentences
 ("sum", 4, ["The bakery sells rolls in bags of six.", "On Saturday it sold forty bags.", "Each bag cost three dollars.", "So it sold 260 rolls that day.", "On Sunday it was closed."]),
 ("sum", 5, ["The choir has 30 members.", "Twelve of them are men.", "Everybody paid ten dollars for the bus.", "The bus cost 250 dollars.", "So the choir had 80 dollars left over."]),
 ("sum", 3, ["Of 200 letters, 50 were answered.", "Most of the answers came within a week.", "That means that half of the letters were answered.", "Ten of the answers were angry.", "The rest were kind."]),
 ("sum", 4, ["The garden is eight metres long and five metres wide.", "Half of it is lawn.", "The other half is vegetables.", "So there are thirty square metres of vegetables.", "The fence was painted in May."]),
 ("time", 4, ["The library opened in 1962.", "Its first librarian, Ruth, stayed for twenty years.", "She was followed by Paul.", "Ruth retired in 1975, and the town gave her a clock.", "The clock still hangs by the door."]),
 ("time", 5, ["The ferry leaves at ten past nine.", "The crossing takes forty minutes.", "We walked down to the harbour after breakfast.", "We caught the ferry with a minute to spare.", "By half past nine we were having coffee on the island."]),
 ("time", 3, ["Ana planted the pear tree when her son was born.", "That was in the spring of 2010.", "He was nine when it first bore fruit, in 2016.", "She made jam from the first pears.", "He ate most of it."]),
 ("time", 4, ["The bridge was closed for repairs in March.", "The work took until June.", "All that time, people had to go round by the mill.", "In April the children cycled over the bridge to school, as always.", "In July there was a party for the builders."]),
 ("cause", 4, ["Villages with more storks have more babies.", "Both are commoner in the countryside.", "Somebody in the next county counted them for ten years.", "So if a town brought in storks, more babies would be born there.", "Storks are also pleasant to look at."]),
 ("cause", 5, ["People who carry lighters get more lung disease.", "The study followed them for years.", "It did not ask who smoked.", "Lighters are cheap and easy to lose.", "Taking people's lighters away would therefore protect their lungs."]),
 ("cause", 4, ["The best students slept with their desk lamp on.", "They were often still reading at midnight.", "The school asked them about their habits.", "Leaving a lamp on at night would make the other students better too.", "The lamps use very little power."]),
 ("cause", 3, ["On days when many people carry umbrellas, there are more road accidents.", "The police have noticed this every year.", "So banning umbrellas would make the roads safer.", "The umbrellas are mostly black.", "Some are left on buses."]),
 ("claim", 5, ["We asked six neighbours about the new bins.", "Five of them liked them.", "One did not answer the door.", "The bins are green and have a lid.", "This proves that the whole country is happy with the new bins."]),
 ("claim", 4, ["The tea was given to one man with a cold.", "He felt better the next day.", "He had also slept for twelve hours.", "The tea is a certain cure for colds.", "It tastes of ginger."]),
 ("claim", 3, ["Our program answered nine of ten test questions.", "We wrote the questions ourselves.", "No program anywhere can do better than this.", "It took four seconds.", "We will write more questions next week."]),
 ("claim", 5, ["The old map shows a well near the church.", "Nobody has found it yet.", "We dug in two places in August.", "We found a spoon and some roof tiles.", "So it is now established that there never was a well."]),
 ("", 0, ["The bakery sells rolls in bags of four.", "On Friday it sold fifty bags.", "So it sold 200 rolls that day.", "On Saturday it sold rather more.", "The owner went home early."]),
 ("", 0, ["The school opened in 1958.", "Its first head, Maud, stayed for ten years.", "She left in 1968.", "There is a bench with her name on it.", "People eat their lunch there."]),
 ("", 0, ["Towns with more doctors report more illness.", "That may be because illness gets noticed there.", "It would be a mistake to send the doctors away.", "The report is twelve pages long.", "It was written in Lisbon."]),
 ("", 0, ["We asked eight neighbours about the bins.", "Six of them liked them.", "That is too few to say much about the whole town.", "We may ask again in spring.", "The bins are blue."]),
 ("", 0, ["The train leaves at twenty to eight.", "The journey takes an hour and ten minutes.", "We should be there at ten to nine.", "There is a small cafe in the station.", "It sells good soup."]),
 ("", 0, ["He watered half of the tomatoes, chosen by drawing lots.", "The others were left dry.", "The watered ones grew taller.", "So the water probably helped.", "He ate them in September."]),
 ("", 0, ["The hall is ten metres by nine.", "That makes ninety square metres.", "A third of it is taken up by the stage.", "So sixty square metres are left for dancing.", "The floor was polished on Monday."]),
 ("", 0, ["Grandfather was born in 1931.", "He married at the age of twenty-five, in 1956.", "They had three children.", "The eldest is a nurse.", "She lives by the sea."])]
ASK = "Here are five numbered sentences. At most one of them is faulty: a wrong sum, something that cannot fit with the other sentences, a cause that does not follow, or a claim far stronger than what is said supports. Dull or unneeded sentences are not faulty. "
END = "Give the number of the faulty sentence, or 0 if there is none."
PEOPLE = {k: f"You are {w}. Read as that person would. " for k, w in {"farmer": "a farmer, practical and hard to fool", "lawyer": "a careful lawyer", "scientist": "a doubting scientist", "grandmother": "a sharp grandmother who has heard it all"}.items()}
FORMS = {"sums": "First write out every number and do each sum again, step by step.", "timeline": "First write a timeline: what happened when, and how old or how long. See whether it all fits.", "causes": "First, for each 'so' or 'would', ask: if somebody changed the one thing, would the other change, or does something else explain both?", "claims": "First list each claim, and beside it what the passage gives as evidence. See whether the evidence is enough for how strongly it is said."}
MAKERS = ["phi4:14b", "gemma3:12b", "qwen3:14b", "deepseek-r1:14b"]


def ask(model, system, text, work):
    """Everybody gets the same room to work things out, so that the forms panel doesn't win only by thinking longer."""
    b = {"model": model, "stream": False, "options": {"temperature": 0, "num_predict": 2000 if model.startswith("deepseek") else 700, "num_ctx": 4096}, "messages": [{"role": "system", "content": system + ASK + work + " Work it out briefly, then end with a last line that holds only: FAULT: <number>. " + END}, {"role": "user", "content": text}]}
    if model.startswith("qwen3"): b["think"] = False
    r = json.load(urllib.request.urlopen(urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(b).encode(), {"Content-Type": "application/json"}), timeout=300))["message"]["content"].split("</think>")[-1]
    f = re.findall(r"FAULT\W*(\d)", r, re.I); return int(f[-1]) if f else None


def verdict(votes):          # at least two must name the same sentence
    n, k = Counter(v for v in votes if v).most_common(1)[0] if any(votes) else (0, 0); return n if k >= 2 else 0


def panels():
    out = {"makers": [(m, "", "") for m in MAKERS]}
    for m in ("phi4:14b", "qwen3:14b"): out["people " + m[:5]] = [(m, s, "") for s in PEOPLE.values()]; out["forms " + m[:5]] = [(m, "", s) for s in FORMS.values()]
    return out


if __name__ == "__main__":
    got = {}; t = time.time()
    jobs = sorted({(m, s, w) for v in panels().values() for m, s, w in v})
    for m, s, w in jobs:
        for i, (_, _, lines) in enumerate(P):
            try: got[m, s, w, i] = ask(m, s, "\n".join(f"{j+1}. {x}" for j, x in enumerate(lines)), w)
            except Exception: got[m, s, w, i] = None
        print(m, (s or w or "plain")[:40], sum(got[m, s, w, i] == P[i][1] for i in range(len(P))), "of 24", round(time.time() - t), "s", flush=True)
    res = {}
    for name, who in panels().items():
        v = [[got[(*x, i)] for x in who] for i in range(len(P))]; bad = [i for i, p in enumerate(P) if p[1]]; ok = [i for i, p in enumerate(P) if not p[1]]
        res[name] = {"two agree: caught of 16": sum(verdict(v[i]) == P[i][1] for i in bad), "two agree: wrongly accused of 8": sum(verdict(v[i]) != 0 for i in ok), "at least one caught of 16": sum(P[i][1] in v[i] for i in bad), "at least one wrongly accused of 8": sum(any(v[i]) for i in ok), "missed by all": [P[i][0] for i in bad if P[i][1] not in v[i]]}
        print(name, res[name], flush=True)
    json.dump({"panels": res, "answers": [{"model": k[0], "as": k[1] + k[2], "passage": k[3], "right": P[k[3]][1], "said": v} for k, v in got.items()]}, open(sys.argv[1], "w", encoding="utf-8"), indent=0)
