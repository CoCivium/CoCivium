"use strict";
const fs=require('node:fs'),crypto=require('node:crypto'),path=require('node:path');
const puppeteer=require(process.env.FU_PUPPETEER_MODULE_PATH||'puppeteer');
const {pathToFileURL}=require('node:url');
const control=process.argv[2],baseline=process.argv[3],outfile=process.argv[4];
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const PIN_A='8682e0345d857fae0a7bbd538a87b95929b2ffb23e4a08554787cbb022d3264a';
const PIN_B='f3b1086e7ab847c63f0d318062502ef0cea1f7aa2e84d5facc2538829fc03670';
const receipt={schema:'CoCivium.CoHalo.FirstUseMechanicalComparator.R0',time:new Date().toISOString(),
 checks:[],source_A_sha256:PIN_A,source_B_sha256:PIN_B,
 scope:'SYNTHETIC_HEADLESS_EDGE__NO_ACTUAL_HUMANS',
 nonclaims:['NO_HUMAN_UX_ACCEPTANCE','NO_PERSONAL_STUDY_DATA','NO_APPROVED_ORIGINAL_LOGO','NO_REAL_REPUTATION_SERVICE','NO_DEPLOYED_AB_TEST','NO_CANON_COEX_RUNTIME']};
function check(name,passed,detail){receipt.checks.push({name,passed:Boolean(passed),detail:detail||null});if(!passed)throw Error('CHECK_FAIL:'+name+':'+JSON.stringify(detail||null));}
(async()=>{
let browser;
try{
 if(!control||!baseline||!outfile)throw Error('Usage: node test_baseline.cjs index.html baseline.html receipt.json');
 check('both_files_source_pinned',sha(fs.readFileSync(control))===PIN_A&&sha(fs.readFileSync(baseline))===PIN_B);
 browser=await puppeteer.launch({executablePath:process.env.FU_EDGE_EXECUTABLE||'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',headless:true,args:['--disable-background-networking','--no-first-run','--disable-extensions']});
 let ledgerA=null;
 for(const variant of [{id:'A',file:control},{id:'B',file:baseline}]){
  for(const width of [320,390,1280]){
   const page=await browser.newPage();
   await page.setViewport({width,height:844});
   let network=0;
   await page.setRequestInterception(true);
   page.on('request',r=>{if(/^https?:/.test(r.url())){network++;r.abort();}else r.continue()});
   await page.setOfflineMode(true);
   await page.goto(pathToFileURL(path.resolve(variant.file)).href,{waitUntil:'load'});
   const before=await page.evaluate(()=>{
    let launcher=document.getElementById('halo-launch');
    let ledger=JSON.parse(document.getElementById('ledger-json').textContent);
    return {nav:document.querySelector('header .under').contains(launcher),
      corner:document.querySelector('.corner').contains(launcher),
      buttonLabel:launcher.getAttribute('aria-label'),
      svgInside:!!launcher.querySelector('svg'),
      expanded:launcher.getAttribute('aria-expanded'),
      ledger:JSON.stringify(ledger),
      overflow:document.documentElement.scrollWidth-document.documentElement.clientWidth,
      cookies:document.cookie,storageKeys:Object.keys(localStorage).length};
   });
   const prefix=variant.id+'_'+width+'_';
   check(prefix+'source_claims_unchanged',ledgerA===null||before.ledger===ledgerA);
   if(ledgerA===null)ledgerA=before.ledger;
   check(prefix+'placement',variant.id==='A'?(before.corner&&!before.nav&&before.svgInside):(before.nav&&!before.corner&&!before.svgInside));
   check(prefix+'visible_label',before.buttonLabel.toLowerCase().includes('evidence'));
   check(prefix+'zero_overflow',before.overflow<=0,{overflow:before.overflow});
   await page.focus('#halo-launch');await page.keyboard.press('Enter');
   const after=await page.evaluate(()=>({open:!document.getElementById('halo-panel').hidden,claimCount:document.querySelectorAll('.claim').length,
      focus:document.activeElement.id,held:Array.from(document.querySelectorAll('.claim')).filter(x=>['cotog','priority'].includes(x.dataset.claimId)).length}));
   check(prefix+'keyboard_opens_same_6_records',after.open&&after.claimCount===6&&after.held===2&&after.focus==='halo-panel');
   await page.keyboard.press('Escape');
   const closed=await page.evaluate(()=>({closed:document.getElementById('halo-panel').hidden,focus:document.activeElement.id}));
   check(prefix+'escape_restores_focus',closed.closed&&closed.focus==='halo-launch');
   check(prefix+'no_page_network_or_account_storage',network===0&&before.cookies===''&&before.storageKeys===0);
   await page.close();
  }
 }
 receipt.state='PASS_BOUNDED_AB_FUNCTIONAL_EQUIVALENCE';
}catch(e){receipt.state='HOLD_COMPARATOR';receipt.error=String(e.stack||e).slice(0,850);process.exitCode=1}
finally{
 if(browser)try{await browser.close()}catch(e){}
 receipt.passed=receipt.checks.filter(x=>x.passed).length;receipt.total=receipt.checks.length;
 const b=Buffer.from(JSON.stringify(receipt,null,2)+'\n');
 try{fs.writeFileSync(outfile,b,{flag:'wx'})}catch(e){process.exitCode=1;console.error(String(e))}
 console.log(JSON.stringify({state:receipt.state,passed:receipt.passed,total:receipt.total,sha256:sha(b),error:receipt.error||null}));
}
})();
