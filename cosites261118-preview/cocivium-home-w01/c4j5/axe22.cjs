"use strict";
// Coverage probe: same pinned axe-core/playwright, adds only wcag22aa; reports rule ids + counts, no DOM text.
const fs=require("node:fs"),path=require("node:path");const {pathToFileURL}=require("node:url");const {chromium}=require("playwright-core");
(async()=>{const b=await chromium.launch({executablePath:"/usr/bin/google-chrome",headless:true,args:["--no-sandbox"]});
const axe=fs.readFileSync(require.resolve("axe-core/axe.min.js"),"utf8");const out={axe_version:require("axe-core/package.json").version};
for(const [label,f] of process.argv.slice(2).map(a=>a.split("="))){out[label]={};
 for(const vp of [{id:"mobile390",width:390,height:844},{id:"desktop1365",width:1365,height:900}]){
  const ctx=await b.newContext({viewport:{width:vp.width,height:vp.height}});await ctx.route(/^https?:/i,r=>r.abort());
  const p=await ctx.newPage();await p.goto(pathToFileURL(path.resolve(f)).href);await p.addScriptTag({content:axe});
  const r=await p.evaluate(()=>window.axe.run(document,{runOnly:{type:"tag",values:["wcag22aa"]},resultTypes:["violations","incomplete"]}));
  const ts=await p.evaluate(()=>window.axe.getRules(["wcag22aa"]).map(x=>x.ruleId));
  out[label][vp.id]={wcag22aa_rules:ts,violations:r.violations.map(x=>[x.id,x.nodes.length]),incomplete:r.incomplete.map(x=>[x.id,x.nodes.length]),passes:r.passes.map(x=>x.id)};await ctx.close();}}
await b.close();console.log(JSON.stringify(out,null,1));})();
