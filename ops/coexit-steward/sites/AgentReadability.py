"""Agent-readability r0 - adds ONLY <head> metadata to a static site (nothing visible changes). Idempotent (marker).
Per page with a <head>: lang="en" if missing; meta description if missing (from first paragraph, else title);
canonical; self hreflang (en + x-default); JSON-LD WebPage (isPartOf WebSite). Skips fragments without </head>.
Usage: python AgentReadability.py <site_root> <base_url> <site_name> [--dry]"""
import html, json, os, re, sys
root, base, site = sys.argv[1], sys.argv[2].rstrip("/") + "/", sys.argv[3]; dry = "--dry" in sys.argv
NOINDEX = [a.split("=", 1)[1] for a in sys.argv if a.startswith("--noindex=")]  # r1: path prefixes to mark noindex (internal pages)
MARK = "<!-- CoSteward agent-readability r1 -->"
strip = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()
stats = {"pages": 0, "fragments_skipped": 0, "already": 0, "lang": 0, "description": 0, "canonical": 0, "hreflang": 0, "jsonld": 0, "noindex": 0}
changed = []
for dp, dns, fns in os.walk(root):
    dns[:] = [d for d in dns if not d.startswith(".")]
    for fn in fns:
        if not fn.lower().endswith((".html", ".htm")): continue
        p = os.path.join(dp, fn); t = open(p, encoding="utf-8", errors="surrogateescape").read(); stats["pages"] += 1
        if "</head>" not in t.lower(): stats["fragments_skipped"] += 1; continue
        if MARK in t: stats["already"] += 1; continue
        rel = os.path.relpath(p, root).replace("\\", "/")
        url = base + (rel[:-10] if rel.endswith("index.html") else rel)
        title = strip((re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I) or [None, ""])[1]) or os.path.splitext(fn)[0]
        noindex = bool(re.search(r'name=["\']robots["\'][^>]*noindex', t, re.I))
        add = [MARK]
        if any(rel.startswith(x) for x in NOINDEX):
            if not re.search(r"<html[^>]*\blang=", t, re.I): t = re.sub(r"<html\b", '<html lang="en"', t, count=1, flags=re.I); stats["lang"] += 1
            if not noindex: add.append('<meta name="robots" content="noindex">'); stats["noindex"] += 1
            i = t.lower().rfind("</head>"); t = t[:i] + "\n  " + "\n  ".join(add) + "\n" + t[i:]; changed.append(rel)
            if not dry: open(p, "w", encoding="utf-8", errors="surrogateescape", newline="").write(t)
            continue
        if not re.search(r"<html[^>]*\blang=", t, re.I):
            t = re.sub(r"<html\b", '<html lang="en"', t, count=1, flags=re.I); stats["lang"] += 1
        m = re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']*)', t, re.I)
        desc = html.unescape(m.group(1)) if m else ""
        if not m:
            body = re.sub(r"<(script|style)\b.*?</\1>", " ", t, flags=re.S | re.I)
            paras = [strip(x) for x in re.findall(r"<p\b[^>]*>(.*?)</p>", body, re.S | re.I)]
            desc = next((x for x in paras if len(x) >= 50), "") or title
            if len(desc) > 158: desc = desc[:155].rsplit(" ", 1)[0] + "..."
            add.append(f'<meta name="description" content="{html.escape(desc, quote=True)}">'); stats["description"] += 1
        if noindex: stats["noindex"] += 1
        else:
            if not re.search(r'rel=["\']canonical', t, re.I): add.append(f'<link rel="canonical" href="{url}">'); stats["canonical"] += 1
            if "hreflang" not in t.lower():
                add += [f'<link rel="alternate" hreflang="en" href="{url}">', f'<link rel="alternate" hreflang="x-default" href="{url}">']; stats["hreflang"] += 1
        if "ld+json" not in t.lower():
            ld = {"@context": "https://schema.org", "@type": "WebPage", "name": title, "url": url, "description": desc, "inLanguage": "en",
                  "isPartOf": {"@type": "WebSite", "name": site, "url": base}}
            add.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"); stats["jsonld"] += 1
        i = t.lower().rfind("</head>"); t = t[:i] + "\n  " + "\n  ".join(add) + "\n" + t[i:]
        changed.append(rel)
        if not dry: open(p, "w", encoding="utf-8", errors="surrogateescape", newline="").write(t)
print(json.dumps({"stats": stats, "changed": len(changed), "sample": changed[:5]}))
