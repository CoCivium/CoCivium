"""CoCivia for the film: the wall's own cloud, drawn frame by frame, brightening with her voice."""
import base64, re, sys, wave, math, numpy as np
from playwright.sync_api import sync_playwright as P
src = open("/tmp/str/cloud_old.js").read(); F = re.search(r"F=`(.*?)`;", src, re.S).group(1)
def env(f, lead, n, fps=30):
    w = wave.open(f); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; r = w.getframerate(); e = np.array([np.sqrt(np.mean(a[int(i/fps*r):int((i+1)/fps*r)]**2)) if int(i/fps*r) < len(a) else 0 for i in range(n)])
    e = np.nan_to_num(e) / max(e.max(), 1e-6); o = np.zeros(n); L = int(lead*fps); o[L:] = e[:n-L]; s = 0
    for i in range(n): s += (o[i]-s)*.35; o[i] = s
    return o
H = """<canvas id=c width=960 height=540></canvas><script>const g=c.getContext('webgl',{alpha:false,preserveDrawingBuffer:true});const sh=(k,x)=>{const s=g.createShader(k);g.shaderSource(s,x);g.compileShader(s);return s},p=g.createProgram();g.attachShader(p,sh(g.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));g.attachShader(p,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(p);g.useProgram(p);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);const l=g.getAttribLocation(p,'p');g.enableVertexAttribArray(l);g.vertexAttribPointer(l,2,g.FLOAT,false,0,0);const u=n=>g.getUniformLocation(p,n);g.viewport(0,0,960,540);window.d=(t,b,o)=>{g.uniform2f(u('r'),960,540);g.uniform1f(u('t'),t);g.uniform1f(u('b'),b);g.uniform1f(u('f'),0);g.uniform1f(u('g'),.6);g.uniform1f(u('o'),o);g.uniform3f(u('a'),.42,.25,.14);g.uniform3f(u('k'),.25,.17,.13);g.drawArrays(g.TRIANGLES,0,3);return c.toDataURL('image/jpeg',.95)}</script>"""
import json
def run(name, wav, lead, secs, t0):
    n = int(secs*30); e = env(wav, lead, n)
    with P() as pw:
        b = pw.chromium.launch(args=["--use-gl=swiftshader","--enable-unsafe-swiftshader"]); pg = b.new_page(); pg.set_content(H.replace("FS", json.dumps(F.replace("-vec2(-.2,-.16)", "-vec2(0.,.05)")), 1))
        for i in range(n):
            t = t0+i/30; x = (i/30/5.5) % 1; bt = math.exp(-((x-.12)/.055)**2)+.55*math.exp(-((x-.3)/.07)**2)
            open(f"/tmp/film2/orb/{name}{i:04d}.jpg","wb").write(base64.b64decode(pg.evaluate("([t,b,o])=>d(t,b,o)", [t*1.2, .5*bt, float(.9*e[i])]).split(",")[1]))
    print(name, n)
if __name__ == "__main__": run(sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]))
