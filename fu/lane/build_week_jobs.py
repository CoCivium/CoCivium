"""python -I build_week_jobs.py <CoCivium repo> <chapter.md> <out.json>   Work FU can do while its owner is away. Drafts and reviews only: nothing here is published."""
import json, re, sys
from pathlib import Path
repo, chap, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]); M = ["qwen3:14b", "gemma3:12b", "phi4:14b"]; J = []
def add(i, group, pr, w, task, source, rubric, words): J.append({"id": i, "group": group, "kind": "draft", "priority": pr, "workers": [w], "judges": [m for m in M if m != w], "max_words": words, "task": task, "source": source, "rubric": rubric})
short = lambda m: m.split(":")[0]
for p in sorted((repo / "docs/Whitepapers").glob("WP[0-9][0-9]_*.md")):
    t = p.read_text(encoding="utf-8"); title = t.split("\n")[0].lstrip("# "); ab = re.search(r"^## Abstract\s+(.+?)(?=\n#|\n---)", t, re.S | re.M).group(1).strip()
    for w in M: add(f"cold2-{p.name[:4]}-{short(w)}", "cold_read_2", 2, w, "You have never heard of this project. Using only the title and abstract, answer four numbered questions. 1. What does this paper claim? 2. What would prove it wrong? If the abstract does not say, write: the abstract does not say. 3. Copy the one phrase that was hardest to understand. 4. Would you read on, yes or no, and why? Use plain words.", f"TITLE: {title}\n\nABSTRACT: {ab}", "All four questions are answered, only from the abstract, in plain words. The phrase in answer 3 appears in the abstract.", 140)
c = chap.read_text(encoding="utf-8")
for r in ("a call-centre worker who has just been asked to train an AI agent", "the owner of a twelve-person firm with little cash", "a senior manager who has already cut staff", "a trade union officer", "an economist who thinks fears about automation are overdone", "a reader who dislikes jargon and invented words"):
    for w in M: add(f"chapter-{re.sub(r'[^a-z]+', '-', r)[:28]}-{short(w)}", "chapter_panel", 1, w, f"You are {r}. Read the chapter. Reply with three numbered points: 1. the sentence that helps you most, copied exactly; 2. the sentence you most disagree with or find unfair, copied exactly, and why; 3. one change that would make you trust it more.", c, "Each of points 1 and 2 copies a sentence that is really in the chapter. The criticism is specific. The suggested change could be made.", 190)
S = {"CoCivium": "The front door. An open, not-for-profit project in which people and AI systems work out how to cooperate fairly. Everything is free to copy. Visitors can read free books, read draft white papers, or point out a mistake.",
     "InSeed": "The one openly commercial site. rick Ballard gives paid talks, seminars and advice to organisations facing AI. No prices are fixed yet. The money covers his costs.",
     "CoPolitic": "Politics as better questions, with no party. Ask a question and see several honest answers side by side. Does not tell anyone how to vote.",
     "CoCivia": "The voice of CoCivium. An AI, always declared as one. A visitor will be able to ask her things and see where her answers come from. Not running yet.",
     "EntMent": "Mentoring in both directions between people, and between people and AI. Test: afterwards, can the other one do more alone? Not running yet; people can say they are interested.",
     "CoScendence": "The idea that when a person and an AI work together for a long time, both change, and it is healthy only if neither gets weaker alone. An idea with a proposed test. No data yet.",
     "CoGibber": "A small free tool that turns a messy note into a plan you can check. Working page.",
     "GroupBuild": "For building something none of us could build alone: find people for one shared task. Early page, no groups running yet."}
for n, s in S.items():
    for w in M: add(f"site-{n}-{short(w)}", "site_draft", 3, w, f"Write the words for the home page of the {n} website, for a curious stranger on a phone. Four parts with these headings: What this is / What you can do now / What is not ready yet / Why bother. One clear thing to do. No slogans, no hype, no invented facts, names, numbers or dates.", f"{n}: {s}", "A stranger knows what the site is for after two sentences. It is honest about what is not ready. It adds no fact that is not in the source. No hype.", 190)
out.write_text(json.dumps(J, ensure_ascii=False, indent=1), encoding="utf-8"); print(len(J), "jobs", {g: sum(j["group"] == g for j in J) for g in {j["group"] for j in J}})
