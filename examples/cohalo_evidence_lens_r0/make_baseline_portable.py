#!/usr/bin/env python3
"""Generate an offline, explicitly experimental plain-link UI comparator.
Does NOT change the source candidate page or its six-claim embedded ledger.
"""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parent
SOURCE=Path(__import__("sys").argv[1]) if len(__import__("sys").argv)>1 else ROOT/"index.html"
EXPECTED="8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a"
src=SOURCE.read_bytes()
if hashlib.sha256(src).hexdigest()!=EXPECTED:raise RuntimeError("UPSTREAM_SOURCE_MOVED_HOLD")
text=src.decode("utf8")
css="""
/* STUDY-ONLY baseline: same panel and claims, ordinary top-nav disclosure. */
body{display:block;height:auto;min-height:100vh;overflow:visible;padding-bottom:0}
body>.wrap{height:auto;min-height:auto;max-height:none;overflow:visible;margin:0 auto;padding-bottom:35px}
.corner{display:none}
.under #halo-launch{display:inline-flex;min-height:42px;padding:8px 12px;background:#243238;border:1px solid #83a094;border-radius:9px;box-shadow:none}
.under #halo-launch svg{display:none}
.under #halo-launch .halo-label{display:block;font-size:13px;letter-spacing:0}
.panel{bottom:20px}
@media(max-width:720px){.under #halo-launch{margin:0;max-width:100%}}
"""
js="""
<script data-study-only="plain-text-control">
(function(){
 "use strict";
 var button=document.getElementById("halo-launch");
 document.querySelector("header .under").appendChild(button);
 button.querySelector("svg").remove();
 button.querySelector(".halo-label").textContent="Evidence &amp; limits".replace("&amp;","&");
 button.setAttribute("aria-label","Open evidence and limitations");
})();
</script>
"""
if text.count("</style>")!=1 or text.count("</body>")!=1:raise RuntimeError("TEMPLATE_STRUCTURE_HOLD")
text=text.replace("</style>",css+"</style>",1).replace("</body>",js+"</body>",1)
out=Path(__import__("sys").argv[2]) if len(__import__("sys").argv)>2 else ROOT/"baseline_plain_evidence_link_r0.html"
with out.open("xb") as f:f.write(text.encode("utf8"))
if out.read_text(encoding="utf8")!=text:raise RuntimeError("READBACK_DIFF")
print(json.dumps({"state":"STUDY_ONLY_BASELINE_CREATED",
 "control_original_sha256":EXPECTED,"baseline_sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
 "bytes":out.stat().st_size,"actual_human_ux":"NOT_TESTED"}))
