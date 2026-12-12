"""Pinned public-only FU startup composition; no personal memory import."""
import hashlib, sys, types
from pathlib import Path

PINS = {
 "work_view.py":"7a4942ec4a6fe18ab5c795803fea4cb84e0c4cdb9725664e4aaf6c6eca7921e7",
 "work_frontdoor.py":"addb6725b41b6ee1a979e8f348ba201305da9c3d684d75fa1f63ebb6fd3d0e4b",
 "cold_reader.py":"e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82",
 "work.json":"ef399982fc0a6cedbfb38a51e8399f6eabd3733fd9cc0b49d77f1d08ac93cd26",
}
WORK_ID="fu-local-comystery-20261210-r0"
def sha(raw):return hashlib.sha256(raw).hexdigest()
def attach(app, root):
    root=Path(root)
    contents={}
    for name,pin in PINS.items():
        with (root/name).open("rb") as f: raw=f.read(262145)
        if sha(raw)!=pin:raise ValueError("PUBLIC_WORK_PIN")
        contents[name]=raw
    modules={}
    for file in ("work_view.py","cold_reader.py","work_frontdoor.py"):
        name="_fu_public_work_r0_"+file[:-3]
        if name in sys.modules:raise ValueError("MODULE_COLLISION")
        m=types.ModuleType(name);m.__file__=str(root/file);sys.modules[name]=m
        modules[file]=m
        try:exec(compile(contents[file],m.__file__,"exec"),m.__dict__)
        except Exception:
            for x in modules.values():sys.modules.pop(x.__name__,None)
            raise
    old=list(app.router.routes)
    try:
        reader=modules["cold_reader.py"];view=modules["work_view.py"];front=modules["work_frontdoor.py"]
        if reader.parse(contents["work.json"])["work_id"]!=WORK_ID:raise ValueError("PUBLIC_WORK_ID")
        def decode(raw,pin,wid):
            o=reader.parse(raw)
            return dict(work_id=o["work_id"],name=o["name"],goal=o["goal"],
                        next_deed=o["next_deed"],source=o["source"],
                        authority="NONE",receiver_ack=False,automatic_adoption=False)
        source=view.WorkSource(WORK_ID,PINS["work.json"],root/"work.json","PUBLIC",decode)
        front.attach(app,view,[source])
    except Exception:
        app.router.routes[:]=old
        for x in modules.values():sys.modules.pop(x.__name__,None)
        raise
    return True
