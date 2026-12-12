/* Separate offline Edge contexts; source-only browser QA. */
"use strict";
const fs=require("node:fs"),os=require("node:os"),path=require("node:path"),cp=require("node:child_process"),url=require("node:url");
const root=__dirname,original=fs.readFileSync(path.join(root,"index.html"),"utf8");
const edge="C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe";
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"fu-canary-"));
function browserTest(importData){
 (async function(){
  const el=id=>document.getElementById(id),checks={};
  const put=(name,val)=>{checks[name]=!!val};
  const publish=(exported)=>{el("fu-check-results").textContent=JSON.stringify({checks,exported:exported||null})};
  try{
   window.fetch=function(){checks.network_fetch_called=true;throw Error("network block")};
   if(!importData){
    el("example").click();el("prepare").click();
    put("example_created",el("output").textContent.includes("WORK: Can an IA reduce human follow-up?"));
    put("no_ack",el("output").textContent.includes("RECEIVER ACK: FALSE"));
    let blob=null,old=URL.createObjectURL.bind(URL);
    URL.createObjectURL=b=>{blob=b;return old(b)};
    el("export").click();
    if(!blob)throw Error("no export blob");
    const exported=await blob.text(),j=JSON.parse(exported);
    put("export_schema",j.schema==="CoCivium.FU.PortableWork.R0"&&j.authority==="NONE"&&j.execution==="NOT_EXECUTED");
    put("export_authorship",j.name==="Can an IA reduce human follow-up?");
    el("forget").click();
    put("clear_local",el("name").value===""&&el("output").textContent.includes("Your portable draft"));
    put("no_remote_resources",!checks.network_fetch_called&&performance.getEntriesByType("resource").every(x=>!/^https?:/.test(x.name)));
    publish(exported);
   }else{
    async function upload(content){
     const item=new File([content],"work.json",{type:"application/json"});
     const transfer=new DataTransfer();transfer.items.add(item);
     const input=el("import");input.files=transfer.files;
     el("feedback").textContent="IMPORT_PENDING";
     input.dispatchEvent(new Event("change",{bubbles:true}));
     for(let k=0;k<35;k++){if(el("feedback").textContent!=="IMPORT_PENDING")break;await new Promise(resolve=>setTimeout(resolve,40));}
     return el("feedback").textContent;
    }
    put("import_success",(await upload(importData)).includes("draft imported locally"));
    const ref=JSON.parse(importData);
    put("id_preserved",el("output").textContent.includes(ref.work_id));
    put("goal_preserved",el("goal").value===ref.goal);
    const before=el("output").textContent;
    const forged={...ref,receiver_ack:true};
    const got=await upload(JSON.stringify(forged));put("reject_ack",got.startsWith("Import rejected"));if(!checks.reject_ack){checks.forged_debug=got;}
    put("unclobbered",el("output").textContent===before);
    put("reject_unknown_field",(await upload(JSON.stringify({...ref,extra:"forgery"}))).startsWith("Import rejected"));
    put("reject_oversized",(await upload(JSON.stringify({...ref,goal:"x".repeat(1301)}))).startsWith("Import rejected"));
    put("no_remote_resources",!checks.network_fetch_called&&performance.getEntriesByType("resource").every(x=>!/^https?:/.test(x.name)));
    publish(null);
   }
  }catch(err){checks.fatal=String(err);publish(null)}
 })()
}
function run(label,data){
 const page=path.join(temp,label+".html"),profile=path.join(temp,"profile-"+label);
 const injected="<pre id=\"fu-check-results\">PENDING</pre><script>"+"("+String(browserTest)+")("+JSON.stringify(data||null)+");</script>";
 fs.writeFileSync(page,original.replace("</body>",injected+"</body>"));
 const args=["--headless=new","--disable-gpu","--no-first-run","--no-default-browser-check","--disable-background-networking","--disable-component-update","--disable-extensions","--user-data-dir="+profile,"--virtual-time-budget=4000","--dump-dom",url.pathToFileURL(page).href];
 const p=cp.spawnSync(edge,args,{encoding:"utf8",timeout:19000,maxBuffer:16*1024*1024,windowsHide:true});
 const m=(p.stdout||"").match(/<pre id="fu-check-results">([\s\S]*?)<\/pre>/);
 if(!m)throw Error(label+": BROWSER_DUMP_MISSING "+(p.stderr||"").slice(0,400));
 const unescape=t=>t.replace(/&quot;/g,'"').replace(/&amp;/g,"&").replace(/&lt;/g,"<").replace(/&gt;/g,">");
 return JSON.parse(unescape(m[1]));
}
const rows=[];
try{
 const A=run("A",null);rows.push({context:"A",checks:A.checks});
 if(!A.exported||Object.values(A.checks).some(x=>x!==true))throw Error("A_FAILED");
 const B=run("B",A.exported);rows.push({context:"B",checks:B.checks});
 const all=rows.every(x=>Object.values(x.checks).every(v=>v===true));
 const result={schema:"CoCivium.CoFU.HeadlessBrowserCanary.R3",observed_utc:new Date().toISOString(),mode:"TWO_TEMPORARY_HEADLESS_EDGE_PROFILES",checks:rows,passed:rows.reduce((n,x)=>n+Object.values(x.checks).filter(Boolean).length,0),total:rows.reduce((n,x)=>n+Object.keys(x.checks).length,0),state:all?"PASS_SCOPED_OFFLINE_BROWSER_CONTINUITY":"HOLD",nonclaims:["HEADLESS_NE_HUMAN_UX_ACCEPTANCE","TWO_PROFILES_SAME_X2_NE_SECOND_FAILURE_DOMAIN","BROWSER_IMPORT_NE_EXECUTION","PUBLIC_BRANCH_NE_RELEASE"]};
 fs.writeFileSync(path.join(root,"FU_BROWSER_CANARY_R3.json"),JSON.stringify(result,null,2)+"\n",{flag:"wx"});
 console.log(JSON.stringify({state:result.state,passed:result.passed,total:result.total,checks:rows}));
 if(!all)process.exitCode=2;
}catch(e){console.log(JSON.stringify({state:"HOLD_BROWSER_TEST",error:String(e),checks:rows}));process.exitCode=2;}
finally{try{fs.rmSync(temp,{recursive:true,force:true})}catch(e){}}
