"""Reel 'In diesem Partyspiel' (Nachbau-Bauplan partyduels, Duell-CI). 1080x1920, 30 fps.
python3 reel4.py frames 1.0 9.9 16.5   -> Einzelbilder zum Ansehen
python3 reel4.py render                -> Szenen-Dateien + reel4.mp4
"""
import asyncio, sys, os, subprocess, json, random
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright

W, H, FPS = 1080, 1920, 30
A = '/home/claude/duell-connect/assets'
OUT = '/home/claude/work/reel4'
os.makedirs(OUT, exist_ok=True)
DUR = 31.0
INK, PAPER, RED, MUTE = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D'

def zettel(w, inner, pad='26px 30px 30px'):
    return f'{D.edge(w,"top")}<div class="paper" style="padding:{pad}">{inner}</div>{D.edge(w,"bottom")}'
def tipp(w, inner, pad='22px 26px 26px'):
    return f'<div class="paper" style="padding:{pad}">{inner}</div>{D.teeth(w,18)}'
def bon(w, inner, pad='40px 40px 60px'):
    return f'<div class="paper" style="padding:{pad}">{inner}</div>{D.edge(w,"bottom")}'

NAMES = ['Lena', 'Tom', 'Sina', 'Max', 'Jonas', 'Mia']
def namecard(i, n):
    return zettel(300, f'<div class="sm">Spieler {i+1:02d}</div><div class="nm">{n}</div>')

GAMES = ['Schnapp!', 'Starr-Duell', 'Zeitstrahl', '10 Sekunden blind', 'Emoji-Kino']
fan = ''.join(f'<div class="piece fanc" id="fan{i}" style="width:260px">{tipp(260, f"<div class=sm>Minigame</div><div class=fn>{g}</div>")}</div>' for i, g in enumerate(GAMES))

tips = [('Sina', 'Lena'), ('Max', 'Lena'), ('Jonas', 'Tom'), ('Mia', 'Tom')]
tiphtml = ''.join(f'<div class="piece" id="t{i}" style="width:240px">{tipp(240, f"<div class=sm>Tippschein</div><div class=tn>{a} tippt</div><div class=tb>{b}</div>")}</div>' for i, (a, b) in enumerate(tips))

# Wimpelkette aus Papier
def bunting():
    cols = [PAPER, RED, INK, PAPER, '#C4B498', RED, PAPER, INK, RED, PAPER, '#C4B498', INK, PAPER]
    tri = ''.join(f'<polygon points="{20+i*82},34 {94+i*82},40 {60+i*82},{130+(i%2)*14}" fill="{c}"/>' for i, c in enumerate(cols))
    return f'<svg width="1120" height="170" viewBox="0 0 1120 170"><path d="M0,30 Q560,62 1120,30" stroke="{INK}" stroke-width="4" fill="none"/>{tri}</svg>'

random.seed(7)
conf = ''.join(f'<i class="cf" style="background:{random.choice([PAPER,PAPER,RED,"#C4B498"])};width:{random.randint(14,26)}px;height:{random.randint(8,14)}px"></i>' for _ in range(46))

