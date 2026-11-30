from pathlib import Path
import subprocess,tempfile,json
RUN=Path(r"D:\CoCivium\CoFarm\CoPingPong_AutoPickup_20261130_R0\runs\20261130T121626374442Z")
EDGE=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
dest=RUN/"qa_narrow_500px.png"
with tempfile.TemporaryDirectory(prefix="coorb_500_") as profile:
    args=[EDGE,"--headless=new","--disable-gpu","--disable-extensions",
          "--disable-background-networking","--hide-scrollbars","--no-first-run",
          "--window-size=500,960","--user-data-dir="+profile,
          "--screenshot="+str(dest),(RUN/"CoOrb_proof.html").as_uri()]
    proc=subprocess.run(args,capture_output=True,timeout=35)
    raw=dest.read_bytes() if dest.exists() else b""
    print(json.dumps({"code":proc.returncode,"png":raw.startswith(b'\x89PNG\r\n\x1a\n'),
                      "width_px":int.from_bytes(raw[16:20],'big') if len(raw)>24 else None,
                      "height_px":int.from_bytes(raw[20:24],'big') if len(raw)>24 else None,
                      "dest":str(dest)}))
