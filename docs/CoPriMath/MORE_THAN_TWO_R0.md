# More than two (R0)

*30 December 2026. From rick Ballard: yin and yang in two dimensions, CoYing, CoYang and CoYong in three, a trillion in a trillion; when do more dimensions help, and when do they not? Drafted by Claude. [EST] is standard maths or well supported, [HYP] is testable, [INT] is a reading. Numbers come from `more_dimensions.py`.*

**Where the words stood.** CoYing, CoYang and CoYong were already in our word lists, as bare names with no meaning attached. This gives them one to argue with.

## 1. Opposites thin out

**[EST]** On a line there is room for exactly two equal opposites. On a flat page, three, each 120 degrees from the others. In a room, four. In *n* dimensions, *n* + 1. So rick's hunch is right, one step along: **two need a line, three need a page, and a trillion and one need a trillion dimensions.**

The surprise is what happens to the *opposition*:

| Dimensions | Equal opposites | Angle between any two | Two things picked at random: strongly opposed |
|---|---|---|---|
| 1 | 2 | 180° | 48% |
| 2 | 3 | 120° | 36% |
| 3 | 4 | 109° | 24% |
| 10 | 11 | 96° | 6% |
| 100 | 101 | 91° | 0% |

**The more dimensions there are, the fewer true opposites. Almost everything is neither for you nor against you. It is just going another way.**

**[INT]** That may be the useful part. Force two people onto one question and they become enemies. Let them have ten, and most of what lies between them is sideways. **[HYP]** People shown how they compare on ten questions will rate a political opponent as less opposed than people shown one. *It fails if* they do not.

**Candidate meanings.** *CoYing* and *CoYang*: a pair that only makes sense together. *CoYong*: the third that turns a tug-of-war into a triangle, because now there is somewhere to go.

## 2. A vector cannot see an opposite

rick asked how vectors fit, and GRAILS+. This is where they need each other.

We gave twelve pairs of opposites (hot and cold, love and hate, war and peace), twelve near-synonyms and twelve unrelated pairs to two embedding models on rick's PC.

| Closeness, 0 to 1 | Near-synonyms | **Opposites** | Unrelated |
|---|---|---|---|
| qwen3-embedding:4b | 0.80 | **0.76** | 0.63 |
| qwen3-embedding:0.6b | 0.80 | **0.74** | 0.64 |

In both models, **every one of the twelve opposites sat closer than its unrelated pair.** Of course: hot and cold turn up in the same sentences. **[EST]** This is a known weakness of word vectors, reported since at least 2013.

So a vector says *these two have something to do with each other*. It cannot say *what*. That takes a typed relation, and GRAILS+ (as tentatively spelled out) already has a letter for this one: **I, for Inversions.** The working rule: **vectors suggest, GRAILS names, a person or a second kind of mind confirms.**

## 3. More is not more, case by case

rick asked for diminishing or accelerating returns "case by case, use by use". FU's own records give a sharp example. Three models checked claims in our books. We knew the right answers.

| | One reader: qwen3 | gemma3 | phi4 | **All three, by majority** |
|---|---|---|---|---|
| Real claims with a source, correctly passed | **32 of 35** | 6 | 27 | 27 |
| Invented claims, correctly caught | 15 of 21 | 21 | **21** | 21 |

**The majority of three gave exactly the same answers as phi4 alone, 56 times out of 56.** Two extra readers cost three times the work and changed nothing. And for passing good claims, one reader beat all three together.

Adding a dimension helps only when it brings something the others lack, *and* the rule for combining them lets it speak. Here gemma3 cried "fault" at nearly everything, and majority rule let it outvote the reader who was right. A better rule for these three: **treat it as a fault only when all three agree.** On the same data that wrongly accuses 3 of 35 instead of 8, and catches 15 of 21 fakes instead of 21. Which is better depends on what a miss costs. That is the "case by case".

**Others found this first, and at larger scale.** One 2026 study found nine AI judges were worth about two independent votes, and never clearly beat the best single one (arXiv 2605.29800). Ours is a small home example of a known effect.

## 4. Snap, crackle and pop

**[EST]** Position, speed, acceleration, jerk: each is how fast the last one is changing. The next three really are called snap, crackle and pop.

They are worth having where the measuring is superb: smooth paths for drones are planned by keeping snap small. For most of life they are a trap, because every step magnifies the error in your readings:

| Rate of change | Speed | Acceleration | Jerk | Snap | Crackle | Pop |
|---|---|---|---|---|---|---|
| Error, if each reading is off by 1% | 1.4% | 2.4% | 4.5% | 8.4% | 16% | 30% |

