"""W04-J8 visitor-readiness audit: real headless Chrome + axe-core over pinned site candidates.
Usage: python3 -I visitor_audit.py <targets.json> <axe.min.js> <outdir>
Serves each extracted tree on 127.0.0.1 (no external network), records deterministic findings."""
import hashlib, json, sys, threading, functools, re
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urljoin, urlparse, unquote
from playwright.sync_api import sync_playwright

targets = json.loads(Path(sys.argv[1]).read_text())
AXE = Path(sys.argv[2]).read_text()
out = Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
VIEWPORTS = {"desktop": (1280, 800), "mobile320": (320, 640)}


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass


def serve(root):
    srv = ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(root)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def internal_link_ok(root, page_rel, href):
    u = urlparse(href)
    if u.scheme or href.startswith("//") or href.startswith(("mailto:", "tel:", "javascript:")):
        return None  # external / not checkable offline
    path = unquote(urljoin("/" + page_rel, u.path or "/" + page_rel)).lstrip("/")
    p = root / path
    if path == "" or p.is_dir():
        p = p / "index.html"
    return p.exists()


results = []
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for t in targets:
        root = Path(t["root"]) if Path(t["root"]).is_absolute() else Path(sys.argv[1]).resolve().parent / t["root"]; srv = serve(root); base = f"http://127.0.0.1:{srv.server_port}/"
        for page_rel in t["pages"]:
            rec = {"site": t["site"], "repo": t["repo"], "commit": t["commit"], "page": page_rel,
                   "page_sha256": hashlib.sha256((root / page_rel).read_bytes()).hexdigest(), "views": {}}
            for vname, (w, h) in VIEWPORTS.items():
                ctx = br.new_context(viewport={"width": w, "height": h}, bypass_csp=True)  # audit-only; CSP presence recorded below
                pg = ctx.new_page()
                errors, failed, external = [], [], set()
                pg.on("console", lambda m: errors.append(m.text[:200]) if m.type == "error" else None)
                pg.on("pageerror", lambda e: errors.append("pageerror: " + str(e)[:200]))
                def route(r):
                    if r.request.url.startswith(base): return r.continue_()
                    external.add(urlparse(r.request.url).netloc); return r.abort()
                pg.route("**/*", route)
                pg.on("requestfailed", lambda r: failed.append(r.url.replace(base, "/")) if r.url.startswith(base) else None)
                resp = pg.goto(base + page_rel, wait_until="load")
                pg.wait_for_timeout(300)
                v = {"http_status": resp.status if resp else None}
                v.update(pg.evaluate("""() => ({
                  lang: document.documentElement.lang || null,
                  title: document.title || null,
                  h1: document.querySelectorAll('h1').length,
                  main: document.querySelectorAll('main,[role=main]').length,
                  viewport_meta: !!document.querySelector('meta[name=viewport]'),
                  csp_meta: (document.querySelector('meta[http-equiv="Content-Security-Policy" i]')||{}).content||null,
                  overflow_px: Math.max(0, document.documentElement.scrollWidth - document.documentElement.clientWidth),
                  overflowing: [...document.querySelectorAll('body *')].filter(e => {const r=e.getBoundingClientRect(); return r.width>0 && r.right > document.documentElement.clientWidth + 1}).slice(0,5).map(e => e.tagName.toLowerCase() + (e.id?'#'+e.id:'') + (e.className&&typeof e.className==='string'?'.'+e.className.trim().split(/\\s+/).slice(0,2).join('.'):'')),
                  imgs_no_alt: [...document.images].filter(i => !i.hasAttribute('alt')).length,
                  links: [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')),
                  words: (document.body.innerText||'').split(/\\s+/).filter(Boolean).length
                })"""))
                pg.keyboard.press("Tab")
                v["first_tab_focus"] = pg.evaluate("() => {const e=document.activeElement; return e ? (e.tagName.toLowerCase()+' '+(e.innerText||e.getAttribute('aria-label')||'').trim().slice(0,40)) : null}")
                pg.add_script_tag(content=AXE)
                ax = pg.evaluate("""async () => { const r = await axe.run(document, {runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}, resultTypes:['violations']});
                    return r.violations.map(x => ({id:x.id, impact:x.impact, count:x.nodes.length, wcag:x.tags.filter(t=>/^wcag\\d/.test(t)), sample:x.nodes.slice(0,2).map(n=>n.target.join(' ')+' :: '+(n.failureSummary||'').split('\\n').slice(1,2).join('').trim().slice(0,160))})) }""")
                v["axe_violations"] = sorted(ax, key=lambda x: x["id"])
                if vname == "desktop":
                    links = v["links"]; broken = sorted({h for h in links if internal_link_ok(root, page_rel, h) is False and not h.startswith("#")})
                    frag = sorted({h for h in links if h.startswith("#") and len(h) > 1 and not pg.evaluate("(id)=>!!document.getElementById(id)", unquote(h[1:]))})
                    v["internal_links"] = sum(1 for h in links if internal_link_ok(root, page_rel, h) is not None)
                    v["external_links"] = sum(1 for h in links if internal_link_ok(root, page_rel, h) is None)
                    v["broken_internal_links"] = broken; v["broken_fragments"] = frag
                    v["blocked_external_requests"] = sorted(external)
                del v["links"]
                v["console_errors"] = errors[:10]; v["failed_local_requests"] = sorted(set(failed))[:10]
                shot = out / f"{t['site']}__{page_rel.replace('/', '_')}__{vname}.png"
                pg.screenshot(path=str(shot), full_page=False); v["screenshot"] = shot.name
                v["screenshot_sha256"] = hashlib.sha256(shot.read_bytes()).hexdigest()
                rec["views"][vname] = v
                ctx.close()
            results.append(rec)
        srv.shutdown()
    br.close()

for r in results:
    vs = r["views"].values()
    serious = sorted({a["id"] for v in vs for a in v["axe_violations"] if a["impact"] in ("serious", "critical")})
    r["summary"] = {
        "axe_serious_or_critical": serious,
        "axe_total_rule_ids": sorted({a["id"] for v in vs for a in v["axe_violations"]}),
        "mobile320_overflow_px": r["views"]["mobile320"]["overflow_px"],
        "broken_internal_links": len(r["views"]["desktop"]["broken_internal_links"]) + len(r["views"]["desktop"]["broken_fragments"]),
        "console_errors": sum(len(v["console_errors"]) for v in vs),
        "visitor_ready_gate": "PASS" if not serious and r["views"]["mobile320"]["overflow_px"] == 0 and not r["views"]["desktop"]["broken_internal_links"] and not r["views"]["desktop"]["broken_fragments"] else "FAIL",
    }
(out / "audit_results.json").write_text(json.dumps(results, indent=2) + "\n")
for r in results:
    print(r["site"], r["page"], json.dumps(r["summary"]))
