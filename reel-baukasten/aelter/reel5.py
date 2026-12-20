"""Reel 'Spielt das nicht, wenn ihr einen ruhigen Abend wollt' – Papierfiguren erklären Duell.
python3 reel5.py frames 1 2 3   |   python3 reel5.py render [szenen...]"""
import asyncio, sys, os, subprocess, random
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright

W, H, FPS, DUR = 1080, 1920, 30, 31.0
A = '/home/claude/duell-connect/assets'
OUT = '/home/claude/work/reel5'; os.makedirs(OUT, exist_ok=True)
INK, PAPER, RED, MUTE, SAND, NAVY, TANNE, BROWN = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D', '#C4B498', '#1C2638', '#1F4D3A', '#7A5C3E'
BODY = 'M95,180 C95,240 40,300 34,392 Q34,416 60,416 L200,416 Q226,416 226,392 C220,300 165,240 165,180 Z'
HEAD = 'M130,25 a85,85 0 1,1 -0.1,0 Z'

def zet(w, inner, pad='6px 0 8px'):
    return f'{D.edge(w,"top")}<div class="paper" style="padding:{pad}">{inner}</div>{D.edge(w,"bottom")}'

def figure(fid, band, name=None):
    tag = f'<div class="tag">{zet(180, f"<div style=\"text-align:center;font:700 44px/1 Oswald;text-transform:uppercase\">{name}</div>")}</div>' if name else ''
    tip = '' if name else f'<div class="tip" id="tip_{fid}"><div class="paper" style="padding:10px 12px 12px"><div class="sm" style="font-size:16px">Tipp</div><div class="tt" style="font:700 54px/1 Oswald;text-transform:uppercase"></div></div>{D.teeth(190,14)}</div>'
    return f'''<div class="fig" id="{fid}"><svg viewBox="0 0 260 430" width="260" height="430" style="overflow:visible">
  <defs><clipPath id="cl{fid}"><path d="{HEAD}"/><path d="{BODY}"/></clipPath></defs>
  <g filter="url(#cut)"><path d="{HEAD}" fill="{PAPER}"/><path d="{BODY}" fill="{PAPER}"/>
   <rect x="0" y="300" width="260" height="56" fill="{band}" clip-path="url(#cl{fid})"/>
   <rect x="0" y="0" width="260" height="430" fill="url(#shade)" clip-path="url(#cl{fid})"/></g>
  <g class="eyes" style="transform-origin:130px 112px">
   <ellipse cx="98" cy="112" rx="22" ry="27" fill="#fff"/><ellipse cx="162" cy="112" rx="22" ry="27" fill="#fff"/>
   <g class="pup"><ellipse cx="98" cy="116" rx="11" ry="14" fill="{INK}"/><ellipse cx="162" cy="116" rx="11" ry="14" fill="{INK}"/>
   <circle cx="102" cy="110" r="3.5" fill="#fff"/><circle cx="166" cy="110" r="3.5" fill="#fff"/></g></g>
 </svg>{tag}{tip}</div>'''

def bunting():
    cols = [PAPER, RED, INK, PAPER, SAND, RED, PAPER, INK, RED, PAPER, SAND, INK, PAPER]
    tri = ''.join(f'<polygon points="{20+i*82},34 {94+i*82},40 {60+i*82},{130+(i%2)*14}" fill="{c}"/>' for i, c in enumerate(cols))
    return f'<svg width="1120" height="170" viewBox="0 0 1120 170"><path d="M0,30 Q560,62 1120,30" stroke="{INK}" stroke-width="4" fill="none"/>{tri}</svg>'

def sofa():
    return f'''<svg width="1000" height="330" viewBox="0 0 1000 330"><g filter="url(#cut)">
 <rect x="70" y="20" width="860" height="200" rx="60" fill="{SAND}"/>
 <rect x="70" y="20" width="860" height="200" rx="60" fill="url(#shade)"/>
 <rect x="40" y="170" width="920" height="130" rx="36" fill="#B5A487"/>
 <rect x="0" y="110" width="130" height="200" rx="50" fill="{SAND}"/><rect x="870" y="110" width="130" height="200" rx="50" fill="{SAND}"/>
 <rect x="480" y="40" width="40" height="150" rx="16" fill="#B5A487" opacity=".55"/></g></svg>'''

