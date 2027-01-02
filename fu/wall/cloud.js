// What changed since this page last looked (see news.py). look() gives back the whole wall, though only the changes were sent. Kept here because the wall and the bar both load this file.
const CoNews=()=>{let S=null,at="",by;const num=v=>+v.split("-")[1];
function take(j){if(!j.news){if(S&&j.v&&j.v.split("-")[0]===at.split("-")[0]&&num(j.v)<num(at))return S;S=j;at=j.v||"";by=new Map();for(const m of S.marks)by.has(m.stroke)?by.get(m.stroke).push(m):by.set(m.stroke,[m]);S.by=by;return S}
 if(!S||j.since!==at)return S;const{news,since,...rest}=j;Object.assign(S,rest);at=j.v;if(!news.length)return S; // an answer that was overtaken by a later one is dropped
 for(const q of news){const i=S.strokes.findIndex(x=>x.id===q.s.id);if(i>=0)S.strokes[i]=q.s;else S.strokes.splice(q.after===null?0:S.strokes.findIndex(x=>x.id===q.after)+1,0,q.s);by.set(q.s.id,q.marks);if(q.near)S.near[q.s.id]=q.near;else delete S.near[q.s.id]}
 S.marks=[...by.values()].flat();return S}
return{take,async look(){const r=await fetch("/state"+(at?"?since="+at:""));if(!r.ok)throw 0;return take(await r.json())}}};
// The cloud. Drawn by the graphics card at half size and 24 pictures a second, and not at all when nobody can see the page. Its colours and its beat are the fire's own: they mean what they always meant. Shared by the wall and the bar.
const CoCloud=(win,c)=>{const g=c.getContext("webgl",{alpha:false,antialias:false,powerPreference:"low-power"});if(!g)return null;
const V="attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}",F=`precision highp float;uniform vec2 r;uniform float t,b,f,g,o,x;uniform vec3 a,k;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),u=fract(p);u=u*u*u*(u*(u*6.-15.)+10.);return mix(mix(h(i),h(i+vec2(1,0)),u.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),u.x),u.y);}
float m(vec2 p){float s=0.,w=.5;for(int i=0;i<5;i++){s+=w*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p+7.3;w*=.5;}return s;}
// a long thin strip (the bar shut to one line) is measured by its length, or the sky shrinks to one small patch. Other shapes are unchanged
void main(){vec2 q=(gl_FragCoord.xy-.5*r)/max(min(r.x,r.y),.4*max(r.x,r.y)),c=q-vec2(-.2,-.16);float d=length(c*vec2(.82,1.));
 float beat=b*exp(-d*2.4);vec2 p=q*(1.55-.07*beat)+vec2(t*.012,-t*.02);
 vec2 w=vec2(m(p+vec2(0.,t*.03)),m(p+vec2(5.2,1.3-t*.026)));vec2 v=vec2(m(p+2.4*w+vec2(1.7,9.2)+t*.018),m(p+2.4*w+vec2(8.3,2.8)-t*.014));float z=m(p+2.6*v);
 float body=smoothstep(.22,.86,z+.28*length(w)-.1),core=exp(-d*d*2.6)*(g+.34*beat+.25*f),rim=smoothstep(1.35,.35,d);
 vec3 dark=vec3(.090,.068,.062),C=dark+(k-dark)*body*rim*1.05+a*body*core*1.15+a*pow(max(v.x,0.),3.)*core*.8+vec3(1.,.74,.46)*pow(z,5.)*core*(.55+.6*beat);
 vec3 odd=vec3(-.012,.004,.030)*smoothstep(.35,.75,w.x)+vec3(-.010,.020,.016)*smoothstep(.45,.8,v.y);C=dark+(C-dark)*(.50+.22*exp(-d*d*1.8)+.16*beat)+odd*body*.9;
 float R=.235+.012*b+.022*o,l=length(q-vec2(-.2,-.16)+.012*(v-.5)),in1=smoothstep(R,R-.05,l),edge=exp(-pow((l-R*.93)/.060,2.)),hz=smoothstep(R*.2,R,l);
 C+=(a*1.5+vec3(.10,.09,.10))*(edge*(.15+.05*b+.50*o)*(.55+.9*z)+in1*(1.-hz)*(.10+.08*b+.60*o)*(.5+z))*(.75+.5*g);
 vec3 calm=dark+(a*.62+vec3(.05,.035,.03))*(1.-.45*hz)*(.86+.14*z+.12*b+.7*o);C=mix(C,calm,in1*.62); // even glow: hollows in a round light read as a skull
 C=dark+(C-dark)*(.62+.38*o); // a shade darker, so that words stay easy to read; it brightens only while CoCivia speaks
 float veil=smoothstep(.0,1.,length(q*vec2(.55,.62)));C=mix(C,dark*.72,veil*.55);
 vec3 mist=vec3(.150,.122,.128)+k*.10;C=mix(C,mist,x*.52*smoothstep(.18,.78,m(p*1.3+1.6*v+3.1))); // the haze: thick where it does not know what comes next
 float e=h(gl_FragCoord.xy+fract(t)*91.7)+h(gl_FragCoord.yx+fract(t*1.7)*53.1)-1.;gl_FragColor=vec4(C+e*1.6/255.,1.);}`;
const sh=(k,x)=>{const s=g.createShader(k);g.shaderSource(s,x);g.compileShader(s);return s},P=g.createProgram();g.attachShader(P,sh(g.VERTEX_SHADER,V));g.attachShader(P,sh(g.FRAGMENT_SHADER,F));g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS)){console.warn(g.getProgramInfoLog(P));return null}
g.useProgram(P);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(P,"p");g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);
const U={};for(const n of["r","t","b","f","g","a","k","o","x"])U[n]=g.getUniformLocation(P,n);
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255),S={a:rgb("#5b3722"),k:rgb("#3a2720"),ta:rgb("#5b3722"),tk:rgb("#3a2720"),beat:6,glow:1,fl:0,ph:0,v:1,t:Math.random()*900},still=win.matchMedia("(prefers-reduced-motion:reduce)");
// one heartbeat: a push, a smaller one close behind it, then a long rest
const hb=x=>Math.exp(-Math.pow((x-.12)/.055,2))+.55*Math.exp(-Math.pow((x-.3)/.07,2));
let last=0;function draw(n){const w=Math.max(2,Math.round(win.innerWidth/2)),H=Math.max(2,Math.round(win.innerHeight/2));if(c.width!==w||c.height!==H){c.width=w;c.height=H;g.viewport(0,0,w,H)}
 const d=Math.min(.1,(n-last)/1e3);last=n;S.t+=d*S.v;S.ph=(S.ph+d*Math.sqrt(S.v)/S.beat)%1;for(const[x,y]of[["a","ta"],["k","tk"]])S[x]=S[x].map((v,i)=>v+(S[y][i]-v)*Math.min(1,d*.8));S.fl+=(S.want-S.fl)*Math.min(1,d*4);
 g.uniform2f(U.r,w,H);g.uniform1f(U.t,S.t);g.uniform1f(U.b,still.matches?.25:hb(S.ph));g.uniform1f(U.f,S.fl);g.uniform1f(U.g,.55*S.glow*Math.min(1,.8+.3*Math.sqrt(S.v)));S.o1=(S.o1||0)+((S.voice?S.voice():0)-(S.o1||0))*Math.min(1,d*14);g.uniform1f(U.o,S.o1);S.sx+=(.55-S.sx)*Math.min(1,d/25);S.x1+=(S.sx-S.x1)*Math.min(1,d*.7);g.uniform1f(U.x,S.x1);g.uniform3fv(U.a,S.a);g.uniform3fv(U.k,S.k);g.drawArrays(g.TRIANGLES,0,3)}
