"""Draws the three pictures for the page blink/ in CoAcademy.   python pictures.py FONTS_FOLDER OUT_FOLDER   (needs Playwright)
One idea for each picture, a few words, and the thing itself as the graph. The caveat stays on the picture, because pictures travel alone."""
import sys, math, os
F, OUT = map(os.path.abspath, sys.argv[1:3])
ROWS=[("now","73,000 years",1),("2035","a lifetime",.82),("2040","a year",.66),("2045","a week",.5),("2047","a day",.36),("2051","an hour",.22),("2056","a minute",.11),("2062","a blink",0)]
def eye(o,w=150):
    h=w*.27; t=-h*o*1.05; b=h*(.75*o+.0)
    if o==0: 
        l=''.join(f'<path d="M{x} {18-abs(x)*.12:.0f} l{x*.12:.0f} 17"/>' for x in(-50,-25,0,25,50))
        return f'<g fill="none" stroke="#14213d" stroke-width="7" stroke-linecap="round"><path d="M{-w/2} 0 Q0 {38} {w/2} 0"/>{l}</g>'
    p=f'M{-w/2} 0 Q0 {2*t:.1f} {w/2} 0 Q0 {2*b:.1f} {-w/2} 0Z'; i=f'c{int(o*100)}'
    return f'<clipPath id="{i}"><path d="{p}"/></clipPath><path d="{p}" fill="#fff"/><g clip-path="url(#{i})"><circle r="33" cy="-3" fill="#1769c9"/><circle r="15" cy="-3" fill="#14213d"/><circle r="6" cx="10" cy="-13" fill="#fff"/></g><path d="{p}" fill="none" stroke="#14213d" stroke-width="7" stroke-linejoin="round"/>'
def svg():
    s=[]
    for k,(y,d,o) in enumerate(ROWS):
        Y=392+k*99
        last=k==len(ROWS)-1
        if last: s.append(f'<rect x="40" y="{Y-52}" width="1000" height="112" rx="56" fill="#ff5d3b"/>')
        s.append(f'<text x="90" y="{Y+17}" class="y">{y}</text><g transform="translate(385 {Y})">{eye(o)}</g><text x="520" y="{Y+20}" class="d">{d}</text>')
    return ''.join(s)
html=f'''<style>@font-face{{font-family:Any;src:url(file://{F}/anybody.woff2);font-weight:100 900;font-stretch:50% 150%}}@font-face{{font-family:Atk;src:url(file://{F}/atkinson.woff2);font-weight:200 800}}
body{{margin:0}}svg{{display:block}}text{{fill:#14213d;font-family:Atk}}.h{{font:900 92px Any;letter-spacing:-2px}}.y{{font-size:44px;font-weight:600}}.d{{font:800 56px Any}}.s{{font-size:33px;font-weight:500}}.f{{font-size:27px;font-weight:500}}</style>
<svg width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="#ffd23f"/>
<text x="60" y="122" class="h">All of history.</text><text x="60" y="212" class="h">In a blink?</text>
<text x="60" y="270" class="s">How long the world’s AI chips would need to do as much</text><text x="60" y="310" class="s">thinking as everyone who ever lived.</text>
{svg()}
<text x="60" y="1207" class="f">If chips keep growing like now, give or take 7 years. If not, much later.</text>
<text x="60" y="1245" class="f">And thinking isn’t living. Nobody ever raised a child in a blink.</text>
<text x="60" y="1306" class="f" style="font-weight:800">CoCivium</text><text x="1020" y="1306" text-anchor="end" class="f">A guess, made 1 January 2027</text></svg>'''
open(f'{OUT}/.card.html','w').write(html)
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch(); g=b.new_page(viewport=dict(width=1080,height=1350)); g.goto(f'file://{OUT}/.card.html'); g.wait_for_timeout(600); g.screenshot(path=f'{OUT}/card.png'); b.close()

def dots(cx,cy,R,n,c,rs):
    o=[];
    for k in range(n):
        a=k*2.399963; d=(R-14)*math.sqrt((k+.5)/n); o.append(f'<circle cx="{cx+d*math.cos(a):.1f}" cy="{cy+d*math.sin(a):.1f}" r="{rs}" fill="{c}"/>')
    return ''.join(o)
