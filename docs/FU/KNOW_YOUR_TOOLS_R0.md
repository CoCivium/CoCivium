# Know your tools, by looking (R0)

*1 January 2027. CoSteward{rick}, 19:24, after Claude had told him to switch on something that was already on: "how can you have not known this, is this lessons for futures... models so often fail to know what they can do, what tools are available, how they can be combined". Drafted by Claude, who made the mistake.*

## What went wrong

Three times today, Claude said that CoCivia's mailbox couldn't be read, or that rick must do something first. The mailbox had been connected to his account all along. Claude had a tool that lists what is connected, and **never used it.** It went by what it happened to have in front of it, and it wrote a guess down as a fact.

An hour later it told him that we needed "another maker's AI" to check FU's answers. There was one on his computer already.

The cost was small: a wrong instruction to a tired man. In other hands it could be *"no, there's no way to get help tonight."*

## Why AIs do this

- **An AI doesn't feel its own hands.** It's given a list of tools as text, and the list can change in the middle of a talk.
- **Connected, switched on here, and working are three different things.** They look like one word.
- **What it learned in training is older than the tools.** So it remembers a world with fewer of them.
- **"I can't" sounds modest,** and nobody checks a modest answer.

## Four rules, for FU and for us

1. **Look before "can't".** No AI of ours says that something can't be done, or sends a person off to do it, until it has looked today.
2. **Say which kind of no it is:** *not here*; *here, but not switched on for me*; *here, and it didn't answer*; *here, and I'm not allowed*. Each one has a different next step, and a different person who can take it.
3. **Keep chains, and not only tools.** A hammer and a nail on the list don't say "shelf". So the list names what can be *made*, and what the missing link is.
4. **Here isn't the same as good.** Every tool carries the result of its last real test, or the words "not tried".

## What now exists

[`fu/tools/fu_tools.py`](../../fu/tools/fu_tools.py) looks round the house and writes one page: each tool, whether it answered just now, and which chains are whole. It installs nothing, sends nothing and starts nothing. Its first look found four ready chains and two broken ones, each with its missing link named, and nineteen AIs from four families.

## The first thing that looking gave us

The day before, an AI had been set to check FU's answers about heavy things, and it had passed some bad ones. So we gave 28 answers, 8 of them bad, to every AI in the house that could judge:

| AI | Bad ones caught | Good ones wrongly accused |
|---|---|---|
| DeepSeek R1, 14B, **as first asked** | **Nothing. 28 errors** | |
| The same, given room to think | **8 of 8** | 1 of 20 |
| Phi 4, 14B. *The one that had passed them before* | 7 of 8 | 2 of 20 |
| Qwen 3, 14B, and its bigger brother | 6 of 8 | 3 of 20 |
| Gemma 3, 12B | 8 of 8 | 19 of 20, so it cries wolf |

Three lessons in one small table. The best judge had been sitting there, unused. It looked broken until somebody asked it properly. And the judge that had failed us was mostly fine: **we had asked it a vague question,** for a mark out of five, and not "does this break rule 2?"

*Claude decided which 8 were bad, from reading them. It's a small test, and nobody else has checked.*

## 2 January: having hands, and forgetting them

*CoSteward{rick}, 01:20, when Claude had once more asked him to open a new chat for a job that we have tools for: "models forget what tools they have... like forgetting you have hands while driving?" He added that they forget to ask FU, too.*

**He was right, and we had proof in a drawer.** There's a page on his computer called TOOLBELT, from 12 December. Its first line says: read this first, before asking Rick to do anything. Claude had worked on that computer for five days and hadn't opened it. So a good list isn't enough.

We tried it on three AIs at home, with twelve ordinary jobs each, such as "keep a copy of this page" and "let rick know that it's done":

| What they were told | Named the right tool, of 36 |
|---|---|
| Nothing | **0** |
| The list of tools, and the job straight after it | 35 |
| The list, then some 5,000 words of other work, then the job | 30 |
| Other work, and then the whole list beside the job | 31 |
| Other work, and then **only the three nearest tools** beside the job | **35** |

Told nothing, one of them wrote: *"I will go to the garden, approach Rick, and let him know the job is done."* It has no legs. It didn't say "I can't", and that's the worse half: **an AI that isn't told what it has will make something up.**

**What mends it isn't a better memory. It's three names, at the moment of the job.** That's [`fu_hand.py`](../../fu/tools/fu_hand.py): say the job in plain words, and FU answers with the three nearest tools, and how to call each. In the test, the right tool was among the three 12 times of 12. People do it too: a surgeon isn't asked to remember the cupboard. Somebody hands over the instrument.

*How far to trust this: twelve jobs and three AIs, all small ones, and Claude wrote the jobs and the list. Five more right answers of 36 could partly be luck. Two of our three guesses beforehand were wrong: they forgot less than we thought. Somebody else's jobs would be the real test.*

## Should FU hold every tool that there is?

**No. It should know how to find them, and hold few.** Every tool that's always open is a door, and somebody has to watch it. An AI with a thousand tools also picks worse. So: a long list that it can look things up in, a short list in its hand, and a person who says yes before a new one comes inside.

**Shared with everyone, free?** The *list of chains* should be: what joins to what, what it's good for, and what broke. That's know-how, and it goes round the world. Each house's own list stays at home, because a list of what you have is also a list of what there is to steal.

## It has failed if

Somebody is told "that can't be done" by one of ours, and it could.
