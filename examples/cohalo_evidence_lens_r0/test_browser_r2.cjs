#!/usr/bin/env node
"use strict";
/* No backend, no model, no remote send. Exact offline Edge UI evidence. */
const fs=require('node:fs'),os=require('node:os'),path=require('node:path'),crypto=require('node:crypto');
const {pathToFileURL}=require('node:url');
const puppeteer=require(process.env.FU_PUPPETEER_MODULE_PATH||'puppeteer');
const root=__dirname,html=path.join(root,'index.html'),ledgerFile=path.join(root,'claims.json'),receipt=path.join(root,'90_BROWSER_QA_R2.json');
const expectedSHA='8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const temp=fs.mkdtempSync(path.join(os.tmpdir(),'CoHalo-UI-R0-'));
let browser;
const proof={schema:'CoCivium.CoHalo.OfflineBrowserQA.R0',time_utc:new Date().toISOString(),checks:[],page_http_requests:[],evidence:'ONE_HOST_SYNTHETIC_EDGE_UI',nonclaims:['NO_APPROVED_LOGO','NO_ORIGINAL_LOGO_PUBLICATION','NO_REPUTATION_CERTIFICATION','NO_HUMAN_UX_ACCEPTANCE','NO_INDEPENDENT_MACHINE','NO_PRODUCT_DEPLOYMENT','NO_COEX_CANON_RUNTIME']};
function check(label,predicate,data) {proof.checks.push({label,pass:Boolean(predicate),detail:data||null});if(!predicate)throw Error('QA_FAIL:'+label+':'+JSON.stringify(data||''));}
async function state(page){return page.evaluate(()=>({
 opened:!document.getElementById('halo-panel').hidden,
 expanded:document.getElementById('halo-launch').getAttribute('aria-expanded'),
 cards:document.querySelectorAll('.claim').length,
 ids:Array.from(document.querySelectorAll('.claim')).map(x=>x.getAttribute('data-claim-id')),
 filter:document.querySelector('[data-filter][aria-pressed=true]')?.getAttribute('data-filter'),
 focus:document.activeElement?.id,
 horizontalOverflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,
 status:document.getElementById('action-status').textContent,
 widget:document.getElementById('halo-launch').getBoundingClientRect().toJSON(),
 panel:document.getElementById('halo-panel').getBoundingClientRect().toJSON(),
 localStorageKeys:Object.keys(localStorage).length,
 cookies:document.cookie}));}
