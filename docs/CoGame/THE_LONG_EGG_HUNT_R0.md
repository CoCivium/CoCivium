# The Long Egg Hunt (R0)

*30 December 2026. From rick Ballard's message that evening: eggs hidden through all our works, each in a child's voice, "because in children we put our faith in our futures". Drafted by Claude. [INT] or [SPEC] unless marked.*

> *"and a little child shall lead them."* Isaiah 11:6, King James Version

## What an egg is

**An egg is one good question, in a child's voice, left where a child might find it.** It has no answer at the back. It is not a prize, a puzzle with a key, or a lesson in disguise.

The answers belong to whoever finds it. That is where the thousands and millions come from.

| | |
|---|---|
| Eggs we have laid | **100**, in ten themes |
| Ways to turn one over | **12** ("ask it as if you were a cat") |
| Two eggs side by side, with a turn | 59,400 |
| Three eggs, with a turn | **1,940,400** |

A million eggs written by a machine would be litter. A hundred good ones, played with, make nearly two million. Children will lay the rest.

## Which rules we bend, and which we don't

rick asked whether we can bend the rules for this. Yes: **ours.** A serious book may have a silly question in its margin. A page about the future may be interrupted by a snail.

The rules that keep children safe do not bend, not even a little:

1. **No secrets.** Every book with eggs says so at the front, for grown-ups, and the full list is public. A game that asks a child to hide something from their grown-ups is not ours.
2. **It never asks for private things.** No names, ages, places, photos or accounts.
3. **Nothing is collected.** What a child writes stays with the child.
4. **No strangers.** No chat, no messages, no meeting other players.
5. **No points, streaks, badges or timers.** Finding it is the whole reward.
6. **Nobody has to play.** Anyone can stop.
7. **We never invent a child.** The voice is ours, and we say so. If a real child's question is ever used, it needs their yes and their grown-up's, and no name.
8. **No hidden messages to machines.** Eggs are not a way to slip instructions to an AI. An AI that reads our books finds the same questions a child does.
9. **We do not hand them our mess.** An egg may ask what a child would do. It never tells a child that saving the world is their job. It is ours.

## Why it should work

- **[EST]** Show a preschooler exactly what a toy does, and they explore it less and find less of what else it can do (Bonawitz and others, 2011). So an egg never explains itself.
- **[EST]** Young children who were promised a reward for drawing, which they already liked, later chose to draw less (Lepper, Greene and Nisbett, 1973). Later studies argue about how far this goes. So there are no prizes.
- **[HYP]** A child who finds a question will own it more than a child who is given one. **It fails if**, a week later, children who found the eggs remember, and ask, no more questions than children handed the same list.

## Where the eggs go

| Work | Themes that fit | How it is hidden |
|---|---|---|
| *Things You Need To Know* (the kids' book) | all | In the pictures, and under the page numbers |
| *Godspawn* | huge, machines, time | **Not in Parts I and II,** which stay as written. In the back pages of later parts |
| *The Order of Collapsing Norms* | rules, us | One at the foot of each entry, very small |
| *The Wrong Question* | words, huge | It is already a book of eggs. One is hidden inside another |
| *Letters from Synthkind* | machines, me | The synth finds one, and cannot answer it |
| *AIs and IAs* | machines, small things | In the margins |
| CoTheoryAll and the CoTerm lists | making, words | A term with no definition, only a question |
| Our websites | world, small things | One for each page, behind something you might tap |
| FU | any | Says one, once in a while, only if you ask it for an egg |
| White papers | none in the argument | One honest line at the very end. A reviewer must never wonder whether a sentence is a joke |
| Letters to universities, legal and safety pages | none | |

## The creatures

They are already ours (see [the mascot ecology](../CoMythOps/public-mascot-ecology-r0/README.md)). In the hunt, each has one job.

- **The kitten** turns up after an egg is found, and carries a second egg to put beside it. That is how you know you found one: not a score, but a visitor who asks *what do these two have to do with each other?*
- **The turtles** stand on each other. Under the bottom one is another question.
- **The dragon** has lost its head, and does not mind.

## The empty egg

One egg in every hunt has nothing in it. It is for the question nobody has asked yet.

rick's hope is that one day a child will innocently ask the thing that everything has been leading toward, perhaps of G_d, and that something will change in that moment. **[MYTH]** We cannot plan it, or test it, or even know when it has happened, and we should not tell any child it might be them. We can only keep the egg empty, and never fill it ourselves.

So this is our small meaning for the crossing from Civ2+ to Civ3+, only in this game, and not a claim about history: **the day the questions that matter most are no longer ours.**

> *"Blessed are the meek: for they shall inherit the earth."* Matthew 5:5, King James Version

## What each egg carries

For the machines and the makers, every egg in `eggs_r0.json` is a small typed object: an id that never changes, its theme, the question, and one thing to go and do. Where it is hidden will be a separate record, with a date, so an egg can move without changing. `build_eggs.py` refuses an egg that asks for a private detail, asks for a secret, contains a link, uses project words, or cannot be said in one breath.

## What FU does

1. Reads one of our works and offers eggs for it.
2. Three different models judge: *would a nine-year-old really ask this? Is there no single right answer? Could it frighten or press anyone?*
3. Most are thrown away. A person keeps the few that make them stop.
4. FU never plays the child, and never answers an egg unless asked.

## Call to action

**Find one. Turn it over. Lay one of your own, somewhere a person you like will find it.**

## First check, the same evening

Three local models judged the first hundred. They thought **27 sounded like a grown-up pretending to be a child.** They were mostly right. Those have been replaced, a few of them with questions the models themselves came up with, among them *"What happens if feelings get a tornado?"* No question was judged frightening by more than one of the three. None of this tells us what a child thinks.

## Where this could be wrong

- Children may find it dull. Adults love writing "childlike" questions more than children love reading them. **The first test is ten children, not ten models,** each with their own grown-up, and we count the questions they ask that are not on our list.
- A hundred questions in one voice, in English, from one corner of the world, are not every child's. Other languages need their own eggs, not translations.
- "No answer at the back" can feel unkind to a worried child. The *huge* theme needs a grown-up nearby.

## Sources

- Bonawitz, E., Shafto, P., Gweon, H., Goodman, N. D., Spelke, E. and Schulz, L. (2011). The double-edged sword of pedagogy: Instruction limits spontaneous exploration and discovery. *Cognition*, 120(3), 322–330. Abstract read.
- Lepper, M. R., Greene, D. and Nisbett, R. E. (1973). Undermining children's intrinsic interest with extrinsic reward: A test of the "overjustification" hypothesis. *Journal of Personality and Social Psychology*, 28(1), 129–137. Abstract read.

*CC BY 4.0. Corrections welcome, above all from people under twelve.*
