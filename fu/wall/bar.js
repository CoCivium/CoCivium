// CoBar: FU in one line. For when a whole wall is too much. Press the line and it opens; press again and it shuts.
// "Keep on top" uses the browser's own small window (Edge, Chrome, Firefox). Nothing is installed. It lives as long as the tab that opened it.
// It says one thing at a time, in this order: thinking, an answer, trouble, a reminder, what FU is doing. It makes no sound and never opens by itself.
const CoBar=(()=>{
const CSS=`:root{color-scheme:dark}*{box-sizing:border-box}html,body{margin:0;height:100%}body.cb{background:#1b1512;color:#f3e6d3;font:16px/1.4 Atk,Candara,system-ui,sans-serif;display:flex;flex-direction:column;overflow:hidden}
.cb button,.cb textarea{font:inherit;color:inherit;background:none;border:0;padding:0}.cb button{cursor:pointer}.cb :focus-visible{outline:2px solid #ffb054;outline-offset:-2px}
.cb .st{display:flex;align-items:center;gap:.7rem;width:100%;min-height:52px;padding:.3rem .9rem;text-align:left}.cb .st span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.cb .st:hover{background:#2a201b}
.cb i{flex:none;width:18px;height:18px;border-radius:50%;background:radial-gradient(circle at 45% 40%,#ffe9c4,var(--h,#ffb054) 45%,transparent 72%);box-shadow:0 0 12px var(--h,#ffb054);animation:cb var(--b,5s) ease-in-out infinite}@keyframes cb{50%{transform:scale(.78);opacity:.75}}@media(prefers-reduced-motion:reduce){.cb i{animation:none}}
.cb .p{flex:1;min-height:0;overflow:auto;padding:.3rem .9rem .8rem;display:flex;flex-direction:column;gap:.7rem}.cb .p[hidden]{display:none}.cb textarea{width:100%;min-height:3.2rem;resize:none;border:1px solid #6b5444;border-radius:.4rem;padding:.5rem .6rem;background:#241b17}.cb textarea::placeholder{color:#b8a28f}
.cb .a{white-space:pre-wrap;overflow-wrap:anywhere;margin:0}.cb .a small{display:block;color:#b8a28f;font-size:.86rem}.cb .n{color:#e9cfae;text-decoration:underline;text-underline-offset:.2em;padding:.2rem .5rem .2rem 0}.cb dl{display:grid;grid-template-columns:auto 1fr;gap:.1rem .8rem;margin:0;font-size:.94rem}.cb dt{color:#b8a28f}.cb dd{margin:0}.cb nav{display:flex;flex-wrap:wrap;gap:.3rem 1.1rem;margin-top:auto;position:sticky;bottom:-.8rem;background:#1b1512;padding:.2rem 0 .5rem}.cb nav button,.cb nav a{color:#e9cfae;text-decoration:underline;text-underline-offset:.2em;padding:.35rem 0}`;
const WHO={"qwen3:14b":"Qwen","gemma3:12b":"Gemma","phi4:14b":"Phi",bigger:"A bigger AI"},DO={ask:"asking what our books leave out",pick:"choosing the best questions",open:"looking for answers in our books",links:"joining ideas from two books",contest:"choosing the best ideas"};
const n=x=>Math.round(x).toLocaleString();
// what the one line says. Kept apart from the drawing, so that it can be tested
function line(s,my){if(!s)return["FU's wall has stopped. Its keeper starts it again within a quarter of an hour.","#7f8a99"];const m=s.mood||{},f=s.fu,h=m.resting?"#96a0e1":m.health==="RED"?"#eb5a5a":"#ffb054";
 if(my.id&&!my.seen){const a=s.marks.filter(x=>x.stroke===my.id);if(a.length)return[my.open?"FU answered":"FU answered. Press to read it",h];if(Date.now()-my.at<45000)return["FU is thinking about it",h]}
 if(m.health==="RED")return["FU needs a look",h];
 if(s.nag&&!my.quiet)return["FU has a small reminder",h];
 if(m.resting)return["FU is resting",h];
 return["FU is "+(DO[m.stage]||"getting on with small jobs")+(f&&f.left?`. ${n(f.left)} to go`+(f.pace>1?`, about ${n(Math.max(1,f.left/f.pace))} min`:""):""),h]}
function build(w,opt){const d=w.document,e=(t,c,x)=>{const o=d.createElement(t);if(c)o.className=c;if(x!=null)o.textContent=x;return o},my={open:false,id:"",at:0,seen:true,quiet:false};let S=null;
 const st=e("style");st.textContent=CSS;d.head.append(st);d.title="CoBar";d.documentElement.lang="en";d.body.className="cb";d.body.replaceChildren();
 const b=e("button","st"),dot=e("i"),tx=e("span"),p=e("div","p"),q=e("textarea"),a=e("p","a"),ng=e("p","a"),dl=e("dl"),nv=e("nav");b.append(dot,tx);b.setAttribute("aria-expanded","false");p.hidden=true;q.placeholder="Say something, then press Enter";q.setAttribute("aria-label","Say something to FU");a.setAttribute("aria-live","polite");p.append(q,a,ng,dl,nv);d.body.append(b,p);
 const post=(u,x)=>fetch(u,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(x)});
 const go=(t,f)=>{const x=e("button",null,t);x.type="button";x.onclick=f;nv.append(x)},away=u=>()=>window.open(u,"_blank");go("CoWall",away("/wall"));go("What FU is doing",away("/"));if(opt.top)go("Keep on top",opt.top);go("Quiet reminders",ev=>{my.quiet=!my.quiet;ev.target.textContent=my.quiet?"Show reminders":"Quiet reminders";draw()});if(opt.close)go("Close",opt.close);
 b.onclick=()=>{my.open=!my.open;p.hidden=!my.open;b.setAttribute("aria-expanded",my.open);try{if(opt.pip)w.resizeTo(w.outerWidth,my.open?430:52+(w.outerHeight-w.innerHeight))}catch(_){}draw();if(my.open)q.focus()};
 d.addEventListener("keydown",ev=>{if(ev.key==="Escape"&&my.open)b.click()});
 q.oninput=()=>{if(Date.now()-(my.w||0)>8000){my.w=Date.now();post("/here",{}).catch(()=>{})}};
 q.onkeydown=ev=>{if(ev.key!=="Enter"||ev.shiftKey||ev.isComposing)return;ev.preventDefault();const t=q.value.trim();if(!t)return;const id=crypto.randomUUID().slice(0,18);post("/write",{id,text:t}).then(r=>{if(!r.ok)throw 0;my.id=id;my.at=Date.now();my.seen=false;q.value="";a.textContent=t;look()}).catch(()=>{a.textContent="Not saved. The wall has stopped, and your words are still in the box."})};
 function draw(){const[t,h]=line(S,my);tx.textContent=t;b.title=t;dot.style.setProperty("--h",h);dot.style.setProperty("--b",S&&S.mood&&S.mood.resting?"9s":S&&S.busy?"2.4s":"5s");if(!S)return;
  if(my.id){const m=S.marks.filter(x=>x.stroke===my.id);if(m.length&&my.open){a.replaceChildren(...m.flatMap(x=>[e("small",null,WHO[x.who]||x.who),x.text+"\n"]));my.seen=true}}
  const nk=S.nag&&!my.quiet?S.nag.kind+S.nag.say:"";if(my.nk!==nk){my.nk=nk;ng.replaceChildren();if(nk){ng.append(e("small",null,"A reminder"),S.nag.say+" ");const N=S.nag;[["Thanks","done"],["Not now","later"],["Never this","never"]].forEach(([w1,v])=>{const x=e("button","n",w1);x.type="button";x.onclick=()=>{ng.replaceChildren();my.nk="";post("/nag",{kind:N.kind,word:v}).then(look)};ng.append(x," ")})}}
  const f=S.fu,m=S.mood||{};dl.replaceChildren(...[["Health",{GREEN:"Everything is well",AMBER:"Something small is off. It can wait",RED:"FU needs a look"}[m.health]||"Not checked lately"],["Speed",f&&f.pace?`${n(f.pace)} small jobs a minute`:"Not measured yet"],["Left to do",f?n(f.left):"Not known"]].flatMap(([k,v])=>[e("dt",null,k),e("dd",null,v)]))}
 async function look(){try{const r=await fetch("/state");if(!r.ok)throw 0;S=await r.json()}catch(_){S=null}draw()}
 let last=0;const T=w.setInterval(()=>{const g=my.id&&!my.seen?700:3000;if(Date.now()-last>=g){last=Date.now();look()}},350);look();return{stop:()=>w.clearInterval(T),my}}
const can="documentPictureInPicture"in window;
async function top(){const w=await documentPictureInPicture.requestWindow({width:380,height:52});build(w,{pip:true,close:()=>w.close()});return w}
return{line,build,top,can}})();
