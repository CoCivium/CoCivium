"""FU public guest profile of the existing first-use lineage.

No incumbent kernel import, personal memory, model, scheduler, write API,
credentials or private source descriptors. Build from pinned public bytes.
Default command binds loopback only. A public deployment is a separate
operator decision; it requires HTTPS, resource limits and acceptance evidence.
"""
import argparse
import base64
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import urllib.request

REF = "28c0a8f84c8d91a58111a61f0747f5a1949c0831"
PREFIX = "examples/fu_portable_work_r0/"
BASE = "https://raw.githubusercontent.com/CoCivium/CoCivium/" + REF + "/"
PINS = {
    "index.html": (PREFIX+"index.html", "0d911b97d625d0422f3a7552f4824eab27d79040"),
    "public_work_bootstrap.py": (PREFIX+"public_work_bootstrap.py", "f623a48d2b7355e3a8cbc98641be6d25035bd7c6"),
    "work_view.py": (PREFIX+"work_view.py", "316e24447e69158b84c5afc5839753572c8d7152"),
    "work_frontdoor.py": (PREFIX+"work_frontdoor.py", "28d1be77674aaa6661549bc5bd5621e715befb71"),
    "cold_reader.py": (PREFIX+"cold_reader.py", "4917be280a2fbff15a7c6058770174d0b0ed4bcd"),
    "work.json": (PREFIX+"work.json", "e22b08050842440683e5c1ec920b69eb55d208ae"),
    "product-brief.md": ("docs/Product/FU_FICUS_UNBOUND_R0_20261210.md", "06e86377cc2b6063942c2c912db7cfb170f9e088"),
}
LIMIT = 262144
def blob(b):
    return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def require(ok, label):
    if not ok:
        raise ValueError(label)
def verified(root):
    root = Path(root).resolve(strict=True)
    out = {}
    for name, (_, pin) in PINS.items():
        p = root/name
        require(p.is_file() and not p.is_symlink(), "MISSING_OR_NONREGULAR_"+name)
        with p.open("rb") as f:
            b = f.read(LIMIT+1)
        require(0 < len(b) <= LIMIT and blob(b)==pin, "PIN_"+name)
        out[name] = b
    return out
def prepare(root):
    """Explicit build-time HTTPS fetch; create-only empty directory."""
    root = Path(root)
    root.mkdir(parents=True, exist_ok=False)
    for name, (path, pin) in PINS.items():
        with urllib.request.urlopen(BASE+path, timeout=15) as r:
            b = r.read(LIMIT+1)
        require(0 < len(b) <= LIMIT and blob(b)==pin, "DOWNLOAD_PIN_"+name)
        with (root/name).open("xb") as f:
            f.write(b)
    verified(root)
