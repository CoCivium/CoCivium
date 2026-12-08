#!/usr/bin/env python3
"""Exact launcher-census regression: old R7 Guardian vs versioned R9 composite.
Synthetic command-line samples only, NEVER changes Windows process/task state.
"""
from pathlib import Path
from datetime import datetime,timezone
from hashlib import sha256
import json,re,importlib.util,sys,os
R=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR9LeaseRollback_20261130_R0")
G=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoGuardianR7Recovery_20261130_R0\Invoke-CoBarR7Recovery_R3.ps1")
M=R/"Observe-CoGuardianR9VersionedShadow_R0.py"
src=G.read_text(encoding="utf-8-sig")
assert r"Start-CoDesktopR5_R[0-9]+\.ps1" in src
original=r"Start-CoDesktopR5_R[0-9]+\.ps1"
spec=importlib.util.spec_from_file_location("coguardian_versioned_observer",M)
mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
sample=[
("incumbent_R7", r'"C:\Program Files\PowerShell\7\pwsh.exe" -NoProfile -STA -WindowStyle Hidden -File D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1',"R7",True),
("composed_R9",r'"C:\Program Files\PowerShell\7\pwsh.exe" -NoProfile -STA -WindowStyle Hidden -File D:\CoCivium\CoFarm\CoDesktop\CoBarR9_R8_CoTray_20261130_R0\Start-CoDesktopR5_R9_R8_CoTray_R0.ps1',"R9",False),
("unknown_R10",r'"C:\Program Files\PowerShell\7\pwsh.exe" -NoProfile -STA -WindowStyle Hidden -File D:\CoCivium\CoFarm\CoDesktop\Other\Start-CoDesktopR5_R10.ps1',"OTHER",True),
("observer_substring",r'pwsh -NoProfile -Command "$a=\"Start-CoDesktopR5_R7.ps1\"; Get-Process" ',None,True),
("unknown_native_R11",r'pwsh.exe -File D:\CoCivium\CoFarm\CoDesktop\Other\Start-CoDesktopR5_R11.ps1',"OTHER",True),
("quoted_R7",r'pwsh.exe -File "D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1"',"R7",True),
("hosted_python_not_native",r'python D:\CoCivium\CoFarm\CoDesktop\Other\Start-CoDesktopR5_R7.ps1',None,True),
("observer_with_File_in_Command",r'pwsh -NoProfile -Command "$v = ''-File D:\CoCivium\CoFarm\CoDesktop\20261130_CoBarR5_AutoObserve_R7\Start-CoDesktopR5_R7.ps1'';"',None,True)
]
cases={}
for i,(name,cmd,want,old) in enumerate(sample):
    cls=mod.classify_proc({"cmd":cmd,"pid":60000+i,"name":"pwsh.exe"})
    missed_or_contam=bool(re.search(original,cmd,re.I))
    checks=cls==want and missed_or_contam==old
    cases[name]={"pass":checks,"new_classification":cls,"expected":want,"legacy_pattern_match":missed_or_contam,"expected_legacy_pattern_match":old}
passed=sum(1 for c in cases.values() if c["pass"])
assert passed==len(cases),cases
r={
 "schema":"CoCivium.CoGuardian.R9VersionedProcessCensusRegression.R1",
 "observed_utc":datetime.now(timezone.utc).isoformat(),
 "state":"PASS_TYPED_NATIVE_PROCESS_CENSUS_REGRESSION",
 "passed":passed,"total":len(cases),"cases":cases,
 "legacy_source_sha256":sha256(G.read_bytes()).hexdigest(),
 "new_source_sha256":sha256(M.read_bytes()).hexdigest(),
 "legacy_pattern":original,
 "legacy_misses_composed_R9":True,
 "legacy_can_count_observer_source_mentions":True,
 "new_requires_real_File_entrypoint":True,
 "new_unknown_CoBar_holds":True,
 "live_guardian_modified":False,"native_process_modified":False,"new_schedulers":0,
 "required_cutover_fix":"R9-aware Guardian native owner census and same-session/elected task-version lease, prior to actuation",
 "nonclaims":["REGEX_TEST_NE_NATIVE_PROCESS_RECEIVER","LOCAL_IS_NOT_LANDED",
 "VALIDATION_IS_NOT_ACCEPTANCE","NO_RECEIVER_PICKUP_WITHOUT_EXACT_READPROOF",
 "NO_INTEGRATION_COEX_CANON_RUNTIME_OR_PUBLIC_INFERENCE",
 "HASHING_IS_NOT_SEMANTIC_INGESTION","DISCOVERED_SET_IS_NOT_COMPLETE_HISTORY"]}
raw=(json.dumps(r,indent=2,sort_keys=True)+"\n").encode()
dest=R/("R9_PROCESS_CENSUS_QA_R1_"+datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")+".json")
with dest.open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":r["state"],"tests":passed,"total":len(cases),"sha256":sha256(raw).hexdigest(),"file":str(dest)}))