blocks=''.join(f'<rect x="{285+dx-44}" y="{700+dy-44}" width="88" height="88" rx="10" fill="#ffd23f"/>' for dx in(-100,0,100) for dy in(-100,0,100))
css=open(f'{OUT}/.card.html').read().split('</style>')[0]+'.b{font:800 38px Any}</style>'
html=css+f'''<svg width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="#ffd23f"/>
<text x="60" y="122" class="h">The other giant</text><text x="60" y="212" class="h">computer is ours.</text>
<text x="60" y="272" class="s">Add up every phone, PC and console that people own, and</text><text x="60" y="312" class="s">you may have as much AI power as all the data centres.</text>
<circle cx="285" cy="700" r="225" fill="#14213d"/>{blocks}<circle cx="795" cy="700" r="225" fill="#ff5d3b"/>{dots(795,700,225,620,"#14213d",4.6)}
<text x="285" y="418" text-anchor="middle" class="b">Data centres</text><text x="795" y="418" text-anchor="middle" class="b">Everybody else</text>
<text x="285" y="985" text-anchor="middle" class="s">Some 30 million chips,</text><text x="285" y="1025" text-anchor="middle" class="s">a few owners</text>
<text x="795" y="985" text-anchor="middle" class="s">Some 9 billion devices,</text><text x="795" y="1025" text-anchor="middle" class="s">asleep most of the day</text>
<text x="60" y="1128" class="f">It has been done. In spring 2020, people lent some 700,000 home PCs to</text><text x="60" y="1166" class="f">study a virus, and together they outran the biggest supercomputer on Earth.</text>
<text x="60" y="1220" class="f">On paper only: small devices talk slowly, and batteries run down.</text>
<text x="60" y="1306" class="f" style="font-weight:800">CoCivium</text><text x="1020" y="1306" text-anchor="end" class="f">Our own rough sum, 1 January 2027</text></svg>'''
open(f'{OUT}/.ours.html','w').write(html)
wide=css+'''<style>.h{font-size:104px}.s{font-size:37px}</style><svg width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="#ffd23f"/><text x="60" y="150" class="h">All of history.</text><text x="60" y="255" class="h">In a blink?</text><g transform="translate(905 400) scale(1.25)">'''+'<path d="M-150 0 Q0 72 150 0" fill="none" stroke="#14213d" stroke-width="14" stroke-linecap="round"/><path d="M-95 24l-14 27M-50 35l-8 30M0 39v31M50 35l8 30M95 24l14 27" stroke="#14213d" stroke-width="14" stroke-linecap="round"/></g><text x="60" y="380" class="s">How long would AI need to do</text><text x="60" y="427" class="s">as much thinking as everyone</text><text x="60" y="474" class="s">who ever lived?</text><text x="60" y="572" class="f" style="font-weight:800">CoCivium</text></svg>'
open(f'{OUT}/.wide.html','w').write(wide)
import universe as U
def line(k):
    n,bl=U.rows[k]; Y=395+k*98; w=150+math.log10(bl)/math.log10(U.rows[0][1])*810; last=k==len(U.rows)-1
    lab=["Steady speed","Speeding up","Jerk","Snap","Crackle","Pop","Doubling each blink","Doubling faster and faster"][k]; t=["5 trillion years"]+[U.say(r[1]*U.BLINK) for r in U.rows[1:]]
    return f'<rect x="60" y="{Y-44}" width="{w:.0f}" height="80" rx="40" fill="{"#ff5d3b" if last else "#f0b400"}"/><text x="90" y="{Y+12}" class="y" style="font-size:37px">{lab}</text><text x="990" y="{Y+15}" text-anchor="end" style="font:800 46px Any">{t[k]}</text>'
