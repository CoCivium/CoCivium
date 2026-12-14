'use strict';
/* Bounded keyboard and occlusion audit of the exact CoHalo public candidate.
 * One host, synthetic. Never call this human or screen-reader acceptance. */
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {pathToFileURL}=require('node:url');
const puppeteer=require(process.env.FU_PUPPETEER_MODULE_PATH||'puppeteer');
const html=process.argv[2], output=process.argv[3];
if(!html||!output)throw Error('USAGE: node audit.cjs input.html receipt.json');
const SHA='8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const report={schema:'CoCivium.CoHalo.AccessibilityAndOcclusionAudit.R0',
 created_utc:new Date().toISOString(),source_sha256:null,
 viewports:[],checks:[],defects:[],scope:'SYNTHETIC_X2_EDGE_BROWSER_NOT_HUMAN_TEST',
 nonclaims:['NO_HUMAN_UX_ACCEPTANCE','NO_ACTUAL_SCREEN_READER_TEST','NO_PRODUCTION_ROLLOUT','NO_APPROVED_ORIGINAL_LOGO','NO_COEX_CANON_RUNTIME']};
let browser;
function check(name,pass,details){report.checks.push({name,pass:Boolean(pass),details:details||null});}
(async()=>{
 try{
  const raw=fs.readFileSync(html);
  report.source_sha256=hash(raw);
  if(report.source_sha256!==SHA)throw Error('SOURCE_HASH_CHANGED');
  browser=await puppeteer.launch({executablePath:process.env.FU_EDGE_EXECUTABLE||'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',headless:true,args:['--no-first-run','--disable-background-networking','--disable-extensions','--disable-sync']});
  for(const config of [{label:'mobile320',width:320,height:720},{label:'mobile390',width:390,height:844},{label:'desktop1280',width:1280,height:820}]){
   const page=await browser.newPage();
   await page.setViewport({width:config.width,height:config.height});
   await page.setOfflineMode(true);
   await page.goto(pathToFileURL(path.resolve(html)).href,{waitUntil:'load'});
   const before=await page.evaluate(()=>({panelHidden:document.querySelector('#halo-panel').hidden,expanded:document.querySelector('#halo-launch').getAttribute('aria-expanded'),lang:document.documentElement.lang}));
   const overlaps=[];
   const limit=await page.evaluate(()=>Math.max(0,document.querySelector('#page-scroll').scrollHeight-document.querySelector('#page-scroll').clientHeight));
   for(let y=0;y<=limit+50;y+=35){
    const hits=await page.evaluate((n)=>{
     document.querySelector('#page-scroll').scrollTop=n;
     let badge=document.getElementById('halo-launch').getBoundingClientRect();
     const elems=[...document.querySelectorAll('main p,main h1,main h2,main .pill,main a,header a,footer a,footer')];
     const matches=[];
     for(const el of elems){
      let box=el.getBoundingClientRect();
      if(box.width===0||box.height===0||box.bottom<0||box.top>innerHeight)continue;
      const clipping=document.getElementById("page-scroll").getBoundingClientRect();
      const paintedTop=Math.max(box.top,clipping.top),paintedBottom=Math.min(box.bottom,clipping.bottom);
      if(paintedBottom<=paintedTop)continue;
      let width=Math.max(0,Math.min(badge.right,box.right)-Math.max(badge.left,box.left));
      let height=Math.max(0,Math.min(badge.bottom,paintedBottom)-Math.max(badge.top,paintedTop));
      const overlap=width*height;
      if(overlap>=60)matches.push({tag:el.tagName,class:el.className,content:(el.innerText||el.textContent||'').trim().slice(0,75),
       overlap_px2:Math.round(overlap),relative_area:Math.round(10000*overlap/(box.width*box.height))/100,
       badge:{x:Math.round(badge.left),y:Math.round(badge.top)}})
     }
     return matches;
    },y);
    if(hits.length){overlaps.push({scroll:y,hits});if(overlaps.length>7)break;}
   }
   const snap=await page.evaluate(()=>({
    panelHidden:document.querySelector('#halo-panel').hidden,
    badgeLabel:document.querySelector('#halo-launch').getAttribute('aria-label'),
    buttonMinTouchPx:{w:Math.round(document.querySelector('#halo-launch').getBoundingClientRect().width),h:Math.round(document.querySelector('#halo-launch').getBoundingClientRect().height)},
    bodyHorizontalOverflow:document.documentElement.scrollWidth-document.documentElement.clientWidth
   }));
   check(config.label+'_initial_evidence_hidden',before.panelHidden&&before.expanded==='false');
   check(config.label+'_brand_accessible_name',snap.badgeLabel.includes('CoCivium evidence'));
   check(config.label+'_no_horizontal_overflow',snap.bodyHorizontalOverflow<=0);
   check(config.label+'_no_obscured_text_or_controls',overlaps.length===0,{counterexamples:overlaps.slice(0,3)});
   await page.evaluate(()=>document.querySelector('#page-scroll').scrollTop=0);
   await page.focus('#halo-launch');
   await page.keyboard.press('Enter');
   const opened=await page.evaluate(()=>({open:!document.querySelector('#halo-panel').hidden,
     focus:document.activeElement.id,expanded:document.querySelector('#halo-launch').getAttribute('aria-expanded')}));
   check(config.label+'_keyboard_launch',opened.open&&opened.focus==='halo-panel'&&opened.expanded==='true',opened);
   const cdps=await page.target().createCDPSession();
   const tree=await cdps.send('Accessibility.getFullAXTree');
   const marked=tree.nodes.filter(x=>!x.ignored&&(/dialog|button/i).test(x.role?.value||'')).map(x=>({role:x.role?.value,name:x.name?.value||''}));
   const dialog=marked.find(x=>x.role==='dialog');
   check(config.label+'_ax_dialog_is_named',Boolean(dialog&&dialog.name.includes('Claims need roots')),dialog||null);
   await page.keyboard.press('Tab');
   const next=await page.evaluate(()=>document.activeElement.id);
   check(config.label+'_first_tab_to_close',next==='close-panel',{focused:next});
   await page.keyboard.press('Escape');
   const closed=await page.evaluate(()=>({hidden:document.querySelector('#halo-panel').hidden,focus:document.activeElement.id}));
   check(config.label+'_escape_returns_launcher',closed.hidden&&closed.focus==='halo-launch',closed);
   report.viewports.push({name:config.label,width:config.width,overlap_samples:overlaps,total_overlap_samples:overlaps.length,controls:marked.slice(0,12),total_scroll_px:limit});
   await page.close();
  }
  report.pass_count=report.checks.filter(x=>x.pass).length;
  report.fail_count=report.checks.length-report.pass_count;
  report.state=report.fail_count?'HOLD_ACCESS_AUDIT_FINDINGS':'PASS_ACCESS_AUDIT_CASES';
 }catch(e){report.state='HOLD_TEST_INFRA';report.error=String(e.stack||e).slice(0,1300);process.exitCode=1}
 finally{if(browser)try{await browser.close()}catch(e){}
  report.finished_utc=new Date().toISOString();
  const bytes=Buffer.from(JSON.stringify(report,null,2)+'\n');
  fs.writeFileSync(output,bytes,{flag:'wx'});
  console.log(JSON.stringify({state:report.state,passed:report.pass_count||0,total:report.checks.length,failed:report.fail_count||0,
    overlap:report.viewports.map(x=>({view:x.name,overlap_samples:x.total_overlap_samples,example:x.overlap_samples[0]})),
    failedChecks:report.checks.filter(x=>!x.pass).map(x=>({name:x.name,detail:x.details})),
    receipt_sha256:hash(bytes),error:report.error||null}));
 }
})();
