// axe-core WCAG 2.0/2.1 A+AA run on a local file, network blocked. Prints violation/incomplete rule ids.
const fs=require("fs"),puppeteer=require("puppeteer-core");
(async()=>{const [, , FILE, W]=process.argv;
const b=await puppeteer.launch({executablePath:"/usr/bin/google-chrome",headless:true,args:["--no-sandbox"]});
const p=await b.newPage(); await p.setBypassCSP(true); await p.setViewport({width:+W,height:900});
await p.setRequestInterception(true); p.on("request",r=>r.url().startsWith("file://")?r.continue():r.abort());
await p.goto("file://"+FILE,{waitUntil:"load"});
await p.addScriptTag({content:fs.readFileSync(require.resolve("axe-core/axe.min.js"),"utf8")});
const r=await p.evaluate(()=>axe.run(document,{runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21a","wcag21aa"]}}));
console.log(JSON.stringify({w:+W,violations:r.violations.map(v=>v.id+"x"+v.nodes.length),incomplete:r.incomplete.map(v=>v.id+"x"+v.nodes.length)}));
await b.close();})();
