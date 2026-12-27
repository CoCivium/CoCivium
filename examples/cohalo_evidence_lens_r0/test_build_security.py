#!/usr/bin/env python3
"""Real builder subprocess proof against synthetic hostile ledgers, preserving current HTML bytes."""
from __future__ import annotations
from pathlib import Path
import copy,hashlib,json,shutil,subprocess,sys,tempfile
ROOT=Path(__file__).resolve().parent
want="8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a"
base=json.loads((ROOT/"claims.json").read_text(encoding="utf8"))
checks=[]
def run(label,change=None,raw_json=None,expect=True,html_check=None):
 with tempfile.TemporaryDirectory(prefix="CoHaloBuilderProof-") as tmp:
  p=Path(tmp)
  for n in ["build.py","validate_ledger.py","index.template.html"]:
   shutil.copyfile(ROOT/n,p/n)
  q=copy.deepcopy(base)
  if change:change(q)
  txt=raw_json if raw_json is not None else json.dumps(q,ensure_ascii=False)
  (p/"claims.json").write_text(txt,encoding="utf8")
  r=subprocess.run([sys.executable,"-B",str(p/"build.py")],cwd=p,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=12)
  h=(p/"index.html")
  success=(r.returncode==0 and h.is_file())
  if expect:
   good=success
   if html_check is not None and success:good=html_check(h.read_bytes())
  else:good=r.returncode!=0 and not h.exists()
  checks.append({"case":label,"pass":bool(good),"builder_exit":r.returncode,
   "html_sha256":hashlib.sha256(h.read_bytes()).hexdigest() if h.is_file() else None,
   "error_prefix":r.stderr.splitlines()[-1][:140] if r.stderr else None})
  if not good:raise RuntimeError("BUILDER_CONTROL_FAILED:"+label)
run("exact_original_produces_same_bytes",expect=True,html_check=lambda b:hashlib.sha256(b).hexdigest()==want)
run("unsafe_javascript_link_refused",change=lambda b:b["claims"][0]["sources"][0].update(url="javascript:alert(1)"),expect=False)
run("false_issuer_signed_refused",change=lambda b:b.update(signed=True),expect=False)
run("held_historical_priority_not_silently_promoted",change=lambda b:next(c for c in b["claims"] if c["category"]=="held").update(priority_status="ESTABLISHED_FOR_NARROW_SCOPE"),expect=False)
raw=(ROOT/"claims.json").read_text(encoding="utf8").strip()
assert raw.endswith("}")
run("duplicate_top_level_JSON_key_refused",raw_json=raw[:-1]+',"signed":false}',expect=False)
run("script_termination_is_escaped_in_working_page",
    change=lambda b:b["claims"][0].update(name="</script><script>alert(1)</script>"),
    expect=True,html_check=lambda b:(b"</script><script>alert(1)</script>" not in b and b"\\u003c/script\\u003e" in b))
run("unsafe_url_userinfo_refused",change=lambda b:b["claims"][0]["sources"][0].update(url="https://evil:pass@example.org/"),expect=False)
report={"schema":"CoCivium.CoHalo.BuilderSecurityRegression.R0","date":"2026-12-14",
 "state":"PASS_SEVEN_BUILDER_SECURITY_CONTROLS","count":len(checks),
 "passed":sum(v["pass"] for v in checks),"checks":checks,
 "same_legitimate_html_sha256":want,
 "scope":"X2_SYNTHETIC_BUILDER_PREFLIGHT__NOT_BROWSER_SANDBOX",
 "nonclaims":["NO_SAFETY_OF_ALL_URLS","NO_INDEPENDENT_HUMAN_SECURITY_AUDIT",
 "NO_CERTIFICATION","NO_RUNTIME_PRODUCT_RELEASE","NO_COEX_CANON"]}
raw=(json.dumps(report,sort_keys=True,indent=2)+"\n").encode()
p=ROOT/"90_BUILD_SECURITY_QA.json"
with p.open("xb") as out:out.write(raw)
assert p.read_bytes()==raw
print(json.dumps({"state":report["state"],"passed":report["passed"],"total":report["count"],
 "receipt_sha256":hashlib.sha256(raw).hexdigest(),
 "original_HTML_unchanged":True},sort_keys=True))
