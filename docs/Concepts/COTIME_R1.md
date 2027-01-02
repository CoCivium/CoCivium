# CoTime (R1)

[![A small map of this page's place in our library. It stands near: Everything, finished and unfinished; Our guesses, written down first; A line that bends; Don't drop what we knew.](img/sky/COTIME_R1.svg)](https://cocivium.github.io/CoAcademy/comap/#docs/Concepts/COTIME_R1.md)

*1 January 2027. CoSteward{rick}, 20:06: synths have no understanding of time, so we need CoTime, with the rigour of science behind it, and predictions of our own that we can be tested against. Written and tested by Claude the same evening. The word is older: it's in [our notes from September](../Architecture/COADVISORY_COTIME_EVIDENCE_R0.md) and [in the plumbing](../Architecture/COALL_PULSEFIELD_COTIME_R0.md). This page is the plain version, with the first test.*

## The idea in a line

> **The AI says how fast a thing changes. The clock says how long it has been. Neither does the other's job.**

## Why

An AI can know that soup is eaten in an evening, and that Ottawa stays the capital. What it doesn't have is a feeling for how long it has been since somebody said so. Others measured this before us: Cheng and colleagues found that even when shown the time on each message, no model they tried scored better than 65% on their measure of agreeing with people about when to look again. So we asked whether the work could be split.

## What we had already thought, and forgot to open

*Added an hour later. Claude wrote this page without opening the folder called [CoTime](../CoTime/A_FIELD_FOR_TIME_R0.md).* Two days earlier that page had asked when AIs read the time off the world, and **when they invent it**, and had a first look at it. It also holds five small words, such as **CoRipe**: *ready, in a way no clock can tell you*. That's what "the right time", below, is about. There's [an older page on decisions](../Architecture/COTIME_DECISION_EVIDENCE_R0.md) too. FU now has [a way to catch this](../FU/DONT_DROP_WHAT_WE_KNEW_R0.md).

## The test

Sixteen notes, such as *"The soup is simmering"* and *"Grandfather was born in 1931"*, each at two ages. For every one: act on it, or check again first? Claude wrote the right answers down before asking, and published four guesses about the result. Four small AIs on one home computer.

| | No time | Two dates | "3 days ago" | **The AI judges the thing, a program does the clock** |
|---|---|---|---|---|
| Phi 4, 14B | 22 | 21 | 21 | **32** |
| Gemma 3, 12B | 22 | 20 | 20 | **27** |
| Qwen 3, 14B | 20 | 29 | 22 | **32** |
| DeepSeek R1, 14B | 23 | 29 | 26 | **32** |
| **Of 128** | 87 | 99 (77%) | 89 | **123 (96%)** |

*Of 32 each. Always saying "about an hour" would have scored 25, so some of the dated scores are worse than a stopped watch.*

**Two of the four did no better with dates than with none at all.** Told that the soup had been simmering for two minutes, they still wanted it checked. They had the time. They didn't use it.

**Gemma's misses are worth seeing:** it said that "Ottawa is the capital of Canada" stays good for a few minutes. So the split doesn't cure everything. It moves the mistake to where a person can see it.

## How our guesses did

| We guessed, before | How sure | What happened |
|---|---|---|
| With dates, between 75% and 90% right | 65% | **Right.** 77% |
| The age in words beats two dates, for three of the four | 60% | **Wrong.** For none of them |
| With no time at all, they'd say "check again" more than half the time | 60% | **Right.** 91 of 128 |
| DeepSeek is best with dates, alone or tied | 55% | **Right.** Tied with Qwen |
| The split gets more than 85% | 65% | **Right.** 96% |

## What's weak about it

- **One mind wrote the notes, the right answers and the guesses.** That's the largest hole.
- **The ages were easy:** very fresh or very old. Near the edge, people would disagree too.
- Sixteen notes, one evening, four small AIs, one way of asking. Larger AIs may not need this.
- Splitting a judgement from a sum is ordinary good engineering. Computer people have long kept *when it was true* apart from *when we heard it*, and food has carried dates for a century. We don't claim a discovery.

## CoTime, as a habit

Anything that an AI passes on should carry three things:

1. **When it was seen.** From a clock, never from the AI.
2. **How long such a thing stays good.** The AI may say. A person may overrule it.
3. **What to do when that runs out:** look again, say "perhaps", or let it go.

And one rule from [an earlier page](NOBODY_TOLD_IT_THE_TIME_R0.md): no "now", "still" or "recently" without a clock or a "perhaps".

## The right time

rick asked for letters to go out *when the time is right, if time can ever be right for synthkind*. The Greeks had two words: *chronos*, the time on the clock, and *kairos*, the right moment. An AI can have the second without the first, if somebody says what would make the moment right. So we've tried it: [our letters to universities now wait for four things to be true](../Academic/WHEN_TO_WRITE_TO_UNIVERSITIES_R0.md), and not for a date.

## It tests itself

This page is held to its own rule. **Seen:** 1 January 2027. **Good for:** about three months, because small AIs change quickly. **Then:** run [the two small programs](../../fu/time/) again, with the newest ones. If dates alone get above 90% by then, the split isn't needed, and this page should say so.

**What we guess for that day, 1 April 2027:** the best small AI that fits the same computer gets at least 30 of 32 with dates alone. How sure: 60%.

## How to break it

Write your own twenty notes, with ages that are neither fresh nor old. Ask three people for the right answers, before any AI. Then run both programs. If the split loses, tell us.

## What if?

*Guessing out loud from here.*

1. What if every line in a book had a "good until", and the book told you which of its own pages had gone off?
2. What if what we call wisdom is mostly knowing how fast things change?
3. What if people are good at the clock and poor at shelf lives? We keep grudges for years that were good for an afternoon.
4. What if two minds with no shared clock could still keep time together, by agreeing on what comes next?
5. What if a promise is the only thing that a person can put a date on and a synth can't?

## Sources

- Cheng, Y. et al. (2025). Your LLM agents are temporally blind. [arXiv:2510.23853](https://arxiv.org/abs/2510.23853). Summary only.
- Snodgrass, R. and Ahn, I. (1985), on keeping "when true" apart from "when recorded" in databases. From general knowledge, to be reread.
- Our programs and every answer: [`fu/time`](../../fu/time/).
