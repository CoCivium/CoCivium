#!/usr/bin/env python3
"""Doors for ebooks: a small exercise inside the book, played with ordinary links, and one door out to the web.

  python cobook_doors.py doors/snap.json out.epub     a small book of its own, for testing on real readers
  python cobook_doors.py doors/snap.json --md out.md  the same pages as a chapter for pandoc to put in a bigger book

A file with "questions" is a quiz. A file with "pages" is a place to walk about in: see doors/play.json.
No scripts, because most readers don't run them. Links go forward only: Amazon turns a pair of links that point
at each other into a pop-up. Each door out has words, a plain address and a square code to point a phone at.
Python only, plus segno for the codes. MIT."""
import json, sys, zipfile, html, uuid
from datetime import datetime, timezone

CSS = """body{line-height:1.5;margin:0 4%}h1,h2{line-height:1.2;text-align:left}p{margin:0 0 .8em;text-indent:0}
.a{margin:0 0 .7em;text-indent:0}.a a{display:block;padding:.7em .8em;border:2px solid currentColor;text-decoration:none;color:inherit}
.big{font-size:1.5em;line-height:1.2;font-weight:bold}.door{margin:1.4em 0 0;padding:.8em;border:1px dashed currentColor}
.door img{width:7em;height:7em;background:#fff;padding:.3em}.url{font-size:.85em;word-wrap:break-word;overflow-wrap:anywhere}"""
E = html.escape


def pages(q):
    """[(id, title, [blocks])]; a block is ('p'|'big', text), ('go', text, page id) or ('door', words, address, code file)."""
    if "pages" in q: return [(i, x["title"], [("big" if t.startswith("!") else "p", t.lstrip("!")) for t in x["say"]] + [("go", t, to) for t, to in x.get("go", [])] + [("door", d["words"], d["url"], f"{i}{k}.png") for k, d in enumerate(x.get("doors", []), 1)]) for i, x in q["pages"].items()]
    n = len(q["questions"]); out = [("q0", q["title"], [("p", t) for t in q["start"]] + [("go", q["go"], "q1")])]
    for i, x in enumerate(q["questions"], 1):
        if not 0 <= x["right"] < len(x["answers"]): raise ValueError(f"question {i}: 'right' is not one of its answers")
        out.append((f"q{i}", x["set"], [("p", x["ask"])] + [("go", t, f"q{i}yes" if k == x["right"] else f"q{i}no") for k, t in enumerate(x["answers"])]))
        on = ("go", "Next" if i < n else q["finish"], f"q{i+1}" if i < n else "end")
        for hit, words in (("yes", "You had it. Keep count on your fingers."), ("no", "Most people miss this one.")):
            out.append((f"q{i}{hit}", "The answer", [("big", x["reveal"]), ("p", words + " " + x["why"]), on]))
    end = [("p", t) for t in q["end"]] + [("door", d["words"], d["url"], f"door{k}.png") for k, d in enumerate(q["doors"], 1)]
    return out + [("end", q["end_title"], end)]


def body(blocks):
    o = []
    for b in blocks:
        if b[0] == "go": o.append(f'<p class="a"><a href="{b[2]}.xhtml">{E(b[1])}</a></p>')
        elif b[0] == "door": o.append(f'<div class="door"><p><b>On the web:</b> <a href="{E(b[2])}">{E(b[1])}</a></p><p class="url">{E(b[2])}</p><p><img src="{b[3]}" alt="A square code. A phone camera opens the same page."/></p></div>')
        else: o.append(f'<p{" class=%sbig%s" % (chr(34), chr(34)) if b[0] == "big" else ""}>{E(b[1])}</p>')
    return "\n".join(o)


def epub(q, path):
    import io, segno
    P = pages(q); D = [b for _, _, bl in P for b in bl if b[0] == "door"]; first, last = P[0], P[-1]; lang = q.get("lang", "en"); uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, q["id"]))
    page = lambda t, b, x="": f'<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="{lang}" xml:lang="{lang}"><head><title>{E(t)}</title><link rel="stylesheet" type="text/css" href="s.css"/></head><body{x}>\n{b}\n</body></html>'
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED); w = lambda n, d: z.writestr(n, d, zipfile.ZIP_DEFLATED)
        w("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="b/p.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        w("b/s.css", CSS)
        for i, t, b in P: w(f"b/{i}.xhtml", page(t, f"<h1>{E(t)}</h1>\n" + body(b)))
        for d in D:
            f = io.BytesIO(); segno.make(d[2], error="m", micro=False).save(f, kind="png", scale=8, border=3); w("b/" + d[3], f.getvalue())
        w("b/nav.xhtml", page("Contents", f'<nav epub:type="toc"><h1>Contents</h1><ol>{"".join(f"<li><a href={chr(34)}{i}.xhtml{chr(34)}>{E(t)}</a></li>" for i, t in ([(first[0], first[1]), (last[0], last[1])] if "pages" not in q else [(i, q["pages"][i]["title"]) for i in q["contents"]]))}</ol></nav>'))
        man = "".join(f'<item id="{i}" href="{i}.xhtml" media-type="application/xhtml+xml"/>' for i, _, _ in P) + "".join(f'<item id="d{k}" href="{d[3]}" media-type="image/png"/>' for k, d in enumerate(D, 1))
        w("b/p.opf", f'<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="u" xml:lang="{lang}"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="u">{uid}</dc:identifier><dc:title>{E(q["title"])}</dc:title><dc:language>{lang}</dc:language><dc:creator>{E(q["by"])}</dc:creator><meta property="dcterms:modified">{datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}</meta></metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="s" href="s.css" media-type="text/css"/>{man}</manifest><spine>{"".join(f"<itemref idref={chr(34)}{i}{chr(34)}/>" for i, _, _ in P)}</spine></package>')


def md(q):
    """A chapter for pandoc. Build with --split-level=2, so that each answer keeps a page of its own."""
    o = []; start = pages(q)[0][0]
    for i, t, b in pages(q):
        o.append(f'{"#" if i == start else "##"} {t} {{#{q["id"].split("/")[-1]}-{i}{"" if i == start else " .unlisted"}}}')
        for x in b:
            o.append({"p": lambda: x[1], "big": lambda: f"**{x[1]}**", "go": lambda: f'[{x[1]}](#{q["id"].split("/")[-1]}-{x[2]})', "door": lambda: f"**On the web:** [{x[1]}]({x[2]})\n\n{x[2]}"}[x[0]]())
    return "\n\n".join(o) + "\n"


if __name__ == "__main__":
    if len(sys.argv) < 3: sys.exit(__doc__)
    q = json.load(open(sys.argv[1], encoding="utf-8"))
    if sys.argv[2] == "--md": open(sys.argv[3], "w", encoding="utf-8", newline="\n").write(md(q))
    else: epub(q, sys.argv[2])
