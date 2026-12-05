'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');const path=require('node:path');const crypto=require('node:crypto');
const root=path.resolve(__dirname,'..');
const core=require('../CoContextRailR1.js');
const manifest=JSON.parse(fs.readFileSync(path.join(root,'manifest.json'),'utf8'));
const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
const coreSource=fs.readFileSync(path.join(root,'CoContextRailR1.js'),'utf8');
const defaults={context:'RESEARCH',question:'WHAT',relation:'SOURCE',lens:'PRACTICAL',time:'PRESENT',surface:'TEXT',privacy:'PUBLIC',gesture:'EXPLICIT_RING',mode:'GLANCE'};
function run(p){return core.decide({...defaults,...p},manifest)};
function zero(result){assert.deepEqual(result.effects,{device:0,network:0,send:0,clipboard:0,model:0,workers:0});assert.equal(result.authority,'NONE');assert.equal(result.receiver_ack,false);}
const tests=[];
function t(name,fn){test(name,fn);tests.push(name)}
t('schema pinned',()=>assert.equal(manifest.schema,'CoAll.CoContextRail.R1'));
t('pure module schema same',()=>assert.equal(core.SCHEMA,manifest.schema));
t('no hardware binding is approved',()=>assert.equal(manifest.approved_physical_gesture,'NONE_UNTIL_X2_RECEIVER_PROOF'));
t('physical middle native by default',()=>assert.equal(manifest.default_physical_middle_click,'NATIVE_PASS_THROUGH'));
t('zero network or hardware calls',()=>assert.equal(manifest.network_calls+manifest.device_io_calls+manifest.provider_calls,0));
t('zero materialized workers',()=>assert.equal(manifest.max_materialized_workers,0));
t('no raw input capture',()=>assert.equal(manifest.raw_input_capture,false));
t('no authorized receiver ACK',()=>assert.equal(manifest.receiver_ack,false));
t('max seven proposals',()=>assert.equal(manifest.max_visible_suggestions,7));
t('narrative source works',()=>assert(manifest.source_donors.length>=5));
t('all donors distinct',()=>assert.equal(new Set(manifest.source_donors.map(x=>x.path)).size,manifest.source_donors.length));
t('all donors valid git SHA1',()=>assert(manifest.source_donors.every(x=>/^[0-9a-f]{40}$/.test(x.git_blob))));
t('Q&A&@ categories present',()=>['WHAT','WHY','HOW','WHEN','WHERE','WHO','WHEREFORE','WHAT_IF','WHY_NOT','NOT_ELSE','AT_RECEIVER'].forEach(x=>assert(manifest.questions.includes(x))));
t('glyph grammar includes counterfactuals and negation',()=>['?','>','→','↔','¬','∅','⊂','≠','◇','∞','@','⏸'].forEach(x=>assert(manifest.glyphs[x])));
t('no duplicate enum entries',()=>['contexts','questions','relations','lenses','times','surfaces'].forEach(k=>assert.equal(manifest[k].length,new Set(manifest[k]).size)));
t('million-level addressability, not active compute',()=>assert(BigInt(core.logicalSize(manifest))>1000000n));
t('known exact logical product',()=>{let p=1n;for(const k of ['contexts','questions','relations','lenses','times','surfaces'])p*=BigInt(manifest[k].length);assert.equal(core.logicalSize(manifest),p.toString())});
t('ordinary middle never intercepts',()=>{const z=run({gesture:'NATIVE_MIDDLE'});assert.equal(z.state,'PASS_THROUGH_NATIVE');assert.equal(z.suggestions.length,0);zero(z)});
t('middle pass-through with candidate file',()=>{const z=run({gesture:'NATIVE_MIDDLE',context:'MEDIA',user_selected:true,source_ref:'sha256:'+'a'.repeat(64)});assert.equal(z.state,'PASS_THROUGH_NATIVE');zero(z)});
t('unbound gesture held',()=>assert.equal(run({gesture:'UNBOUND'}).state,'HELD_UNBOUND_GESTURE'));
t('garbage gesture held',()=>assert.equal(run({gesture:'AUTO_HIJACK'}).state,'HELD_UNBOUND_GESTURE'));
t('sensitive privacy fails closed',()=>{const z=run({privacy:'SENSITIVE',context:'OUTREACH',source_ref:'sha256:'+'a'.repeat(64)});assert.equal(z.state,'HELD_PRIVACY');assert.equal(z.context,'REDACTED');assert.equal(z.source_ref,null);zero(z)});
t('unclassified privacy fails closed',()=>assert.equal(run({privacy:'UNKNOWN'}).state,'HELD_PRIVACY'));
t('missing privacy fails closed',()=>assert.equal(core.decide({gesture:'EXPLICIT_RING',context:'FILE'},manifest).state,'HELD_PRIVACY'));
t('garbage privacy fails closed',()=>assert.equal(run({privacy:'SUPERADMIN'}).state,'HELD_PRIVACY'));
t('unknown context no text leak',()=>{const z=run({context:'UNKNOWN'});assert.equal(z.state,'HELD_UNKNOWN_CONTEXT');assert.equal(z.suggestions.length,0);zero(z)});
t('invalid context held',()=>assert.equal(run({context:'PASSWORD_APP'}).state,'HELD_UNKNOWN_CONTEXT'));
t('explicit sensitive context held',()=>assert.equal(run({context:'SENSITIVE'}).state,'HELD_UNKNOWN_CONTEXT'));
t('plain preview one suggestion',()=>{const z=run({});assert.equal(z.state,'PROPOSED_ONLY');assert.equal(z.suggestions.length,1);zero(z)});
t('MORE max seven suggestions',()=>{const z=run({mode:'MORE'});assert(z.suggestions.length>1&&z.suggestions.length<=7);zero(z)});
t('MORE options distinct',()=>{const z=run({mode:'MORE'});assert.equal(z.suggestions.length,new Set(z.suggestions.map(x=>x.id)).size)});
t('all suggestions keep non-authorization',()=>{const z=run({mode:'MORE'});for(const a of z.suggestions){assert.equal(a.allowed_to_execute,false);assert.equal(a.status,'PROPOSED_ONLY');zero({...z,effects:a.effects})}});
t('user-selected file needed for meaningful capsule',()=>{const z=run({context:'FILE',question:'WHAT_ELSE',mode:'MORE'});assert.match(z.explanation,/Explicit file\/media selection/);assert(!z.suggestions.some(a=>a.id==='PROPOSE_MEDIA_CAPSULE'))});
t('media with declared fixture can propose but never read',()=>{const z=run({context:'MEDIA',user_selected:true,source_ref:'sha256:'+'0'.repeat(64),mode:'MORE',question:'WHAT'});assert.equal(z.state,'PROPOSED_ONLY');assert.equal(z.source_ref,'sha256:'+'0'.repeat(64));zero(z)});
t('private fixture hash withheld',()=>{const z=run({context:'MEDIA',privacy:'PRIVATE_LOCAL',user_selected:true,source_ref:'sha256:'+'a'.repeat(64)});assert.equal(z.source_ref,null);zero(z)});
t('invalid file hash cannot qualify selection',()=>{const z=run({context:'FILE',user_selected:true,source_ref:'not-a-hash',mode:'MORE'});assert.match(z.explanation,/Explicit file\/media/);assert.equal(z.source_ref,null)});
t('fake user selection flag cannot qualify',()=>{const z=run({context:'FILE',user_selected:'true',source_ref:'sha256:'+'a'.repeat(64)});assert.match(z.explanation,/Explicit file\/media/)});
t('SHA fixture labelled unverified',()=>{const z=run({context:'FILE',user_selected:true,source_ref:'sha256:'+'a'.repeat(64)});assert.equal(z.selected_object_proof,'USER_DECLARED_HASH_NOT_VERIFIED')});
t('WHAT_ELSE yields alternate branch',()=>{const z=run({question:'WHAT_ELSE'});assert.equal(z.suggestions[0].id,'WHAT_ELSE')});
t('NOT_ELSE preserves null baseline',()=>{const z=run({question:'NOT_ELSE'});assert.equal(z.suggestions[0].id,'NOT_ELSE')});
t('WHY_NOT yields falsifier',()=>{const z=run({question:'WHY_NOT'});assert.equal(z.suggestions[0].id,'ASK_FALSIFIER')});
t('WHO checks consent not identity',()=>{const z=run({question:'WHO'});assert.match(z.suggestions[0].explanation,/not an identified human/)});
t('WHEREFORE asks purpose not authority',()=>{const z=run({question:'WHEREFORE'});assert.equal(z.suggestions[0].id,'WHEREFORE');zero(z)});
t('@ route no external send',()=>{const z=run({question:'AT_RECEIVER',context:'OUTREACH'});assert.equal(z.suggestions[0].id,'CHECK_AUTHORITY');zero(z)});
t('G_d label never becomes evidence',()=>{const z=run({lens:'G_D_HYPOTHESIS',context:'RESEARCH',mode:'MORE'});assert(z.suggestions.some(x=>x.id==='SEPARATE_HYPOTHESIS'));zero(z)});
t('ET label never triggers a feed',()=>{const z=run({lens:'ET_HYPOTHESIS',context:'RESEARCH'});assert.equal(z.suggestions[0].id,'SEPARATE_HYPOTHESIS');zero(z)});
t('device action only read-only',()=>{const z=run({context:'DEVICE'});assert.equal(z.suggestions[0].id,'READ_ONLY_HEALTH');zero(z)});
t('outreach action draft not send',()=>{const z=run({context:'OUTREACH',question:'WHAT'});assert.equal(z.state,'PROPOSED_ONLY');zero(z)});
t('inverse is not reverse causation',()=>{const z=run({context:'MAP',relation:'INVERSE',mode:'MORE'});assert(z.suggestions.some(x=>/not imply reverse causation/.test(x.explanation)));zero(z)});
t('NULL_BASELINE ranking survives',()=>{const z=run({relation:'NULL_BASELINE',mode:'MORE'});assert(z.suggestions.some(x=>x.id==='NOT_ELSE'))});
t('future scenario remains proposed',()=>{const z=run({time:'FUTURE_SCENARIO',lens:'ET_HYPOTHESIS'});assert.equal(z.time,'FUTURE_SCENARIO');assert.equal(z.state,'PROPOSED_ONLY');zero(z)});
t('question default unknown never broadens authority',()=>{const z=run({question:'LAUNCH_NOW'});assert.equal(z.question,'WHAT');zero(z)});
t('lenses all have zero effect',()=>manifest.lenses.forEach(lens=>zero(run({lens}))));
t('contexts all have zero effect',()=>manifest.contexts.forEach(context=>zero(run({context}))));
t('questions all have zero effect',()=>manifest.questions.forEach(question=>zero(run({question}))));
t('relations all have zero effect',()=>manifest.relations.forEach(relation=>zero(run({relation}))));
t('surfaces all have zero effect',()=>manifest.surfaces.forEach(surface=>zero(run({surface}))));
t('times all have zero effect',()=>manifest.times.forEach(time=>zero(run({time}))));
t('all physical gestures have zero effect',()=>['NATIVE_MIDDLE','EXPLICIT_RING','KEYBOARD_FALLBACK','UNBOUND','SILENT_HOOK'].forEach(gesture=>zero(run({gesture}))));
t('replay seed stable',()=>assert.deepEqual(core.sampleAddresses(manifest,'glyph-one',32),core.sampleAddresses(manifest,'glyph-one',32)));
t('different seed changes indices',()=>assert.notDeepEqual(core.sampleAddresses(manifest,'glyph-one',16),core.sampleAddresses(manifest,'glyph-two',16)));
t('sampling returns at most 64',()=>assert.equal(core.sampleAddresses(manifest,'glyph-one',64).length,64));
t('no duplicate sampled candidate index',()=>{const a=core.sampleAddresses(manifest,'glyph-one',64);assert.equal(a.length,new Set(a).size)});
t('zero selection creates no index',()=>assert.equal(core.sampleAddresses(manifest,'glyph-one',0).length,0));
t('reject 65 candidates',()=>assert.throws(()=>core.sampleAddresses(manifest,'seed',65),/BOUND/));
t('reject negative candidates',()=>assert.throws(()=>core.sampleAddresses(manifest,'seed',-1),/BOUND/));
t('reject noninteger candidate cap',()=>assert.throws(()=>core.sampleAddresses(manifest,'seed',1.1),/BOUND/));
t('reject oversized seed',()=>assert.throws(()=>core.sampleAddresses(manifest,'x'.repeat(257),3),/INVALID_SEED/));
t('decode all indices in range',()=>{core.sampleAddresses(manifest,'nexus',64).forEach(index=>{const row=core.decode(manifest,index);['context','question','relation','lens','time','surface'].forEach(k=>assert.equal(typeof row[k],'string'))})});
t('decode rejects out of range',()=>assert.throws(()=>core.decode(manifest,core.logicalSize(manifest)),/OUT_OF_LOGICAL_RANGE/));
t('decode rejects negative',()=>assert.throws(()=>core.decode(manifest,-1),/OUT_OF_LOGICAL_RANGE/));
t('reject altered policy schema',()=>assert.throws(()=>core.decide(defaults,{...manifest,schema:'CoAll.Other'}),/INVALID_CONTRACT/));
t('reject array as packet',()=>assert.throws(()=>core.decide([],manifest),/INVALID_CONTRACT/));
t('exact generated HTML includes core source',()=>assert(html.includes(coreSource)));
t('HTML includes exact embedded manifest values',()=>{const hit=html.match(/<script type="application\/json" id="manifest">(.*?)<\/script>/s);assert(hit);assert.deepEqual(JSON.parse(hit[1]),manifest)});
t('strict CSP denies network',()=>assert(html.includes("connect-src 'none'")));
t('strict CSP denies forms',()=>assert(html.includes("form-action 'none'")));
t('no global input hooks',()=>assert(!/document\.addEventListener\(['"]key|window\.addEventListener\(['"]key|navigator\.keyboard|addEventListener\(['"]pointermove/.test(html)));
t('no clipboard operations',()=>assert(!/navigator\.clipboard|document\.execCommand|ClipboardEvent/.test(html)));
t('no camera microphone or screen recording',()=>assert(!/getUserMedia|getDisplayMedia|mediaDevices/.test(html)));
t('no fetch/request send APIs',()=>assert(!/\bfetch\s*\(|XMLHttpRequest|WebSocket|sendBeacon|EventSource/.test(html)));
t('no covert persistence or background service',()=>assert(!/sessionStorage|indexedDB|serviceWorker|document\.cookie/.test(html)));
t('only explicit synthetic WorkID persistence is offered',()=>{assert(html.includes('id="workPreserve"'));assert(html.includes('id="workRecover"'));assert(html.includes('id="workRevoke"'));assert(html.includes('CoOwnedWorkR0'));});
t('download only via explicit click',()=>assert(html.includes("$('download').addEventListener('click'")));
t('download initially disabled',()=>assert(html.includes('id="download" disabled')));
t('no source bytes or private messages encoded',()=>assert(!/BEGIN PRIVATE KEY|password\s*=|xoxb-|sk-ant-api/.test(html)));
t('keyboard focus visible',()=>assert(html.includes(':focus-visible')));
t('mobile layout handled',()=>assert(html.includes('@media(max-width:800px)')));
t('reduced motion supported',()=>assert(html.includes('prefers-reduced-motion')));
t('glyph dictionary provides plaintext',()=>assert.equal(Object.keys(manifest.glyphs).length,20));
t('no more than 7 after any combination',()=>{for(const q of manifest.questions){for(const c of manifest.contexts){const z=run({question:q,context:c,mode:'MORE'});assert(z.suggestions.length<=7);zero(z)}}});
t('no auto G_d truth',()=>assert(manifest.nonclaims.includes('G_D_AND_ET_ARE_SPECULATIVE_LENSES')));
// CoEvergreen R0 candidate: presentation-only greens, with accessible light and classic blue options.
const themeVars=(name)=>{
  const hit=html.match(new RegExp(':root\\[data-theme="'+name+'"\\]\\{([^}]+)\\}'));
  assert(hit,'missing CSS theme '+name);
  return Object.fromEntries(hit[1].split(';').filter(Boolean).map(s=>s.trim().split(':').map(v=>v.trim())));
};
const themeContrast=(a,b)=>{
  const lum=h=>{
    const c=h.slice(1).match(/../g).map(v=>parseInt(v,16)/255).map(v=>v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4));
    return c[0]*.2126+c[1]*.7152+c[2]*.0722;
  };
  const x=lum(a),y=lum(b);
  return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);
};
t('green palettes are optional and classic blue survives',()=>{
  assert(html.includes('<html lang="en" data-theme="forest">'));
  for(const theme of ['forest','moss','sage','classic']) assert(html.includes('<option value="'+theme+'"'));
  assert(html.includes('Background · appearance only'));
  assert(html.includes('Colour never replaces PASS, FAIL or HELD evidence.'));
});
t('three green themes satisfy 42 scoped text and boundary contrast checks',()=>{
  const pairs=[['--ink','--bg',4.5],['--ink','--pane',4.5],['--ink','--result-bg',4.5],
    ['--soft','--pane',4.5],['--soft','--result-bg',4.5],['--teal','--pane',4.5],
    ['--accent','--result-bg',4.5],['--ink','--chip-bg',4.5],['--ink','--action-bg',4.5],
    ['--ink','--control-bg',4.5],['--button-text','--button-bg',4.5],
    ['--primary-text','--primary-bg',4.5],['--link','--pane',4.5],['--stroke','--pane',3]];
  let count=0;
  for(const theme of ['forest','moss','sage']){
    const css=themeVars(theme);
    for(const [fg,bg,min] of pairs){
      assert(/^#[0-9a-fA-F]{6}$/.test(css[fg]),fg+' invalid '+theme);
      assert(/^#[0-9a-fA-F]{6}$/.test(css[bg]),bg+' invalid '+theme);
      const ratio=themeContrast(css[fg],css[bg]);
      assert(ratio>=min,theme+' '+fg+'/'+bg+' contrast='+ratio+' required='+min);
      count++;
    }
  }
  assert.equal(count,42);
});
t('green background never changes authority, telemetry or input capture',()=>{
  assert(html.includes("document.documentElement.dataset.theme=selected;"));
  assert(html.includes("['forest','moss','sage','classic'].includes(selected)"));
  assert(html.includes("id=\"palette\" aria-describedby=\"paletteExplanation\""));
  assert(!/localStorage|sessionStorage|indexedDB|serviceWorker/.test(html));
  assert.equal(manifest.device_io_calls,0);
  assert.equal(manifest.network_calls,0);
  zero(run({context:'RESEARCH'}));
});
console.log(`CoContextRail R1: declared ${tests.length} deterministic tests`);
