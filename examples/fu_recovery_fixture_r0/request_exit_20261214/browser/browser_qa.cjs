/* SPDX-License-Identifier: GPL-3.0-only
 * Disposable browser/client fixture; no real inference or FU service.
 * Run by qualify_client.py with a dynamically allocated loopback origin.
 */
"use strict";
const fs=require("fs"),path=require("path"),os=require("os"),crypto=require("crypto");
const pp=require(process.env.FU_PUPPETEER||"puppeteer");
const origin=process.argv[2],route="/fu/v1/ephemeral/chat/completions";
if(!/^http:\/\/127\.0\.0\.1:\d+$/.test(origin))throw Error("Fixture loopback origin required");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"FU_Client_"));
const checks={},versions={},requests=[],errors=[];let edge,ff,download;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function check(n,v){checks[n]=!!v;if(!v)throw Error(n)}
const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
async function configure(mode){const r=await fetch(origin+"/qa/mode",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({mode}),redirect:"error"});if(!r.ok)throw Error("fixture mode")}
async function status(){return (await fetch(origin+"/qa/status",{redirect:"error"})).json()}
async function waitText(p,s){await p.waitForFunction(s=>document.querySelector("#status").textContent.includes(s),{timeout:7000},s)}
const enabled=(p,id)=>p.$eval(id,e=>!e.disabled);
async function input(p,text){await p.$eval("#question",(e,t)=>{e.value=t;e.dispatchEvent(new Event("input",{bubbles:true}))},text)}
async function submit(p,text){
 await input(p,text);await p.click("#none");await p.click("#send");
}
async function launch(engine,width){
 const firefox=engine==="firefox";
 const b=await pp.launch(firefox?{browser:"firefox",headless:true,executablePath:process.env.FU_FIREFOX_EXE,userDataDir:path.join(tmp,"ff")}:{headless:true,executablePath:process.env.FU_EDGE_EXE,userDataDir:path.join(tmp,"edge"),args:["--disable-background-networking","--disable-sync","--no-first-run"]});
 const p=await b.newPage();await p.setViewport({width,height:900});versions[engine]=await b.version();
 p.on("pageerror",e=>errors.push(String(e)));
 p.on("request",r=>requests.push({engine,url:r.url(),method:r.method(),body:!firefox&&r.method()==="POST"?r.postData():null}));
 if(!firefox){await p.setRequestInterception(true);p.on("request",r=>r.url().startsWith(origin+"/")||r.url().startsWith("blob:")||r.url().startsWith("data:")?r.continue():r.abort())}
 await p.goto(origin+"/",{waitUntil:"load"});return {b,p};
}
(async()=>{try{
 edge=await launch("edge",390);const p=edge.p;
 check("mobile_layout",await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 check("initial_no_selection_or_send",!await p.$eval("#none",e=>e.checked)&&!await enabled(p,"#send")&&!await enabled(p,"#save")&&(await status()).attempts===0);
 await input(p,"Fictional question");
 check("text_alone_cannot_send",!await enabled(p,"#send"));
 await p.evaluate(()=>document.querySelector("#request").dispatchEvent(new Event("submit",{bubbles:true,cancelable:true})));
 await sleep(150);check("unselected_submit_no_request",(await status()).attempts===0);
 await p.focus("#none");await p.keyboard.press("Space");
 check("explicit_keyboard_selection",await enabled(p,"#send"));
 await p.focus("#send");await p.keyboard.press("Enter");await waitText(p,"Response and witness match");
 const a=await status();check("one_actual_ephemeral_request",a.attempts===1&&a.legacy===0&&a.calls.filter(x=>x==="model").length===1);
 check("mode_consumed_after_request",!await p.$eval("#none",e=>e.checked)&&!await enabled(p,"#send"));
 const sent=requests.find(x=>x.method==="POST");
 check("exact_path_and_request_markers",sent.url===origin+route&&JSON.stringify(JSON.parse(sent.body))===JSON.stringify({model:"fu-ephemeral",fu_retention:"NONE",stream:false,messages:[{role:"user",content:"Fictional question"}]}));
 const witness=JSON.parse(await p.$eval("#witness",e=>e.textContent));
 check("visible_receipt_matches_route",witness.route===route&&witness.request_retention==="NONE"&&witness.authenticated===false&&witness.route_report.backend_retention==="UNKNOWN"&&witness.client_checks==="PROMPT_PROJECTION_AND_RESPONSE_DIGESTS_MATCH");
 check("response_hash_matches_display",witness.route_report.response_sha256===hash(Buffer.from(await p.$eval("#answer",e=>e.textContent))));
 const dir=path.join(tmp,"downloads");fs.mkdirSync(dir);const cdp=await p.target().createCDPSession();
 await cdp.send("Page.setDownloadBehavior",{behavior:"allow",downloadPath:dir});
 await p.click("#save");await waitText(p,"Witness export requested");
 download=path.join(dir,"fu-request-witness.json");
 for(let i=0;i<100&&!fs.existsSync(download);i++)await sleep(50);
 check("actual_receipt_download",fs.existsSync(download)&&JSON.stringify(JSON.parse(fs.readFileSync(download)))===JSON.stringify(witness));
 check("export_omits_question_and_response",!fs.readFileSync(download,"utf8").includes("Fictional question")&&!fs.readFileSync(download,"utf8").includes("Synthetic reply"));
 await p.click("#clear");check("clear_removes_local_result",!(await p.$eval("#question",e=>e.value))&&!await enabled(p,"#save")&&(await p.$eval("#answer",e=>e.textContent))==="No response retained here."&&fs.existsSync(download));
 check("clear_does_not_claim_erasure",(await p.$eval("#status",e=>e.textContent)).includes("Earlier exports remain"));
 await input(p,"x".repeat(16001));await p.click("#none");
 check("client_byte_cap",!await enabled(p,"#send"));await p.click("#clear");
 for(const fault of ["missing","wrong_mode","response_digest","projection_digest","redirect","unavailable","too_large","bad_json","duplicate_response","escaped_duplicate","nested_duplicate","nonfinite","bad_utf8","bom","deep_json","wrong_media_type","blank_model"]){
  await configure(fault);const before=await status();
  await submit(p,"Fictional "+fault);await waitText(p,"HOLD:");
  check("hold_"+fault,!await enabled(p,"#save")&&(await p.$eval("#answer",e=>e.textContent))==="No response retained here.");
  await sleep(150);const after=await status();
  check("no_downgrade_or_retry_"+fault,after.attempts===before.attempts+1&&after.legacy===0);
 }
 await configure("markup");await submit(p,"Fictional markup");await waitText(p,"Response and witness match");
 check("untrusted_reply_text_only",await p.evaluate(()=>document.querySelector("#answer").textContent.includes("<img")&&!document.querySelector("#answer img")&&!window.__fixtureExecuted));
 await configure("normal");await submit(p,"Fictional \u007f \u0085 \u2028 🧪\n\"quote\" \\ slash");await waitText(p,"Response and witness match");
 check("python_projection_unicode_parity",await enabled(p,"#save"));
 await configure("delayed");const prior=(await status()).attempts;await submit(p,"Fictional delayed");
 for(let i=0;i<100&&(await status()).attempts===prior;i++)await sleep(50);
 check("delayed_request_admitted",(await status()).attempts===prior+1);
 await p.click("#clear");await sleep(1550);
 check("late_response_cannot_revive_clear",!await enabled(p,"#save")&&!(await p.$eval("#question",e=>e.value))&&(await p.$eval("#answer",e=>e.textContent))==="No response retained here.");
 await configure("delayed");await submit(p,"Fictional older intent");await sleep(150);
 await input(p,"Fictional newer intent");await configure("normal");await p.click("#none");await p.click("#send");await waitText(p,"Response and witness match");
 const newWitness=await p.$eval("#witness",e=>e.textContent);await sleep(1550);
 check("newer_intent_not_overwritten",await p.$eval("#witness",e=>e.textContent)===newWitness);
 // Exercise the actual cutoff callback by accelerating only its 60000ms timer.
 await p.evaluate(()=>{const real=window.setTimeout;window.setTimeout=(fn,ms,...args)=>real(fn,ms===60000?120:ms,...args);});
 await configure("delayed");const beforeDeadline=await status();await submit(p,"Fictional bounded wait");
 await waitText(p,"HOLD: local wait timed out");
 await sleep(1550);
 check("deadline_no_retry_no_late_display",(await status()).attempts===beforeDeadline.attempts+1&&!await enabled(p,"#save")&&(await p.$eval("#answer",e=>e.textContent))==="No response retained here.");
 await p.reload({waitUntil:"load"});check("reload_no_page_persistence",!(await p.$eval("#question",e=>e.value))&&!await enabled(p,"#save"));
 check("no_web_storage_written",await p.evaluate(()=>localStorage.length===0&&sessionStorage.length===0));
 ff=await launch("firefox",1440);const q=ff.p;check("desktop_layout",await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 check("second_browser_explicit_selection",!await enabled(q,"#send")&&!await q.$eval("#none",e=>e.checked));
 await submit(q,"Fictional second browser");await waitText(q,"Response and witness match");
 check("second_browser_actual_validated_result",await enabled(q,"#save"));
 const final=await status();
 check("no_memory_helpers_or_disk_writes",final.calls.every(x=>x==="model")&&final.files===0);
 check("no_legacy_requests",final.legacy===0&&requests.filter(x=>x.method==="POST").every(x=>x.url===origin+route));
 check("no_external_page_requests",requests.every(x=>x.url.startsWith(origin+"/")||x.url.startsWith("blob:")||x.url.startsWith("data:")));
 check("no_browser_errors",errors.length===0);
 console.log(JSON.stringify({state:"PASS_PERSONAL_EPHEMERAL_CLIENT_BROWSER_TCP_FIXTURE",checks,versions,actual_ephemeral_requests:final.attempts,synthetic_model_helper_calls:final.calls.length,legacy_requests:final.legacy,memory_fixture_files:final.files,external_page_requests:requests.filter(x=>!x.url.startsWith(origin+"/")&&!x.url.startsWith("blob:")&&!x.url.startsWith("data:")).length,download_sha256:hash(fs.readFileSync(download)),scope:"Real Edge and Firefox loopback TCP requests to the exact extracted R2 FastAPI routes; synthetic inference and memory helpers, injected response faults. No real inference, personal kernel, public guest, backend privacy or independent human/host acceptance."}));
}catch(e){console.log(JSON.stringify({state:"HOLD_CLIENT_BROWSER_FIXTURE",checks,versions,error:String(e),errors}));process.exitCode=2}
finally{if(ff)await ff.b.close();if(edge)await edge.b.close();fs.rmSync(tmp,{recursive:true,force:true,maxRetries:3})}})();
