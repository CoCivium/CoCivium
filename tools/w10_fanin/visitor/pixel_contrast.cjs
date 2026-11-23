// Measure text contrast against the ACTUAL rendered background (handles gradients/pseudo-elements):
// screenshot the element with its text made transparent, then compare the text colour with every
// background pixel; report the worst (lowest) ratio and the 5th-percentile ratio.
const puppeteer=require("puppeteer-core");const {PNG}=(()=>{try{return require("pngjs")}catch(e){return {}}})();
(async()=>{const [, , FILE, W, ...SELS]=process.argv;
const b=await puppeteer.launch({executablePath:"/usr/bin/google-chrome",headless:true,args:["--no-sandbox"]});
const p=await b.newPage(); await p.setViewport({width:+W,height:900});
await p.setRequestInterception(true); p.on("request",r=>r.url().startsWith("file://")?r.continue():r.abort());
await p.goto("file://"+FILE,{waitUntil:"load"});
const lum=([r,g,bb])=>{const f=c=>{c/=255;return c<=.03928?c/12.92:Math.pow((c+.055)/1.055,2.4)};return .2126*f(r)+.7152*f(g)+.0722*f(bb)};
const ratio=(a,c)=>{const x=lum(a),y=lum(c);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
for(const sel of SELS){const el=await p.$(sel); if(!el){console.log(sel,"missing");continue;}
 const info=await p.evaluate(e=>{const cs=getComputedStyle(e);return {color:cs.color,size:parseFloat(cs.fontSize),weight:+cs.fontWeight}},el);
 const fg=info.color.match(/[\d.]+/g).slice(0,3).map(Number);
 await p.evaluate(e=>{e.dataset.w10c=e.style.color;e.style.setProperty("color","transparent","important");e.querySelectorAll("*").forEach(c=>c.style.setProperty("color","transparent","important"))},el);
 const buf=await el.screenshot(); await p.evaluate(e=>{e.style.color=e.dataset.w10c;e.querySelectorAll("*").forEach(c=>c.style.removeProperty("color"))},el);
 const png=PNG.sync.read(Buffer.from(buf)); const rs=[];
 for(let i=0;i<png.data.length;i+=4) rs.push(ratio(fg,[png.data[i],png.data[i+1],png.data[i+2]]));
 rs.sort((a,b)=>a-b); const large=info.size>=24||(info.size>=18.66&&info.weight>=700); const need=large?3:4.5;
 console.log(JSON.stringify({sel,fg:info.color,font_px:info.size,weight:info.weight,required:need,worst:+rs[0].toFixed(2),p5:+rs[Math.floor(rs.length*.05)].toFixed(2),median:+rs[Math.floor(rs.length/2)].toFixed(2),pass_at_p5:rs[Math.floor(rs.length*.05)]>=need}));}
await b.close();})();