// It guesses when the next key will come, from the beat of the last few. Right: the haze clears. Wrong: it thickens. With nobody there it does not know, and drifts back to half. Only the beat, never the key; nothing is kept or sent.
function guess(n){const y=Math.log(Math.max(30,Math.min(6e3,n-(S.k0||n-400))));S.k0=n;if(S.ly===undefined)S.ly=y;const off=Math.min(1,Math.abs(y-S.ly)/1.3);S.sx+=(off-S.sx)*(off>S.sx?.30:.10);S.ly+=(y-S.ly)*.18}
S.want=0;S.sx=.35;S.x1=.35;let at=0;function loop(n){if(!win.document.hidden&&n-at>(still.matches?5000:40)){at=n;draw(n)}win.requestAnimationFrame(loop)}win.requestAnimationFrame(loop);
c.addEventListener("webglcontextlost",e=>{e.preventDefault();win.document.body.classList.remove("cloud")});
return{now(){return{beat:S.beat/Math.sqrt(S.v),glow:S.glow,voice:S.o1||0,speed:S.v,haze:S.x1}},mood(v){S.v=v},voice(f){S.voice=f},set(a,k,beat,glow){S.ta=rgb(a);S.tk=rgb(k);S.beat=beat;S.glow=glow},touch(){guess(performance.now());S.want=1;clearTimeout(S.o);S.o=setTimeout(()=>S.want=0,700)}}};
// Calm, as it is, or lively. The person chooses, it is kept in this browser, and nothing ever changes it behind their back.
CoCloud.M=[["as it is",.45],["calm",.2],["lively",1.3]];
CoCloud.at=()=>{try{return(+localStorage.getItem("cocloud")||0)%3}catch{return 0}};
CoCloud.button=(b,cl)=>{b.title="The haze clears when it guessed the beat of your typing, and thickens when it does not know what comes next. It follows the beat and never the words, and keeps nothing.";let k=CoCloud.at();const s=()=>{b.textContent="Background: "+CoCloud.M[k][0];cl()?.mood(CoCloud.M[k][1])};b.type="button";b.onclick=()=>{k=(k+1)%3;try{localStorage.setItem("cocloud",k)}catch{}s()};s()};
