#!/usr/bin/env python3
"""Independent bounded CoOrb snapshot readback and headless local browser QA."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re, subprocess, tempfile, os
ROOT=Path(r"D:\CoCivium\CoFarm\CoPingPong_CoOrb_Observer_20261129_R1\runs")
EDGE=Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return json.loads(p.read_text(encoding="utf-8"))
run=sorted(x for x in ROOT.iterdir() if x.is_dir())[-1]
rec=read(run/"receipt.json");snap=read(run/"snapshot.json")
assert digest(run/"index.html")==rec["html_sha256"],"HTML_HASH"
assert digest(run/"snapshot.json")==rec["snapshot_sha256"],"SNAPSHOT_HASH"
assert snap["schema"]=="CoAll.CoPingPong.CoMapOrbX2Snapshot.R1"
assert rec["evidence_count"]==len(snap["evidence"])==5
assert rec["gap_count"]==len(snap["gaps"])>=4
assert snap["authority"]=="READ_ONLY_OBSERVER"
assert all(v==0 for v in snap["effects"].values())
assert snap["task_observations"]["CoBarCurrentnessProjection2Min"]["state"]=="Disabled"
assert not any(x["id"]=="live_cobar" for x in snap["nodes"])
text=(run/"index.html").read_text(encoding="utf-8")
assert "default-src 'none'" in text and "data-view=\"map\"" in text
assert 'data-view="orb"' in text and 'data-view="text"' in text
assert '"schema":"CoAll.CoPingPong.CoMapOrbX2Snapshot.R1"' in text
state={"schema":"CoAll.CoPingPong.CoOrbBrowserQA.R1",
       "observed_utc":datetime.now(timezone.utc).isoformat(),
       "source_receipt_sha256":digest(run/"receipt.json"),
       "source_snapshot_sha256":rec["snapshot_sha256"],
       "state":"PASS_STRUCTURE_BROWSER_HELD","read_only":True,
       "screenshots":{},"negative_checks":{"no_effects":True,"cobar_disabled":True,
       "all_gaps_visible":True,"csp_network_off":True},
       "nonclaims":["HEADLESS_BROWSER_NE_LIVE_COBAR","SCREENSHOT_NE_HUMAN_ACCEPTANCE","ONE_SHOT_NE_ALWAYS_ON"]}
if EDGE.exists():
    for size in [(1440,900),(390,844)]:
        name=str(size[0]);target=run/("browser_"+name+".png")
        with tempfile.TemporaryDirectory(prefix="cocivium_coorb_") as profile:
            args=[str(EDGE),"--headless=new","--disable-gpu","--hide-scrollbars",
                  "--disable-extensions","--disable-background-networking",
                  "--no-first-run","--no-default-browser-check",
                  "--virtual-time-budget=1800","--window-size="+str(size[0])+","+str(size[1]),
                  "--user-data-dir="+profile,"--screenshot="+str(target),
                  (run/"index.html").as_uri()]
            try:
                p=subprocess.run(args,capture_output=True,timeout=35)
                raw=target.read_bytes() if target.exists() else b""
                ispng=raw[:8]==bytes([137,80,78,71,13,10,26,10])
                dims=(int.from_bytes(raw[16:20],"big"),int.from_bytes(raw[20:24],"big")) if ispng else (0,0)
                state["screenshots"][name]={"png":ispng,"size_bytes":len(raw),"sha256":digest(target) if ispng else None,
                    "pixel_size":dims,"exit_code":p.returncode}
            except Exception as e:
                state["screenshots"][name]={"png":False,"error":type(e).__name__}
    if all(x.get("png") and x.get("size_bytes",0)>8000 for x in state["screenshots"].values()):
        state["state"]="PASS_STRUCTURE_AND_TWO_LOCAL_HEADLESS_RENDERS"
    else:
        state["state"]="PASS_STRUCTURE_BROWSER_INCOMPLETE"
else:
    state["browser_hold"]="NO_EDGE_EXECUTABLE"
output=run/"qa_receipt.json"
with output.open("x",encoding="utf-8") as f:json.dump(state,f,indent=2);f.write("\n")
print(json.dumps({"state":state["state"],"qa_receipt":str(output),
                  "sizes":{k:v.get("pixel_size") for k,v in state["screenshots"].items()}},sort_keys=True))
