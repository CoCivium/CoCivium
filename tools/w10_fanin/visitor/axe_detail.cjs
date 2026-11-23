const fs=require("fs"),puppeteer=require("puppeteer-core");
(async()=>{const [, , FILE, W]=process.argv;
const b=await puppeteer.launch({executablePath:"/usr/bin/google-chrome",headless:true,args:["--no-sandbox"]});
const p=await b.newPage(); await p.setBypassCSP(true); await p.setViewport({width:+W,height:900});
await p.setRequestInterception(true); p.on("request",r=>r.url().startsWith("file://")?r.continue():r.abort());
await p.goto("file://"+FILE,{waitUntil:"load"});
await p.addScriptTag({content:fs.readFileSync(require.resolve("axe-core/axe.min.js"),"utf8")});
const r=await p.evaluate(()=>axe.run(document,{runOnly:{type:"rule",values:["color-contrast"]}}));
for(const n of r.incomplete.flatMap(i=>i.nodes)){const d=(n.any[0]||{}).data||{};console.log(JSON.stringify({target:n.target.join(" "),reason:d.messageKey,fg:d.fgColor,bg:d.bgColor,ratio:d.contrastRatio}));}
await b.close();})();
