from pathlib import Path
from hashlib import sha256
import json,os
r9=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoBarR9_OneOwnerHostCandidate_20261130_R0")
menu=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_MenuAdapter_R0_20261130\CoTrayToolsAdapter_R1.ps1")
out=Path(r"D:\CoCivium\CoFarm\CoDesktop\CoSingleTray_R9Composition_20261130_R0")
def h(b):return sha256(b).hexdigest()
manifest_raw=(r9/"BUILD_HOST_R9_R0.json").read_bytes()
assert h(manifest_raw)=="42a04e60a945c97ab1d166654dd50e6009fdd6717b9a8e52ba6b9f9f5cf051e5"
m=json.loads(manifest_raw)
assert m["lifecycle"]=="VERIFIED_LOCAL_CANDIDATE_NOT_STARTED" and m["runtime_started"] is False
pins=m["derived_files"]
for n,metadata in pins.items():
 b=(r9/n).read_bytes()
 assert h(b)==metadata["sha256"],("SOURCE_PIN_CHANGED",n)
 if n=="Start-CoDesktopR5_R9.ps1":continue
 with (out/n).open("xb") as f:f.write(b);f.flush();os.fsync(f.fileno())
menu_bytes=menu.read_bytes()
assert h(menu_bytes)=="7792c74d78dc6ce18c59917d2e07019d49dc79ae97410c6db9e7b970eb990913"
with (out/menu.name).open("xb") as f:f.write(menu_bytes);f.flush();os.fsync(f.fileno())
s=(r9/"Start-CoDesktopR5_R9.ps1").read_text(encoding="utf-8-sig")
a='. "$PSScriptRoot\\CoAutoObserveR7.ps1"'
b="    $item=$menu.Items.Add('Hide orb');$item.Add_Click({$orb.Hide()})"
assert s.count(a)==1 and s.count(b)==1,("SOURCE_LAYOUT_DRIFT",s.count(a),s.count(b))
s=s.replace(a,a+'\n. "$PSScriptRoot\\CoTrayToolsAdapter_R1.ps1"')
s=s.replace(b,b+"\n    Add-CoTrayR0ToolsMenu -RootMenu $menu")
name="Start-CoDesktopR5_R9_PlusCoTrayR1.ps1"
raw=s.encode("utf-8")
with (out/name).open("xb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
receipt={"schema":"CoCivium.CoSingleTray.R9.MenuRebaseSource.R0",
"state":"PASS_PINNED_R9_MENU_COMPOSITION_NOT_ELECTED",
"r9_build_sha256":h(manifest_raw),
"original_R9_sha256":pins["Start-CoDesktopR5_R9.ps1"]["sha256"],
"derived_menu_R9_sha256":h(raw),
"adapter_sha256":h(menu_bytes),"source_files_qualified":len(pins),
"live_owner_changed":False,"guardian_changed":False,"release_work_id_spent":False,
"same_host_single_owner_mutex_inherited":True,
"R8_exit_intent_not_composed":True,
"R9_guardian_lease_and_rollback":"HOLD_NOT_READY",
"native_R9_started":False,"new_tasks":0,
"no_external_effects":True}
rb=(json.dumps(receipt,indent=2)+"\n").encode()
with (out/"BUILD_R9_MENU_R0.json").open("xb") as f:f.write(rb);f.flush();os.fsync(f.fileno())
print(json.dumps({"state":receipt["state"],"derived_sha256":receipt["derived_menu_R9_sha256"],
"source_files_qualified":len(pins),"receipt_sha256":h(rb)}))
