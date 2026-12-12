# SPDX-License-Identifier: GPL-3.0-only
"""Exact R2 route and no-downgrade client over disposable loopback TCP.
Public source, synthetic model/memory helpers, no production port or data.
"""
import hashlib,http.server,json,pathlib,runpy,socket,subprocess,sys,tempfile,threading,time,urllib.request
import uvicorn
P=pathlib.Path
BASE="https://raw.githubusercontent.com/CoCivium/CoCivium/"
REV="12fe9e529b0362145d7f297fb1b54db344468dfd"
def blob(b):return hashlib.sha1(("blob "+str(len(b))+"\0").encode()+b).hexdigest()
def get(rev,path,pin):
    with urllib.request.urlopen(BASE+rev+"/"+path,timeout=10) as r:b=r.read(262145)
    if not 0<len(b)<=262144 or blob(b)!=pin:raise RuntimeError("SOURCE_PIN")
    return b
def main():
    client=P(__file__).with_name("ephemeral_client.py")
    c=runpy.run_path(str(client));checks={}
    def ck(k,v):
        if not v:raise RuntimeError("HOLD "+k)
        checks[k]=True
    def held(k,call,reason):
        try:call()
        except c["Hold"] as e:ck(k,str(e)==reason)
        else:raise RuntimeError("UNEXPECTED_ACCEPT "+k)
    raw=get("b0ae37d33a9cdeb107341aa658b733b758a62f1e","fu/fu_kernel.py","c614ab6c510ca44338d3e08f3ebb7a064599ad1b")
    prior=get("4f4f0e4877cdca9996021bc92cecffa1dde2e795","fu/fu_kernel.py","155bed53bf3f82bf547bc1a1d58ef55060e6eca4")
    donor=get(REV,"examples/fu_recovery_fixture_r0/request_exit_20261211/request_exit.py","cc7f3623e6d0020b8345d205e5e05ff224d2fe3c")
    qraw=get(REV,"examples/fu_recovery_fixture_r0/request_exit_20261212/qualify.py","5bedbc74fa24bb115d17c5e99f0359168151ae90")
    with tempfile.TemporaryDirectory(prefix="FU_EPHEMERAL_CLIENT_") as td:
        root=P(td);inp=root/"inputs";inp.mkdir();mem=root/"memory";mem.mkdir()
        qpath=inp/"qualify.py";qpath.write_bytes(qraw)
        donorpath=inp/"donor.py";donorpath.write_bytes(donor)
        q=runpy.run_path(str(qpath));candidate=q["compose"](raw,prior,donorpath)
        digest=hashlib.sha256(candidate).hexdigest()
        ck("exact_composed_candidate",digest=="553579896b87f4d8053fed79dbda331cb4d572387683cc55404c7bfb80522de1")
        app,calls=q["build_app"](candidate,mem)
        sock=socket.socket();sock.bind(("127.0.0.1",0));port=sock.getsockname()[1]
        server=uvicorn.Server(uvicorn.Config(app,log_level="critical",access_log=False,timeout_graceful_shutdown=2))
        t=threading.Thread(target=server.run,kwargs={"sockets":[sock]});t.start()
        msg=[{"role":"user","content":"Fictional FU source review."}]
        try:
            deadline=time.monotonic()+5
            while not server.started and t.is_alive() and time.monotonic()<deadline:time.sleep(.025)
            ck("actual_loopback_server",server.started)
            held("no_explicit_selection",lambda:c["submit"](msg,port=port),"EXPLICIT_NO_FU_MEMORY_SELECTION_REQUIRED")
            ck("no_request_before_selection",not calls)
            held("invalid_input_before_connect",lambda:c["submit"]([{"role":"system","content":"fictional"}],explicit=True,port=port),"MESSAGE_SHAPE")
            ck("no_invalid_model_call",not calls)
            result=c["submit"](msg,explicit=True,port=port)
            ck("actual_candidate_response",result["state"]=="RESPONSE_WITNESS_CONSISTENT")
            ck("real_tcp_one_model_helper",[x[0] for x in calls]==["model"])
            ck("no_inherited_memory",calls[0][2][1:]==msg and calls[0][2][0]["content"]==c["PROMPT"])
            ck("no_fixture_disk_effect",not list(mem.iterdir()))
            ck("backend_unknown",result["backend_retention"]=="UNKNOWN" and result["server_claim_independently_verified"] is False)
            ck("no_authority",result["authority"]=="NONE" and result["receiver_ack"] is False and result["retry_authorized"] is False)
            z=subprocess.run([sys.executable,"-I","-B",str(client),"--no-fu-memory","--port",str(port)],input=b"Fictional CLI question.",capture_output=True,timeout=10)
            ck("actual_cli_visible_selection",z.returncode==0 and b"backend retention UNKNOWN" in z.stderr)
            ck("actual_cli_reply",json.loads(z.stdout)["state"]=="RESPONSE_WITNESS_CONSISTENT" and len(calls)==2)
            ck("second_call_no_memory",all(x[0]=="model" for x in calls) and not list(mem.iterdir()))
        finally:
            server.should_exit=True;t.join(5);sock.close()
            if t.is_alive():raise RuntimeError("SERVER_STOP_HELD")
        with socket.socket() as probe:
            probe.settimeout(.5);ck("exact_candidate_stopped",probe.connect_ex(("127.0.0.1",port))!=0)
        paths=[]
        good={"object":"chat.completion","model":"fu","choices":[{"index":0,"finish_reason":"stop","message":{"role":"assistant","content":result["reply"]}}],"fu_receipt":result["fu_receipt"]}
        modes=[(302,"application/json",b"{}", "DEDICATED_ROUTE_HELD_HTTP_302"),
               (404,"application/json",b"{}", "DEDICATED_ROUTE_HELD_HTTP_404"),
               (200,"text/html",b"<html>legacy</html>","RESPONSE_MEDIA_TYPE"),
               (200,"application/json",json.dumps({k:v for k,v in good.items() if k!="fu_receipt"}).encode(),"INVALID_RESPONSE"),
               (200,"application/json",json.dumps({**good,"fu_receipt":{**good["fu_receipt"],"backend_retention":"NONE"}}).encode(),"WITNESS_MISMATCH"),
               (200,"application/json",json.dumps({**good,"fu_receipt":{**good["fu_receipt"],"response_sha256":"0"*64}}).encode(),"WITNESS_MISMATCH"),
               (200,"application/json",json.dumps({**good,"fu_receipt":{**good["fu_receipt"],"prompt_projection_sha256":"0"*64}}).encode(),"WITNESS_MISMATCH"),
               (200,"application/json",b'{"object":"x","object":"y"}',"AMBIGUOUS_RESPONSE"),
               (200,"application/json",b" "*262145,"RESPONSE_LIMIT")]
        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self,*a):pass
            def do_POST(self):
                paths.append(self.path)
                self.rfile.read(int(self.headers["Content-Length"]))
                status,typ,data,_=modes[len(paths)-1]
                self.send_response(status);self.send_header("Content-Type",typ);self.send_header("Content-Length",str(len(data)))
                if status==302:self.send_header("Location","/v1/chat/completions")
                self.end_headers()
                try:self.wfile.write(data)
                except (BrokenPipeError,ConnectionResetError):pass
        with http.server.ThreadingHTTPServer(("127.0.0.1",0),Handler) as srv:
            t=threading.Thread(target=srv.serve_forever);t.start()
            try:
                for i,(_,_,_,reason) in enumerate(modes):
                    held("negative_"+str(i)+"_"+reason,lambda:c["submit"](msg,explicit=True,port=srv.server_port),reason)
                ck("exact_one_request_per_negative",paths==[c["ROUTE"]]*len(modes))
            finally:srv.shutdown();t.join(3)
    print(json.dumps({"state":"FU_EPHEMERAL_CLIENT_TCP_REHEARSAL","matched":len(checks),"checks":checks,
        "client_blob":blob(client.read_bytes()),"qa_blob":blob(P(__file__).read_bytes()),
        "donor_revision":REV,"candidate_sha256":digest,"scope":"Exact composed R2 route, temporary TCP and synthetic helpers; JSON client, no real inference, production activation, authentication, backend storage or independent privacy assurance.",
        "authority":"NONE","backend_retention":"UNKNOWN"},sort_keys=True))
if __name__=="__main__":main()
