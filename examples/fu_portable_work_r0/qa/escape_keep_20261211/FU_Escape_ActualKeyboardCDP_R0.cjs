/* FU unmodified real file:// Edge CDP inspection. No injection into source HTML. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),os=require("node:os"),cp=require("node:child_process"),crypto=require("node:crypto"),url=require("node:url");
const PIN=process.env.FU_EXPECTED_GIT||"b7c41c132db55f2d045a63286fd6633ea13c2cbd";
const APP=process.env.FU_HTML_PATH||path.join(__dirname,"baseline.html");
const EDGE="C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
const bytes=fs.readFileSync(APP),blob=crypto.createHash("sha1").update(Buffer.concat([Buffer.from("blob "+bytes.length+"\0"),bytes])).digest("hex");
if(blob!==PIN)throw Error("SOURCE_PIN_DRIFT "+blob);
if(!fs.existsSync(EDGE)||typeof WebSocket!=="function")throw Error("EDGE_OR_WEBSOCKET_UNAVAILABLE");
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"fu-source-cdp-")),profile=path.join(temp,"profile"),checks={},requests=[],exceptions=[];
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let proc=null,ws=null,seq=0;
const pending=new Map();
function send(method,params={},sessionId){
 return new Promise((resolve,reject)=>{
  const id=++seq,timeout=setTimeout(()=>{pending.delete(id);reject(Error("TIMEOUT "+method))},11000);
  pending.set(id,{resolve,reject,timeout});
  const obj={id,method,params};if(sessionId)obj.sessionId=sessionId;
  ws.send(JSON.stringify(obj));
 });
}
function message(e){
 let m;try{m=JSON.parse(String(e.data))}catch(x){exceptions.push("BAD_CDP_JSON");return}
 if(m.id){const p=pending.get(m.id);if(!p)return;pending.delete(m.id);clearTimeout(p.timeout);m.error?p.reject(Error(m.error.message)):p.resolve(m.result||{});return}
 if(m.method==="Network.requestWillBeSent")requests.push(m.params?.request?.url||"");
 if(m.method==="Runtime.exceptionThrown")exceptions.push(String(m.params?.exceptionDetails?.text||"JS_EXCEPTION"));
}
async function evaluate(session,expression){
 const r=await send("Runtime.evaluate",{expression,returnByValue:true,awaitPromise:true,userGesture:true},session);
 if(r.exceptionDetails)throw Error("PAGE_EXCEPTION "+String(r.exceptionDetails.exception?.description||r.exceptionDetails.text));
 return r.result?.value;
}
async function browserChecks(){
 const g=id=>document.getElementById(id),checks={},check=(k,x)=>checks[k]=!!x;
 const sleep=ms=>new Promise(r=>setTimeout(r,ms));
 check("file_scheme",location.protocol==="file:");
 check("unmodified_source_path",["/baseline.html","/candidate.html"].some(end=>decodeURI(location.pathname).toLowerCase().endsWith(end)));
 check("one_original_inline_script",document.scripts.length===1&&!document.scripts[0].src);
 check("first_use_page",document.title.includes("Ficus Unbound")&&!!g("workform")&&!!g("replace-review"));
 g("example").click();
 check("clean_example_no_modal",g("replace-review").hidden&&g("name").value.startsWith("Can an IA"));
 g("prepare").click();
 check("first_prepare_honest",g("feedback").textContent.includes("Local draft prepared")&&g("output").textContent.includes("RECEIVER ACK: FALSE"));
 g("goal").value="Human correction, keep this";
 g("goal").dispatchEvent(new Event("input",{bubbles:true}));
 check("editor_dirty_state_visible",g("projection-state").textContent.includes("Editor changes are not included yet"));
 g("example").click();
 check("replacement_requires_review",!g("replace-review").hidden&&g("goal").value==="Human correction, keep this");
 check("focus_defaults_keep",document.activeElement.id==="keep-work");
 g("keep-work").click();
 check("keep_preserves_editor",g("goal").value==="Human correction, keep this"&&g("replace-review").hidden);
 g("example").click();g("replace-work").click();
 check("deliberate_replace_changes_work",g("goal").value!=="Human correction, keep this"&&g("replace-review").hidden);
 check("stale_projection_cleared",g("output").textContent.includes("Your portable draft will appear here"));
 g("prepare").click();
 let captured=null;
 const native=URL.createObjectURL.bind(URL);
 URL.createObjectURL=b=>{captured=b;return native(b)};
 g("export").click();
 let draft={};
 try{draft=JSON.parse(await captured.text())}catch(e){}
 check("export_no_authority",!!draft.work_id&&draft.authority==="NONE"&&draft.consent===false&&draft.receiver_ack===false&&draft.execution==="NOT_EXECUTED");
 check("first_created_updated_equal",draft.created_utc===draft.updated_utc);
 async function upload(raw){
  const file=new File([raw],"fixture.json",{type:"application/json"}),dt=new DataTransfer();dt.items.add(file);
  g("feedback").textContent="PENDING";g("import").files=dt.files;g("import").dispatchEvent(new Event("change",{bubbles:true}));
  for(let i=0;i<70&&g("feedback").textContent==="PENDING";i++)await sleep(35);
  return g("feedback").textContent;
 }
 const msg=await upload(JSON.stringify({...draft,goal:"Another same-ID note"}));
 check("conflict_review",msg.includes("Review replacement")&&!g("replace-review").hidden&&g("replace-detail").textContent.includes("different contents"));
 check("conflict_not_clobber",g("goal").value===draft.goal);
 g("keep-work").click();
 check("keep_after_import",g("goal").value===draft.goal);
 const forged=await upload(JSON.stringify({...draft,authority:"EXECUTE"}));
 check("forged_authority_denied",forged.startsWith("Import rejected:")&&g("replace-review").hidden);
 g("forget").click();
 check("local_clear",g("goal").value===""&&g("output").textContent.includes("Your portable draft will appear here"));
 check("language_en",document.documentElement.lang==="en");
 check("no_password_input",!document.querySelector("input[type=password]"));
 return {checks,origin:location.href};
}
async function main(){
 proc=cp.spawn(EDGE,["--headless=new","--disable-gpu","--no-first-run","--no-default-browser-check","--disable-background-networking","--disable-component-update","--disable-extensions","--no-proxy-server","--remote-debugging-port=0","--user-data-dir="+profile,"about:blank"],{windowsHide:true,stdio:"ignore"});
 const active=path.join(profile,"DevToolsActivePort");
 let port,endpoint;
 for(let i=0;i<100;i++){
  if(proc.exitCode!==null)throw Error("EDGE_EXIT_EARLY");
  if(fs.existsSync(active)){
   const chunks=fs.readFileSync(active,"utf8").trim().split(/\r?\n/);
   if(chunks.length>=2){port=+chunks[0];endpoint=chunks[1];break;}
  }
  await sleep(100);
 }
 if(!port||!endpoint)throw Error("CDP_ENDPOINT_NOT_ESTABLISHED");
 ws=new WebSocket("ws://127.0.0.1:"+port+endpoint);
 ws.onmessage=message;
 await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject;setTimeout(()=>reject(Error("WS_OPEN_TIMEOUT")),8000)});
 const address=url.pathToFileURL(APP).href;
 const target=await send("Target.createTarget",{url:address});
 const attached=await send("Target.attachToTarget",{targetId:target.targetId,flatten:true});
 const sid=attached.sessionId;
 await send("Page.enable",{},sid);await send("Runtime.enable",{},sid);await send("Network.enable",{},sid);
 let ready=false;
 for(let i=0;i<80;i++){try{ready=await evaluate(sid,"document.readyState==='complete'&&!!document.getElementById('workform')");if(ready)break;}catch(e){}await sleep(100)}
 if(!ready)throw Error("FU_PAGE_NEVER_LOADED");
 const page=await evaluate(sid,"("+browserChecks.toString()+")()");
 for(const [k,v] of Object.entries(page.checks))checks[k]=v;
 checks.cdp_page_url_matches_exact_source_file=page.origin===address;
 const beforeEscape=await evaluate(sid,`(function(){
   const g=id=>document.getElementById(id);
   g("example").click();g("prepare").click();
   g("goal").value="Keep this human correction";
   g("goal").dispatchEvent(new Event("input",{bubbles:true}));
   g("example").click();
   return {review:!g("replace-review").hidden,focus:document.activeElement.id,value:g("goal").value};
 })()`);
 checks.escape_precondition_review_open=beforeEscape.review&&beforeEscape.focus==="keep-work"&&beforeEscape.value==="Keep this human correction";
 await send("Input.dispatchKeyEvent",{type:"keyDown",key:"Escape",code:"Escape",windowsVirtualKeyCode:27,nativeVirtualKeyCode:27},sid);
 await send("Input.dispatchKeyEvent",{type:"keyUp",key:"Escape",code:"Escape",windowsVirtualKeyCode:27,nativeVirtualKeyCode:27},sid);
 const afterEscape=await evaluate(sid,`(function(){
   const g=id=>document.getElementById(id);
   return {hidden:g("replace-review").hidden,focus:document.activeElement.id,value:g("goal").value,
           status:g("feedback").textContent};
 })()`);
 checks.escape_closes_review=afterEscape.hidden;
 checks.escape_keeps_unsaved_human_correction=afterEscape.value==="Keep this human correction";
 checks.escape_restores_initiating_focus=afterEscape.focus==="example";
 checks.escape_announces_keep=afterEscape.status.includes("Current work kept");
 const previous=afterEscape.value;
 await send("Input.dispatchKeyEvent",{type:"keyDown",key:"Escape",code:"Escape",windowsVirtualKeyCode:27,nativeVirtualKeyCode:27},sid);
 await send("Input.dispatchKeyEvent",{type:"keyUp",key:"Escape",code:"Escape",windowsVirtualKeyCode:27,nativeVirtualKeyCode:27},sid);
 checks.escape_without_review_no_mutation=(await evaluate(sid,"document.getElementById('goal').value"))===previous;
 checks.no_external_requests_observed=requests.every(x=>!/^https?:/i.test(x));
 checks.no_page_exceptions=exceptions.length===0;
 const passed=Object.values(checks).filter(Boolean).length,total=Object.keys(checks).length;
 const receipt={schema:"CoCivium.CoFU.EscapeKeepCandidate.CDPTest.R0",observed_utc:new Date().toISOString(),source_git_blob_sha1:PIN,source_bytes:bytes.length,original_file_url:address,
  browser:"Microsoft Edge Windows 11 X2; unmodified original app source file opened using file:// under temporary isolated CDP profile",
  mode:"EXACT_ORIGINAL_FILE_NAVIGATION__CDP_EXTERNAL_TEST_INTERACTION__NO_PAGE_SOURCE_INSTRUMENTATION",
  checks,passed,total,state:passed===total?"PASS_UNMODIFIED_FILE_ORIGIN_CDP":"HOLD_FAILURE",
  network_requests:requests.map(x=>x.slice(0,180)),page_exceptions:exceptions,
  effects:{new_schedulers:0,model_calls:0,external_sends_by_fu_app:0,live_cobar_edits:0},
  nonclaims:["UNMODIFIED_SOURCE_NAVIGATION_NE_HUMAN_FIRST_USE","CDP_TEST_ACTIONS_NE_HUMAN_ACCESSIBILITY","X2_NE_INDEPENDENT_SECOND_USER_CONTROLLED_DEVICE","NO_FU_WORKID_RECEIVER_ACK","NO_DEPLOYMENT_COEX_OR_CANON"]};
 const receiptPath=path.join(__dirname,"FU_ESCAPE_"+(process.env.FU_CASE||"UNKNOWN")+"_RECEIPT_R0.json");
 fs.writeFileSync(receiptPath,JSON.stringify(receipt,null,2)+"\n",{flag:"wx"});
 console.log(JSON.stringify({state:receipt.state,passed,total,source_blob:PIN,readproof:receiptPath,failed_checks:Object.keys(checks).filter(k=>!checks[k]),original_file_url:address}));
 if(passed!==total)process.exitCode=2;
}
main().catch(e=>{console.log(JSON.stringify({state:"HOLD_CDP_QA",error:String(e?.stack||e),checks}));process.exitCode=2}).finally(async()=>{
 try{if(ws&&ws.readyState===1)ws.close()}catch(e){}
 try{if(proc)proc.kill()}catch(e){}
 try{fs.rmSync(temp,{recursive:true,force:true,maxRetries:2,retryDelay:100})}catch(e){}
});
