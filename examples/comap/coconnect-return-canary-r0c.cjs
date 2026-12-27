// CoConnect R0C: offline source-graph navigation and reconciliation fixture.
// Run from repo root: node examples/comap/coconnect-return-canary-r0c.cjs
// Requires exact source blob; fails closed on changed input.
const fs = require('node:fs');
const crypto = require('node:crypto');
const bytes = fs.readFileSync("ai/copre-omnidirectional-navigation-r0-20261109.json");
const blob = crypto.createHash('sha1').update(Buffer.from('blob '+bytes.length+'\0')).update(bytes).digest('hex');
if(blob!=="62efee48924e3b9430f48d0e7ca1b8bd2dfb2207") throw new Error('HOLD_SOURCE_BLOB_CHANGED');
function run(source){
 const g=source.navigation,ids=Object.keys(g).sort(),checks=[];
 const ok=(name,pass)=>checks.push({name,pass:!!pass});
 const start=ids.find(i=>g[i].forward_outgoing.length>0),next=g[start].forward_outgoing[0];
 const snapshot={current:start,anchor:"source",view:"graph",trail:[],intent:"compare source views",sourceVersion:"fixture-v1",authority:"READ_ONLY"};
 const original=JSON.stringify(snapshot);
 const traveled={...snapshot,current:next,trail:[{from:start,to:next,kind:"FORWARD_LOOKUP"}]};
 const morphed={...traveled,view:"machine"};
 const restored=JSON.parse(JSON.stringify(morphed));
 const returnTo=(s)=>{const edge=s.trail.at(-1);return edge?{...s,current:edge.from,trail:s.trail.slice(0,-1)}:{...s};};
 ok("source graph permits first traversal",Object.hasOwn(g,next));
 ok("view switch retains identity and anchor",morphed.current===traveled.current&&morphed.anchor===traveled.anchor&&morphed.sourceVersion===traveled.sourceVersion);
 ok("portable roundtrip retains exact state",JSON.stringify(restored)===JSON.stringify(morphed));
 ok("return restores starting object and intent",returnTo(restored).current===start&&returnTo(restored).intent===snapshot.intent);
 ok("original snapshot not rewritten",JSON.stringify(snapshot)===original);
 const newer=JSON.parse(JSON.stringify(g)); newer[start].forward_outgoing=newer[start].forward_outgoing.filter(x=>x!==next);newer[next].derived_reverse_incoming=newer[next].derived_reverse_incoming.filter(x=>x!==start);
 const audit=(s,n)=>{let reasons=[];if(!Object.hasOwn(n,s.current))reasons.push("OBJECT_UNAVAILABLE");for(const e of s.trail){if(!Object.hasOwn(n,e.from)||!n[e.from].forward_outgoing.includes(e.to))reasons.push("TRAVERSED_EDGE_CHANGED");}return reasons;};
 const disposition=(d)=>d.length?"HOLD_REBIND_REQUIRED":"KEEP_CURRENT";
 ok("unchanged state does not trigger rescan",audit(restored,g).length===0&&disposition(audit(restored,g))==="KEEP_CURRENT");
 const delta=audit(restored,newer);
 ok("removed traversal edge detected",delta.includes("TRAVERSED_EDGE_CHANGED"));
 ok("changed edge holds rebind rather than silent rewrite",disposition(delta)==="HOLD_REBIND_REQUIRED"&&restored.sourceVersion==="fixture-v1");
 const missing={...g};delete missing[restored.current];
 ok("missing object explicit",audit(restored,missing).includes("OBJECT_UNAVAILABLE"));
 ok("reverse lookup is not authority",g[next].derived_reverse_incoming.includes(start)&&restored.authority==="READ_ONLY");
 return {checks,pass:checks.filter(x=>x.pass).length,fail:checks.filter(x=>!x.pass).length,source_nodes:ids.length,scope:"Existing pinned public graph with synthetic edge removal and missing object. In-memory state, no browser, live agent, external effect, or independent restore."};
}
const result=run(JSON.parse(bytes.toString('utf8')));
console.log(JSON.stringify({source_commit:"3226f9d04d7b546871a9597a36192ecee475c77e",source_blob:blob,...result},null,2));
if(result.fail)process.exitCode=1;