def create_app(root):
    from fastapi import FastAPI
    from fastapi.responses import HTMLResponse, PlainTextResponse, JSONResponse
    from starlette.middleware.trustedhost import TrustedHostMiddleware
    root = Path(root).resolve(strict=True)
    contents = verified(root)
    original = contents["index.html"].decode("utf-8")
    require(original.count("</header>")==1, "HEADER_SEAM")
    nav = ("<nav aria-label='Public research'><p><a href='/fu/work/view'>"
           "Explore a real public research question</a> | <a href='/fu/work'>"
           "Machine-readable work</a> | <a href='/fu/capabilities'>"
           "Capability discovery</a> | <a href='/fu/source'>"
           "Take this offline interface with you</a></p></nav>"
           "<p class='quiet'>Guest web edition: this page is fetched from a server. "
           "The editor does not send its contents; the host can still observe ordinary web request metadata. "
           "No model or private memory is connected.</p>")
    # Correct the offline-only introduction for the hosted context, without touching the editor script.
    old = "No account. No network. No trained IA behind this screen."
    require(original.count(old)==1,"INTRO_SEAM")
    page = original.replace(old,"No account. No editor upload. No model behind this screen.").replace("</header>",nav+"</header>")
    scripts = re.findall(r"<script>(.*?)</script>", page, flags=re.S)
    require(len(scripts)==1,"SCRIPT_COUNT")
    require(scripts==re.findall(r"<script>(.*?)</script>",original,flags=re.S),"SCRIPT_DRIFT")
    digest = base64.b64encode(hashlib.sha256(scripts[0].encode("utf-8")).digest()).decode("ascii")
    csp = ("default-src 'none'; script-src 'sha256-"+digest+
           "'; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; "
           "base-uri 'none'; frame-ancestors 'none'; form-action 'none'; object-src 'none'")
    app = FastAPI(title="FU public guest R0",docs_url=None,redoc_url=None,openapi_url=None)
    # Loopback profile by default; public operators must explicitly supply allowed hostnames.
    hosts = [x.strip() for x in os.environ.get("FU_GUEST_HOSTS","localhost,127.0.0.1").split(",") if x.strip()]
    require(hosts and all(re.fullmatch(r"[a-zA-Z0-9.-]+",h) for h in hosts),"HOST_ALLOWLIST")
    app.add_middleware(TrustedHostMiddleware,allowed_hosts=hosts,www_redirect=False)
    @app.middleware("http")
    async def guest_headers(request,call_next):
        response=await call_next(request)
        for k,v in {"Cache-Control":"no-store","X-Content-Type-Options":"nosniff",
                    "Referrer-Policy":"no-referrer",
                    "Permissions-Policy":"camera=(), microphone=(), geolocation=()",
                    "Content-Security-Policy":"default-src 'none'; base-uri 'none'; frame-ancestors 'none'; form-action 'none'"}.items():
            if k not in response.headers:
                response.headers[k]=v
        return response
    ns={"__name__":"_fu_guest_bootstrap","__file__":str(root/"public_work_bootstrap.py")}
    exec(compile(contents["public_work_bootstrap.py"],ns["__file__"],"exec"),ns)
    require(ns["attach"](app,root) is True,"BOOTSTRAP")
    @app.get("/",include_in_schema=False)
    def home():
        return HTMLResponse(page,headers={"Content-Security-Policy":csp})
    @app.get("/fu/source",include_in_schema=False)
    def source():
        return HTMLResponse(original,headers={"Content-Disposition":"attachment; filename=fu-portable-work-r0.html"})
    @app.get("/docs/Product/FU_FICUS_UNBOUND_R0_20261210.md",include_in_schema=False)
    def brief():
        return PlainTextResponse(contents["product-brief.md"].decode("utf-8"))
    @app.get("/health",include_in_schema=False)
    def health():
        # Source presence alone is not currentness, uptake, or model health.
        return JSONResponse({"profile":"FU_PUBLIC_GUEST_R0","source_revision":REF,
                             "private_memory":False,"model":False,"authority":"NONE",
                             "execution":"NOT_EXECUTED"})
    @app.get("/fu/capabilities",include_in_schema=False)
    def capabilities():
        # Descriptive capability advertisement, never a grant or receiver receipt.
        # Paths are relative to this same origin, not arbitrary adapter destinations.
        return JSONResponse({
            "schema":"CoCivium.FU.GuestCapabilities.R0",
            "profile":"FU_PUBLIC_GUEST_R0",
            "profile_revision":"R0.1",
            "public_input_revision":REF,
            "available":[
                {"id":"fu.guest.editor.r0","path":"/","method":"GET","media_type":"text/html",
                 "meaning":"Browser-local draft preparation, correction, export and clear.",
                 "work_schema":"CoCivium.FU.PortableWork.R0"},
                {"id":"fu.guest.source.r0","path":"/fu/source","method":"GET","media_type":"text/html",
                 "sha256":sha(contents["index.html"])},
                {"id":"fu.public-work.r0","path":"/fu/work","method":"GET","media_type":"application/json",
                 "response_schema":"CoCivium.FU.ReadOnlyWorkView.R0"},
                {"id":"fu.public-work-human.r0","path":"/fu/work/view","method":"GET","media_type":"text/html"},
                {"id":"fu.guest.health.r0","path":"/health","method":"GET","media_type":"application/json"},
                {"id":"fu.guest.capabilities.r0","path":"/fu/capabilities","method":"GET","media_type":"application/json"},
                {"id":"fu.guest.brief.r0","path":"/docs/Product/FU_FICUS_UNBOUND_R0_20261210.md",
                 "method":"GET","media_type":"text/plain"}
            ],
            "not_available":["model_inference","server_side_user_storage","private_memory",
                             "protected_effects","autonomous_execution","federated_worker_exchange"],
            "authority":"NONE","receiver_ack":False,"execution":"NOT_EXECUTED",
            "compatibility":{"unknown_capability":"NOT_QUALIFIED",
                             "unknown_schema":"REVIEW_REQUIRED",
                             "unknown_fields":"DO_NOT_INFER_PERMISSION",
                             "source_match":"NOT_SEMANTIC_ACCEPTANCE",
                             "advertisement":"NOT_AUTHENTICATION_OR_AUTHORIZATION"},
            "meaning":"Describes this guest profile only; independent clients must validate schema, origin, actual behavior and their own permissions."
        })
    expected={"/","/fu/source","/fu/work","/fu/work/view","/health","/fu/capabilities",
              "/docs/Product/FU_FICUS_UNBOUND_R0_20261210.md"}
    require({r.path for r in app.routes}==expected and
            all(r.methods=={"GET"} for r in app.routes),"ROUTE_ALLOWLIST")
    return app

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=["prepare","serve"])
    p.add_argument("directory",type=Path)
    p.add_argument("--port",type=int,default=8768)
    a=p.parse_args()
    if a.mode=="prepare":
        prepare(a.directory)
        print(json.dumps({"state":"PINNED_PUBLIC_FILES_PREPARED","count":len(PINS),"source":REF}))
    else:
        require(1024<=a.port<=65535 and a.port!=4200,"PORT_BOUNDARY")
        import uvicorn
        uvicorn.run(create_app(a.directory),host="127.0.0.1",port=a.port,
                    access_log=False,log_level="warning",timeout_keep_alive=5,limit_concurrency=32)
if __name__=="__main__":
    main()
