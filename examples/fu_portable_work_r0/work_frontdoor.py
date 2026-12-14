"""Public-only human projection of the existing FU work view.

Attach to the incumbent FastAPI app once, before startup. No additional
server, scheduler, persistence, inference, private access or effect authority.
The caller explicitly configures public source descriptors.
"""
import json
from html import escape

def attach(app, adapter, sources):
    from fastapi import Request
    from fastapi.responses import HTMLResponse
    sources=tuple(sources)
    if any(s.visibility!="PUBLIC" for s in sources):
        raise ValueError("PUBLIC_ONLY_FRONTDOOR")
    if any(getattr(r,"path",None) in ("/fu/work","/fu/work/view") for r in app.routes):
        raise ValueError("ROUTE_ALREADY_OWNED")
    observe=adapter.install(app,sources)
    def text(v):
        return escape(v if isinstance(v,str) else str(v),quote=True)
    def page(request: Request):
        j=json.loads(observe(request).body)
        rows=[]
        for r in j["work"]:
            p=r.get("projection",{})
            held=r["state"]!="SOURCE_MATCH"
            heading=p.get("name") or r["work_id"]
            body=("<p>Source held: "+text(r.get("reason","UNKNOWN"))+
                  ". Restore or review the configured source before continuing.</p>") if held else (
                  "<p>"+text(p.get("goal","Source verified; review the work before acting."))+"</p>"
                  "<h3>Proposed next deed</h3><p>"+text(p.get("next_deed","Review this work through the elected owner."))+"</p>")
            rows.append("<article><h2>"+text(heading)+"</h2><p class='state'>"+
                ("HOLD ? source unavailable or changed" if held else "Exact source matched ? not execution")+"</p>"+body+
                "<details><summary>Evidence and limits</summary><dl><dt>WorkID</dt><dd>"+text(r["work_id"])+
                "</dd><dt>Expected SHA-256</dt><dd>"+text(r["expected_sha256"])+
                "</dd><dt>Authority</dt><dd>None</dd><dt>Receiver acceptance</dt><dd>Not established</dd></dl></details></article>")
        if not rows:rows=["<p>No public work has been configured. Nothing has been accepted or executed.</p>"]
        title={"HOLD_SOURCE":"Some work needs source review","SOURCE_MATCH":"Public work sources matched","NO_VISIBLE_WORK":"No visible public work"}.get(j["state"],"Work status unknown")
        html=("<!doctype html><html lang='en'><head><meta charset='utf-8'>"
            "<meta name='viewport' content='width=device-width,initial-scale=1'>"
            "<meta name='color-scheme' content='dark light'><title>FU | Work</title>"
            "<style>body{font:16px/1.55 system-ui,sans-serif;margin:auto;padding:24px;max-width:760px}"
            "article{border:1px solid #8888;border-radius:12px;padding:18px;margin:16px 0}"
            "h1{font-size:1.55rem;margin:.25em 0}h2{font-size:1.2rem}h3{font-size:1rem}"
            "p,dd{overflow-wrap:anywhere}dd{margin:0 0 8px}dt{font-weight:600}"
            "summary,a{cursor:pointer}a:focus-visible,summary:focus-visible{outline:3px solid #a78bfa;outline-offset:4px}"
            ".state{font-weight:600}.muted{opacity:.8}</style></head><body>"
            "<header><p class='muted'>FU / CoHereNow ? read-only public work</p><h1>"+text(title)+"</h1>"
            "<p>Source observations, not current task execution or permission.</p>"
            "<p><a href='/fu/work/view'>Refresh work</a> ? <a href='/fu/work'>Machine-readable view</a></p></header>"
            "<main>"+"".join(rows)+"</main><footer><p>Private records are not configured for this view. "
            "No model invoked, no action taken, no receiver acceptance inferred.</p></footer></body></html>")
        return HTMLResponse(html,headers={"Cache-Control":"no-store","Content-Security-Policy":"default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'","X-Content-Type-Options":"nosniff","Referrer-Policy":"no-referrer"})
    app.add_api_route("/fu/work/view",page,methods=["GET"],include_in_schema=False)
    return page
