# Doors in books (R0)

*31 December 2026. CoSteward{rick} asked whether an ebook can bounce its readers out to exercises, "but if they can all the better". Yes. And some of the exercise can stay in the book.*

## Two kinds of door

1. **A door inside.** The exercise is played in the book, with ordinary links. Each answer is a link, and each leads to its own page. It needs no internet and no scripts. It should work wherever a table of contents works.
2. **A door out.** A link to one of our web pages, for what a book can't do: keep score, draw, listen, or hear from you. On a phone or a tablet it opens the browser. On an e-ink reader it may open badly or not at all, so each one also carries the plain address and a square code to point a phone at.

**Rule: a book must be whole without its doors out.** They are for more, never for the missing half.

## What the shops say

| | Checked 31 December 2026 |
|---|---|
| **Amazon** | Allows links that add to the book. Refuses links to other ebook shops, and to web forms that ask for customers' details. Two links that point at each other can turn into a pop-up, so ours go forward only |
| **Apple Books** | Reported to ask "leave the book?" first |
| **Scripts** | Apple's guide has them. Many readers don't run them, so we use none |

## How to make one

Write the questions in a small file such as [snap.json](kit/doors/snap.json), then:

```
python docs/Books/kit/cobook_doors.py docs/Books/kit/doors/snap.json try-me.epub
python docs/Books/kit/cobook_doors.py docs/Books/kit/doors/snap.json --md chapter.md
```

The first makes a tiny book for testing on real readers. The second makes a chapter for a bigger one; build that with `--split-level=2`, so that each answer keeps its own page.

**Tested:** both forms pass EPUBCheck. Every link was followed by a script, and every road reaches the end. Looked at in a phone-sized window. **Not yet tested** on ReadEra, a Kindle or a Kobo.

## The way back

A door out is also how a reader's correction gets in. Each book should have at least one that says *tell us where this is wrong* and leads to the page behind the chapter, where every sentence can be suggested against. Then the round is: read, try, disagree, next edition, and the reader's change is in it.

We don't count who taps a door. We can't tell from here whether anyone does. We will know that this works when a correction arrives that names the book it came from.

## Next

- One door in each book, at the point where a reader would most like to try the thing. One, not ten.
- The three editions for 7 January stay as they are. The doors go into the round after, once one has been tried on a real phone.

**It has failed if** readers get lost in the answers and stop reading. Then the exercise goes to the back of the book.
