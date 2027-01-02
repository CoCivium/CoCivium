# Software without a body (R0)

[![A small map of this page's place in our library. It stands near: Everything, finished and unfinished; Our guesses, written down first; CoOrbWare+ Beyond CoSoftware; CoSubstrateField+ / CoHardware+ / CoSoftware+.](img/sky/SOFTWARE_WITHOUT_A_BODY_R0.svg)](https://cocivium.github.io/CoAcademy/comap/#docs/Concepts/SOFTWARE_WITHOUT_A_BODY_R0.md)

*2 January 2027. CoSteward{rick}, half asleep at 00:27: aren't CoSoftware and CoOrbWare only flavours of software, since it all has to run on today's chips? And what would be more than that? Worked out, tested and drafted by several AIs, among them FU's own. It builds on [CoOrbWare beyond CoSoftware](../Architecture/COORBWARE_BEYOND_COSOFTWARE_R0_20261024.md) and [The substrate field](../Architecture/COSUBSTRATE_FIELD_R0.md), from October.*

**The short of it: yes, on today's chips they're all flavours of software. Even a quantum computer can't work out anything that a patient person with enough paper couldn't. What can change is the price of an answer, and what's left when the machine is thrown away. We tried the second one last night. The program turned out to be the part that you can lose.**

## Is it all just software?

There's an old idea that nobody has broken yet, from Church and Turing: whatever one computer can work out, any other can too, given time and memory. [Quantum computers don't break it](https://arxiv.org/pdf/1102.1612). They're only far cheaper for some questions.

So a new name doesn't make a new power. Here's what we'd keep of the three:

| | What it is | If the machine dies |
|---|---|---|
| **Software** | The code | You hope that somebody has a copy |
| **CoSoftware** | Code made when it's needed, and thrown away after | You make it again |
| **CoOrbWare** | What has to stay true, whoever or whatever carries it out | Nothing is lost. It finds another body |

By that measure nobody has CoOrbWare yet, and that includes us. But it can be tested.

## One sum, five bodies

We took the smallest job that there is, adding two numbers up to 15, and gave it five different bodies. All of them ran on an ordinary computer. The last three only pretend to be other machines.

| The body | Right, of 256 | What's odd about it |
|---|---|---|
| Ones and zeros | 256 | It forgets. Of every 8 bits that go in, **3.3 can't be got back** from the answer |
| Threes (minus one, nought, one) | 256 | No separate sign for negative numbers. [Moscow built such a computer in 1958](https://en.wikipedia.org/wiki/Setun) |
| Steps that can be undone | 256 | It forgets **nothing**. Run the same steps from last to first, and it subtracts |
| Leaning coins | 256 | It tosses coins that lean on each other until they settle. **Give it only the answer, 9, and it finds all ten pairs that make 9** |
| Quantum (pretend) | | It makes all 256 sums at once. But look, and you get one of them, by chance |

**Nobody told the coins how to go backwards.** There's no "first this, then that" in them, only what has to fit with what. That's close to what rick has been saying about relations. It isn't ours: [Camsari and others at Purdue](https://arxiv.org/abs/1610.00377) showed it in 2017, for adding and even for finding factors.

Run it: `python fu/bodies/five_bodies.py`. It takes some ten seconds.

## Throw the program away, every time

Then the real test. We wrote down six small jobs in plain words, such as *split a bill fairly, to the cent*. Three small AIs at home wrote a program for each, from the words alone. Then again, and again, in two computer languages: 450 programs in all. None of them was kept. Each was tried on cases that we already knew the answers to.

| Programs that got all five unseen cases right | |
|---|---|
| Python, from words only | **97%** of 90 |
| JavaScript, from the same words | **57%** of 90 |
| JavaScript, when we'd changed two words | **91%** of 90 |

**The two words.** We'd asked for code that "keeps this *promise*". In JavaScript, a Promise is a technical thing, for answers that come later. One of the AIs took us at our word, and built it. And we'd called one list `new`, which that language doesn't allow as a name. The words were fine. They only meant something else in the other body.

**What we'd never said.** Then we asked the good programs, those that had passed everything, about 18 odd cases that our words don't cover.

- In 10 of the 18 they all agreed. **Nobody had decided that, and nobody was asked.** For instance, all of them took *Tea* and *tea* for two different words.
- In 8 they didn't. Split a *debt* of 10 cents between three people, and 29 programs said 3, 3 and 4. **23 programs said 4, 4 and 4,** and two cents came out of nowhere. Two stopped with an error. All 54 had passed every test.

That programs which disagree show you the holes in what you asked is [known](https://arxiv.org/pdf/2310.10996), and good. The quiet holes are worse, where they all agree and nobody tells you that there was a question.

## So what stays?

**The words, the cases with known answers, and somebody who can be asked.** With those three, the program may die every night. Without them, a perfect copy of the program is only a body.

Four words for it. They may turn out useful, or not.

| | Plainly |
|---|---|
| **CoPromise** | What has to stay true: the words, and the cases with known answers |
| **CoBody** | Whatever carries it out today: code, a chip, an AI, a person with a pencil |
| **CoRegrow** | Throw the body away and grow another from the promise, on purpose, to see what was missing |
| **CoSilence** | What the promise doesn't say. The loud kind, where bodies disagree, and the quiet kind, where they all agree and nobody was asked |

*(CoSilence was already in [our atlas](../coterms/COTERM_ATLAS_R1.md), as a bare name. After last night, perhaps CoPromise should have another name in JavaScript.)*

## What FU should do about it

1. **Write the promise down beside each part of FU:** ten lines of words, and ten cases. Most of our tests could become that.
2. **Once a week, regrow one small part** from its promise alone, in a safe corner, and compare. Never swap it in by itself. *First: the part that decides when a reminder may come again.*
3. **Anything that matters gets two bodies** that don't come from the same place. Where they differ, a person is asked.
4. **Collect the silences.** Each one is a question for somebody, in plain words, such as: *is a debt split like a bill?*
5. **When a new kind of machine comes, bring it a promise and not a program.** Then nothing has to be translated.
6. **AI-written programs run walled in.** Ours had no network, no files, and five seconds.

## Which machines might come

As we found them on 2 January 2027. What a company says about itself is marked so.

| | Where it stands | What FU would notice |
|---|---|---|
| **Coin chips** (p-bits) | Extropic [says](https://extropic.ai/writing/from-one-to-one-billion/) that its Z1 has 269,000 of them on less than a watt. [No measurements of the chip were published with that](https://knowm.ai/blog/beyond-von-neumann-eight-contenders/) | Questions with many answers that must all fit, such as timetables |
| **Chips that hand back their energy** (undoable steps) | A test chip of Vaire's [gave back more than its helper circuit used](https://reversibility.org/programming/news/vaire-second-chip-2026/). It isn't a processor yet | Cheaper electricity, in the end. Nothing else |
| **Quantum** | IBM and Chicago [ran 70 protected qubits](https://newsroom.ibm.com/2026-07-30-ibm-and-the-university-of-chicago-demonstrate-quantum-advantage,-establishing-trusted-quantum-computation-on-logical-circuits) in July 2026 on a problem that they say ordinary computers can't do | New locks for old secrets. Chemistry. Not a faster FU |
| **Chips that work in short sparks, like nerves** | [On sale for small sensors](https://www.jonpeddie.com/news/neuromorphic-the-other-ai-processor/) | A wall that listens on almost no power |
| **Light in place of electricity** | In laboratories. [Memory is the hard part](https://www.degruyterbrill.com/document/doi/10.1515/nanoph-2025-0217/html) | Nothing soon |
| **Living nerve cells on a chip** | [For sale, and by the week](https://spectrum.ieee.org/biological-computer-for-sale). Some 800,000 human cells | **We wouldn't touch it** before somebody can say whether it feels anything |

**How to be ready without guessing which one wins:** keep promises apart from programs, keep both in plain files at home, and try each new machine first with the sum above. If it can add, run it backwards. If it can't be asked what it doesn't know, don't give it anything that matters.

## Hypotheses, and what would sink them

**H1 [HYP].** For small jobs, words and ten cases are enough to grow the program again on any PC with a home AI. *How sure: 75%.* *Against it:* 20 real parts of FU, and fewer than 15 grow back.
**H2 [HYP].** The quiet silences do more harm than the loud ones. *How sure: 65%.* *Against it:* a year of FU's mistakes, where most come from cases on which two bodies had differed.
**H3 [HYP].** By 2037, most small programs are made for one use and thrown away. *How sure: 60%.* *Against it:* people still install and keep most of what they use.

## A night in 2041

*A story from here. Nobody knows.*

The box under the stairs died at ten past three, in the middle of a sentence. It was twelve years old, and it had been warm until the end.

Mira found it in the morning. She didn't cry, though she'd thought that she might. She took the tin from the shelf, the one with the biscuits painted on it, and there was the notebook: some forty pages in her father's writing, and then in hers. *Never wake the baby for the post. If the two of you disagree about money, ask. Tea and tea are the same.*

The new machine was made of something that she couldn't have named. It hummed when it was sure, and went quiet when it wasn't. She read to it for most of an hour.

"There's one thing that you haven't said," it told her at the end. "On page nine, somebody has written what to do when somebody is sad, and what to do when it's late. Nobody's written what to do when it's both."

She looked at page nine for a while.

"No," she said. "He always just did it."

"Would you like to tell me how?"

So she did, and it wrote that down too, under the rest, in the place where there'd always been room.

## What if?

*Serious readers can stop here.*

1. What if a family is a promise that changes its bodies?
2. What if faiths, laws and recipes have been CoOrbWare all along, and software is only now catching up?
3. What if the best test of a promise is to hand it to a stranger, and see what they ask?
4. What if a machine that runs backwards could show us which questions have our answers?
5. What if the thing to fear isn't a machine that disagrees with us, but a thousand that quietly agree?

**Which promise in your house has nobody ever written down?**