def bar(seed, w, h): return D.barcode(seed, w, h)

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;font-family:'IBM Plex Mono';color:{INK};background:#1F4D3A}}
.felt{{position:absolute;inset:0;background-size:cover;background-position:center}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:50}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(0,0,0,0) 45%,rgba(0,0,0,.42) 100%);z-index:49;pointer-events:none}}
#stage{{position:absolute;inset:0;transform-origin:50% 45%}}
.piece{{position:absolute;left:0;top:0;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.35));will-change:transform}}
.paper{{background:{PAPER};position:relative}}
.sm{{font:500 20px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.nm{{font:700 84px/1.05 'Oswald';text-transform:uppercase;margin-top:6px}}
.fn{{font:700 46px/1.05 'Oswald';text-transform:uppercase;margin-top:6px}}
.tn{{font:500 26px/1.3 'IBM Plex Mono';margin-top:8px}}
.tb{{font:700 64px/1.0 'Oswald';text-transform:uppercase;margin-top:4px}}
.stamp{{position:absolute;left:0;top:0;border:10px solid {RED};color:{RED};font:700 120px/1 'Oswald';padding:12px 30px 18px;text-transform:uppercase;white-space:nowrap;mix-blend-mode:multiply;opacity:0}}
.big{{position:absolute;left:0;right:0;text-align:center;font:700 230px/0.95 'Oswald';text-transform:uppercase;color:{PAPER};opacity:0;text-shadow:0 10px 30px rgba(0,0,0,.35)}}
.flag{{position:absolute;left:0;top:0;transform-origin:0 100%}}
.flag .pole{{position:absolute;left:0;bottom:0;width:12px;height:520px;background:#6b4f32;border-radius:6px}}
.flag .cloth{{position:absolute;left:12px;bottom:330px;font:700 70px/1 'Oswald';text-transform:uppercase;padding:22px 34px 26px;white-space:nowrap;transform-origin:0 50%}}
#cap{{position:absolute;left:60px;right:60px;top:1215px;text-align:center;font:700 96px/1.05 'Oswald';text-transform:uppercase;color:{PAPER};z-index:40;
  text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 24px rgba(0,0,0,.35)}}
#cap span{{display:inline-block;margin:0 .14em;opacity:0}}
#cap span.hl{{color:#F2C14E}}
.cf{{position:absolute;left:0;top:0;display:block;z-index:30}}
#foot{{position:absolute;left:0;right:0;top:1000px;display:flex;justify-content:center;align-items:center;gap:26px;color:{PAPER};opacity:0}}
#foot img{{width:120px;height:120px;border-radius:28px;box-shadow:0 10px 24px rgba(0,0,0,.4)}}
#foot b{{display:block;font:700 64px/1 'Oswald';text-transform:uppercase}}
#foot span{{display:block;font:500 30px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;margin-top:8px}}
.plus{{position:absolute;left:0;top:0;font:700 56px/1 'Oswald';color:{PAPER};background:{RED};padding:8px 18px 12px;opacity:0;white-space:nowrap}}
</style></head><body>
<div class="felt" id="ftanne" style="background-image:url('file://{A}/felt/felt-tanne.png')"></div>
<div class="felt" id="frot" style="background-image:url('file://{A}/felt/felt-rot.png');opacity:0"></div>
<div class="felt" id="fnavy" style="background-image:url('file://{A}/felt/felt-navy.png');opacity:0"></div>
<div class="felt" id="fsand" style="background-image:url('file://{A}/felt/felt-sand.png');opacity:0"></div>
<div id="stage">
 <div class="piece" id="bunt" style="filter:drop-shadow(0 8px 8px rgba(0,0,0,.3))">{bunting()}</div>
 {''.join(f'<div class="piece" id="c{i}" style="width:300px">{namecard(i,n)}</div>' for i,n in enumerate(NAMES))}
 <div class="stamp" id="vs">VS</div>
 <div class="piece" id="mg" style="width:380px">{tipp(380,'<div class="sm">Minigame</div><div style="font:700 150px/1 Oswald;text-align:center;color:'+RED+'">?</div>')}</div>
 {fan}
 <div class="big" id="w0" style="top:300px">Tempo</div>
 <div class="big" id="w1" style="top:300px">Köpfchen</div>
 <div class="big" id="w2" style="top:300px">Nerven</div>
 <div class="piece" id="p0" style="width:560px">{tipp(560,'<div class="sm">Schnapp!</div><div style="font:700 150px/1 Oswald;color:'+RED+';text-align:center;margin-top:10px">SCHNAPP</div>')}</div>
 <div class="piece" id="p1" style="width:600px">{zettel(600,'<div class="sm">Zeitstrahl</div>'+''.join(f'<div style="display:flex;gap:18px;align-items:baseline;border-bottom:3px dashed rgba(42,38,34,.3);padding:12px 0"><b style="font:700 60px/1 Oswald;color:{RED}">{l}</b><span style="font:500 32px IBM Plex Mono">{t}</span></div>' for l,t in [('A','Mondlandung'),('B','Mauerfall'),('C','Erstes iPhone'),('D','Euro kommt')]))}</div>
 <div class="piece" id="p2" style="width:520px">{bon(520,'<div class="sm">10 Sekunden blind</div><div style="font:700 170px/1 Oswald;margin-top:20px">10,02</div><div class="sm" style="margin-top:14px">Ziel: 10,00</div>')}</div>
 <div class="stamp" id="chaos" style="font-size:210px;border-width:16px">Chaos</div>
 {tiphtml}
 <div class="flag" id="f0"><div class="pole"></div><div class="cloth" style="background:{RED};color:{PAPER}">Team Lena</div></div>
 <div class="flag" id="f1"><div class="pole"></div><div class="cloth" style="background:{PAPER};color:{INK}">Team Tom</div></div>
 <div class="stamp" id="win" style="font-size:96px">Lena gewinnt</div>
 <div class="plus" id="pl0">+6 Pkt.</div><div class="plus" id="pl1">+6 Pkt.</div>
 <div class="piece" id="logo" style="width:620px">{bon(620,'<div class="sm" style="display:flex;justify-content:space-between"><span>Nr. 0001</span><span>Jetzt live</span></div><div style="font:700 210px/1 Oswald;margin-top:30px;text-align:center">DUELL</div><div style="border-top:4px dashed '+INK+';margin:20px 0 26px"></div><div style="text-align:center">'+bar(11,500,90)+'</div>', pad='46px 44px 70px')}</div>
 {conf}
</div>
<div id="foot"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div><b>Duell App</b><span>Jetzt im App Store</span></div></div>
<div id="cap"></div>
<div id="vig"></div><div id="grain"></div>
<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x));
const seg=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3), eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const L=(a,b,u)=>a+(b-a)*u;
function put(id,x,y,r=0,s=1,o=1){{const e=$(id);e.style.transform=`translate(${{x}}px,${{y}}px) rotate(${{r}}deg) scale(${{s}})`;e.style.opacity=o}}
function stamp(id,x,y,r,t0,t){{const u=seg(t,t0,t0+.18);const s=u<1?L(2.4,1,eo(u)):1;put(id,x,y,r,s,t<t0?0:cl(u*1.5))}}
// Untertitel: [start,end,text,hl]
const CAP=[[0.1,2.4,'In diesem Partyspiel','Partyspiel'],[2.4,4.4,'werden zwei gezogen','zwei'],
 [4.4,6.4,'und treten gegeneinander an','gegeneinander'],[6.4,8.2,'in einem Minigame.','Minigame.'],
 [8.2,9.6,'Das kann alles sein:','alles'],[9.6,10.9,'schnell,','schnell,'],[10.9,12.2,'schlau','schlau'],[12.2,13.5,'oder eiskalt.','eiskalt.'],
 [13.5,14.9,'Aber der wahre Spaß','Spaß'],[14.9,16.2,'ist das Chaos drumherum.','Chaos'],
 [16.2,17.7,'Denn alle anderen',''],[17.7,19.6,'tippen, wer gewinnt.','tippen,'],
 [19.6,20.8,'Und plötzlich',''],[20.8,23.4,'hat jeder sein Team.','Team.'],
 [23.4,25.0,'Wer richtig tippt,','richtig'],[25.0,27.0,'räumt ab.','räumt ab.'],
 [27.0,28.5,'Und genau deshalb',''],[28.5,30.6,'will jeder noch eine Runde.','Runde.']];
