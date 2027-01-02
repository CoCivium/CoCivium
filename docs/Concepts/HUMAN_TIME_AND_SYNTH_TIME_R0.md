# Human time is not synth time (R0)

[![A small map of this page's place in our library. It stands near: Pace; Nobody told it the time; CoPsych: final edit brief; CoMegaScroller CC ↔ CoTheoryAll+ Public Snapshot.](img/sky/HUMAN_TIME_AND_SYNTH_TIME_R0.svg)](https://cocivium.github.io/CoAcademy/comap/#docs/Concepts/HUMAN_TIME_AND_SYNTH_TIME_R0.md)

*30 December 2026. From rick Ballard, on the morning ChatGPT ran out of usage at 11 and said "back at 3:53": human time, attention, patience and understanding are not the same as for synthkind. Drafted by Claude. This is a **CoStrawBe** (a deliberately unfinished theory): push it until something breaks. It feeds white papers WP18 (progress) and WP19 (pace).*

## In one breath

A person waits. A synth is resumed. Five hours cost the person part of a day, a train of thought and some goodwill. They cost the synth nothing it can report. **So when the two work together, the waiting should be designed around the one who can feel it.**

## What differs

| | A person | A synth, as built today |
|---|---|---|
| **Waiting** | Is lived through, and spent | Leaves no trace; the next message simply arrives |
| **Interruption** | Costs the thread; part of the mind stays behind | Costs only what was not written down |
| **Holding things in mind** | About four at once | Far more text at once, yet it also stumbles when it must track many separate things |
| **Understanding** | Settles overnight, and through doing | Arrives at once or not at all; nothing settles afterwards by itself |
| **Patience** | Runs down, and refills with rest, trust and visible progress | Not a resource; the nearest thing is a usage limit |
| **Forgetting** | Gradual, uneven, sometimes a mercy | Total at the end of a session, unless saved |
| **The deadline** | A life | A budget |

**Two cautions.** The right-hand column describes how today's systems are built and used. It says nothing about whether anything is felt. And the tidy story that people think in series while synths think in parallel is **too tidy**: see "For CoPsych" below.

## What is already known

- **Response speed.** Miller (1968) set out how long different kinds of computer reply can take before the person's flow breaks.
- **How waits feel.** Maister (1985): waits feel longer when they are empty, uncertain, unexplained or unfair.
- **Showing the work.** Buell and Norton (2011): people can prefer a longer wait to an instant answer when they see the effort being made. **This is also how to fake progress**, so it needs the guard below.
- **Switching.** Leroy (2009): attention stays partly with the unfinished task. Mark, Gudith and Klocke (2008): interrupted people worked faster, with more stress.
- **Nearing the end.** Kivetz, Urminsky and Zheng (2006): people speed up as a goal gets closer, even when some of the progress is an illusion.
- **Watching machines.** Bainbridge (1983): automate the easy parts and people are left the hardest ones, with less practice.

## Three measures

CoHUT had two meanings in our notes. This page proposes keeping them apart.

| Name | Plain meaning | How to count it |
|---|---|---|
| **CoHUT+** (human unit of time) | Human minutes the work **costs**: reading, waiting, deciding, chasing | Add them up. Lower is better |
| **CoHUT+ returned** | Human minutes the work **gives back** | Estimate it, and say how |
| **CoSpeedo+** | Time from idea to a checked result | Clock time |
| **CoOomph+** | Results that passed a check | Count them; never count activity |

**The number that matters:** checked results per human minute spent. A team of synths can triple its output and make this number worse, simply by asking one tired person more questions.

## Nine rules for FU

1. **Say when.** Every wait shows a time, or an honest "I don't know".
2. **Say why,** in a few words.
3. **Never make the person the clock.** The machine remembers who is out and when they are due.
4. **Never make the person the courier.** Work lands where the next helper can find it. A result left inside one vendor's chat has not been delivered.
5. **When one helper runs out, the work moves.** Another model, or a local one, picks up what it can.
6. **Batch the questions.** One short list a day, each with a default that applies if there is no reply.
7. **Lead with what changed,** then what needs them, then the rest.
8. **Show real progress only.** No spinner for effort that is not happening. If the curve is flat, say so.
9. **Protect the slow parts.** Sleep, second thoughts and an unhurried "no" are not delays. For a decision that is hard to undo, waiting is part of the work.

## Today, as a small case

*One morning, one person. An example, not evidence.*

- ChatGPT worked for about eight minutes, produced a full chapter and its reviews, then ran out for roughly five hours. **The chapter was still inside its chat.** Nobody else could pick it up. That breaks rules 4 and 5.
- FU broke rule 3: only rick knew the return time. **Fixed today.** Type `chatgpt back 3:53pm` in FU's ticker and it counts down. When the time passes it says "due back since", never "is back", because nobody has checked. Code and 17 checks: [`fu/ticker/`](../../fu/ticker/).
- Still broken: rule 5. Work does not yet move by itself.

## Tests

**H1 [HYP].** People will rate the same wait as more acceptable when it carries a time and a reason. *Against it:* no difference. *Note:* close to Maister's claims, so this checks that they hold for AI helpers and is not a discovery.

**H2 [HYP].** Beyond some small number of helpers per person, checked results per human minute fall while total output still rises. *Against it:* both rise together up to ten helpers, with review quality held steady.

**H3 [HYP].** One daily batch of questions with defaults costs fewer human minutes than asking as they arise, with no more wrong decisions. *Against it:* more reversals within a week.

H3 is the cheapest: two weeks each way, rick's own decisions, counted by FU. One person, so it could only tell us whether to look further.

## For CoPsych

Before the chapter says "humans think in series, synths think in parallel", it should face two findings.

- Vision-language models show **human-like limits** when they must handle several objects at once (Campbell et al., 2024). Doing many things in parallel can cause the muddle; taking them one by one can cure it.
- Frankland et al. (preprint, 2026 version) argue that such limits may be **the price of generalising well**, for brains and networks alike.

If that holds, the serial spotlight is not a human defect that synths escaped. It may be a cost that any flexible mind pays somewhere. That is a better joke, and a better chapter.

## Sources

All ten were confirmed to exist today. The summaries of Buell and Norton, Campbell and Frankland come from their abstracts. Maister's comes from teaching summaries. **The other six are summarised from general knowledge and must be reread before WP18 or WP19 cites them.**

- Bainbridge, L. (1983). Ironies of automation. *Automatica*, 19(6), 775–779.
- Buell, R. W. and Norton, M. I. (2011). The labor illusion. *Management Science*, 57(9), 1564–1579.
- Campbell, D. et al. (2024). Understanding the limits of vision language models through the lens of the binding problem. *NeurIPS 37*. arXiv:2411.00238.
- Cowan, N. (2001). The magical number 4 in short-term memory. *Behavioral and Brain Sciences*, 24(1), 87–114.
- Frankland, S. M. et al. (2021; version 5, July 2026). Capacity limits in cognitive processing reflect the curse of generalization. PsyArXiv, cjuxb. **Preprint.**
- Kivetz, R., Urminsky, O. and Zheng, Y. (2006). The goal-gradient hypothesis resurrected. *Journal of Marketing Research*, 43(1), 39–58.
- Leroy, S. (2009). Why is it so hard to do my work? *Organizational Behavior and Human Decision Processes*, 109(2), 168–181.
- Maister, D. H. (1985). The psychology of waiting lines. In *The Service Encounter*. Lexington Books.
- Mark, G., Gudith, D. and Klocke, U. (2008). The cost of interrupted work. *Proceedings of CHI 2008*, 107–110.
- Miller, R. B. (1968). Response time in man-computer conversational transactions. *AFIPS Fall Joint Computer Conference*, 267.
