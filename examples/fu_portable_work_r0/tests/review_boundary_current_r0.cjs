'use strict';
const fs=require('node:fs'),os=require('node:os'),path=require('node:path'),crypto=require('node:crypto');
const {spawnSync}=require('node:child_process');
const {pathToFileURL}=require('node:url');
const puppeteer=require(process.env.FU_PUPPETEER_MODULE_PATH||'puppeteer');
const root=__dirname,html=path.join(root,'source','index.html'),reader=path.join(root,'source','cold_reader.py');
const receipt=path.join(root,'90_REPLACEMENT_BOUNDARY_QA.json');
const PIN_BROWSER='0d911b97d625d0422f3a7552f4824eab27d79040';
const PIN_READER='4917be280a2fbff15a7c6058770174d0b0ed4bcd';
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const git=b=>crypto.createHash('sha1').update(Buffer.from('blob '+b.length+'\0')).update(b).digest('hex');
const out={schema:'CoFU.Ficus.R0.ReplacementBoundaryQA.v1',created_utc:new Date().toISOString(),source_html_blob:PIN_BROWSER,source_reader_blob:PIN_READER,checks:[],external_requests:[],nonclaims:['ONE_X2_HOST_ONLY','NO_HUMAN_UX_ACCEPTANCE','NO_AUTHORITY_OR_ACK','NO_INDEPENDENT_RECEIVER','NO_RUNTIME_COEX_CANON_OR_PRODUCT_RELEASE']};
const check=(name,predicate,notes)=>{out.checks.push({name,pass:Boolean(predicate),notes:notes||null});if(!predicate)throw Error('CHECK_FAILED:'+name+' '+JSON.stringify(notes||''));};
const temp=fs.mkdtempSync(path.join(os.tmpdir(),'CoFU-ReviewBoundary-'));
let browser;
async function state(page){return page.evaluate(()=>({name:document.querySelector('#name').value,goal:document.querySelector('#goal').value,output:document.querySelector('#output').textContent,feedback:document.querySelector('#feedback').textContent,reviewHidden:document.querySelector('#replace-review').hidden,reviewText:document.querySelector('#replace-detail').textContent,originalDisabled:document.querySelector('#original').disabled,projection:document.querySelector('#projection-state').textContent}));}
function obj(name,goal,updated){
 return {schema:'CoCivium.FU.PortableWork.R0',work_id:'fu-local-abcdef1234567890abcdef12',name,goal,context:'fictional synthetic input',source:'synthetic benchmark',next_deed:'review',created_utc:'2026-12-10T10:00:00.000Z',updated_utc:updated,state:'DRAFT',authority:'NONE',consent:false,receiver_ack:false,execution:'NOT_EXECUTED'};
}
function make(name,value) {const file=path.join(temp,name+'.json');fs.writeFileSync(file,JSON.stringify(value),{flag:'wx'});return file;}
function pythonCheck(file){const r=spawnSync('py',['-3','-B',reader,file],{encoding:'utf8',timeout:8000});let body={};try{body=JSON.parse(r.stdout)}catch(e){};return {accepted:r.status===0&&body.state==='VALID_DRAFT_OBSERVED',code:r.status,body};}
async function choose(page,file) {
 await page.evaluate(()=>{document.querySelector('#feedback').textContent='PENDING_FILE';});
 const input=await page.$('#import');await input.uploadFile(file);
 await page.waitForFunction(()=>document.querySelector('#feedback').textContent!=='PENDING_FILE',{timeout:6000});
 return state(page);
}
(async()=>{
 try {
  const hb=fs.readFileSync(html),pb=fs.readFileSync(reader);
  out.source_html_sha256=sha(hb);out.source_reader_sha256=sha(pb);
  check('exact_html_git_blob',git(hb)===PIN_BROWSER);
  check('exact_python_reader_git_blob',git(pb)===PIN_READER);
  const versionA=obj('Original synthetic work','Keep this work','2026-12-10T10:01:00.000Z');
  const versionB=obj('Replacement synthetic work','Changed goal','2026-12-10T10:02:00.000Z');
  const fileA=make('original',versionA),fileB=make('replacement',versionB);
  const reject=make('forged_ack',{...versionB,receiver_ack:true});
  check('python_accepts_original',pythonCheck(fileA).accepted);
  check('python_accepts_replacement',pythonCheck(fileB).accepted);
  check('python_holds_forged_ack',!pythonCheck(reject).accepted);
  browser=await puppeteer.launch({executablePath:process.env.FU_EDGE_EXECUTABLE||'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe',headless:true,userDataDir:path.join(temp,'profile'),args:['--no-first-run','--disable-background-networking','--disable-extensions','--disable-sync']});
  const page=await browser.newPage();
  await page.setRequestInterception(true);
  page.on('request',r=>{if(/^https?:/i.test(r.url())){out.external_requests.push(r.url());r.abort();}else r.continue()});
  await page.setOfflineMode(true);await page.goto(pathToFileURL(html).href,{waitUntil:'load'});
  check('browser_loaded_offline',(await page.title()).includes('Ficus Unbound'));
  let s=await choose(page,fileA);
  check('initial_import_accepted',s.name===versionA.name&&s.reviewHidden===true&&s.feedback.startsWith('Portable draft imported'));
  check('import_does_not_inherit_authority',s.output.includes('AUTHORITY: NONE')&&s.output.includes('RECEIVER ACK: FALSE'));
  check('original_export_available',!s.originalDisabled);
  const baseline=s.output;
  s=await choose(page,fileB);
  check('replacement_prompts_not_silent',s.name===versionA.name&&s.output===baseline&&s.reviewHidden===false&&s.feedback.includes('Review replacement'));
  check('replacement_review_notes_same_workid',s.reviewText.includes('Same WorkID'));
  await page.click('#keep-work');s=await state(page);
  check('keep_leaves_work_exact',s.name===versionA.name&&s.output===baseline&&s.reviewHidden);
  s=await choose(page,fileB);
  check('review_reappears_after_keep',s.reviewHidden===false&&s.name===versionA.name);
  await page.keyboard.press('Escape');s=await state(page);
  check('escape_is_keep',s.name===versionA.name&&s.output===baseline&&s.reviewHidden);
  s=await choose(page,fileB);
  check('review_required_again',s.reviewHidden===false&&s.name===versionA.name);
  await page.click('#replace-work');s=await state(page);
  check('explicit_replace_changes_work',s.name===versionB.name&&s.goal===versionB.goal&&s.reviewHidden);
  check('authority_still_zero_after_replace',s.output.includes('AUTHORITY: NONE')&&s.output.includes('RECEIVER ACK: FALSE')&&s.output.includes('NOT EXECUTED'));
  const replaced=s.output;
  s=await choose(page,reject);
  check('forged_ack_rejected_without_clobber',s.feedback.startsWith('Import rejected:')&&s.output===replaced&&s.reviewHidden);
  await page.click('#forget');s=await state(page);
  check('clear_removes_projection',s.name===''&&s.goal===''&&s.output.includes('will appear'));
  check('no_app_http_requests',out.external_requests.length===0);
  out.state='PASS_BOUNDED_EXPLICIT_REPLACEMENT_GUARD';
 }catch(e){out.state='HOLD_REPLACEMENT_GUARD';out.error=String(e.stack||e).slice(0,1000);process.exitCode=1;}
 finally {
  if(browser)try{await browser.close()}catch(e){}
  out.finished_utc=new Date().toISOString();
  out.check_count=out.checks.length;out.passed_checks=out.checks.filter(x=>x.pass).length;
  fs.writeFileSync(receipt,JSON.stringify(out,null,2)+'\n',{flag:'wx'});
  console.log(JSON.stringify({state:out.state,passed:out.passed_checks,total:out.check_count,error:out.error||null,receipt_sha256:sha(fs.readFileSync(receipt))}));
  if(out.state.startsWith('PASS'))try{fs.rmSync(temp,{recursive:true,force:true})}catch(e){}
 }
})();