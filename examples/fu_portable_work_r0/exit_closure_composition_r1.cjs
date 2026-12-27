/* SPDX-License-Identifier: GPL-3.0-only
 * Actual browser downloads + existing Python cold reader; fictional data.
 * Set FU_EDGE_EXE, FU_FIREFOX_EXE, FU_PYTHON, optional FU_PUPPETEER.
 * Run beside candidate index.html and the pinned existing cold_reader.py.
 */
"use strict";
const fs=require("fs"),path=require("path"),os=require("os"),crypto=require("crypto"),cp=require("child_process"),{pathToFileURL}=require("url");
const pp=require(process.env.FU_PUPPETEER||"puppeteer");
const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
const html=path.join(__dirname,"index.html"),reader=path.join(__dirname,"cold_reader.py");
const pin="ae43be4280f5417450289c73f5fef69e7102c79cafdde20faf8d6e6833780c3a",readerPin="e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82";
if(hash(fs.readFileSync(html))!==pin||hash(fs.readFileSync(reader))!==readerPin)throw Error("PIN_DRIFT");
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"FU_exit_closure_"));
const checks={},versions={},errors=[],requests=[];let edge,ff,serial=0,downloads=0,coldCalls=0;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function check(n,v){checks[n]=!!v;if(!v)throw Error(n)}
function cold(file,prior){
 coldCalls++;
 const z=cp.spawnSync(process.env.FU_PYTHON||"python3",["-I","-B",reader,file,...(prior?["--prior",prior]:[])],{encoding:"utf8",timeout:10000});
 if(z.error)throw z.error;
 return {exit:z.status,...JSON.parse(z.stdout)};
}
const work={schema:"CoCivium.FU.PortableWork.R0",work_id:"fu-local-exit-fixture",name:"  Fictional 🧪 study  ",goal:"Compare correction",context:"  alpha\r\nbeta  ",source:"Source A\r\nSource B",next_deed:"  Review\r\n",created_utc:"2026-01-01T00:00:00.000Z",updated_utc:"2026-01-01T00:00:01.000Z",state:"DRAFT",authority:"NONE",consent:false,receiver_ack:false,execution:"NOT_EXECUTED"};
const json=o=>Buffer.from(JSON.stringify(o,null,2)+"\n");
const info=p=>p.$eval("#feedback",e=>e.textContent);
const view=p=>p.$eval("#output",e=>e.textContent);
const fields=p=>p.evaluate(()=>Object.fromEntries(["name","goal","context","source","next"].map(k=>[k,document.getElementById(k).value])));
async function status(p,s){await p.waitForFunction(s=>document.querySelector("#feedback").textContent.includes(s),{timeout:5000},s)}
async function upload(p,b,settle="Portable draft imported"){
 const f=path.join(temp,"input-"+(++serial)+".json");fs.writeFileSync(f,b);
 await p.evaluate(()=>document.querySelector("#feedback").textContent="QA waiting for import");
 await (await p.$("#import")).uploadFile(f);
 if(settle==="Portable draft imported"){
 await p.waitForFunction(()=>/Portable draft imported|Review replacement|Exact current import already present/.test(document.querySelector("#feedback").textContent),{timeout:5000});
 if(await p.$eval("#replace-review",e=>!e.hidden)){await p.click("#replace-work");await status(p,"Portable draft imported")}
 }else if(settle)await status(p,settle);
 return f;
}
async function launch(engine,width){
 const firefox=engine==="firefox";
 const b=await pp.launch(firefox?{browser:"firefox",headless:true,executablePath:process.env.FU_FIREFOX_EXE,userDataDir:path.join(temp,"ff")}:{headless:true,executablePath:process.env.FU_EDGE_EXE,userDataDir:path.join(temp,"edge"),args:["--disable-background-networking","--disable-sync","--no-first-run"]});
 const p=await b.newPage();versions[engine]=await b.version();await p.setViewport({width,height:900});
 p.on("pageerror",e=>errors.push(String(e)));p.on("request",r=>{if(!/^(file|data|blob):/.test(r.url()))requests.push(engine+":"+r.url())});
 if(!firefox){await p.setRequestInterception(true);p.on("request",r=>/^(file|data|blob):/.test(r.url())?r.continue():r.abort())}
 await p.goto(pathToFileURL(html).href,{waitUntil:"load"});return {b,p};
}
async function actualDownload(p,button="#export"){
 const dir=path.join(temp,"download-"+(++serial));fs.mkdirSync(dir);
 const cdp=await p.target().createCDPSession();await cdp.send("Page.setDownloadBehavior",{behavior:"allow",downloadPath:dir});
 await p.evaluate(()=>document.querySelector("#feedback").textContent="QA waiting for export");
 await p.click(button);
 await status(p,button==="#export"?"JSON export requested":"Original import export requested");
 const f=path.join(dir,button==="#export"?"fu-portable-work-r0.json":"fu-original-import-r0.json");
 for(let i=0;i<100&&!fs.existsSync(f);i++)await sleep(50);
 if(!fs.existsSync(f))throw Error("download missing");
 await cdp.detach();downloads++;return {file:f,bytes:fs.readFileSync(f)};
}
async function edit(p,k,v){await p.$eval("#"+k,(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))},v)}
function sameFields(a,b){return Object.keys(work).filter(k=>k!=="updated_utc").every(k=>a[k]===b[k])}
(async()=>{try{
 edge=await launch("edge",390);const p=edge.p;
 check("narrow_view_no_overflow",await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 const initial=Buffer.from(" \n"+JSON.stringify(work)+"\r\n");
 const f=await upload(p,initial);
 const out=await actualDownload(p);
 check("untouched_import_exact_bytes",out.bytes.equals(initial));
 const first=cold(out.file,f);check("cold_reader_exact_replay",first.exit===0&&first.comparison==="EXACT_SEMANTIC_REPLAY"&&first.raw_sha256===hash(initial));
 check("original_field_fidelity",sameFields(JSON.parse(out.bytes),work));
 await edit(p,"goal","A deliberate correction");const changed=await actualDownload(p);const changedO=JSON.parse(changed.bytes);
 check("one_deliberate_edit_preserves_other_fields",sameFields(changedO,{...work,goal:"A deliberate correction"}));
 check("edited_revision_cold_reader_review",cold(changed.file,f).comparison==="NEWER_CLAIM_REVIEW_REQUIRED");
 check("retained_original_after_edit",(await actualDownload(p,"#original")).bytes.equals(initial));
 await edit(p,"goal","Unexported correction");
 await upload(p,initial,"Review replacement");
 check("older_import_review_visible",await p.$eval("#replace-review",e=>!e.hidden)&&await p.$eval("#replace-detail",e=>e.textContent.includes("apparently older")));
 check("review_retains_unsaved_input",(await fields(p)).goal==="Unexported correction");
 check("review_focus_keep",await p.evaluate(()=>document.activeElement.id==="keep-work"));
 await p.click("#keep-work");
 check("keep_retains_edit",(await fields(p)).goal==="Unexported correction"&&await p.$eval("#replace-review",e=>e.hidden));
 check("keep_retains_original",(await actualDownload(p,"#original")).bytes.equals(initial));
 // Existing reader defines exact UTF-16 limits, Unicode blank profile,
 // calendar dates and duplicate handling. Compare both readers.
 const goodView=await view(p);
 const bads={
  duplicate:Buffer.from('{"authority":"EXECUTE",'+JSON.stringify(work).slice(1)),
  escaped_duplicate:Buffer.from('{"\\u0061uthority":"NONE",'+JSON.stringify(work).slice(1)),
  invalid_utf8:Buffer.concat([Buffer.from([0xff]),json(work)]),
  bom:Buffer.concat([Buffer.from([0xef,0xbb,0xbf]),json(work)]),
  unpaired_surrogate:json({...work,context:"\ud800"}),
  impossible_date:json({...work,updated_utc:"2026-02-30T00:00:01.000Z"}),
  year_zero:json({...work,created_utc:"0000-01-01T00:00:00.000Z"}),
  whitespace_0085:json({...work,name:"\u0085"}),
  mixed_blank:json({...work,goal:" \ufeff\u0085 "}),
  id_newline:json({...work,work_id:"fu-local-test\n"}),
  forged_ack:json({...work,receiver_ack:true}),
  forged_authority:json({...work,authority:"EXECUTE"}),
  extra_field:json({...work,other:"not supported"}),
  over_utf16_limit:json({...work,name:"😀".repeat(81)}),
  oversized_input:Buffer.alloc(16001,32)
 };
 for(const [n,b] of Object.entries(bads)){
  const q=await upload(p,b,"Import rejected");
  check("both_readers_hold_"+n,cold(q).exit===2&&await view(p)===goodView);
 }
 // An accepted 16000 byte file must exit as the exact same bytes.
 const packed=Buffer.from(JSON.stringify(work));
 const near=Buffer.concat([packed,Buffer.alloc(16000-packed.length,32)]);
 const nf=await upload(p,near);const nearOut=await actualDownload(p);
 check("exact_16000_byte_exit",nearOut.bytes.equals(near)&&cold(nearOut.file,nf).comparison==="EXACT_SEMANTIC_REPLAY");
 // Pathological valid field lengths but oversized serialized bytes.
 for(const [k,n] of [["goal",1200],["context",1200],["source",360],["next",600]])await edit(p,k,"\u0001".repeat(n));
 await p.click("#prepare");await status(p,"Encoded draft exceeds 16 KB");
 check("oversized_edit_not_prepared",(await view(p)).includes(work.goal));
 await p.click("#export");await status(p,"Encoded draft exceeds 16 KB");
 check("oversized_edit_original_still_available",(await actualDownload(p,"#original")).bytes.equals(near));
 // Future timestamps are untrusted clocks, not loss of access.
 for(const [label,future] of [["future_creation",{...work,created_utc:"2099-01-01T00:00:00.000Z",updated_utc:"2099-01-01T00:00:01.000Z"}],["future_update",{...work,updated_utc:"2099-01-01T00:00:00.000Z"}]]){
  const b=json(future),q=await upload(p,b);const z=await actualDownload(p);
  check(label+"_exact_unedited_exit",z.bytes.equals(b)&&cold(z.file,q).comparison==="EXACT_SEMANTIC_REPLAY");
  await edit(p,"goal","Future timestamp edit");
  await p.click("#export");await status(p,"Clock ordering is uncertain");
  check(label+"_edited_hold_original_exit",(await actualDownload(p,"#original")).bytes.equals(b));
 }
 // Delay actual File.arrayBuffer completion; later explicit intent wins.
 await p.evaluate(()=>{window.__reads=[];const real=Blob.prototype.arrayBuffer;File.prototype.arrayBuffer=function(){const f=this;return new Promise((resolve,reject)=>window.__reads.push(()=>real.call(f).then(resolve,reject)))}});
 await upload(p,json({...work,name:"Delayed draft"}),null);await p.waitForFunction(()=>window.__reads.length===1);
 await p.click("#forget");await p.evaluate(()=>window.__reads[0]());await sleep(250);
 check("delayed_import_cannot_revive_clear",Object.values(await fields(p)).every(x=>x==="")&&await p.$eval("#original",e=>e.disabled));
 await upload(p,json({...work,name:"Delayed edit"}),null);await p.waitForFunction(()=>window.__reads.length===2);
 await p.type("#name","New human edit");await p.evaluate(()=>window.__reads[1]());await sleep(250);
 check("delayed_import_cannot_overwrite_edit",(await fields(p)).name==="New human edit");
 await upload(p,json({...work,name:"Older intent"}),null);await p.waitForFunction(()=>window.__reads.length===3);
 await upload(p,json({...work,name:"Newer intent"}),null);await p.waitForFunction(()=>window.__reads.length===4);
 await p.evaluate(()=>window.__reads[3]());await status(p,"Review replacement");await p.click("#replace-work");await status(p,"Portable draft imported");
 await p.evaluate(()=>window.__reads[2]());await sleep(250);
 check("latest_selection_wins_out_of_order",(await fields(p)).name==="Newer intent");
 // Real file-origin new creation with an injected millisecond transition.
 await p.click("#forget");await p.click("#example");
 await p.evaluate(()=>{const Native=Date;let n=0;window.Date=class extends Native{constructor(...a){if(a.length)super(...a);else super(1767225600000+n++)}}});
 await p.click("#prepare");await status(p,"Local draft prepared");
 const born=JSON.parse((await actualDownload(p)).bytes);
 check("new_creation_single_clock_sample",born.created_utc===born.updated_utc);
 // No inherited authority on a real cross-engine import.
 ff=await launch("firefox",1440);const q=ff.p;
 await (await q.$("#import")).uploadFile(changed.file);await status(q,"Portable draft imported");
 check("cross_browser_edited_result",(await fields(q)).goal==="A deliberate correction"&&(await view(q)).includes("AUTHORITY: NONE")&&(await view(q)).includes("RECEIVER ACK: FALSE"));
 check("desktop_no_overflow",await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 await edit(q,"goal","Firefox unsaved note");
 await q.click("#example");await status(q,"Review replacement");
 check("firefox_review_keeps_editor",(await fields(q)).goal==="Firefox unsaved note"&&await q.$eval("#replace-review",e=>!e.hidden));
 await q.click("#keep-work");
 check("firefox_keep_preserves_editor",(await fields(q)).goal==="Firefox unsaved note"&&await q.$eval("#replace-review",e=>e.hidden));
 check("zero_external_page_requests",requests.length===0);check("no_js_errors",errors.length===0);
 console.log(JSON.stringify({state:"PASS_EXIT_CLOSURE_COMPOSITION_FIXTURE",checks,versions,source_sha256:pin,cold_reader_sha256:readerPin,actual_downloads:downloads,cold_reader_processes:coldCalls,external_page_requests:requests.length,scope:"Actual browser downloads and reimports, exact existing Python cold reader, Edge and Firefox same host, synthetic data, injected asynchronous read delays. No OS-wide isolation, human acceptance, independent failure-domain, model or runtime effect."}));
}catch(e){console.log(JSON.stringify({state:"HOLD_EXIT_CLOSURE_TEST",checks,versions,error:String(e),external_page_requests:requests.length,actual_downloads:downloads,cold_reader_processes:coldCalls,errors}));process.exitCode=2}
finally{if(ff)await ff.b.close();if(edge)await edge.b.close();fs.rmSync(temp,{recursive:true,force:true,maxRetries:3})}})();
