// Exact static FU hosting candidate, cold browser portability qualification.
// Public inputs only, temporary loopback server, no actual hosting deployment.
"use strict";
const assert=require("node:assert/strict");
const crypto=require("node:crypto");
const fs=require("node:fs/promises");
const os=require("node:os");
const path=require("node:path");
const http=require("node:http");
const {chromium}=require("playwright-core");
const REV="09ec8e1e6061b4e3d36bca56dba90fd8740d1bcb";
const SHA="425aa2597ffc7e7d935aee23bbda61bc6918f6a96ace6f105cd992801ace56de";
const WORK_SHA="ef399982fc0a6cedbfb38a51e8399f6eabd3733fd9cc0b49d77f1d08ac93cd26";
const sha=b=>crypto.createHash("sha256").update(b).digest("hex");
async function main(){
  const checks={};const ck=(n,v)=>{assert.ok(v,n);checks[n]=true};
  const raw=await fetch("https://raw.githubusercontent.com/CoCivium/CoAcademy/"+REV+"/docs/fu/index.html",{redirect:"error",signal:AbortSignal.timeout(15000)});
  assert.equal(raw.status,200);
  const html=Buffer.from(await raw.arrayBuffer());
  ck("exact_hosting_candidate",html.length===21316&&sha(html)===SHA);
  const work=await fs.readFile(path.join(__dirname,"..","work.json"));
  ck("exact_x2_work_input",sha(work)===WORK_SHA);
  const original=JSON.parse(work.toString("utf8"));
  ck("work_id_preserved_input",original.work_id==="fu-local-comystery-20261210-r0");
  const script=html.toString("utf8").match(/<script>([\s\S]*?)<\/script>/);
  ck("script_hash_matches_csp",!!script&&html.toString("utf8").includes("sha256-"+crypto.createHash("sha256").update(script[1]).digest("base64")));
  const server=http.createServer((req,res)=>{
    if(req.method!=="GET"||req.url!=="/"){res.writeHead(404);res.end();return;}
    res.writeHead(200,{"Content-Type":"text/html; charset=utf-8","Content-Length":html.length});res.end(html);
  });
  const tmp=await fs.mkdtemp(path.join(os.tmpdir(),"fu-static-linux-"));
  let browser;
  try{
    await new Promise((resolve,reject)=>{server.once("error",reject);server.listen(0,"127.0.0.1",resolve)});
    const url="http://127.0.0.1:"+server.address().port+"/";
    browser=await chromium.launch({headless:true,executablePath:process.env.FU_CHROME,timeout:30000});
    const external=[],errors=[],requests=[];
    async function cold(){
      const ctx=await browser.newContext({viewport:{width:390,height:844},acceptDownloads:true,serviceWorkers:"block"});
      await ctx.route("**/*",async route=>{
        const u=route.request().url();
        requests.push(u);
        if(u===url||u===url+"favicon.ico")await route.continue();
        else {external.push(u);await route.abort();}
      });
      const p=await ctx.newPage();
      p.on("pageerror",e=>errors.push(String(e)));
      await p.goto(url,{waitUntil:"load",timeout:10000});
      return {ctx,p};
    }
    async function exportBytes(p,selector,name){
      const event=p.waitForEvent("download",{timeout:10000});
      await p.locator(selector).click();
      const download=await event;
      const dest=path.join(tmp,name);
      await download.saveAs(dest);
      return fs.readFile(dest);
    }
    async function importBytes(p,bytes){
      await p.locator("#import").setInputFiles({name:"portable-work.json",mimeType:"application/json",buffer:bytes});
    }
    async function waitText(p,id,fragment){
      await p.waitForFunction(({id,fragment})=>document.getElementById(id).textContent.includes(fragment),{id,fragment},{timeout:5000});
    }
    let a=await cold(),p=a.p;
    ck("mobile_no_horizontal_overflow",await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
    ck("cold_start_no_work",await p.locator("#name").inputValue()==="");
    await importBytes(p,work);
    await waitText(p,"output",original.work_id);
    ck("actual_work_imported",await p.locator("#name").inputValue()===original.name);
    const exported=await exportBytes(p,"#export","first.json");
    ck("unchanged_import_export_exact_bytes",exported.equals(work));
    const orig=await exportBytes(p,"#original","original.json");
    ck("original_copy_exact_bytes",orig.equals(work));
    const forged={...original,receiver_ack:true};
    await importBytes(p,Buffer.from(JSON.stringify(forged)));
    await waitText(p,"feedback","Authority, state or ACK was changed.");
    ck("forged_ack_rejected_without_replacement",await p.locator("#output").textContent().then(s=>s.includes(original.work_id)&&s.includes("RECEIVER ACK: FALSE")));
    const duplicate=work.toString("utf8").trimEnd().replace(/}\s*$/,',"authority":"NONE"}');
    await importBytes(p,Buffer.from(duplicate));
    await waitText(p,"feedback","Duplicate JSON property.");
    ck("duplicate_field_rejected",await p.locator("#feedback").textContent().then(s=>/duplicate/i.test(s)));
    await p.locator("#example").click();
    await p.locator("#keep-work").waitFor({state:"visible"});
    ck("replacement_default_focus_keep",await p.evaluate(()=>document.activeElement.id==="keep-work"));
    await p.keyboard.press("Escape");
    ck("escape_preserves_work",await p.locator("#name").inputValue()===original.name);
    await p.locator("#forget").click();
    ck("clear_view",await p.locator("#name").inputValue()===""&&await p.locator("#original").isDisabled());
    await a.ctx.close();
    // Independent fresh browser storage context, same runner; not a third host.
    a=await cold();p=a.p;
    ck("second_context_no_inherited_state",await p.locator("#name").inputValue()==="");
    await importBytes(p,exported);
    await waitText(p,"output",original.work_id);
    const again=await exportBytes(p,"#export","second.json");
    ck("cold_reentry_exact_bytes",again.equals(work));
    const decoded=JSON.parse(again.toString("utf8"));
    ck("authority_boundaries_preserved",decoded.authority==="NONE"&&decoded.consent===false&&decoded.receiver_ack===false&&decoded.execution==="NOT_EXECUTED");
    await a.ctx.close();
    ck("no_external_page_requests",external.length===0&&requests.length>=2);
    ck("no_page_errors",errors.length===0);
    console.log(JSON.stringify({state:"FU_STATIC_INDEPENDENT_BROWSER_REHEARSAL",host_os:process.platform,browser:browser.version(),hosting_revision:REV,hosting_sha256:SHA,work_sha256:WORK_SHA,export_sha256:sha(again),matched:Object.keys(checks).length,checks,observed_page_requests:requests.length,authority:"NONE",receiver_ack:false,public_deployed:false,scope:"Actual cold Chromium contexts on qualification host, exact public X2 work round trip; no human acceptance, live HTTPS or effect execution."}));
  }finally{
    if(browser)await browser.close();
    if(server.listening)await new Promise(resolve=>server.close(resolve));
    await fs.rm(tmp,{recursive:true,force:true});
  }
}
main().catch(e=>{console.error(e);process.exitCode=1});
