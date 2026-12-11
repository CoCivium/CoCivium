/* SPDX-License-Identifier: GPL-3.0-only
 * FU keyboard + accessibility-tree smoke. Synthetic data only.
 * Node/Puppeteer/Edge. Actual pinned file origin, disposable profile.
 */
"use strict";
const fs=require("node:fs"),path=require("node:path"),os=require("node:os"),crypto=require("node:crypto"),{pathToFileURL}=require("node:url");
const pp=require(process.env.FU_PUPPETEER||"puppeteer");
const pin="ae43be4280f5417450289c73f5fef69e7102c79cafdde20faf8d6e6833780c3a";
const html=path.resolve(process.argv[2]||path.join(__dirname,"index.html"));
const hash=b=>crypto.createHash("sha256").update(b).digest("hex");
if(hash(fs.readFileSync(html))!==pin)throw Error("PIN_DRIFT");
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"FU_keyboard_"));
const checks={},details={},errors=[],requests=[];
let browser;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
function check(k,v){checks[k]=Boolean(v)}
async function main(){
 browser=await pp.launch({headless:true,executablePath:process.env.FU_EDGE_EXE,userDataDir:path.join(temp,"profile"),args:["--disable-background-networking","--disable-sync","--no-first-run","--disable-extensions","--disable-component-update"]});
 const p=await browser.newPage();
 await p.setViewport({width:390,height:844});
 p.on("pageerror",e=>errors.push(String(e)));
 await p.setRequestInterception(true);
 p.on("request",r=>{if(/^(file|blob|data):/.test(r.url()))r.continue();else{requests.push(r.url());r.abort()}});
 await p.setOfflineMode(true);
 await p.goto(pathToFileURL(html).href,{waitUntil:"load"});
 const active=()=>p.evaluate(()=>document.activeElement.id||document.activeElement.tagName);
 const press=k=>p.keyboard.press(k);
 const go=async id=>{const trace=[await active()];for(let i=0;i<24;i++){if(await active()===id)return trace;await press("Tab");trace.push(await active())}throw Error("TAB_UNREACHABLE "+id+" "+trace.join(","))};
 const status=s=>p.waitForFunction(s=>document.querySelector("#feedback").textContent.includes(s),{timeout:5000},s);
 const value=id=>p.$eval("#"+id,e=>e.value);
 const visible=()=>p.$eval("#replace-review",e=>!e.hidden);
 const cd=await p.target().createCDPSession();
 await cd.send("Accessibility.enable");
 async function ax(){return (await cd.send("Accessibility.getFullAXTree")).nodes.filter(n=>!n.ignored)}
 const name=n=>n.name?.value, role=n=>n.role?.value;
 const named=(ns,r,s)=>ns.some(n=>role(n)===r&&name(n)===s);
 const before=await ax();
 const required=(ns,s)=>ns.some(n=>role(n)==="textbox"&&name(n)===s&&n.properties?.some(q=>q.name==="required"&&q.value.value===true));
 check("accessible_required_name",required(before,"What are you working on?"));
 check("accessible_required_goal",required(before,"What would count as useful progress?"));
 check("accessible_optional_fields",["Optional constraints or concerns","Optional source or evidence pointer","One next deed you choose"].every(s=>named(before,"textbox",s)));
 check("accessible_export_button",named(before,"button","Export readable JSON"));
 check("accessible_import_name",before.some(n=>name(n)==="Import a portable work JSON file"));
 check("accessible_status_role",before.some(n=>role(n)==="status"));
 check("hidden_review_absent_from_ax",!named(before,"group","Keep or replace this work?"));
 details.initial_ax_controls=before.filter(n=>["button","textbox","status","group"].includes(role(n))).map(n=>({role:role(n),name:name(n)||""}));
 // Every interaction here uses keyboard events, including opening the chooser.
 details.first_tab=await go("name");
 await p.keyboard.type("Keyboard research fixture");
 await go("goal");await p.keyboard.type("Retain useful work");
 await go("context");await p.keyboard.type("Fictional only");
 await go("source");await p.keyboard.type("Public example");
 await go("next");await p.keyboard.type("Review");
 await go("prepare");await press("Enter");await status("Local draft prepared");
 check("keyboard_created_draft",(await p.$eval("#output",e=>e.textContent)).includes("WORK: Keyboard research fixture"));
 const downloadDir=path.join(temp,"download");fs.mkdirSync(downloadDir);
 await cd.send("Page.setDownloadBehavior",{behavior:"allow",downloadPath:downloadDir});
 await go("export");await press("Enter");await status("JSON export requested");
 const exported=path.join(downloadDir,"fu-portable-work-r0.json");
 for(let i=0;i<100&&!fs.existsSync(exported);i++)await sleep(50);
 if(!fs.existsSync(exported))throw Error("KEYBOARD_DOWNLOAD_MISSING");
 const data=fs.readFileSync(exported),o=JSON.parse(data);
 check("keyboard_export_fields",o.name==="Keyboard research fixture"&&o.goal==="Retain useful work"&&o.context==="Fictional only"&&o.source==="Public example"&&o.next_deed==="Review");
 check("keyboard_export_no_authority",o.authority==="NONE"&&o.receiver_ack===false&&o.consent===false&&o.execution==="NOT_EXECUTED");
 details.export_sha256=hash(data);
 // Type an actual correction. No page script mutates editor state.
 await go("goal");await press("End");await p.keyboard.type(" corrected");
 check("keyboard_edit_marks_projection_stale",(await p.$eval("#projection-state",e=>e.textContent)).includes("Editor changes are not included"));
 await go("example");await press("Enter");await status("Review replacement");
 check("keyboard_review_visible",await visible());
 check("review_focus_default_keep",await active()==="keep-work");
 check("review_preserves_pending_edit",await value("goal")==="Retain useful work corrected");
 const review=await ax();
 const group=review.find(n=>role(n)==="group"&&name(n)==="Keep or replace this work?");
 check("accessible_review_group_name",!!group);
 check("accessible_review_description",!!group?.description?.value?.includes("example would replace"));
 check("accessible_review_buttons",named(review,"button","Keep current work")&&named(review,"button","Load example"));
 check("accessible_focus_keep",review.some(n=>name(n)==="Keep current work"&&n.properties?.some(q=>q.name==="focused"&&q.value.value===true)));
 await press("Enter");await status("Current work kept");
 check("keyboard_keep_retains_edit",await value("goal")==="Retain useful work corrected"&&!await visible());
 check("keyboard_keep_restores_origin",await active()==="example");
 check("canceled_review_absent_from_ax",!named(await ax(),"group","Keep or replace this work?"));
 await go("forget");await press("Enter");await status("view was cleared");
 check("keyboard_clear",await value("goal")===""&&await value("name")==="");
 await go("import");
 details.import_focus_indicator=await p.$eval(".file-button",e=>({outline:e.ownerDocument.defaultView.getComputedStyle(e).outlineStyle,width:e.ownerDocument.defaultView.getComputedStyle(e).outlineWidth,focusWithin:e.matches(":focus-within")}));
 check("keyboard_import_visible_focus",details.import_focus_indicator.focusWithin&&details.import_focus_indicator.outline!=="none"&&parseFloat(details.import_focus_indicator.width)>0);
 const [chooser]=await Promise.all([p.waitForFileChooser({timeout:5000}),press("Enter")]);
 // The file chooser is triggered with Enter; automation supplies its fictional selected path.
 await chooser.accept([exported]);await status("Portable draft imported locally");
 check("keyboard_opened_chooser_and_fixture_import",await value("goal")===o.goal&&await value("name")===o.name);
 check("import_no_receiver_authority",(await p.$eval("#output",e=>e.textContent)).includes("RECEIVER ACK: FALSE"));
 const dir2=path.join(temp,"original");fs.mkdirSync(dir2);
 await cd.send("Page.setDownloadBehavior",{behavior:"allow",downloadPath:dir2});
 await go("original");await press("Enter");await status("Original import export requested");
 const exact=path.join(dir2,"fu-original-import-r0.json");
 for(let i=0;i<100&&!fs.existsSync(exact);i++)await sleep(50);
 check("keyboard_original_export_exact",fs.existsSync(exact)&&fs.readFileSync(exact).equals(data));
 check("narrow_view_no_horizontal_overflow",await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1));
 check("no_page_errors",errors.length===0);
 check("zero_external_page_requests",requests.length===0);
 await cd.detach();
 return {browser:await browser.version(),checks,details,source_sha256:pin,passed:Object.values(checks).filter(Boolean).length,total:Object.keys(checks).length,scope:"Actual keyboard events and Edge accessibility tree on pinned unmodified local file; fictional chooser path supplied by automation. No screen-reader or human participant, independent host, OS-wide network audit or runtime effects."};
}
(async()=>{let report;try{report=await main();report.state=report.passed===report.total?"PASS_KEYBOARD_AX_SMOKE":"HOLD_OBSERVATION"}catch(e){report={state:"HOLD_HARNESS_OR_PRODUCT",error:String(e),checks,details,source_sha256:pin,passed:Object.values(checks).filter(Boolean).length,total:Object.keys(checks).length,errors,requests}}finally{try{if(browser)await browser.close()}finally{fs.rmSync(temp,{recursive:true,force:true,maxRetries:3})}}console.log(JSON.stringify(report));if(report.state!=="PASS_KEYBOARD_AX_SMOKE")process.exitCode=2})();