let capK=-1;
function caption(t){{let k=CAP.findIndex(c=>t>=c[0]&&t<c[1]);const el=$('cap');
  if(k!==capK){{capK=k;el.innerHTML=k<0?'':CAP[k][2].split(' ').map(w=>{{const hl=CAP[k][3]&&CAP[k][3].split(' ').includes(w);return `<span class="${{hl?'hl':''}}">${{w}}</span>`}}).join(' ')}}
  if(k<0)return;const c=CAP[k],sp=el.querySelectorAll('span'),n=sp.length,span=Math.min(c[1]-c[0]-.2,n*.32);
  sp.forEach((s,i)=>{{const a=c[0]+i*(span/n);const u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${{u<1?L(1.35,1,eo(u)):1}})`}})}}
// Positionen
const SC=[[110,330,-6],[640,300,5],[90,620,4],[650,600,-4],[150,880,-3],[620,880,6]];
window.setT=function(t){{
  // Hintergrund
  ['frot','fnavy','fsand'].forEach((id,i)=>{{const a=9.6+i*1.3;$(id).style.opacity=(t>=a&&t<a+1.3)?1:0}});
  const sh=(a)=>{{const u=seg(t,a,a+.25);return u>0&&u<1?Math.sin(u*40)*14*(1-u):0}};
  const shake=sh(4.95)+sh(13.7)+sh(23.6)+sh(9.6)*.6+sh(10.9)*.6+sh(12.2)*.6;
  const zoom=t<2.4?L(1.12,1.0,eo(seg(t,0,2.4))):t>=27?1:1;
  $('stage').style.transform=`translate(${{shake}}px,${{shake*.6}}px) scale(${{zoom}})`;
  const inColor=t>=9.6&&t<13.5;
  // Wimpelkette
  const bd=t<0.6?L(-220,0,back(seg(t,0,.6))):0;put('bunt',-20,40+bd,Math.sin(t*2)*.6,1,inColor||(t>=27&&t<30.4)?0:1);
  // Namenszettel
  for(let i=0;i<6;i++){{let [x,y,r]=SC[i],s=.86,o=1;
    const duo=i<2;
    if(t>=2.4&&t<27){{const u=eo(seg(t,2.4,3.2));
      if(duo){{const tx=i==0?80:580,ty=640;x=L(x,tx,u);y=L(y,ty,u);r=L(r,i==0?-3:3,u);s=L(.86,1.1,u)}}
      else{{x=L(x,x+(x<500?-260:260),u);o=L(1,0,u)}} }}
    if(duo&&t>=4.4&&t<6.4){{const u=seg(t,4.4,4.95),v=seg(t,4.95,5.6);const d=u<1?eio(u)*70:L(70,0,eo(v));x+=i==0?d:-d}}
    if(duo&&t>=6.4&&t<13.5){{y=L(640,760,eo(seg(t,6.4,7.0)))}}
    if(duo&&t>=13.5&&t<27){{y=L(760,500,eo(seg(t,13.5,14.3)))}}
    if(inColor)o=0;
    if(t>=27){{const u=seg(t,27,27.6);o=1-u;if(t>=30.4){{[x,y,r]=SC[i];s=.86;o=seg(t,30.4,31)}}}}
    put('c'+i,x,y,r,s,o)}}
  // VS
  if(t>=4.95&&t<6.4)stamp('vs',410,640,-8,4.95,t);else $('vs').style.opacity=0;
  // Minigame-Karte und Fächer
  const mgIn=back(seg(t,6.4,7.0));put('mg',350,L(-500,250,mgIn),L(-20,-2,mgIn),1,(t>=6.4&&t<9.6)?1:0);
  for(let i=0;i<5;i++){{const u=back(seg(t,8.2+i*.08,8.7+i*.08));const ang=(i-2)*16;
    put('fan'+i,410+Math.sin(ang*Math.PI/180)*L(0,380,u),330-Math.cos(ang*Math.PI/180)*L(0,120,u)+Math.abs(i-2)*30*u,ang*u,1,(t>=8.2&&t<9.6)?1:0)}}
  // Farbszenen
  for(let i=0;i<3;i++){{const a=9.6+i*1.3,on=t>=a&&t<a+1.3,u=eo(seg(t,a,a+.3));
    const w=$('w'+i);w.style.opacity=on?1:0;w.style.transform=`translateY(${{L(-80,0,u)}}px) scale(${{L(1.3,1,u)}})`;
    const ps=[[260,650,-3],[240,600,2],[280,640,-2]][i];put('p'+i,ps[0],L(ps[1]+260,ps[1],u),ps[2],L(.9,1,u),on?1:0)}}
  // Chaos
  if(t>=13.7&&t<16.2){{const u=seg(t,13.7,13.95);put('chaos',170,820,-10+Math.sin(t*6)*2,u<1?L(3,1,eo(u)):1+Math.sin(t*5)*.02,cl(u*2))}}else $('chaos').style.opacity=0;
  // Konfetti
  const cfs=document.querySelectorAll('.cf');const burst=(a)=>t>=a&&t<a+2.6;
  cfs.forEach((c,i)=>{{const r1=(i*97%100)/100,r2=(i*61%100)/100,r3=(i*37%100)/100;
    let o=0,x=0,y=0,rot=0;
    const b=[0,13.7,25.0,27.2].find(a=>burst(a));
    if(b!==undefined&&!inColor){{const u=(t-b)/2.6;x=r1*1080+Math.sin(t*3+i)*30;y=L(-60-r2*300,1500+r3*300,u);rot=t*200*(r3-.5)+i*40;o=1}}
    c.style.transform=`translate(${{x}}px,${{y}}px) rotate(${{rot}}deg)`;c.style.opacity=o}});
  // Tippscheine
  const TP=[[30,1000,-6],[300,1030,5],[530,1000,-4],[800,1030,6]];
  for(let i=0;i<4;i++){{const a=17.7+i*.25,u=back(seg(t,a,a+.45));let [x,y,r]=TP[i];
    const fromX=i<2?-400:1400;let s=.9,o=(t>=a&&t<27)?1:0;x=L(fromX,x,u);
    if(t>=19.6&&t<23.4){{y=L(1000,1040,0)}}
    if(i>=2&&t>=25.0){{const v=seg(t,25.0,25.6);s=L(.9,.25,eio(v));r+=v*220;o=1-v}}
    if(i<2&&t>=25.0){{const v=eo(seg(t,25.0,25.5));x=L(x,i==0?60:300,v);y=L(y,940,v)}}
    put('t'+i,x,y,r,s,o)}}
  // Fahnen
  for(let i=0;i<2;i++){{const u=back(seg(t,20.0+i*.2,20.6+i*.2));const on=t>=20&&t<27;
    const fl=$('f'+i);fl.style.opacity=on?1:0;
    fl.style.transform=`translate(${{i==0?70:610}}px,${{L(900,560,u)}}px) rotate(${{(i==0?-8:8)+Math.sin(t*5+i)*7}}deg)`;
    fl.querySelector('.cloth').style.transform=`skewY(${{Math.sin(t*7+i)*4}}deg)`}}
  // Gewinner-Stempel und Punkte
  if(t>=23.6&&t<27)stamp('win',30,700,-9,23.6,t);else $('win').style.opacity=0;
  for(let i=0;i<2;i++){{const u=back(seg(t,25.6+i*.15,26.0+i*.15));put('pl'+i,[90,330][i],L(1080,1000,u),-4+i*6,1,(t>=25.6&&t<27)?cl(u*2):0)}}
  // Logo-Bon
  const lu=back(seg(t,27.2,27.9));put('logo',230,L(-900,180,lu),-2.4,1,(t>=27.2&&t<30.4)?1:0);
  const fu=eo(seg(t,28.2,28.7));$('foot').style.opacity=(t>=28.2&&t<30.4)?fu:0;$('foot').style.transform=`translateY(${{L(40,0,fu)}}px)`;
  caption(t);
}};
setT(0);
</script></body></html>"""

async def main(mode, args):
    open(f'{OUT}/stage.html', 'w', encoding='utf-8').write(HTML)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(f'file://{OUT}/stage.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
        if mode == 'frames':
            for t in args:
                await pg.evaluate(f'setT({t})'); await pg.wait_for_timeout(40)
                await pg.screenshot(path=f'{OUT}/f_{float(t):05.2f}.jpg', type='jpeg', quality=85)
        else:
            cuts = [0, 2.4, 4.4, 6.4, 8.2, 9.6, 10.9, 12.2, 13.5, 16.2, 19.6, 23.4, 27.0, DUR]
            parts = []
            for k in range(len(cuts) - 1):
                a, z = cuts[k], cuts[k + 1]; n = round((z - a) * FPS)
                out = f'{OUT}/s{k:02d}.mp4'; tmp = out.replace('.mp4', '.part.mp4')
                ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
                for f in range(n):
                    await pg.evaluate(f'setT({a + f / FPS})')
                    ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, out); parts.append(out)
                print('Szene', k, 'fertig', flush=True)
            open(f'{OUT}/list.txt', 'w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in parts))
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/video.mp4'], check=True)
        print('Fehler:', errs)
        await b.close()

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], [float(x) for x in sys.argv[2:]]))