async function waitFile(file) {for(let i=0;i<60;i++){if(fs.existsSync(file)&&fs.statSync(file).size>100)return;await new Promise(r=>setTimeout(r,80));}throw Error('EXPORT_NOT_OBSERVED');}
(async()=>{
 try {
  proof.html_sha256=hash(fs.readFileSync(html));
  proof.ledger_sha256=hash(fs.readFileSync(ledgerFile));
  check('pinned_source',proof.html_sha256===expectedSHA);
  const expected=JSON.parse(fs.readFileSync(ledgerFile,'utf8'));
  check('six_ledger_claims',expected.claims.length===6&&expected.reputation_score===null);
  browser=await puppeteer.launch({headless:true,executablePath:process.env.FU_EDGE_EXECUTABLE||'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',userDataDir:path.join(temp,'profile'),args:['--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-component-update','--disable-extensions','--disable-sync']});
  const page=await browser.newPage();
  await page.setRequestInterception(true);
  page.on('request',r=>{if(/^https?:/i.test(r.url())){proof.page_http_requests.push(r.url());r.abort();}else r.continue()});
  await page.setOfflineMode(true);
  await page.setViewport({width:1280,height:820});
  await page.goto(pathToFileURL(html).href,{waitUntil:'load',timeout:10000});
  check('offline_page_loaded',(await page.title()).includes('CoCivium'));
  let s=await state(page);
  check('initially_closed',!s.opened&&s.expanded==='false');
  check('desktop_no_horizontal_overflow',s.horizontalOverflow<=0,{overflow:s.horizontalOverflow});
  await page.screenshot({path:path.join(root,'91_DESKTOP_CLOSED_R2.png')});
  await page.click('#halo-launch');
  s=await state(page);
  check('open_exposes_all_claims',s.opened&&s.expanded==='true'&&s.cards===6);
  check('opens_with_focus_inside',s.focus==='halo-panel');
  await page.screenshot({path:path.join(root,'92_DESKTOP_OPEN_R2.png')});
  const cases=[['documented',2],['tested',1],['hypothesis',1],['held',2],['all',6]];
  for(const [filter,count] of cases){
    await page.click('[data-filter="'+filter+'"]');
    s=await state(page);
    check('filter_'+filter,s.filter===filter&&s.cards===count,{observed:s.cards});
  }
  await page.click('[data-filter="held"]');
  s=await state(page);
  check('unproven_cotog_visibly_held',s.ids.includes('cotog')&&s.ids.includes('priority'));
  await page.click('.claim summary');
  const observed=await page.evaluate(()=>({txt:document.querySelector('.claim details').textContent,open:document.querySelector('.claim details').open}));
  check('held_claim_exposes_missing_sources',observed.open&&observed.txt.includes('No qualified public source'));
  await page.click('[data-filter="all"]');
  check('details_source_links_exist',await page.evaluate(()=>document.querySelectorAll('.claim details a[href^="https://"]').length>=5));
  await page.click('#export-claims');
  await page._client().send('Page.setDownloadBehavior',{behavior:'allow',downloadPath:temp}).catch(()=>{});
  // If download permission had not been enabled in time, click once more deliberately.
  const target=path.join(temp,'cocivium-cohalo-claims-r0.json');
  if(!fs.existsSync(target)){await page.click('#export-claims');}
  await waitFile(target);
  const exported=JSON.parse(fs.readFileSync(target,'utf8'));
  check('portable_ledger_identical',require('node:util').isDeepStrictEqual(exported,expected));
  check('export_makes_no_signature_claim',exported.signed===false&&exported.issued_credential===false);
  await page.keyboard.press('Escape');
  s=await state(page);
  check('escape_closes_and_refocuses',!s.opened&&s.expanded==='false'&&s.focus==='halo-launch');
  await page.keyboard.press('Enter');
  s=await state(page);
  check('keyboard_enter_reopens',s.opened&&s.cards===6);
  await page.click('#close-panel');
  s=await state(page);
  check('close_button_focus_restores',!s.opened&&s.focus==='halo-launch');
  await page.click('#halo-launch');
  await page.click('h1');
  s=await state(page);
  check('outside_click_dismisses',!s.opened&&s.expanded==='false');
  await page.setViewport({width:390,height:844,isMobile:true,deviceScaleFactor:1,hasTouch:true});
  await page.reload({waitUntil:'load'});
  s=await state(page);
  check('mobile_390px_no_overflow',s.horizontalOverflow<=0&&s.widget.x>=0&&s.widget.x+s.widget.width<=390.1,{overflow:s.horizontalOverflow,widget:s.widget});
  await page.click('#halo-launch');
  s=await state(page);
  check('mobile_panel_within_screen',s.panel.x>=0&&s.panel.x+s.panel.width<=390.1&&s.opened,{panel:s.panel});
  await page.screenshot({path:path.join(root,'93_MOBILE_OPEN_R2.png')});
  check('no_browser_cookie_storage',s.cookies===''&&s.localStorageKeys===0);
  check('no_page_http_requests',proof.page_http_requests.length===0,{count:proof.page_http_requests.length});
  proof.state='PASS_BOUNDED_OFFLINE_BRAND_LENS_QA';
 }catch(e){proof.state='HOLD_OFFLINE_BRAND_LENS_QA';proof.error=String(e.stack||e).slice(0,1000);process.exitCode=1;}
 finally {
  if(browser)try{await browser.close()}catch(e){}
  proof.passed=proof.checks.filter(x=>x.pass).length;proof.total=proof.checks.length;
  proof.finished_utc=new Date().toISOString();
  try{fs.writeFileSync(receipt,JSON.stringify(proof,null,2)+'\n',{flag:'wx'});}catch(e){proof.receipt_error=String(e);process.exitCode=1}
  console.log(JSON.stringify({state:proof.state,passed:proof.passed,total:proof.total,error:proof.error||null,receipt_sha256:fs.existsSync(receipt)?hash(fs.readFileSync(receipt)):null}));
  if(proof.state.startsWith('PASS'))try{fs.rmSync(temp,{recursive:true,force:true})}catch(e){}
 }
})();
