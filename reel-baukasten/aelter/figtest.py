"""Testszene 5 s: Papierfiguren auf Filz, Starr-Duell. python3 figtest.py frames 1 2 3 | render"""
import asyncio, sys, os, subprocess, random
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright

W, H, FPS, DUR = 1080, 1920, 30, 5.0
A = '/home/claude/duell-connect/assets'
OUT = '/home/claude/work/figtest'; os.makedirs(OUT, exist_ok=True)
INK, PAPER, RED, MUTE, SAND, NAVY, TANNE = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D', '#C4B498', '#1C2638', '#1F4D3A'

def figure(fid, band, scale=1.0, name=None):
    # Papierfigur: Kopf + Körper, leicht unregelmäßig geschnitten (Filter), Band in Farbe, Augen separat animierbar
    tag = f'<div class="tag">{zet(name)}</div>' if name else ''
    return f'''<div class="fig" id="{fid}" style="width:{260*scale}px;height:{430*scale}px">
 <svg viewBox="0 0 260 430" width="{260*scale}" height="{430*scale}" style="overflow:visible">
  <defs><clipPath id="cl{fid}"><path d="M130,25 a85,85 0 1,1 -0.1,0 Z"/><path d="M95,180 C95,240 40,300 34,392 Q34,416 60,416 L200,416 Q226,416 226,392 C220,300 165,240 165,180 Z"/></clipPath></defs>
  <g filter="url(#cut)">
   <path d="M130,25 a85,85 0 1,1 -0.1,0 Z" fill="{PAPER}"/>
   <path d="M95,180 C95,240 40,300 34,392 Q34,416 60,416 L200,416 Q226,416 226,392 C220,300 165,240 165,180 Z" fill="{PAPER}"/>
   <rect x="0" y="300" width="260" height="56" fill="{band}" clip-path="url(#cl{fid})"/>
   <rect x="0" y="0" width="260" height="430" fill="url(#shade)" clip-path="url(#cl{fid})"/>
  </g>
  <g class="eyes" style="transform-origin:130px 112px">
   <ellipse cx="98" cy="112" rx="22" ry="27" fill="#fff"/><ellipse cx="162" cy="112" rx="22" ry="27" fill="#fff"/>
   <g class="pup"><ellipse cx="98" cy="116" rx="11" ry="14" fill="{INK}"/><ellipse cx="162" cy="116" rx="11" ry="14" fill="{INK}"/>
   <circle cx="102" cy="110" r="3.5" fill="#fff"/><circle cx="166" cy="110" r="3.5" fill="#fff"/></g>
  </g>
 </svg>{tag}</div>'''

def zet(name):
    return f'{D.edge(180,"top")}<div class="paper" style="padding:6px 0 8px;text-align:center;font:700 44px/1 Oswald;text-transform:uppercase">{name}</div>{D.edge(180,"bottom")}'

def bunting():
    cols = [PAPER, RED, INK, PAPER, SAND, RED, PAPER, INK, RED, PAPER, SAND, INK, PAPER]
    tri = ''.join(f'<polygon points="{20+i*82},34 {94+i*82},40 {60+i*82},{130+(i%2)*14}" fill="{c}"/>' for i, c in enumerate(cols))
    return f'<svg width="1120" height="170" viewBox="0 0 1120 170"><path d="M0,30 Q560,62 1120,30" stroke="{INK}" stroke-width="4" fill="none"/>{tri}</svg>'

