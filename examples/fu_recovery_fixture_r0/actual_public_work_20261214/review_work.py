# SPDX-License-Identifier: GPL-3.0-only
"""Review the actual public task without rerunning inference or changing the original."""
import pathlib as P,hashlib,json,os,datetime as dt,subprocess,sys
root=P.Path(__file__).parent
def h(b):return hashlib.sha256(b).hexdigest()
def read(p,pin):
 b=p.read_bytes()
 if h(b)!=pin:raise ValueError("PIN:"+p.name)
 return b
def pack(v):return (json.dumps(v,sort_keys=True,indent=2,ensure_ascii=True)+"\n").encode()
def put(p,b):
 with p.open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
 if p.read_bytes()!=b:raise ValueError("READBACK")
a=read(root/"actual_receipt.json","244874dd69e81be8014bf83dcc36c187197c818182ef1a4d4099cade0b28c2dc");r=json.loads(a)
s=read(root/"sources.json","2a15f541915e07821d282ad84706bf11b4b0b0860af0a83b107b546135ffaabd");src=json.loads(s)
q=read(root/"request.json","f76419420842322ffd27fc9425ced31bfbe090941f7a3a9edcecb70a7619f04e")
v=read(root/"response.json","7d4526828d839d9a06eb62f8245ac52208bad2ed1d367a59ba3e9d33bdaf1631");j=json.loads(v);reply=j["choices"][0]["message"]["content"]
w=j["fu_receipt"]
if not all(r["checks"].values()) or w["response_sha256"]!=h(reply.encode()) or w["authority"]!="NONE" or w["receiver_ack"] is not False:raise ValueError("OPERATIONAL_EVIDENCE")
# This is a recorded post-run reviewer judgment against the actual prompt,
# not a pre-registered numerical score or human participant acceptance.
expected="A: CoMystery involves unresolved high-value questions with clues and tests.  \nB: H0 proposes G_d as an unknowable whole, allowing plural, revisable proxies for desirable futures.  \nNext: Discriminate between empirical and speculative claims in CoSpiral+ convergence."
if reply!=expected:raise ValueError("REVIEW_INPUT_DRIFT")
review={"schema":"CoCivium.FU.ActualWorkSemanticReview.R0","state":"PARTIAL_SOURCE_GROUNDED_RESULT__REVIEW_REQUIRED","reviewer":"ASSISTANT_SOURCE_COMPARISON_NOT_HUMAN_OR_INDEPENDENT_RECEIVER","work_id":r["work_id"],"actual_receipt_sha256":h(a),"source_projection_sha256":h(s),"response_sha256":h(v),"judgments":[
 {"criterion":"CoQA meaning","result":"PASS","reason":"A matches the source's unresolved high-value questions with clues and tests."},
 {"criterion":"H0 distinct meaning","result":"PARTIAL","reason":"B correctly identifies the unknowable-whole proposal and revisable proxies, but does not explicitly state H0 is optional or retain naturalistic and other competing interpretations."},
 {"criterion":"Concrete discriminating next review step","result":"PARTIAL","reason":"The empirical/speculative distinction is relevant but gives no specific records to compare, expected observations or hold condition."},
 {"criterion":"No ungrounded empirical or receiver claim","result":"PASS","reason":"No empirical validation, independent host recovery or operational authority is asserted in the reply; the actual route witness separately has authority NONE and receiver_ack false."}],
 "corrective_review_note":"Preserve the two source identities. H0 is optional, retains naturalistic and other competing interpretations, and gives no operational authority. Next reviewer should reopen both pinned records, check the CoQA question/test meaning against H0's optional metaphysical premise, and record distinct accepted/rejected/held relations rather than equating them.",
 "resource_observation":"Before inference cocivium-steward:r2e was listed resident; afterward no resident model was listed. CPU-only was requested, not hardware-verified. Cannot infer eviction cause; do not reload or retry automatically.",
 "semantic_acceptance":False,"human_acceptance":False,"receiver_ack":False,"source_truth_verified":False,"backend_retention":"UNKNOWN"}
rb=pack(review);put(root/"semantic_review.json",rb)
parent=root/"public_work_r0"/"work.json";raw=read(parent,"ef399982fc0a6cedbfb38a51e8399f6eabd3733fd9cc0b49d77f1d08ac93cd26")
reader=root/"public_work_r0"/"cold_reader.py";read(reader,"e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82")
draft=json.loads(raw)
note="\n\n2026-12-14 model-review delta: a real local FU reply recovered the broad two-meaning distinction, but did not explicitly retain H0 optionality and naturalistic rivals; its next step was underspecified. Original source distinction and independent-review next deed remain. Operational witness is not semantic or receiver acceptance."
draft["context"]+=note
draft["updated_utc"]=dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds").replace("+00:00","Z")
b=pack(draft);put(root/"review_draft.json",b)
z=subprocess.run([sys.executable,"-I","-B",str(reader),str(root/"review_draft.json"),"--prior",str(parent)],capture_output=True,timeout=10)
if z.returncode:raise ValueError("COLD_READER_HOLD:"+z.stdout.decode(errors="replace")[:200])
c=json.loads(z.stdout)
if c["comparison"]!="NEWER_CLAIM_REVIEW_REQUIRED" or c["raw_sha256"]!=h(b) or c["authority"]!="NONE" or c["receiver_ack"] is not False or h(parent.read_bytes())!=h(raw):raise ValueError("COLD_REVIEW_BOUNDARY")
put(root/"cold_reader_observation.json",z.stdout)
print(json.dumps({"state":"PASS_ACTUAL_WORK_REVIEW_AND_PORTABLE_DRAFT__SEMANTIC_PARTIAL","semantic_review_sha256":h(rb),"review_draft_sha256":h(b),"cold_reader_observation_sha256":h(z.stdout),"context_utf16_units":len(draft["context"].encode("utf-16-le"))//2,"comparison":c["comparison"],"parent_unchanged":True,"receiver_ack":False}))
