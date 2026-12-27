#!/usr/bin/env python3
"""Normalize XML declaration only; leave original pinned bytes immutable.
A parseable restore candidate is not an executed or rehearsed rollback.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,re,os,xml.etree.ElementTree as ET
ROOT=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0")
PRE=ROOT/"GUARDIAN_R9_PREFLIGHT_20261130T1639168301074Z.json"
R=json.loads(PRE.read_bytes())
old=Path(R["private_snapshot_path"]);orig=old.read_bytes()
assert sha256(orig).hexdigest()==R["private_snapshot_sha256"],"SOURCE_DRIFT"
t=orig.decode("utf-8-sig")
decl=re.match(r'^\s*<\?xml[^>]*\?>',t)
assert decl,"XML_DECLARATION_NOT_PRESENT"
declaration=decl.group(0)
assert re.search(r'\bencoding=(["\'])utf-16\1',declaration,flags=re.I),declaration
fixed_declaration=re.sub(r'\bencoding=(["\'])utf-16\1','encoding="utf-8"',declaration,count=1,flags=re.I)
normal=fixed_declaration+t[len(declaration):]
nb=normal.encode("utf-8")
n=ET.fromstring(nb)
assert n.tag.endswith("Task"),n.tag
# Validate preservation of entire semantic XML body, not one happy-path attribute.
assert t[len(declaration):]==normal[len(fixed_declaration):]
assert normal.count("CoGuardianPlusR7_R6.vbs")==1
assert "MSFT_TaskTimeTrigger" not in normal # CIM class names are not XML serialized tags
assert "TimeTrigger" in normal and "LogonTrigger" in normal
stamp=datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
target=ROOT/("GuardianTaskRestoreUtf8_"+stamp+".xml")
with target.open("xb") as f:f.write(nb);f.flush();os.fsync(f.fileno())
assert ET.fromstring(target.read_bytes()).tag.endswith("Task")
record={"schema":"CoCivium.CoGuardian.R9LeaseRollback.EncodingCorrectRestoreCandidate.R0",
"observed_utc":datetime.now(timezone.utc).isoformat(),
"state":"PASS_NORMALIZED_RESTORE_XML_PARSE_ONLY",
"original_xml_file":str(old),"original_sha256":sha256(orig).hexdigest(),
"original_encoding_declaration":"utf-16","original_actual_byte_encoding":"utf-8",
"original_parser_status":"HOLD_STRICT_PARSER_REJECTED_ENCODING_MISMATCH",
"normalized_file":str(target),"normalized_sha256":sha256(nb).hexdigest(),
"normalized_encoding_declaration":"utf-8","normalized_byte_encoding":"utf-8",
"semantic_body_unchanged_except_xml_encoding_declaration":True,
"xml_root":n.tag,"test_scope":"BYTE_PARSE_AND_XML_SEMANTIC_BODY_ONLY",
"restore_execution":"NOT_EXECUTED","task_mutation":False,
"rollback_transaction":"NOT_REHEARSED", "new_tasks":0, "external_sends":0,
"nonclaims":["PARSEABLE_XML_NE_TASK_RESTORE_PROVEN","LOCAL_IS_NOT_LANDED",
"VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
"NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE","HASHING_IS_NOT_SEMANTIC_INGESTION",
"DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
blob=(json.dumps(record,indent=2,sort_keys=True)+"\n").encode()
receipt=ROOT/("NORMALIZED_XML_RECEIPT_"+stamp+".json")
with receipt.open("xb") as f:f.write(blob);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":record["state"],"normalized_sha256":record["normalized_sha256"],
"receipt_sha256":sha256(blob).hexdigest(),"receipt":str(receipt),"file":str(target)}))