random.seed(5)
conf = ''.join(f'<i class="cf" style="background:{random.choice([PAPER,PAPER,RED,SAND])};width:{random.randint(14,26)}px;height:{random.randint(8,14)}px"></i>' for _ in range(50))
crowd = [('k0', SAND, 0.62), ('k1', NAVY, 0.6), ('k2', RED, 0.64), ('k3', MUTE, 0.6)]

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:{TANNE};font-family:'IBM Plex Mono';color:{INK}}}
#felt{{position:absolute;inset:0;background:url('file://{A}/felt/felt-tanne.png');background-size:cover}}
#rug{{position:absolute;left:90px;top:900px;width:900px;height:330px;border-radius:50%;background:rgba(0,0,0,.18);box-shadow:inset 0 0 0 10px rgba(243,240,232,.08)}}
#stage{{position:absolute;inset:0;transform-origin:50% 55%}}
.fig{{position:absolute;left:0;top:0;transform-origin:50% 100%;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.38))}}
.tag{{position:absolute;left:50%;bottom:-70px;width:180px;margin-left:-90px;transform:rotate(-3deg)}}
.paper{{background:{PAPER};position:relative}}
.piece{{position:absolute;left:0;top:0;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.35))}}
.sm{{font:500 22px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.stamp{{position:absolute;left:0;top:0;border:12px solid {RED};color:{RED};font:700 120px/1 'Oswald';padding:12px 30px 18px;text-transform:uppercase;white-space:nowrap;mix-blend-mode:multiply;opacity:0}}
#cap{{position:absolute;left:60px;right:60px;top:1420px;text-align:center;font:700 96px/1.05 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35)}}
#cap span{{display:inline-block;margin:0 .14em;opacity:0}} #cap .hl{{color:#F2C14E}}
.cf{{position:absolute;left:0;top:0;display:block}}
#bang{{position:absolute;left:0;top:0;font:700 150px/1 'Oswald';color:{RED};opacity:0;text-shadow:0 6px 0 rgba(0,0,0,.25)}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 40%,rgba(0,0,0,.5) 100%);pointer-events:none}}
#spot{{position:absolute;inset:0;background:radial-gradient(ellipse 520px 700px at 50% 62%,rgba(0,0,0,0) 0%,rgba(0,0,0,.55) 100%);opacity:0;pointer-events:none}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div id="stage">
 <div class="piece" id="bunt" style="filter:drop-shadow(0 8px 8px rgba(0,0,0,.3))">{bunting()}</div>
 <div id="rug"></div>
 {''.join(figure(k, c, s) for k, c, s in crowd)}
 {figure('lena', RED, 1.0, 'Lena')}
 {figure('tom', INK, 1.0, 'Tom')}
 <div class="piece" id="mg" style="width:520px">{D.teeth(520,18).join(['',''])}</div>
 <div id="bang">!</div>
 <div class="stamp" id="win">Lena gewinnt</div>
 {conf}
</div>
<div id="spot"></div>
<div id="cap"></div>
<div id="vig"></div><div id="grain"></div>
<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,u)=>a+(b-a)*u;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const bounceOut=x=>{{const n=7.5625,d=2.75;if(x<1/d)return n*x*x;if(x<2/d)return n*(x-=1.5/d)*x+.75;if(x<2.5/d)return n*(x-=2.25/d)*x+.9375;return n*(x-=2.625/d)*x+.984375}};
// Minigame-Zettel füllen
$('mg').innerHTML='<div class="paper" style="padding:22px 30px 26px"><div class="sm">Minigame</div><div style="font:700 92px/1 Oswald;text-transform:uppercase;margin-top:8px">Starr-Duell</div></div>'+$('mg').innerHTML;
function fig(id,x,y,o){{ // o: rot, sx, sy, look(-1..1), blink(0..1), op
  const e=$(id);e.style.transform=`translate(${{x}}px,${{y}}px) rotate(${{o.rot||0}}deg) scale(${{o.sx||1}},${{o.sy||1}})`;e.style.opacity=o.op===undefined?1:o.op;
  e.querySelector('.pup').style.transform=`translate(${{(o.look||0)*9}}px,${{(o.up||0)*-4}}px)`;
  e.querySelector('.eyes').style.transform=`scaleY(${{1-(o.blink||0)*.92}})`}}
// Sprung mit Stauchen/Strecken: liefert y-Versatz und Skalierung
function hop(t,a,d,hgt){{const u=seg(t,a,a+d);if(u<=0||u>=1){{const land=seg(t,a+d,a+d+.18);const sq=land>0&&land<1?Math.sin(land*Math.PI)*.16:0;return [0,1+sq,1-sq]}}
  const y=-4*hgt*u*(1-u);const st=u<.15?(.15-u)/.15*.18:u>.85?0:.08;return [y,1-st*.6,1+st]}}
const CAP=[[1.25,2.9,'Starr-Duell.','Starr-Duell.'],[2.9,5.0,'Wer blinzelt, fliegt.','fliegt.']];let ck=-1;
function caption(t){{const k=CAP.findIndex(c=>t>=c[0]&&t<c[1]),el=$('cap');if(k!==ck){{ck=k;el.innerHTML=k<0?'':CAP[k][2].split(' ').map(w=>`<span class="${{CAP[k][3].split(' ').includes(w)?'hl':''}}">${{w}}</span>`).join(' ')}}
  if(k<0)return;const sp=el.querySelectorAll('span');sp.forEach((s,i)=>{{const a=CAP[k][0]+i*.22,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${{u<1?L(1.35,1,eo(u)):1}})`}})}}
const CR=[[60,560],[300,540],[580,545],[820,560]];
window.setT=function(t){{
  // Kamera: leichter Push-in während des Starrens
  const z=1+.10*eio(seg(t,1.6,3.0))-.06*eo(seg(t,3.2,3.6));
  const sh=(()=>{{const u=seg(t,4.0,4.3);return u>0&&u<1?Math.sin(u*40)*12*(1-u):0}})()+(()=>{{const u=seg(t,3.55,3.8);return u>0&&u<1?Math.sin(u*30)*10*(1-u):0}})();
  $('stage').style.transform=`translate(${{sh}}px,${{sh*.5}}px) scale(${{z}})`;
  $('spot').style.opacity=.85*eio(seg(t,1.6,2.2))*(1-seg(t,3.6,4.0));
  // Publikum: wippt, schaut zur Mitte, jubelt am Ende
  CR.forEach(([x,y],i)=>{{const bob=Math.sin(t*4+i*1.7)*4;const [hy,sx,sy]=hop(t,3.95+i*.07,.38,70);
    const look=t<1.2?Math.sin(t*2+i):(x<500?1:-1);fig('k'+i,x,y+bob+hy,{{sx:sx*.62/.62,sy,look,up:0,blink:(Math.abs(((t+i*.9)%2.6)-1.3)<.05)?1:0}})}});
  // Lena und Tom springen rein
  const LX=L(-320,180,eo(seg(t,0,1.1))),TX=L(1150,640,eo(seg(t,.1,1.2)));
  let [ly,lsx,lsy]=hop(t,0,.55,160);if(t>=.55){{const h2=hop(t,.55,.55,110);ly=h2[0];lsx=h2[1];lsy=h2[2]}}
  let [ty,tsx,tsy]=hop(t,.1,.55,160);if(t>=.65){{const h2=hop(t,.65,.55,110);ty=h2[0];tsx=h2[1];tsy=h2[2]}}
  // Lena jubelt nach dem Sieg (mehrere Hüpfer)
  if(t>=3.8){{const k=Math.floor((t-3.8)/.42),a=3.8+k*.42;const h=hop(t,a,.36,140);ly=h[0];lsx=h[1];lsy=h[2]}}
  const face=eio(seg(t,1.2,1.5));
  const tomBlink=(t>=3.0&&t<3.14)?Math.sin(seg(t,3.0,3.14)*Math.PI):0;
  const fall=t>=3.2?bounceOut(seg(t,3.2,3.75)):0;
  const lenaLook=t<1.2?Math.sin(t*6)*.6:L(0,1,face);
  const tomLook=t<1.2?Math.sin(t*6+1)*.6:L(0,-1,face);
  // Anspannung: leichtes Zittern beim Starren
  const tens=(t>=1.8&&t<3.0)?Math.sin(t*55)*1.6*seg(t,1.8,2.8):0;
  fig('lena',LX+tens,880+ly-430,{{sx:lsx,sy:lsy,look:lenaLook,up:t>=3.8?1:0}});
  fig('tom',TX-tens+fall*30,880+ty-430+fall*120,{{sx:tsx,sy:tsy,look:t>=3.2?-1:tomLook,blink:t>=3.2?1:tomBlink,rot:fall*88}});
  // Minigame-Zettel
  const mu=back(seg(t,1.2,1.7));const mg=$('mg');mg.style.transform=`translate(280px,${{L(-500,190,mu)}}px) rotate(${{L(-14,-2,mu)}}deg)`;mg.style.opacity=t>=1.2&&t<3.9?1-seg(t,3.6,3.9):0;
  // Ausrufezeichen beim Blinzeln
  const bu=seg(t,3.0,3.15);const bg=$('bang');bg.style.opacity=t>=3.0&&t<3.6?1-seg(t,3.4,3.6):0;bg.style.transform=`translate(${{TX+150}}px,${{360-30*eo(bu)}}px) scale(${{L(.3,1,back(bu))}}) rotate(12deg)`;
  // Stempel
  const wu=seg(t,4.0,4.18);const w=$('win');w.style.opacity=t>=4.0?cl(wu*1.5):0;w.style.transform=`translate(140px,1180px) rotate(-7deg) scale(${{wu<1?L(2.4,1,eo(wu)):1}})`;
  // Konfetti
  document.querySelectorAll('.cf').forEach((c,i)=>{{const r1=(i*97%100)/100,r2=(i*61%100)/100,r3=(i*37%100)/100;const u=(t-4.0)/1.6;
    if(u<0){{c.style.opacity=0;return}}c.style.opacity=1;c.style.transform=`translate(${{r1*1080+Math.sin(t*3+i)*30}}px,${{L(-60-r2*400,1700+r3*300,u)}}px) rotate(${{t*220*(r3-.5)+i*40}}deg)`}});
  $('bunt').style.transform=`translate(-20px,40px) rotate(${{Math.sin(t*2)*.6}}deg)`;
  caption(t);
}};
setT(0);
</script></body></html>"""

async def main(mode, args):
    open(f'{OUT}/stage.html', 'w', encoding='utf-8').write(HTML)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H}); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(f'file://{OUT}/stage.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(500)
        if mode == 'frames':
            for t in args:
                await pg.evaluate(f'setT({t})'); await pg.wait_for_timeout(30)
                await pg.screenshot(path=f'{OUT}/f_{t:04.2f}.jpg', type='jpeg', quality=85)
        else:
            tmp = f'{OUT}/video.part.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
            for f in range(int(DUR * FPS)):
                await pg.evaluate(f'setT({f / FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, f'{OUT}/video.mp4')
        print('Fehler:', errs); await b.close()

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], [float(x) for x in sys.argv[2:]]))
