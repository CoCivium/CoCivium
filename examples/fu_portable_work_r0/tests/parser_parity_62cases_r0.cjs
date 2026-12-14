#!/usr/bin/env node
"use strict";
/* Source-pinned FU parser differential on one X2 host. Synthetic inputs only.
   Browser file importer vs independent Python standard-library cold reader.
   No service, account, model, network or receiver authority. */
const fs=require('node:fs'),os=require('node:os'),path=require('node:path'),crypto=require('node:crypto');
const {spawnSync}=require('node:child_process');
const {pathToFileURL}=require('node:url');
const puppeteer=require(process.env.FU_PUPPETEER_MODULE_PATH || 'puppeteer');
const html=process.argv[2],reader=process.argv[3],receipt=process.argv[4];
const EDGE=process.env.FU_EDGE_EXECUTABLE || 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
const HTML_BLOB='fda2fdf4fed5d9773d3bb8b23f0d80ee85c38dc4';
const HTML_SHA='035a92d0d9142ebc6cb14d27a6b8d1e2b7f3c579a20dc7ee16ecae8f46479ff3';
const READER_SHA='e3b8ae770e9524b96ba1a9ee10437d82c91d82a8225b98cc197e41d08a502c82';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const git=b=>crypto.createHash('sha1').update(Buffer.from('blob '+b.length+'\0')).update(b).digest('hex');
const record={schema:'CoCivium.FU.ParserDifferentialR0',created_utc:new Date().toISOString(),
  source_browser_blob:HTML_BLOB,source_reader_blob:'4917be280a2fbff15a7c6058770174d0b0ed4bcd',
  scope:'SYNTHETIC_ONE_HOST_TWO_PARSERS',case_results:[],network_page_requests:[],state:'HOLD_NOT_RUN',
  nonclaims:['NO_INDEPENDENT_MACHINE','NO_HUMAN_FIRST_USE','NO_PRODUCTION_RUNTIME',
    'NO_SOURCE_ATTESTATION_BY_READER','NO_AUTHENTICATED_RECEIVER_ACK','NO_COEX_CANON_PUBLIC_PRODUCT_RELEASE',
    'NO_CROSS_PLATFORM_EXECUTION','NO_FORMAL_VERIFICATION']};
const temp=fs.mkdtempSync(path.join(os.tmpdir(),'FU-ParserDifferential-'));
const base={
 schema:'CoCivium.FU.PortableWork.R0',work_id:'fu-local-testid000001',
 name:'Fictional task',goal:'Preserve independent comparison',context:'Synthetic only',
 source:'Public hypothetical note',next_deed:'Review',
 created_utc:'2026-12-11T12:34:56.000Z',updated_utc:'2026-12-11T12:35:00.000Z',
 state:'DRAFT',authority:'NONE',consent:false,receiver_ack:false,execution:'NOT_EXECUTED'
};
function envelope(patch){return Object.assign({},base,patch)}
function str(o){return Buffer.from(JSON.stringify(o),'utf8')}
const cases=[];
function add(name, expected, raw){cases.push({name,expected,raw:Buffer.isBuffer(raw)?raw:Buffer.from(raw,'utf8')});}
function pos(name,patch){add(name,'ACCEPT',str(envelope(patch)))}
function neg(name,patch){add(name,'REJECT',str(envelope(patch)))}
function special(name,expected,raw){add(name,expected,raw)}
pos('canonical',{});
special('reordered_keys','ACCEPT',JSON.stringify(Object.fromEntries(Object.entries(base).reverse())));
special('pretty_json','ACCEPT',JSON.stringify(base,null,3));
special('crlf_whitespace','ACCEPT',' \r\n'+JSON.stringify(base,null,1).replaceAll('\n','\r\n')+'\t ');
pos('emoji_single',{name:'Test 😀'});
pos('emoji_80_utf16_limit',{name:'😀'.repeat(80)});
pos('name_max_160',{name:'A'.repeat(160)});
pos('goal_max_1200',{goal:'G'.repeat(1200)});
pos('context_max_1200',{context:'C'.repeat(1200)});
pos('source_max_360',{source:'S'.repeat(360)});
pos('next_deed_max_600',{next_deed:'N'.repeat(600)});
pos('unicode_multilingual',{name:'日本語 فارسی العربية ಕನ್ನಡ'});
pos('escaped_control_string',{goal:'Line 1\nLine 2\tTab'});
pos('control_001f_in_name',{name:'\u001fX'});
pos('neutral_html_in_context',{context:'<script>alert("unused")</script>'});
pos('nonbreaking_space_inner',{goal:'A\u00a0B'});
pos('workid_short_prefix_only',{work_id:'fu-local-'});
pos('workid_hyphen_suffix',{work_id:'fu-local-abcdef-123'});
pos('leap_day_valid',{created_utc:'2024-02-29T00:00:00.000Z',updated_utc:'2024-02-29T00:00:00.001Z'});
pos('year_0001_valid',{created_utc:'0001-01-01T00:00:00.000Z',updated_utc:'0001-01-01T00:00:00.001Z'});
pos('max_year_valid',{created_utc:'9999-12-31T00:00:00.000Z',updated_utc:'9999-12-31T00:00:00.001Z'});
special('escaped_unicode_sequence','ACCEPT',JSON.stringify(base).replace('"Fictional task"','"Fictional \\u0074ask"'));
special('escaped_key_name','ACCEPT',JSON.stringify(base).replace('"name":','"n\\u0061me":'));
special('esc_slash','ACCEPT',JSON.stringify(base).replace('"DRAFT"','"DRA\\u0046T"'));
neg('forged_ack',{receiver_ack:true});
neg('forged_authority',{authority:'ACT'});
neg('forged_execution',{execution:'EXECUTED'});
neg('consent_true',{consent:true});
neg('state_running',{state:'RUNNING'});
neg('wrong_schema',{schema:'CoCivium.FU.PortableWork.R1'});
neg('empty_name',{name:''});
neg('whitespace_only_name',{name:'\u00a0\u2003\u3000'});
neg('bom_only_name',{name:'\ufeff'});
neg('empty_goal',{goal:''});
neg('long_name_161',{name:'A'.repeat(161)});
neg('emoji_81_over_limit',{name:'😀'.repeat(81)});
neg('long_goal_1201',{goal:'G'.repeat(1201)});
neg('long_context_1201',{context:'C'.repeat(1201)});
neg('long_source_361',{source:'S'.repeat(361)});
neg('long_next_deed_601',{next_deed:'N'.repeat(601)});
neg('unknown_prop',{random_field:'x'});

