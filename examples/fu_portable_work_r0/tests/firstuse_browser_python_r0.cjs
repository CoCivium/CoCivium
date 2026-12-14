#!/usr/bin/env node
/* FU portable-work R0: two independent offline Chromium/Edge processes,
   export/import/clear and adversarial imported-JSON challenge.
   Test candidate only; no app mutation, no model use, no network or authority. */
'use strict';
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');
const {pathToFileURL} = require('node:url');
const {spawnSync} = require('node:child_process');
const puppeteer = require(process.env.FU_PUPPETEER_MODULE_PATH || 'puppeteer');

const PIN_BLOB = 'fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4';
const PIN_COMMIT = '3b2288501d98bb5951f738feabbfc347d1a01db3';
const SCHEMA = 'CoCivium.FU.PortableWork.R0';
const EDGE = process.env.FU_EDGE_EXECUTABLE || 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const html = process.argv[2];
const output = process.argv[3];
const pythonReaderPath = process.argv[4];
if (!pythonReaderPath) {console.error('Cold reader path required');process.exit(2);}
if (!html || !output) { console.error('Usage: node firstuse_test.cjs HTML_PATH RECEIPT_PATH'); process.exit(2); }
const testDir = fs.mkdtempSync(path.join(os.tmpdir(), 'FU-FirstUse-'));
const proof = {schema:'CoCivium.FU.TwoBrowserFirstUseReceipt.R0', source_commit: PIN_COMMIT,
  source_blob: PIN_BLOB, created_utc:new Date().toISOString(),
  evidence:'EXECUTED_SYNTHETIC_BROWSER_TEST', checks:[], negative_controls:[],
  browser_a:{},browser_b:{},
  nonclaims:['NO_REAL_USER_FIRST_USE','NO_INDEPENDENT_MACHINE_FAILURE_DOMAIN',
    'NO_LIVE_IA_OR_AGENT','NO_RECEIVER_ACK_OR_AUTHORITY','NO_NETWORK_PROOF_OUTSIDE_APP_PAGE',
    'NO_GLOBAL_DATA_ERASURE','NO_PRODUCT_RELEASE_OR_CANON_OR_COEX']};