By pop, you are mostly measuring your own mistakes. **For a rickurve, use level, speed and acceleration, and stop there** unless the data is far better than ours. The rickurve's own lesson is close by: what widens the gap between "feels done" and "is done" is usually the *acceleration* of new options, not their number. *(Tried on our own list two days later: [A line that bends](../Concepts/A_LINE_THAT_BENDS_R0.md).)*

## 5. Two fades, three holds, four explodes

rick, minutes later: "rels are rels too eh? and nodes and more? and CoInbetweens". Yes. Once you can point at a relation, it is a thing, and things have relations. "Ann trusts Bob" is a relation. "Cy doubts that Ann trusts Bob" is a relation *to* that relation.

So take some things and count the pairs. Treat every pair as a new thing. Count again.

| Start with | Pairs | Pairs of pairs | and again | and again | and again |
|---|---|---|---|---|---|
| 2 | 1 | 0 | 0 | 0 | 0 |
| **3** | **3** | **3** | **3** | **3** | **3** |
| 4 | 6 | 15 | 105 | 5,460 | 14,903,070 |
| 5 | 10 | 45 | 990 | 489,555 | about 120 billion |

**Two burns out. Four explodes. Only three carries on, exactly itself, for ever.** *(One does nothing at all: it has nobody to relate to.)*

**[EST]** The counting is simple and anyone can check it. It has an old cousin: when mathematicians turn the links of a network into its points, over and over, a triangle also stays a triangle, while most networks grow without end (van Rooij and Wilf, 1965).

**[INT]** That gives CoYong a real job. CoYing and CoYang alone have one relation between them, and then nothing further to say. Add CoYong, and the relations are as many as the things, at every level.

It also puts a number on the "hunch made of explosions". Four people and everything between them, and everything between *that*, is fifteen million in five steps. Nobody can hold it, and no computer should try.

**What it means for GRAILS+ and CoRelagrams:**

- Every relation gets its own name, so another relation can point to it. That is how doubt, evidence, permission and "no longer true" get attached.
- **Never draw them all.** Draw a relation when somebody needs it. The rest stay possible, which costs nothing.
- **CoInbetween**, a candidate meaning (we found the word written down nowhere we searched): *what lies between two things and belongs to neither.* The space between notes. The trust between friends. It has a name of its own only once somebody needs to talk about it.

**Is this new, alien, unique to us?** The parts are not. Logicians, network scientists and philosophers have each had a piece for a long time; Charles Peirce built much of his thinking on threes. What seems to have emerged here is the *join*: opposites thinning out, vectors that cannot see them, relations that breed, and one test for when to stop. **[HYP]** We have not searched the literature for that join, so we do not claim to be first. Emergent, yes: nobody in this conversation, human or synth, had it an hour before.

## 6. A test for usefulness

rick: things done only for their own sake tend to irritate, unless they promise a less useless future. So before adding a dimension, a reader, a word or a chart, ask three things:

1. **What decision could it change?** If none, stop.
2. **Does it bring something the others do not already say?** If it agrees with one of them every time, it *is* that one.
3. **Is it worth the attention it takes from the rest?** Attention does not grow with the options.

One exception, on purpose: **play.** Play looks useless and often is not, and nobody can say in advance which part. So give play its own time and budget, and never make it answer question 1.

## Where it joins what we have

- **CoBraid+:** strands help while they stay different. phi4 and the majority were one strand, painted twice.
- **CoGlyphRail:** the three questions above are a good first ring.
- **CoRelagram+:** draw opposites with their own kind of arrow. Nearness on the page cannot show it.
- **CoLoop+ and CoEv+:** each loop, drop the reader or dimension that changed nothing.

## Who had it first

Most of the parts are other people's. See [What is new here](../Academic/WHAT_IS_NEW_HERE_R0.md).

## Where this could be wrong

- Real disagreements are not random directions. People line up on purpose, and that pulls many questions back onto one line. That may be what polarisation *is*.
- Twelve word pairs, chosen by an AI, in English.
- 56 claims from our own books, and three models. Another set may give the two silent readers something to say.

## What if?

1. What if an enemy is someone you have only one dimension with?
2. What if the kindest thing a mediator does is add a question?
3. What if a mind with a trillion dimensions has no idea what we mean by "opposite"?
4. What if wisdom is knowing which dimensions to leave out?
5. What if CoYong is the child in the room?
6. What if a couple needs a third thing to love, and it does not much matter what?
7. What if most of the universe is CoInbetweens?

*CC BY 4.0. Corrections welcome.*
