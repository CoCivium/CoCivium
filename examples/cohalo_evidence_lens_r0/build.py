#!/usr/bin/env python3
"""Build CoHalo offline page from a sole source ledger; no network, no source clobber."""
from pathlib import Path
from validate_ledger import load_ledger,validate_claims
import json,hashlib
HERE=Path(__file__).resolve().parent
MARKER="__CLAIMS_JSON__"
def main():
 template=(HERE/"index.template.html").read_text(encoding="utf-8")
 raw=(HERE/"claims.json").read_bytes()
 claims=load_ledger(HERE/"claims.json")
 validate_claims(claims)
 if claims.get("schema")!="CoCivium.CoLineage.CoHalo.PublicClaimLedger.R0":raise ValueError("BAD_SCHEMA")
 if template.count(MARKER)!=1:raise ValueError("MARKER_NOT_EXACTLY_ONCE")
 safe=json.dumps(claims,ensure_ascii=True,sort_keys=True,separators=(",",":"))
 safe=safe.replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
 output=template.replace(MARKER,safe).encode("utf-8")
 path=HERE/"index.html"
 with path.open("xb") as f:f.write(output)
 if path.read_bytes()!=output:raise RuntimeError("READBACK_MISMATCH")
 print(json.dumps({"schema":claims["schema"],"claims":len(claims["claims"]),
 "ledger_sha256":hashlib.sha256(raw).hexdigest(),
 "html_sha256":hashlib.sha256(output).hexdigest(),
 "built":"EXCLUSIVE_CREATE_LOCAL_ONLY"},sort_keys=True))
if __name__=="__main__":main()