universe=css+f'''<svg width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="#ffd23f"/>
<text x="60" y="118" class="h" style="font-size:80px">Think for the whole</text><text x="60" y="200" class="h" style="font-size:80px">universe. How long?</text>
<text x="60" y="260" class="s">All human thinking so far is one Earth. Now do one for every</text><text x="60" y="300" class="s">rocky planet out there. You manage one in the first blink. Then:</text>
{"".join(line(k) for k in range(8))}
<text x="60" y="1190" class="f">Only the sums: the whole Sun couldn’t power the fast ones.</text><text x="60" y="1228" class="f">What matters isn’t how fast you start. It’s what your speed does next.</text>
<text x="60" y="1306" class="f" style="font-weight:800">CoCivium</text><text x="1020" y="1306" text-anchor="end" class="f">1 January 2027</text></svg>'''
open(f'{OUT}/.universe.html','w').write(universe)
def dot(x,y,c): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="17" fill="{c}"/>'
def grid(x0,n): return ''.join(dot(x0+(k%9)*46,490+(k//9)*46,"#14213d" if k<n else "#f0b400") for k in range(90))
relay=css+f'''<svg width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="#ffd23f"/>
<text x="60" y="122" class="h">Don’t think faster.</text><text x="60" y="212" class="h">Pass it on.</text>
<text x="60" y="272" class="s">We asked a small AI for an idea, 90 times, two ways.</text><text x="60" y="312" class="s">How many different ideas came out?</text>
<text x="77" y="430" class="b">Nobody listens</text><text x="607" y="430" class="b">Each hears the rest</text>{grid(94,14)}{grid(624,84)}
<text x="77" y="1075" style="font:900 130px Any">14</text><rect x="597" y="955" width="270" height="150" rx="75" fill="#ff5d3b"/><text x="732" y="1075" text-anchor="middle" style="font:900 130px Any">84</text>
<text x="60" y="1175" class="f">Different isn’t the same as good: some of the 84 were silly, and one was wrong.</text><text x="60" y="1213" class="f">That’s why somebody has to listen, too.</text>
<text x="60" y="1306" class="f" style="font-weight:800">CoCivium</text><text x="1020" y="1306" text-anchor="end" class="f">On a home computer, 1 January 2027</text></svg>'''
open(f'{OUT}/.relay.html','w').write(relay)
one=css+'''<svg width="1080" height="1350" viewBox="0 0 1080 1350"><rect width="1080" height="1350" fill="#ffd23f"/>
<text x="60" y="130" class="s" style="font-size:46px;font-weight:600">We gave a small AI one blink</text><text x="60" y="190" class="s" style="font-size:46px;font-weight:600">to say what matters most</text><text x="60" y="250" class="s" style="font-size:46px;font-weight:600">in all of human history.</text>
<g transform="translate(540 480) scale(2.2)"><path d="M-150 0 Q0 72 150 0" fill="none" stroke="#14213d" stroke-width="11" stroke-linecap="round"/><path d="M-95 24l-14 27M-50 35l-8 30M0 39v31M50 35l8 30M95 24l14 27" stroke="#14213d" stroke-width="11" stroke-linecap="round"/></g>
<rect x="40" y="745" width="1000" height="240" rx="120" fill="#ff5d3b"/><text x="540" y="902" text-anchor="middle" style="font:900 124px Any;letter-spacing:-3px">Connection.</text>
<text x="60" y="1075" style="font:800 46px Any">Ten times out of ten.</text>
<text x="60" y="1140" class="f">It learned from what people wrote. So perhaps it’s our own answer.</text>
<text x="60" y="1178" class="f">Asked another way, it mostly began with “Struggle”. What would you say?</text>
<text x="60" y="1306" class="f" style="font-weight:800">CoCivium</text><text x="1020" y="1306" text-anchor="end" class="f">On a home computer, 1 January 2027</text></svg>'''
open(f'{OUT}/.one.html','w').write(one)
from playwright.sync_api import sync_playwright as P
with P() as p:
    b=p.chromium.launch()
    for f,w,h in(('ours',1080,1350),('one',1080,1350),('relay',1080,1350),('universe',1080,1350),('wide',1200,630)):
        g=b.new_page(viewport=dict(width=w,height=h)); g.goto(f'file://{OUT}/.{f}.html'); g.wait_for_timeout(500); g.screenshot(path=f'{OUT}/{f}.png')
    b.close()
