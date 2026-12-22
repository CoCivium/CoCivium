#!/usr/bin/env python3
"""Bounded machine-readable external prior-art crosswalk audit; URLs not independently fetched here."""
import json,copy,re,hashlib
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parent
p=ROOT/"EXTERNAL_ANTECEDENTS_R0.json"
d=json.loads(p.read_text(encoding="utf8"))
checks=[]
def ok(name,boolean):
 checks.append({"check":name,"pass":bool(boolean)})
 if not boolean:raise RuntimeError("CHECK_FAILED:"+name)
list_=d["external_work"]
ok("eight_unique_external_public_works",len(list_)==8 and len({x["id"] for x in list_})==8)
ok("every_work_has_source_and_distinction",all(x["source_url"].startswith("https://") and x["overlap"] and x["difference"] for x in list_))
ok("no_historical_first_claim",d["independent_world_first_claims"]==0 and all(x["novelty_claim"]=="NONE" for x in list_))
ok("no_unqualified_ancestor_date",all(x["reference_date"] is None or date.fromisoformat(x["reference_date"] if len(x["reference_date"])==10 else x["reference_date"]+"-01-01")<=date(2026,12,14) for x in list_))
ok("solid_is_community_group_not_W3C_rec",next(x for x in list_ if x["id"]=="solid")["date_type"].find("not W3C")>=0)
ok("VC_existing_does_not_claim_implemented",next(x for x in list_ if x["id"]=="w3c-vc-v2")["difference"].find("unsigned")>=0)
ok("open_badges_ne_certification",next(x for x in list_ if x["id"]=="open-badges-v3")["difference"].find("does not issue")>=0)
ok("activitypub_ref_is_W3C_recommendation",next(x for x in list_ if x["id"]=="activitypub")["reference_date"]=="2018-01-23")
ok("prov_existing_2013",next(x for x in list_ if x["id"]=="prov-o")["reference_date"]=="2013-04-30")
ok("attribution_comparison_not_global_search",d["classification"]=="BOUNDED_PRIMARY_SOURCE_COMPARISON_NOT_GLOBAL_PRIOR_ART_SEARCH")
ok("each_entry_scoped_to_known_claim",all(set(x["relates_to"])<={"project-root","cohalo","cotog","portable-work","priority","gdside"} for x in list_))
ok("no_approval_claim",d["publisher_approval"] is False)
# Negative control for accidental invented chronological superiority.
mutated=copy.deepcopy(d);mutated["external_work"][0]["novelty_claim"]="CoCivium invented provenance first"
ok("synthetic_priority_injection_detected",not all(x["novelty_claim"]=="NONE" for x in mutated["external_work"]))
out={"schema":"CoCivium.CoRoot.ExternalAntecedentsDataQA.R0",
"state":"PASS_BOUNDED_EXTERNAL_SOURCE_CROSSWALK_CONTRACT",
"passed":sum(c["pass"] for c in checks),"total":len(checks),
"checks":checks,"crosswalk_sha256":hashlib.sha256(p.read_bytes()).hexdigest(),
"proof_scope":"AUTHOR_CHECKED_PRIMARY_SOURCES_AND_BOUNDED_MACHINE_SCHEMA__NO_COMPLETE_PRIOR_ART_SURVEY",
"human_historical_originality_review":"NOT_PERFORMED",
"nonclaims":["NO_GLOBAL_FIRST_PROOF","NO_STANDARDS_IMPLEMENTATION","NO_LICENSING_FINDING","NO_COEX_CANON_RUNTIME"]}
b=(json.dumps(out,sort_keys=True,indent=2)+"\n").encode()
q=ROOT/"90_EXTERNAL_ANTECEDENTS_QA.json"
with q.open("xb") as f:f.write(b)
assert q.read_bytes()==b
print(json.dumps({"passed":out["passed"],"total":out["total"],"receipt_sha256":hashlib.sha256(b).hexdigest()}))
