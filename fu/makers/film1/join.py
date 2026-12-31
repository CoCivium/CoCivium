"""Home version of the first film: stills by FLUX.2 klein at home, voice by Kokoro at home, moved and joined with FFmpeg."""
import subprocess, sys, wave, os, math, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D="/tmp/film/"; W,H,F=1080,1920,30
FT=lambda s: ImageFont.truetype(D+"any.ttf",s)
dur=lambda n:(lambda w:w.getnframes()/w.getframerate())(wave.open(D+n+".wav"))
def big(n,s=1.45):
    im=Image.open(D+n+".png").convert("RGB"); h=int(H*s); return im.resize((int(h*im.width/im.height),h),Image.LANCZOS)
def crop(im,z,dy=0.0):                       # z=1 shows the most, larger is closer
    m=min(im.width/W,im.height/H); w,h=W*m/z,H*m/z; cx,cy=im.width/2,im.height/2+dy*im.height
    cy=min(max(cy,h/2),im.height-h/2); return im.resize((W,H),Image.BICUBIC,box=(cx-w/2,cy-h/2,cx+w/2,cy+h/2))
def shade():
    a=np.zeros((H,W),np.float32); y=np.linspace(0,1,H)[:,None]; a[:]=np.clip(1-y/.42,0,1)**1.2*.72; return Image.fromarray((a*255).astype("uint8"))
SH=shade(); BK=Image.new("RGB",(W,H),(8,10,22))
def text(im,lines,y,s,fill=(255,247,232),a=1.0):
    if a<=0: return im
    f=FT(s); L=Image.new("L",(W,H),0); d=ImageDraw.Draw(L)
    for l in lines: w=d.textlength(l,font=f); d.text(((W-w)/2,y),l,font=f,fill=int(255*a)); y+=int(s*1.12)
    im.paste(Image.new("RGB",(W,H),(6,8,18)),(0,5),L.filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.8))); im.paste(Image.new("RGB",(W,H),fill),(0,0),L); return im
def dark(im): im=im.copy(); im.paste(BK,(0,0),SH); return im
ease=lambda t: t*t*(3-2*t); cl=lambda t:min(1,max(0,t))
v=[dur(f"v{i}") for i in range(1,6)]
A=v[0]+1.0; B=max(v[1]+4.6,9.0); C=v[2]+1.4; E_=v[3]+2.0; G=v[4]+3.2
import json; NT=json.load(open(D+'n.json')); IM={}
def pic(n): 
    if n not in IM: IM[n]=big(n)
    return IM[n]
def km(x): return f"{x:,.0f} m" if x<1000 else f"{x/1000:,.0f} km"
def frame(sc,t):
    if sc==0:
        im=dark(crop(pic("street"),1.30-.10*t/A)); n=min(30,int(1+29*cl(t/(v[0]*.8)))); return text(text(im,["Thirty steps"],230,118),[f"step {n}: {km(n*.75)}"],390,66)
    if sc==1:                                 # the count: slow, then a rush. It stops at step 24, when she asks where you are
        u=cl((t-.4)/(B-3.4)); n=1+int(23*u**1.25); d=.75*(2**n-1); S=["street","city","coast"]
        x=cl((math.log10(d)-1.6)/4.6)*2; i=min(1,int(x)); q=x-i; k=ease(cl((q-.35)/.4))
        a=crop(pic(S[i]),1.20-.18*q if i else 1.20-.18*cl(q)); im=a if k<=0 else Image.blend(a,crop(pic(S[i+1]),1.38-.18*q),k)
        im=dark(im); im=text(text(im,["Each step","twice the last"],200,112),[f"step {n}: {km(d)}"],480,66)
        z=cl((t-(B-2.9))/.5); return im if z<=0 else text(Image.blend(im,BK,ease(z)),["Where are you","after thirty?"],780,124,a=ease(z))
    if sc==2:
        im=crop(pic("earth"),1.0+.10*t/C); im=dark(im); im=Image.blend(BK,im,ease(cl(t/.5)))
        im=text(im,["Twenty times","round the Earth"],200,116); s=cl((t-v[2]*.50)/.5); return text(im,["The last step","was half of it"],500,72,a=ease(s))
    if sc==3:                                 # the voice starts .35 s into the scene; day 25 really is about 3% of the pond
        q=t-.35; z=1.16-.10*t/E_; im=crop(pic("pond1"),z); k=ease(cl((q-NT[4]+.05)/.22))
        if k>0: im=Image.blend(im,crop(pic("pond3"),z+.05*(1-cl((q-NT[4])/.5))),k)
        im=dark(im); n=sum(q>=x-.05 for x in NT[:3])
        if k>.5: return text(text(im,["Everything."],230,150),["day 30"],420,66)
        return text(text(im,["Nothing."],230,140),["day "+["10","20","25"][n-1]],420,66) if n else text(im,["How the big","things come"],220,128)
    k=ease(cl(t/.6)); im=Image.blend(dark(crop(pic("pond3"),1.04)),BK,.35*k+.25); im=text(im,["Don't ask how fast.","Ask how long","it takes to double."],560,104,a=k)
    return text(text(im,["Try the other three:"],1180,54,a=ease(cl((t-v[4]-.2)/.5))),["cocivium.github.io/","CoAcademy/steps"],1255,62,(255,205,130),ease(cl((t-v[4]-.2)/.5)))
T=[A,B,C,E_,G]
if __name__=="__main__":
    if sys.argv[1]=="look":
        P=[(0,.8*A),(1,.45*B),(1,.62*B),(1,B-.6),(2,.8*C),(3,NT[0]+.6),(3,NT[2]+.6),(3,E_-.3),(4,G-.4)]
        o=Image.new("RGB",(270*len(P),480))
        for i,(s,t) in enumerate(P): o.paste(frame(s,t).resize((270,480)),(i*270,0))
        o.save(D+"look.png"); print([round(x,1) for x in v],"total",round(sum(T),1)); sys.exit()
    from multiprocessing import Pool
    def one(s):
        n=round(T[s]*F); o=f"{D}s{s}.part.mp4"; p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(F),"-i","-","-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p",o],stdin=subprocess.PIPE)
        for i in range(n): p.stdin.write(frame(s,i/F).tobytes())
        p.stdin.close(); assert p.wait()==0; os.replace(o,f"{D}s{s}.mp4"); return n
    with Pool(5) as q: N=q.map(one,range(5))
    open(D+"l.txt","w").write("".join(f"file 's{s}.mp4'\n" for s in range(5))); st=np.cumsum([0]+[n/F for n in N]); lead=[.35,.4,.45,.35,.5]
    inp=sum((["-i",f"{D}v{i+1}.wav"] for i in range(5)),[]); fl=";".join(f"[{i+1}:a]aresample=48000,adelay={int(1000*(st[i]+lead[i]))}:all=1[a{i}]" for i in range(5))+";"+"".join(f"[a{i}]" for i in range(5))+f"amix=inputs=5:normalize=0,loudnorm=I=-15:TP=-1.5,apad=whole_dur={st[-1]:.3f}[a]"
    subprocess.check_call(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",D+"l.txt",*inp,"-filter_complex",fl,"-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-ar","48000","-t",f"{st[-1]:.3f}","-movflags","+faststart","-metadata","comment=Made with AI at home: pictures FLUX.2 klein 4B, voice Kokoro 82M, joined with FFmpeg. CoCivium.",D+"film.mp4"]); print("ok",st[-1])
