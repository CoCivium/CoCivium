# A line that bends (R0)

[![A small map of this page's place in our library. It stands near: Everything, finished and unfinished; CoTime; Our guesses, written down first; More than two.](img/sky/A_LINE_THAT_BENDS_R0.svg)](https://cocivium.github.io/CoAcademy/comap/#docs/Concepts/A_LINE_THAT_BENDS_R0.md)

*2 January 2027. CoSteward{rick}, 01:08: are rickurves about the meaning of what lies between two points on a map, and of crossings that become points themselves? Worked out, counted and drafted by Claude. About three minutes.*

**Of 130 things that we had marked DONE, 94 still said that something was left to do.**

A **rickurve** is the gap between *feels done* and *is done*, and how it widens as new options pile in. So no, it wasn't about maps. But rick's question joins two ideas that had never met, and it gave us something to count.

## We tried it on ourselves

We have [a list of everything](../Handoffs/MASTER_LIST_R0.md) that was asked for, and all 182 of its saved versions. Claude wrote down [how to count, and three guesses](../../fu/rickurve/README.md), before looking.

![A line graph from 27 December to 1 January. Things asked for rise from 123 to 379. Things that look done rise from 21 to 128. Things with nothing left rise from 9 to 36.](media/as_finished_as_it_looks.png)

| At the end of | Asked for | Marked done | Done, with nothing left | The gap |
|---|---|---|---|---|
| 30 December | 187 | 21 | 9 | 6% |
| 31 December | 323 | 81 | 27 | 17% |
| 1 January | 379 | 128 | 36 | 24% |

**The guess that failed is the interesting one.** Claude expected the share marked done to sink, as in the classic rickurve, where the list outruns the work. It rose. We didn't look less finished. We looked *more* finished, and weren't.

## Why, and what to do about it

We have a habit: every finished thing ends with the word NEXT. Claude read fourteen of those, picked by chance. By its eye, about four were really unfinished. The rest were new ideas, and one of them had already been done without anybody noting it.

So most of the gap isn't undone work. **It's wishes, dressed as leftovers.** rick's own essay has the rule for that: [a new possibility must not silently become a new obligation](https://rickpublic.substack.com/p/coscendence-and-rickurves).

**A small change, offered:** in place of NEXT, two words.

- **LEFT:** it isn't done until this is.
- **COULD:** only if somebody still wants it in a month. Nobody owes it.

## The same curve, without a clock

*CoSteward{rick}, 01:12: time is always a mystery to synths, so what can we use instead?*

**Count what has happened since.** Not "two days later", but "192 requests later". Between the first point and the last on our graph, 192 more things were asked for. 107 more looked done, and 27 more had nothing left. **So about one in seven was really finished for each thing asked.** No date is needed for that, and an AI can't get it wrong by guessing the hour.

It's an old idea in computing, where machines with no shared clock agree on what came before what (Lamport, 1978). FU's wall got it last night too: a page no longer asks for "the last ten seconds". It asks, *what has changed since version 41?*

| In place of | Ask |
|---|---|
| How long has it been? | What has changed since? |
| When is it due? | What has to be true first? ([ready, in a way no clock can tell you](../CoTime/A_FIELD_FOR_TIME_R0.md)) |
| Is it old? | Has anything that it rests on changed? |

**It doesn't replace the clock.** Soup burns and people wait, whether or not anybody writes it down. For those, [the clock says how long, and the AI says how fast such things change](COTIME_R1.md).

## Now the map

On [CoMap](COMAP_FLY_THROUGH_R0.md), a line joins two things, and it's straight. What if it bent, and the bend meant something?

![Six pairs of points, joined by lines. Three are dotted, marked "not known". The next three bulge by 6%, 17% and 24%.](media/line_that_bends.png)

| You see | It means |
|---|---|
| A straight line | It's as done as it looks |
| A bulge | It looks more done than it is. The height is the gap |
| A bulge the other way | It's more finished than it feels. Some people need to be shown this one |
| Dots | Nobody has measured. The line may not pretend to know |
| Two bulges that cross | On its own, nothing: lines cross on a flat page because it's flat |

**The last row matters most.** It's tempting to make a new point wherever two lines cross. Move the points a little, and the crossing is gone. So a crossing is only a question: *do these two gaps have the same cause?* If somebody finds one, the cause gets a point of its own. That's how a [CoRelOnt](CORELONT_R0.md) grows: a thing is whatever *keeps* turning up at the same crossing.

And one rule for every curve that we draw: **say what it measures, or say that it's decoration.** A line that bends for beauty will be believed.

## Keep the words apart

- **Rickurve:** the gap between feels done and is done, over time.
- **[CoInbetween](../CoPriMath/MORE_THAN_TWO_R0.md):** what lies between two things and belongs to neither.

A bent line can show the first. It can't show the second, which is the part that no number reaches.

## Where this is weak

- Six days, one project, and we marked our own work. "Marked done" stands in for "feels done". Nobody was asked how they felt.
- An item can be a word or a book. All count as one.
- On the first three days almost nothing was marked. That's a habit beginning, and not slow work.
- A program decided what "left" means, by looking for words such as NEXT and WAITING. The fourteen were read by one AI.
- People have long drawn such things: finished work against growing work in burn-up charts, and meaning in the curve of a line on many kinds of map. We haven't searched for anybody who bends a line by this gap.

**It has failed if** people who see a bulge can't say what it means, without being told.

## What if?

1. What if a friendship has a rickurve: how close it feels, against how long since anybody rang?
2. What if the kindest use is the bulge the other way, for somebody who thinks that they've done nothing all year?
3. What if most to-do lists are wish lists that have lost their joy?
4. What if a map were honest enough to be mostly dots?
5. What if a mind is something that keeps turning up at the same crossing?

*Count it again: `python fu/rickurve/count.py`. CC BY 4.0. Corrections welcome.*
