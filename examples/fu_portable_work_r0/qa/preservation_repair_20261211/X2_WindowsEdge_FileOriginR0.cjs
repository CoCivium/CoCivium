/* FU R0: source-pinned actual Windows Edge file:// browser smoke, staged only. */
"use strict";
const fs=require("node:fs"),path=require("node:path"),os=require("node:os"),cp=require("node:child_process"),crypto=require("node:crypto"),url=require("node:url");
const root=__dirname,app=fs.readFileSync(path.join(root,"index.html")),expected="b7c41c132db55f2d045a63286fd6633ea13c2cbd";
const git=crypto.createHash("sha1").update(Buffer.concat([Buffer.from("blob "+app.length+"\0"),app])).digest("hex");
if(git!==expected)throw Error("APP_SOURCE_GIT_PIN_CHANGED "+git);
const edge="C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
if(!fs.existsSync(edge))throw Error("NO_EDGE_BINARY");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"fu-edge-review-"));
function test(){
(async function(){
 const el=id=>document.getElementById(id),checks={},put=(name,bool)=>{checks[name]=!!bool};
 const show=(error)=>{el("fu-test-results").textContent=JSON.stringify({checks,error:error||null})};
 try{
 put("source_rendered",document.title.includes("Ficus Unbound"));
 put("no_network_scripts",!document.querySelector("script[src]"));
 put("first_no_login",!document.querySelector("input[type=password]"));
 el("example").click();put("clean_example_no_review",el("replace-review").hidden===true&&el("name").value.startsWith("Can an IA"));
 el("prepare").click();put("draft_prepared",el("output").textContent.includes("STATE: DRAFT")&&el("output").textContent.includes("RECEIVER ACK: FALSE"));
 el("goal").value="Human correction that must not be lost";el("goal").dispatchEvent(new Event("input",{bubbles:true}));
 put("editing_shows_stale_projection",el("projection-state").textContent.includes("Editor changes are not included yet"));
 el("example").click();
 put("replacement_prompt_visible",el("replace-review").hidden===false&&el("replace-detail").textContent.includes("replace the current local draft"));
 put("default_focus_keep",document.activeElement.id==="keep-work");
 put("unsaved_text_still_present",el("goal").value==="Human correction that must not be lost");
 el("keep-work").click();
 put("keep_preserves_edit",el("goal").value==="Human correction that must not be lost"&&el("replace-review").hidden);
 el("example").click();el("replace-work").click();
 put("replace_is_explicit",el("goal").value!=="Human correction that must not be lost"&&el("replace-review").hidden);
 put("projection_not_stale_after_replacement",el("output").textContent.includes("Your portable draft will appear here")&&el("projection-state").textContent.includes("Unprepared editor"));
 el("prepare").click();
 let exported=null;const old=URL.createObjectURL.bind(URL);URL.createObjectURL=b=>{exported=b;return old(b)};
 el("export").click();if(!exported)throw Error("NO_EXPORT_BLOB");
 const raw=await exported.text(),work=JSON.parse(raw);
 put("export_draft_no_authority",work.authority==="NONE"&&work.receiver_ack===false&&work.consent===false&&work.execution==="NOT_EXECUTED");
 put("timestamps_single_sample",work.created_utc===work.updated_utc);
 const conflict={...work,goal:"Same WorkID conflicting contents"};
 async function upload(bytes){
  const file=new File([bytes],"synthetic.json",{type:"application/json"}),transfer=new DataTransfer();transfer.items.add(file);
  el("feedback").textContent="FU_TEST_PENDING";el("import").files=transfer.files;el("import").dispatchEvent(new Event("change",{bubbles:true}));
  for(let i=0;i<50&&el("feedback").textContent==="FU_TEST_PENDING";i++)await new Promise(r=>setTimeout(r,35));
  return el("feedback").textContent;
 }
 const msg=await upload(JSON.stringify(conflict));
 put("same_timestamp_conflict_requires_review",msg.includes("Review replacement")&&el("replace-review").hidden===false&&el("replace-detail").textContent.includes("different contents"));
 put("existing_state_not_overwritten",el("goal").value===work.goal);
 el("keep-work").click();
 put("reject_stays_on_current",el("goal").value===work.goal);
 const second=await upload(JSON.stringify({...work,authority:"EXECUTE"}));
 put("forged_authority_rejected",second.startsWith("Import rejected:")&&el("replace-review").hidden===true);
 el("forget").click();
 put("clear_works",el("goal").value===""&&el("output").textContent.includes("Your portable draft will appear here"));
 put("no_remote_resource_entries",performance.getEntriesByType("resource").every(x=>!/^https?:/i.test(x.name)));
 show();
 }catch(e){checks.fatal_error=String(e&&e.stack||e);show(String(e&&e.message||e))}
})();
}
try{
 const fixture=path.join(tmp,"fixture.html");
 const inject="<pre id=\"fu-test-results\">PENDING</pre><script>("+String(test)+")();</script>";
 fs.writeFileSync(fixture,app.toString("utf8").replace("</body>",inject+"</body>"));
 const profile=path.join(tmp,"profile");
 const args=["--headless=new","--disable-gpu","--no-first-run","--no-default-browser-check","--disable-background-networking","--disable-component-update","--disable-extensions","--user-data-dir="+profile,"--virtual-time-budget=5000","--dump-dom",url.pathToFileURL(fixture).href];
 const proc=cp.spawnSync(edge,args,{encoding:"utf8",timeout:24000,maxBuffer:22*1024*1024,windowsHide:true});
 const html=proc.stdout||"",match=html.match(/<pre id="fu-test-results">([\s\S]*?)<\/pre>/);
 if(!match)throw Error("NO_EDGE_DOM_READBACK exit "+proc.status+" stderr "+(proc.stderr||"").slice(0,300));
 const decoded=match[1].replace(/&quot;/g,'"').replace(/&lt;/g,"<").replace(/&gt;/g,">").replace(/&amp;/g,"&");
 const result=JSON.parse(decoded),total=Object.keys(result.checks).length,passed=Object.values(result.checks).filter(x=>x===true).length;
 const receipt={schema:"CoCivium.CoFU.WindowsEdgeFileOriginRepairTest.R0",observed_utc:new Date().toISOString(),source_git_blob_sha1:git,source_bytes:app.length,source_file:root+"\\index.html",browser:"Microsoft Edge headless, actual file:/// fixture on user-controlled Windows X2",profile_isolated:true,checks:result.checks,passed,total,result:passed===total?"PASS_SOURCE_BOUND_WINDOWS_EDGE_FILE_ORIGIN_SMOKE":"HOLD_FAILURE",effects:{live_cobar_changes:0,new_schedulers:0,external_sends:0,model_calls:0},nonclaims:["INJECTED_TEST_FIXTURE_NE_UNMODIFIED_APP_FILE_DIRECT_NAVIGATION","X2_WINDOWS_QA_NE_INDEPENDENT_SECOND_OWNED_DEVICE","HEADLESS_NE_HUMAN_FIRST_USE","NO_RECEIVER_ACK_RUNTIME_COEX_OR_RELEASE"]};
 const out=path.join(root,"FU_EDGE_FILE_ORIGIN_RECEIPT_R0.json");
 fs.writeFileSync(out,JSON.stringify(receipt,null,2)+"\n",{flag:"wx"});
 console.log(JSON.stringify({status:receipt.result,passed,total,checks:receipt.checks,receipt:out}));
 if(passed!==total)process.exitCode=2;
}catch(e){console.log(JSON.stringify({status:"HOLD_EDGE_RUN",error:String(e)}));process.exitCode=2}
finally{try{fs.rmSync(tmp,{recursive:true,force:true})}catch(e){}}