def bell():
    return f'''<svg width="150" height="130" viewBox="0 0 150 130"><g filter="url(#cut)">
 <rect x="10" y="100" width="130" height="24" rx="8" fill="{INK}"/>
 <path d="M22,100 Q22,30 75,30 Q128,30 128,100 Z" fill="{PAPER}"/><path d="M22,100 Q22,30 75,30 Q128,30 128,100 Z" fill="url(#shade)"/>
 <rect x="66" y="12" width="18" height="22" rx="6" fill="{INK}"/></g></svg>'''

SLOT = ['Starr-Duell', 'Zeitstrahl', 'Wissensfrage', 'Emoji-Kino', 'Höher oder tiefer', 'Kopfrechnen', 'Starr-Duell', 'Zeitstrahl', 'Wellenlänge', 'Schnapp!']
slot_items = ''.join(f'<div class="si">{g}</div>' for g in SLOT)

random.seed(5)
conf = ''.join(f'<i class="cf" style="background:{random.choice([PAPER,PAPER,RED,SAND])};width:{random.randint(14,26)}px;height:{random.randint(8,14)}px"></i>' for _ in range(56))
FIGS = [('k0', SAND, None), ('k1', NAVY, None), ('k2', MUTE, None), ('k3', BROWN, None), ('tom', INK, 'Tom'), ('lena', RED, 'Lena')]

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:{TANNE};font-family:'IBM Plex Mono';color:{INK}}}
#felt{{position:absolute;inset:0;background:url('file://{A}/felt/felt-tanne.png');background-size:cover}}
#stage{{position:absolute;inset:0;transform-origin:50% 60%}}
#rug{{position:absolute;left:40px;top:1110px;width:1000px;height:270px;border-radius:50%;background:rgba(0,0,0,.2);box-shadow:inset 0 0 0 12px rgba(243,240,232,.07)}}
#sofa{{position:absolute;left:40px;top:600px;filter:drop-shadow(10px 16px 12px rgba(0,0,0,.35))}}
.fig{{position:absolute;left:0;top:0;width:260px;height:430px;transform-origin:50% 100%;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.38))}}
.tag{{position:absolute;left:50%;bottom:-62px;width:180px;margin-left:-90px;transform:rotate(-3deg)}}
.tip{{position:absolute;left:35px;top:-200px;width:190px;opacity:0;transform-origin:50% 100%;filter:drop-shadow(6px 10px 8px rgba(0,0,0,.3))}}
.paper{{background:{PAPER};position:relative}}
.piece{{position:absolute;left:0;top:0;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.35))}}
.sm{{font:500 22px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.stamp{{position:absolute;left:0;top:0;border:12px solid {RED};color:{RED};font:700 120px/1 'Oswald';padding:12px 30px 18px;text-transform:uppercase;white-space:nowrap;mix-blend-mode:multiply;opacity:0}}
#cap{{position:absolute;left:50px;right:50px;top:1430px;text-align:center;font:700 92px/1.05 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3);z-index:20}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:#F2C14E}}
.cf{{position:absolute;left:0;top:0;display:block}}
#spot{{position:absolute;inset:0;pointer-events:none;opacity:0}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(0,0,0,.5) 100%);pointer-events:none}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none}}
#slot .win{{height:150px;overflow:hidden;position:relative;border-top:3px dashed {INK};border-bottom:3px dashed {INK};margin-top:10px}}
#strip{{position:absolute;left:0;right:0;top:0}}
.si{{height:150px;display:flex;align-items:center;justify-content:center;font:700 96px/1 'Oswald';text-transform:uppercase;white-space:nowrap}}
#word .wd{{font:700 120px/1 'Oswald';text-transform:uppercase;text-align:center}}
#ding{{position:absolute;left:0;top:0;font:700 110px/1 'Oswald';color:{RED};opacity:0;text-shadow:0 6px 0 rgba(0,0,0,.25)}}
#foot{{position:absolute;left:0;right:0;top:770px;display:flex;justify-content:center;align-items:center;gap:26px;color:{PAPER};opacity:0}}
#foot img{{width:120px;height:120px;border-radius:28px;box-shadow:0 10px 24px rgba(0,0,0,.4)}}
#foot b{{display:block;font:700 64px/1 'Oswald';text-transform:uppercase}}
#foot span{{display:block;font:500 30px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;margin-top:8px}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div id="stage">
 <div class="piece" id="bunt" style="filter:drop-shadow(0 8px 8px rgba(0,0,0,.3))">{bunting()}</div>
 <div id="sofa">{sofa()}</div>
 <div id="rug"></div>
 {''.join(figure(f, c, n) for f, c, n in FIGS)}
 <div class="piece" id="bell">{bell()}</div>
 <div id="ding">DING!</div>
 <div class="piece" id="slot" style="width:620px"><div class="paper" style="padding:20px 26px 24px"><div class="sm">Minigame wird gelost</div><div class="win"><div id="strip">{slot_items}</div></div></div>{D.teeth(620,18)}</div>
 <div class="piece" id="word" style="width:520px">{zet(520,'<div class="sm" style="text-align:center">Schnapp!</div><div class="wd" id="wd">Ball</div>', pad='20px 20px 26px')}</div>
 <div class="stamp" id="win">Lena gewinnt</div>
 <div class="piece" id="logo" style="width:700px">{D.edge(700,'top').replace('<svg','<svg style="display:none"')}<div class="paper" style="padding:40px 44px 60px"><div class="sm" style="display:flex;justify-content:space-between"><span>Nr. 0001</span><span>Jetzt live</span></div><div style="font:700 230px/1 Oswald;margin-top:24px;text-align:center">DUELL</div><div style="border-top:4px dashed {INK};margin:18px 0 22px"></div><div style="text-align:center">{D.barcode(11,580,96)}</div></div>{D.edge(700,'bottom')}</div>
 {conf}
</div>
<div id="spot"></div>
<div id="foot"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div><b>Duell App</b><span>Jetzt im App Store</span></div></div>
<div id="cap"></div>
<div id="vig"></div><div id="grain"></div>
<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,u)=>a+(b-a)*u;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const bounceOut=x=>{{const n=7.5625,d=2.75;if(x<1/d)return n*x*x;if(x<2/d)return n*(x-=1.5/d)*x+.75;if(x<2.5/d)return n*(x-=2.25/d)*x+.9375;return n*(x-=2.625/d)*x+.984375}};
function hop(t,a,d,h){{const u=seg(t,a,a+d);if(u<=0||u>=1){{const ld=seg(t,a+d,a+d+.18),sq=ld>0&&ld<1?Math.sin(ld*Math.PI)*.15:0;return [0,1+sq,1-sq]}}
  const st=u<.15?(.15-u)/.15*.18:.07;return [-4*h*u*(1-u),1-st*.6,1+st]}}
function hops(t,a,z,period,h){{if(t<a||t>=z)return [0,1,1];const k=Math.floor((t-a)/period);return hop(t,a+k*period,period*.85,h)}}
function pose(keys,t){{ // keys: [t,x,y,s]; Übergang über die folgenden 0.7 s
  let k=keys[0];for(const q of keys)if(t>=q[0])k=q;const i=keys.indexOf(k),n=keys[i+1];
  return [k[1],k[2],k[3]]}}
function tween(keys,t){{ // keys: [t0,t1,x,y,s] Zielposition, ab t0 Bewegung bis t1
  let x=keys[0][2],y=keys[0][3],s=keys[0][4];
  for(const [a,b,X,Y,S] of keys.slice(1)){{const u=eio(seg(t,a,b));x=L(x,X,u);y=L(y,Y,u);s=L(s,S,u)}}return [x,y,s]}}
function fig(id,x,yb,s,o){{const e=$(id);
  e.style.transform=`translate(${{x-130}}px,${{yb-430}}px) rotate(${{o.rot||0}}deg) scale(${{s*(o.sx||1)}},${{s*(o.sy||1)}})`;e.style.opacity=o.op===undefined?1:o.op;
  e.querySelector('.pup').style.transform=`translate(${{(o.look||0)*9}}px,${{(o.up||0)*-4}}px)`;
  e.querySelector('.eyes').style.transform=`scaleY(${{1-(o.blink||0)*.92}})`}}
const DL=[300,1250,1.3],DT=[780,1250,1.3];
const SOFA={{k0:[110,900,.62],k1:[960,900,.62],k2:[290,890,.62],k3:[790,890,.62]}};
const TEAM={{k0:[80,905,.62],k2:[240,890,.62],k3:[400,900,.62],k1:[980,900,.62]}};
const GROUP={{k0:[200,955,.72],tom:[540,940,.72],k2:[880,955,.72],lena:[200,1240,.92],k3:[540,1250,.92],k1:[880,1240,.92]}};
const LINE={{k0:[110,1250,.6],k2:[280,1250,.6],lena:[450,1250,.6],tom:[630,1250,.6],k3:[800,1250,.6],k1:[970,1250,.6]}};
const TIPS={{k0:'Lena',k1:'Tom',k2:'Lena',k3:'Lena'}};
const CAP=[[0.05,1.3,'Spielt das nicht,',''],[1.3,2.9,'wenn ihr einen ruhigen Abend wollt.','ruhigen'],
 [3.1,4.6,'Ihr sitzt zusammen.',''],[4.6,6.0,'3 bis 10 Leute.','3 bis 10'],
 [6.0,9.0,'Die App zieht zwei von euch.','zwei'],[9.0,12.0,'Dazu wird ein Minigame gelost.','Minigame'],
 [12.0,15.5,'Alle anderen tippen, wer gewinnt.','tippen,'],
 [15.5,17.3,'Das war noch nicht mal',''],[17.3,19.0,'der Fun-Part.','Fun-Part.'],
 [19.0,20.4,'Richtig heiß wird es,','heiß'],[20.4,22.2,'wenn alle auf ihre Favoriten getippt haben.','Favoriten'],
 [22.2,25.5,'Jeder feuert seinen Kandidaten an.','Kandidaten'],
 [25.5,28.0,'Richtig getippt? Punkte für dich.','Punkte'],
 [28.0,30.7,'Na, wer kennt seine Freunde am besten?','am besten?']];
let ck=-1;
function caption(t){{const k=CAP.findIndex(c=>t>=c[0]&&t<c[1]),el=$('cap');
  if(k!==ck){{ck=k;if(k<0)el.innerHTML='';else{{const hl=CAP[k][3];let txt=CAP[k][2];
    el.innerHTML=txt.split(' ').map(w=>`<span class="${{hl&&hl.split(' ').includes(w)?'hl':''}}">${{w}}</span>`).join(' ')}}}}
  if(k<0)return;const sp=el.querySelectorAll('span'),n=sp.length,span=Math.min(CAP[k][1]-CAP[k][0]-.25,n*.24);
  sp.forEach((s,i)=>{{const a=CAP[k][0]+i*span/n,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${{u<1?L(1.35,1,eo(u)):1}})`}})}}
function stamp(id,x,y,r,t0,t,z){{const e=$(id);if(t<t0||t>=z){{e.style.opacity=0;return}}const u=seg(t,t0,t0+.18);
  e.style.opacity=cl(u*1.6);e.style.transform=`translate(${{x}}px,${{y}}px) rotate(${{r}}deg) scale(${{u<1?L(2.4,1,eo(u)):1}})`}}
function shakeAt(t,a,amp){{const u=seg(t,a,a+.28);return u>0&&u<1?Math.sin(u*38)*amp*(1-u):0}}
window.setT=function(t){{
  const cold=t<2.75, rew=t>=2.75&&t<3.1;
  // Kamera
  let z=1,camX=0;
  if(t>=15.5&&t<19)z=1+.06*eio(seg(t,15.5,19));
  if(t>=19&&t<22.2)z=1.06+.04*eio(seg(t,19,22));
  if(t>=22.2&&t<25.5)z=L(1.10,1,eo(seg(t,24.3,24.8)));
  if(rew)camX=Math.sin(seg(t,2.75,3.1)*Math.PI)*-160;
  const sh=shakeAt(t,0.55,12)+shakeAt(t,23.75,14)+shakeAt(t,24.75,10)+shakeAt(t,25.55,12)+shakeAt(t,28.45,10);
  $('stage').style.transform=`translate(${{camX+sh}}px,${{sh*.5}}px) scale(${{z}})`;
  $('stage').style.filter=rew?`blur(${{Math.sin(seg(t,2.75,3.1)*Math.PI)*10}}px)`:'none';
  // Spot
  let spotO=0,sx=540,sy=1050,rx=420,ry=520;
  if(t>=6&&t<8.6){{spotO=.8*eo(seg(t,6,6.4));const u=seg(t,6.2,7.8);const path=[[200,1000],[880,1000],[540,800],[200,1100],[540,950]];
    const f=u*(path.length-1),i=Math.min(path.length-2,Math.floor(f)),v=eio(f-i);sx=L(path[i][0],path[i+1][0],v);sy=L(path[i][1],path[i+1][1],v);rx=300;ry=420;
    if(t>=7.8){{sx=540;sy=1050;rx=L(300,520,eo(seg(t,7.8,8.4)));ry=L(420,560,eo(seg(t,7.8,8.4)))}}
    spotO*=1-seg(t,8.2,8.6)}}
  if(t>=19&&t<25.6){{spotO=.75*eo(seg(t,19,19.6))*(1-seg(t,25.3,25.6));sx=540;sy=1040;rx=560;ry=560}}
  $('spot').style.opacity=spotO;$('spot').style.background=`radial-gradient(ellipse ${{rx}}px ${{ry}}px at ${{sx}}px ${{sy}}px,rgba(0,0,0,0) 0%,rgba(0,0,0,.7) 100%)`;
  // Figuren
  const ids=['k0','k1','k2','k3','tom','lena'];
  ids.forEach((id,idx)=>{{let x,y,s,o={{}};const duo=id==='lena'||id==='tom';
    if(cold){{[x,y,s]=duo?(id==='lena'?DL:DT):SOFA[id]}}
    else if(t<28){{
      const g=GROUP[id];const end1=duo?(id==='lena'?DL:DT):SOFA[id];
      let p=[g[0],g[1],g[2]];
      if(t>=8.2){{const u=eio(seg(t,8.2,8.9));p=[L(g[0],end1[0],u),L(g[1],end1[1],u),L(g[2],end1[2],u)]}}
      if(!duo&&t>=19){{const tm=TEAM[id],u=eio(seg(t,19.2,20.0));p=[L(p[0],tm[0],u),L(p[1],tm[1],u),L(p[2],tm[2],u)]}}
      [x,y,s]=p;
    }} else {{const from=duo?(id==='lena'?DL:DT):TEAM[id],ln=LINE[id],u=eio(seg(t,28,28.8));x=L(from[0],ln[0],u);y=L(from[1],ln[1],u);s=L(from[2],ln[2],u)}}
    // Blickrichtung
    let look=Math.sin(t*1.7+idx)*.5;
    if(t>=6&&t<8.2)look=Math.sin(t*5+idx)*.8;
    if(t>=8.2&&t<28&&!duo)look=x<540?.6:-.6;
    if(duo&&t>=9&&t<28)look=id==='lena'?1:-1;
    if(t>=15.5&&t<19&&!duo)look=0;
    // Wippen und Jubeln
    let hy=0,hsx=1,hsy=1;
    const bob=Math.sin(t*4+idx*1.7)*3;
    if(t>=3&&t<6&&!duo){{[hy,hsx,hsy]=hops(t,3.2+idx*.1,5.8,.62,30)}}
    if(duo&&t>=8.2&&t<8.95){{[hy,hsx,hsy]=hop(t,8.2,.7,120)}}
    if(!duo&&t>=22.4&&t<25.4){{const hgt=(TIPS[id]==='Lena'&&t>23.8)?90:45;[hy,hsx,hsy]=hops(t,22.4+idx*.06,25.4,.42,hgt)}}
    if(!duo&&t>=25.6&&t<28&&TIPS[id]==='Lena'){{[hy,hsx,hsy]=hops(t,25.6+idx*.07,28,.42,80)}}
    if(cold&&!duo){{[hy,hsx,hsy]=hops(t,.6+idx*.08,2.7,.42,60)}}
    // Duo-Aktionen: Kalteinstieg-Sturz, Schnapp-Hechtsprung, Sieg
    let rot=0,blink=0,dx=0,dy=0,sc=1;
    if(id==='tom'&&cold){{const f=bounceOut(seg(t,.15,.6));rot=f*78;dx=-f*190;dy=f*40;sc=1-f*.12;blink=t>=.15?1:0}}
    if(id==='lena'&&cold){{[hy,hsx,hsy]=hops(t,.55,2.75,.42,140);look=0;o.up=1}}
    if(t>=23.55&&t<24.6&&duo){{const u=eo(seg(t,23.55,23.75)),v=eio(seg(t,24.0,24.4));const lean=(id==='lena'?1:-1);
      const late=id==='tom'?eo(seg(t,23.62,23.85)):u;rot=lean*16*late*(1-v);dx=lean*70*late*(1-v);}}
    if(id==='tom'&&t>=24.4&&t<28){{const f=bounceOut(seg(t,24.4,24.85));rot=f*78;dx=-f*190;dy=f*40;sc=1-f*.12;blink=1}}
    if(id==='lena'&&t>=24.4&&t<28){{[hy,hsx,hsy]=hops(t,24.45,28,.44,120);o.up=1;look=0}}
    if(id==='tom'&&t>=28)blink=0;
    // Blinzeln ab und zu
    if(!blink&&Math.abs(((t+idx*.83)%3.1)-1.5)<.05)blink=1;
    fig(id,x+dx,y+bob*(duo?0:1)+hy+dy,s*sc,{{sx:hsx,sy:hsy,look,rot,blink,up:o.up||0}});
    // Tippscheine der Zuschauer
    if(!duo){{const tp=$('tip_'+id),tt=tp.querySelector('.tt');const a=12.2+idx*.18;const u=back(seg(t,a,a+.35));
      let op=(t>=a&&t<28)?1:0,ts=L(.3,1,u),tr=Math.sin(t*3+idx)*4,tY=0;
      tt.textContent=TIPS[id];tt.style.color=TIPS[id]==='Lena'?'{RED}':'{INK}';
      if(t>=25.8&&TIPS[id]==='Lena'){{tt.textContent='+4 Pkt.';tt.style.fontSize='44px';const v=back(seg(t,25.8,26.1));ts=L(.6,1.15,v);tY=-30*v}}
      else tt.style.fontSize='54px';
      if(t>=25.6&&TIPS[id]==='Tom'){{const v=seg(t,25.6,26.1);ts=L(1,.2,eio(v));tr+=v*260;op=1-v}}
      tp.style.opacity=op;tp.style.transform=`translateY(${{tY}}px) rotate(${{tr}}deg) scale(${{ts}})`}}
  }});
  // Slot
  const slot=$('slot');const so=t>=9&&t<12.3;const su=back(seg(t,9,9.4));
  slot.style.opacity=so?1-seg(t,12,12.3):0;slot.style.transform=`translate(230px,${{L(-400,240,su)}}px) rotate(${{L(-10,-1.5,su)}}deg)`;
  const n={len(SLOT)};const pos=eo(seg(t,9.3,11.3))*(n-1);$('strip').style.transform=`translateY(${{-pos*150}}px)`;
  $('strip').lastElementChild.style.color=t>=11.3?'{RED}':'{INK}';
  // Schnapp-Wörter und Klingel
  const wo=t>=22.2&&t<24.3;const wu=back(seg(t,22.2,22.55));const word=$('word');
  word.style.opacity=wo?1-seg(t,24.0,24.3):0;word.style.transform=`translate(280px,${{L(-400,260,wu)}}px) rotate(-2deg)`;
  const wd=$('wd');const words=[[22.2,'Ball'],[22.75,'Hund'],[23.25,'Lampe'],[23.55,'Schnapp!']];let cw='Ball';words.forEach(([a,w])=>{{if(t>=a)cw=w}});
  wd.textContent=cw;wd.style.color=cw==='Schnapp!'?'{RED}':'{INK}';wd.style.transform=`scale(${{cw==='Schnapp!'?L(1.4,1,eo(seg(t,23.55,23.7))):1}})`;
  const bo=t>=22.2&&t<25.6;const bu=back(seg(t,22.3,22.7));const bl=$('bell');bl.style.opacity=bo?1-seg(t,25.3,25.6):0;
  const ring=t>=23.75&&t<24.2?Math.sin((t-23.75)*80)*8*(1-seg(t,23.75,24.2)):0;
  bl.style.transform=`translate(465px,${{L(1500,1120,bu)}}px) rotate(${{ring}}deg)`;
  const di=$('ding');const du=seg(t,23.75,23.9);di.style.opacity=t>=23.75&&t<24.6?1-seg(t,24.3,24.6):0;di.style.transform=`translate(400px,${{980-40*eo(du)}}px) scale(${{L(.4,1,back(du))}}) rotate(-6deg)`;
  // Stempel
  if(cold)stamp('win',150,330,-7,.55,t,2.75);else stamp('win',150,330,-7,25.55,t,28);
  // Logo und Footer
  const lu=back(seg(t,28.2,28.8));$('logo').style.opacity=t>=28.2&&t<30.7?1:0;$('logo').style.transform=`translate(190px,${{L(-900,170,lu)}}px) rotate(-2.4deg)`;
  const fu=eo(seg(t,28.9,29.3));$('foot').style.opacity=t>=28.9&&t<30.7?fu:0;$('foot').style.transform=`translateY(${{L(40,0,fu)}}px)`;
  const leave=seg(t,30.7,31);['logo','sofa'].forEach(i=>{{}});
  // Konfetti
  const bursts=[.55,25.55,28.4];document.querySelectorAll('.cf').forEach((c,i)=>{{const r1=(i*97%100)/100,r2=(i*61%100)/100,r3=(i*37%100)/100;
    const b=bursts.find(a=>t>=a&&t<a+2.2);if(b===undefined||rew){{c.style.opacity=0;return}}const u=(t-b)/2.2;c.style.opacity=1;
    c.style.transform=`translate(${{r1*1080+Math.sin(t*3+i)*30}}px,${{L(-60-r2*400,1750+r3*300,u)}}px) rotate(${{t*220*(r3-.5)+i*40}}deg)`}});
  $('bunt').style.transform=`translate(-20px,40px) rotate(${{Math.sin(t*2)*.6}}deg)`;
  // Übergang zurück an den Anfang
  $('stage').style.opacity=t>=30.75?L(1,.0,seg(t,30.75,31)):1;
  caption(t);
}};
setT(0);
</script></body></html>"""

CUTS = [0, 3.1, 6.0, 9.0, 12.0, 15.5, 19.0, 22.2, 25.5, 28.0, DUR]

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
                await pg.screenshot(path=f'{OUT}/f_{t:05.2f}.jpg', type='jpeg', quality=85)
        else:
            only = [int(x) for x in args] if args else list(range(len(CUTS) - 1))
            for k in range(len(CUTS) - 1):
                if k not in only: continue
                a, z = CUTS[k], CUTS[k + 1]; out = f'{OUT}/s{k:02d}.mp4'; tmp = out[:-4] + '.part.mp4'
                ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
                for f in range(round((z - a) * FPS)):
                    await pg.evaluate(f'setT({a + f / FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close(); assert ff.wait() == 0; os.replace(tmp, out); print('Szene', k, flush=True)
            open(f'{OUT}/list.txt', 'w').write(''.join(f"file 's{k:02d}.mp4'\n" for k in range(len(CUTS) - 1)))
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/video.mp4'], check=True)
        print('Fehler:', errs); await b.close()

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], [float(x) for x in sys.argv[2:]]))