special('missing_goal','REJECT',JSON.stringify(Object.fromEntries(Object.entries(base).filter(([k])=>k!=='goal'))));
special('null_field','REJECT',JSON.stringify({...base,name:null}));
special('numeric_authority','REJECT',JSON.stringify({...base,authority:0}));
special('wrong_root_array','REJECT',JSON.stringify([base]));
special('duplicate_prop','REJECT',JSON.stringify(base).slice(0,-1)+',"authority":"NONE"}');
special('duplicate_escaped_key','REJECT',JSON.stringify(base).slice(0,-1)+',"\\u0061uthority":"NONE"}');
special('trailing_comma','REJECT',JSON.stringify(base).slice(0,-1)+',}');
special('unescaped_newline','REJECT',JSON.stringify(base).replace('"Fictional task"','"Fi\nctional task"'));
special('nan_literal','REJECT',JSON.stringify(base).replace('"DRAFT"','NaN'));
special('invalid_utf8','REJECT',Buffer.concat([str(base),Buffer.from([0xff])]));
special('utf8_bom','REJECT',Buffer.concat([Buffer.from([0xef,0xbb,0xbf]),str(base)]));
special('over_16kb','REJECT',Buffer.concat([str(base),Buffer.alloc(16001,0x20)]));
neg('reversed_timestamp',{updated_utc:'2026-12-11T12:34:55.999Z'});
neg('impossible_february',{updated_utc:'2026-02-30T12:35:00.000Z'});
neg('bad_month',{updated_utc:'2026-13-11T12:35:00.000Z'});
neg('timezone_offset',{updated_utc:'2026-12-11T07:35:00.000-05:00'});
neg('zero_year',{created_utc:'0000-01-01T00:00:00.000Z'});
neg('invalid_time_sec',{updated_utc:'2026-12-11T12:35:60.000Z'});
special('unpaired_surrogate','REJECT',JSON.stringify(base).replace('"Fictional task"','"\\ud800"'));
special('prototype_key','REJECT',JSON.stringify(base).slice(0,-1)+',"__proto__":"injected"}');
special('prefix_trailing_garbage','REJECT',JSON.stringify(base)+'null');
function pythonRead(file) {
 const r=spawnSync('py',['-3','-B',reader,file],{timeout:7000,encoding:'utf8',maxBuffer:1000000});
 let p;
 try{p=JSON.parse(r.stdout);}catch(e){p={state:'NON_JSON_RESPONSE'};}
 return {accepted:r.status===0 && p.state==='VALID_DRAFT_OBSERVED',
    exit:r.status,reason:p.reason||null,source_reference:p.browser_blob_reference||null};
}
async function run() {
 if(!html||!reader||!receipt)throw Error('USAGE: node differential.cjs HTML PY RECEIPT');
 const h=fs.readFileSync(html),r=fs.readFileSync(reader);
 if(git(h)!==HTML_BLOB||hash(h)!==HTML_SHA||hash(r)!==READER_SHA)throw Error('PINNED_SOURCE_HASH_MISMATCH');
 record.source_browser_sha256=hash(h);
 record.source_reader_sha256=hash(r);
 const browser=await puppeteer.launch({
  executablePath:EDGE,headless:true,userDataDir:path.join(temp,'browser-profile'),
  args:['--no-first-run','--disable-background-networking','--disable-component-update','--disable-extensions','--disable-sync']});
 try {
  const page=await browser.newPage();
  page.on('request',request=>{if(/^https?:/i.test(request.url())){record.network_page_requests.push(request.url());request.abort();}else request.continue();});
  await page.setRequestInterception(true);
  await page.setOfflineMode(true);
  await page.goto(pathToFileURL(path.resolve(html)).toString(),{waitUntil:'load',timeout:10000});
  record.browser_version=await browser.version();
  for(let i=0;i<cases.length;i++) {
   const c=cases[i],file=path.join(temp,String(i)+'-'+c.name+'.json');
   fs.writeFileSync(file,c.raw,{flag:'wx'});
   const before=await page.evaluate(()=>document.querySelector('#output').textContent);
   await page.evaluate(()=>{document.querySelector('#feedback').textContent='PENDING_COMPARISON';});
   let browserStatus='UNKNOWN',browserReason='';
   try{
    const inp=await page.$('#import');
    await inp.uploadFile(file);
    await page.waitForFunction(()=>{
      const z=document.querySelector('#feedback').textContent;
      return z.startsWith('Portable draft imported locally.')||z.startsWith('Import rejected:');
    },{timeout:5000});
    const snap=await page.evaluate(()=>({status:document.querySelector('#feedback').textContent,
      output:document.querySelector('#output').textContent,
      fields:Object.fromEntries(['name','goal','context','source','next'].map(k=>[k,document.getElementById(k).value]))}));
    browserStatus=snap.status.startsWith('Portable draft imported')?'ACCEPT':'REJECT';
    browserReason=browserStatus==='REJECT'?snap.status.slice(0,160):'';
    if(browserStatus==='REJECT'&&snap.output!==before)browserStatus='REJECT_WITH_CLOBBER';
    if(browserStatus==='ACCEPT'){
      let decoded;
      try{decoded=JSON.parse(c.raw.toString('utf8'))}catch(e){}
      if(decoded && typeof decoded==='object'&& !Array.isArray(decoded)){
        for(const [key,ui] of [['name','name'],['goal','goal'],['context','context'],['source','source'],['next_deed','next']]){
          if(decoded[key]!==snap.fields[ui]){browserStatus='ACCEPT_WITH_FIELD_DRIFT';break;}
        }
      }
    }
   }catch(e){browserStatus='BROWSER_ERROR';browserReason=String(e).slice(0,180)}
   const py=pythonRead(file);
   const pyStatus=py.accepted?'ACCEPT':'REJECT';
   const parity=browserStatus===pyStatus;
   const matchExpected=(c.expected===browserStatus&&c.expected===pyStatus);
   record.case_results.push({
     id:c.name,expected:c.expected,bytes:c.raw.length,raw_sha256:hash(c.raw),
     browser:browserStatus,python:pyStatus,python_error:py.reason,
     browser_error:browserReason,parity,match_expected:matchExpected
   });
  }
 }finally{await browser.close();}
 record.case_count=cases.length;
 record.valid_expected=cases.filter(c=>c.expected==='ACCEPT').length;
 record.invalid_expected=cases.filter(c=>c.expected==='REJECT').length;
 record.parity_matches=record.case_results.filter(x=>x.parity).length;
 record.expected_matches=record.case_results.filter(x=>x.match_expected).length;
 record.differences=record.case_results.filter(x=>!x.parity||!x.match_expected);
 record.state=(record.differences.length===0&&record.network_page_requests.length===0)?
  'PASS_BOUNDED_SYNTHETIC_BROWSER_PYTHON_PARITY':
  'HOLD_DIFFERENTIAL_DISCREPANCY';
}
(async()=>{
 try{await run();}catch(e){record.state='HOLD_TEST_ERROR';record.error=String(e.stack||e).slice(0,1200);process.exitCode=1;}
 finally{
  record.completed_utc=new Date().toISOString();
  try{fs.writeFileSync(receipt,JSON.stringify(record,null,2)+'\n',{flag:'wx'});}catch(e){process.exitCode=1;console.error('RECEIPT_WRITE_FAILED:'+String(e))}
  console.log(JSON.stringify({state:record.state,count:record.case_count,
    parity:record.parity_matches,expected:record.expected_matches,
    discrepancies:record.differences?.slice(0,20),network:record.network_page_requests.length,
    source_sha256:record.source_browser_sha256,receipt_sha256:fs.existsSync(receipt)?hash(fs.readFileSync(receipt)):null}));
  if(record.state.startsWith('PASS'))try{fs.rmSync(temp,{recursive:true,force:true})}catch(e){}
 }})();