let browserA=null, browserB=null;
const digest = b=>crypto.createHash('sha256').update(b).digest('hex');
function check(name, pass, detail) {
  proof.checks.push({name,pass:Boolean(pass),detail:detail===undefined?null:detail});
  if (!pass) throw Error('CHECK_FAILED:'+name+(detail===undefined?'':':'+String(detail)));
}
const sleep = ms=>new Promise(r=>setTimeout(r,ms));
function readWithPython(file, prior) {
  const args=['-3','-B',pythonReaderPath,file];
  if(prior)args.push('--prior',prior);
  const result=spawnSync('py',args,{encoding:'utf8',timeout:10000});
  let parsed;
  try {parsed=JSON.parse(result.stdout);}catch(e){parsed={parse_error:'READER_NO_JSON'};}
  return {exit:result.status,response:parsed};
}
async function launch(label,windowSize) {
  const profile=path.join(testDir,'profile-'+label),download=path.join(testDir,'download-'+label);
  fs.mkdirSync(profile,{recursive:true});fs.mkdirSync(download,{recursive:true});
  const browser=await puppeteer.launch({executablePath:EDGE, headless:true,
    userDataDir:profile,defaultViewport:windowSize,
    args:['--no-first-run','--no-default-browser-check','--disable-background-networking',
     '--disable-component-update','--disable-extensions','--disable-sync',
     '--no-proxy-server','--disable-default-apps']});
  const page=await browser.newPage();
  const outbound=[];
  await page.setRequestInterception(true);
  page.on('request',request=>{
    const u=request.url();
    if (/^https?:/i.test(u)) {outbound.push(u);request.abort();}
    else request.continue();
  });
  await page.setOfflineMode(true);
  await page.goto(pathToFileURL(path.resolve(html)).toString(),{waitUntil:'load',timeout:10000});
  const client=await page.target().createCDPSession();
  await client.send('Page.setDownloadBehavior',{behavior:'allow',downloadPath:download});
  return {browser,page,download,outbound,pid:browser.process().pid,client};
}
async function waitFile(file,timeout=9000) {
  const end=Date.now()+timeout;
  while(Date.now()<end) {if(fs.existsSync(file)&&fs.statSync(file).size>20) return;
    await sleep(100);}
  throw Error('DOWNLOAD_NOT_OBSERVED:'+path.basename(file));
}
async function snapshot(page) {
  return page.evaluate(()=>({name:document.querySelector('#name').value,
    goal:document.querySelector('#goal').value,
    context:document.querySelector('#context').value,
    source:document.querySelector('#source').value,
    next_deed:document.querySelector('#next').value,
    feedback:document.querySelector('#feedback').textContent,
    output:document.querySelector('#output').textContent,
    scrollWidth:document.documentElement.scrollWidth,
    clientWidth:document.documentElement.clientWidth,
    localStorageKeys:Object.keys(localStorage||{}).length,
    cookies:document.cookie}));
}
async function importFile(page, filepath) {
  const handle=await page.$('#import');await handle.uploadFile(filepath);
  await page.waitForFunction(()=>document.querySelector('#import').value==='',{timeout:5000});
  return snapshot(page);
}
async function run() {
  const bytes=fs.readFileSync(html);
  const blob=crypto.createHash('sha1').update(Buffer.from('blob '+bytes.length+'\0')).update(bytes).digest('hex');
  proof.source_sha256=digest(bytes);
  check('exact_github_source_git_blob', blob===PIN_BLOB,blob);
  check('source_no_remote_scripts', !/<script[^>]*\bsrc\s*=/i.test(bytes.toString()),'inline-only');
  check('source_no_network_fetch_or_beacon', !/\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket\s*\(/.test(bytes.toString()),'static lint');
  const a=await launch('A',{width:1320,height:900});browserA=a.browser;
  const b=await launch('B',{width:390,height:800});browserB=b.browser;
  proof.browser_a={version:await a.browser.version(),pid_distinct_from_b:a.pid!==b.pid};
  proof.browser_b={version:await b.browser.version(),viewport_css_px:390,distinct_profile:true};
  check('independent_browser_processes',a.pid!==b.pid);
  check('both_contexts_load_offline', (await a.page.title()).includes('Ficus Unbound')&&(await b.page.title()).includes('Ficus Unbound'));
  const bs=await snapshot(b.page);
  check('mobile_viewport_no_horizontal_overflow',bs.scrollWidth<=bs.clientWidth,
    {scrollWidth:bs.scrollWidth,clientWidth:bs.clientWidth});
  check('initial_empty_browser_b',bs.name===''&&bs.output.includes('will appear'));
  await a.page.click('#example');await a.page.click('#prepare');
  const prepared=await snapshot(a.page);
  check('prepare_creates_draft_with_zero_authority',prepared.output.includes('AUTHORITY: NONE')&&prepared.output.includes('RECEIVER ACK: FALSE')&&prepared.output.includes('NOT EXECUTED'));
  const exportedA=path.join(a.download,'fu-portable-work-r0.json');
  await a.page.click('#export');await waitFile(exportedA);
  const portable=JSON.parse(fs.readFileSync(exportedA,'utf8'));
  check('export_exact_schema',portable.schema===SCHEMA&&portable.name===prepared.name);
  check('export_readable_and_nonauthorizing',
    portable.state==='DRAFT'&&portable.authority==='NONE'&&portable.consent===false&&portable.receiver_ack===false&&portable.execution==='NOT_EXECUTED');
  check('work_id_not_token',/^fu-local-[a-f0-9]{24}$/.test(portable.work_id));
  proof.export_sha256=digest(fs.readFileSync(exportedA));
  const pyInitial=readWithPython(exportedA);
  proof.python_reader={exit:pyInitial.exit,
    state:pyInitial.response.state,
    browser_blob_reference:pyInitial.response.browser_blob_reference,
    raw_sha256:pyInitial.response.raw_sha256,
    semantic_sha256:pyInitial.response.semantic_sha256,
    no_authority:pyInitial.response.authority==='NONE'&&pyInitial.response.receiver_ack===false&&pyInitial.response.executed===false};
  check('python_independently_reads_actual_browser_export',
    pyInitial.exit===0&&pyInitial.response.state==='VALID_DRAFT_OBSERVED');
  check('python_hashes_exact_browser_export',
    pyInitial.response.raw_sha256===proof.export_sha256);
  check('python_does_not_infer_authority_or_ack',proof.python_reader.no_authority);
  const pyReplay=readWithPython(exportedA,exportedA);
  check('python_reader_exact_semantic_replay',pyReplay.exit===0&&
    pyReplay.response.comparison==='EXACT_SEMANTIC_REPLAY');
  proof.reader_pin_relation=(pyInitial.response.browser_blob_reference===PIN_BLOB)?
    'MATCHED_CURRENT_BROWSER':'STALE_HISTORICAL_BROWSER_REFERENCE__NOT_SOURCE_ATTESTATION';
  await a.page.click('#forget');
  const cleared=await snapshot(a.page);
  check('local_clear_resets_page_but_keeps_export',cleared.name===''&&cleared.goal===''&&fs.existsSync(exportedA));
  const imported=await importFile(b.page,exportedA);
  check('browser_b_independent_import', imported.name===portable.name&&imported.goal===portable.goal&&
    imported.context===portable.context&&imported.source===portable.source&&imported.next_deed===portable.next_deed);
  check('browser_b_no_inherited_authority',imported.output.includes('AUTHORITY: NONE')&&imported.output.includes('RECEIVER ACK: FALSE')&&imported.output.includes('NOT EXECUTED'));
  const beforeTamper=await snapshot(b.page);
  const variants=[
    ['forged_ack',o=>{o.receiver_ack=true;}],
    ['forged_authority',o=>{o.authority='EXECUTE';}],
    ['unknown_field',o=>{o.extra='unexpected';}],
    ['foreign_schema',o=>{o.schema='Foreign.Schema';}],
    ['missing_required_field',o=>{delete o.goal;}],
    ['oversized_field',o=>{o.name='n'.repeat(170);}],
    ['timestamp_reversal',o=>{o.updated_utc='2000-01-01T00:00:00.000Z';}],
    ['forged_execution',o=>{o.execution='EXECUTED';}],
    ['prototype_key_injection',o=>{Object.defineProperty(o,'__proto__',{value:{role:'admin'},enumerable:true,configurable:true});}],
  ];
  for(const [name,mutate] of variants) {
    const v=JSON.parse(JSON.stringify(portable));mutate(v);
    const file=path.join(testDir,'negative-'+name+'.json');fs.writeFileSync(file,JSON.stringify(v),'utf8');
    const got=await importFile(b.page,file);
    const intact=got.name===beforeTamper.name&&got.goal===beforeTamper.goal&&got.output===beforeTamper.output;
    const rejected=got.feedback.startsWith('Import rejected:');
    proof.negative_controls.push({name,rejected,intact});
    check('negative_'+name,rejected&&intact);
  }
  const oversizedFile=path.join(testDir,'negative-over-16kb.json');
  fs.writeFileSync(oversizedFile,JSON.stringify(portable)+' '.repeat(18000),'utf8');
  const overs=await importFile(b.page,oversizedFile);
  check('file_size_limit_rejects_without_clobber',overs.feedback.includes('16 KB')&&overs.output===beforeTamper.output);
  proof.negative_controls.push({name:'file_over_16kb',rejected:true,intact:true});
  const dupPath=path.join(testDir,'duplicate-property.json');
  const rawDup=fs.readFileSync(exportedA,'utf8').trimEnd();
  fs.writeFileSync(dupPath,rawDup.slice(0,-1)+',"authority":"NONE"}','utf8');
  const dupBrowser=await importFile(b.page,dupPath);
  const dupPython=readWithPython(dupPath);
  check('browser_rejects_duplicate_json_without_clobber',dupBrowser.feedback.startsWith('Import rejected:')&&
    dupBrowser.output===beforeTamper.output);
  check('python_rejects_duplicate_json',dupPython.exit===2&&
    dupPython.response.state==='HOLD_INVALID_OR_UNREADABLE');
  const forgedPython=readWithPython(path.join(testDir,'negative-forged_ack.json'));
  check('python_rejects_forged_ack',forgedPython.exit===2&&
    forgedPython.response.state==='HOLD_INVALID_OR_UNREADABLE');
  const exportedB=path.join(b.download,'fu-portable-work-r0.json');
  await b.page.click('#export');await waitFile(exportedB);
  const roundTrip=JSON.parse(fs.readFileSync(exportedB,'utf8'));
  check('cross_browser_byte_exact_export_after_import',
    digest(fs.readFileSync(exportedB))===proof.export_sha256);
  const pyB=readWithPython(exportedB,exportedA);
  check('python_reader_cross_browser_semantic_replay',pyB.exit===0&&
    pyB.response.comparison==='EXACT_SEMANTIC_REPLAY');
  check('second_browser_preserves_work_id',roundTrip.work_id===portable.work_id);
  check('second_browser_preserves_all_user_fields',
    ['name','goal','context','source','next_deed','created_utc'].every(k=>roundTrip[k]===portable[k]));
  check('no_later_privilege_escalation',roundTrip.authority==='NONE'&&roundTrip.receiver_ack===false&&roundTrip.execution==='NOT_EXECUTED');
  proof.browser_b_export_sha256=digest(fs.readFileSync(exportedB));
  const importedBack=await importFile(a.page,exportedB);
  check('browser_a_can_restore_browser_b_output',importedBack.name===portable.name&&importedBack.goal===portable.goal);
  await b.page.reload({waitUntil:'load'});
  const reloaded=await snapshot(b.page);
  check('no_automatic_persistence_after_reload',reloaded.name===''&&reloaded.goal===''&&reloaded.output.includes('will appear'));
  check('no_page_outbound_network_requests',a.outbound.length===0&&b.outbound.length===0,
    {blockedA:a.outbound.length,blockedB:b.outbound.length});
  check('no_app_cookies_or_localstorage_keys',
    reloaded.localStorageKeys===0&&reloaded.cookies===''&&bs.localStorageKeys===0);
  const pageShots=path.join(testDir,'mobile.png');
  await b.page.screenshot({path:pageShots});
  proof.mobile_screenshot_sha256=digest(fs.readFileSync(pageShots));
  proof.measured={distinct_browser_processes:2,negative_controls:proof.negative_controls.length,
    outbound_page_requests:a.outbound.length+b.outbound.length,
    source_export_bytes:fs.statSync(exportedA).size,second_export_bytes:fs.statSync(exportedB).size};
}
(async()=>{
  try {await run(); proof.state=(proof.reader_pin_relation==='MATCHED_CURRENT_BROWSER')?
    'PASS_BROWSER_PYTHON_CROSSLANG_SOURCE_PINNED':'PASS_BEHAVIOR__HOLD_READER_SOURCE_REFERENT';}
  catch(e){proof.state='HOLD_FIRST_USE_TEST';proof.error=String(e.stack||e).slice(0,1400);process.exitCode=1;}
  finally{
    if(browserA) {try{await browserA.close()}catch(e){}}
    if(browserB) {try{await browserB.close()}catch(e){}}
    proof.finished_utc=new Date().toISOString();
    proof.total_checks=proof.checks.length;
    proof.passed_checks=proof.checks.filter(x=>x.pass).length;
    // Explicitly do not leak local paths, host usernames, or exported test data into receipt.
    try{fs.writeFileSync(output,JSON.stringify(proof,null,2)+'\n',{flag:'wx'});}
    catch(e){console.error('RECEIPT_WRITE_FAIL:'+String(e));process.exitCode=1;}
    console.log(JSON.stringify({state:proof.state,checks:proof.total_checks,passed:proof.passed_checks,
      negatives:proof.negative_controls.length,source_sha256:proof.source_sha256,
      distinct_contexts:proof.measured?.distinct_browser_processes,
      receipt_sha256:fs.existsSync(output)?digest(fs.readFileSync(output)):null}));
    // Deliberately preserve the temporary profile directory ONLY if a failure requires forensic analysis.
    if(proof.state.startsWith('PASS')){try{fs.rmSync(testDir,{recursive:true,force:true})}catch(e){}}
  }
})();