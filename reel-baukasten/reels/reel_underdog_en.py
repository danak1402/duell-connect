"""Reel EN „Underdog“ (play.duell) – Papier auf Filz.
python3 reel40.py frames t1 t2 ...   |   python3 reel40.py render [szenen...]"""
import asyncio, sys, os, subprocess, json
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright

W, H, FPS = 1080, 1920, 30
A = '/home/claude/duell-connect/assets'
OUT = '/home/claude/work/reel40'; os.makedirs(OUT, exist_ok=True)
INK, PAPER, RED, MUTE, SAND, NAVY, BROWN, GOLD = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D', '#C4B498', '#1C2638', '#7A5C3E', '#F2C14E'
TL = json.load(open(f'{OUT}/timeline.json'))
WORDS = [(w['text'], w['t']) for w in TL['words']]
def Wt(txt, n=0): return [t for w, t in WORDS if w == txt][n]
R = dict(lose=Wt('lose'), still=Wt('still'), win=Wt('win.'), friend=Wt('friend'), dead=Wt('dead'), last=Wt('last.'), here=Wt("Here's"), fifteen=Wt('fifteen'),
         the1=Wt('The'), two=Wt('two'), minigame=Wt('minigame.'), everyone=Wt('Everyone'), picks2=Wt('picks', 1), win2=Wt('win.', 1), trick=Wt('trick'), andthat=Wt('And', 1),
         you=Wt('You'), cleans=Wt('cleans'), nope=Wt('Nope.'), five=Wt('five'), only=Wt('only'), twelve=Wt('twelve.'), not_=Wt('Not'), rules=Wt('rules.'),
         worse=Wt('worse.'), and4=Wt('And', 2), every=Wt('Every'), one=Wt('one', 1), shot=Wt('shot'), get=Wt('Get'), wrong=Wt('wrong,'), never=Wt('never'), forget=Wt('forget'),
         send=Wt('Send'), group=Wt('group'), exposed=Wt('exposed.'))
DUR = round(TL['words'][-1]['e'] + 2.4, 2); R['END'] = DUR
CUTS = [0, R['here'] - .1, R['the1'] - .1, R['you'] - .1, R['not_'] - .1, R['every'] - .1, R['send'] - .1, DUR]
# Untertitel
HL = {'lose', 'win.', 'last.', 'fifteen', 'two', 'minigame.', 'picks', 'trick', 'Nope.', 'five', 'only', 'twelve.', 'rules.', 'worse.', 'shot', 'wrong,', 'forget', 'chat.', 'exposed.'}
GROUPS, n = [], 0
for k, (w, t) in enumerate(WORDS):
    n += 1; nxt = WORDS[k + 1] if k + 1 < len(WORDS) else None
    if nxt is None or (w[-1] in '.,:?!' and n >= 2) or n >= 3 or (nxt[1] - t > .8): GROUPS.append(n); n = 0
CAPS, i = [], 0
for n in GROUPS:
    ws = WORDS[i:i + n]; i += n; CAPS.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS[k + 1]['w'][0][1] - .07) if k + 1 < len(CAPS) else DUR - .3, c['w'][-1][1] + 1.2)

BODY = 'M95,180 C95,240 40,300 34,392 Q34,416 60,416 L200,416 Q226,416 226,392 C220,300 165,240 165,180 Z'
HEAD = 'M130,25 a85,85 0 1,1 -0.1,0 Z'
def figure(fid, band):
    return f'''<div class="fig" id="{fid}"><svg viewBox="0 0 260 430" width="260" height="430" style="overflow:visible">
  <defs><clipPath id="cl{fid}"><path d="{HEAD}"/><path d="{BODY}"/></clipPath></defs>
  <g filter="url(#cut)"><path d="{HEAD}" fill="{PAPER}"/><path d="{BODY}" fill="{PAPER}"/>
   <rect x="0" y="300" width="260" height="56" fill="{band}" clip-path="url(#cl{fid})"/>
   <rect x="0" y="0" width="260" height="430" fill="url(#shade)" clip-path="url(#cl{fid})"/></g>
  <g class="eyes" style="transform-origin:130px 112px">
   <ellipse cx="98" cy="112" rx="22" ry="27" fill="#fff"/><ellipse cx="162" cy="112" rx="22" ry="27" fill="#fff"/>
   <g class="pup"><ellipse cx="98" cy="116" rx="11" ry="14" fill="{INK}"/><ellipse cx="162" cy="116" rx="11" ry="14" fill="{INK}"/>
   <circle cx="102" cy="110" r="3.5" fill="#fff"/><circle cx="166" cy="110" r="3.5" fill="#fff"/></g></g>
  <path class="brow" d="M70,78 L124,92 M190,78 L136,92" stroke="{INK}" stroke-width="10" stroke-linecap="round" style="opacity:0"/>
 </svg></div>'''
def zet(i, w, inner, pad='18px 30px 24px'):
    return f'<div class="piece" id="{i}" style="width:{w}px">{D.edge(w,"top")}<div class="paper" style="padding:{pad}">{inner}</div>{D.edge(w,"bottom")}</div>'
def bon(i, w, inner, pad='26px 34px 22px'):
    return f'<div class="piece" id="{i}" style="width:{w}px"><div class="paper" style="padding:{pad}">{inner}</div>{D.edge(w,"bottom")}</div>'
def stamp(i, txt, fs, col=RED):
    return f'<div class="piece" id="{i}" style="filter:none"><div style="border:10px solid {col};border-radius:18px;padding:8px 30px;font:700 {fs}px/1.15 Oswald;text-transform:uppercase;color:{col};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'


HTML_HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#1F4D3A;font-family:'IBM Plex Mono';color:{INK}}}
#felt{{position:absolute;inset:0;background:url('file://{A}/felt/felt-tanne.png');background-size:cover}}
.safe{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;transform:translate(116px,207px) scale(.72)}}
#stage{{position:absolute;inset:0}}
.paper{{background:{PAPER};position:relative}}
.piece{{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.3))}}
.sm{{font:500 22px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.fig{{position:absolute;left:0;top:0;width:260px;height:430px;transform-origin:50% 100%;opacity:0;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.32))}}
.cf{{position:absolute;left:0;top:0;opacity:0;z-index:30}}
#dim{{position:absolute;left:-400px;top:-600px;width:1900px;height:3100px;background:rgba(0,0,0,.6);opacity:0;z-index:11}}
#flash{{position:absolute;left:-400px;top:-600px;width:1900px;height:3100px;background:{RED};opacity:0;z-index:12;mix-blend-mode:multiply}}
#cap{{position:absolute;left:30px;right:30px;top:1545px;text-align:center;font:700 104px/1.2 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3);z-index:40}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:{GOLD}}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:50}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
"""

JS_HELP = '<script>\nconst $=id=>document.getElementById(id);\nconst cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,u)=>a+(b-a)*u;\nconst eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;\nconst back=x=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};\nconst R=__R__,CAP=__CAP__,CUTS=__CUTS__;\nconst RNG=i=>{let x=Math.sin(i*91.7)*43758.5;return x-Math.floor(x)};\nlet t_=0,ck=-1;\nfunction caption(t){const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$(\'cap\');\n  if(k!==ck){ck=k;el.innerHTML=k<0?\'\':CAP[k].w.map(w=>`<span class="${w[2]?\'hl\':\'\'}">${w[0]}</span>`).join(\' \')}\n  if(k<0)return;el.querySelectorAll(\'span\').forEach((s,i)=>{const a=CAP[k].w[i][1]-.04,u=sg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${u<1?L(1.35,1,eo(u)):1})`})}\nfunction shk(t,a,amp){const u=sg(t,a,a+.4);return u>0&&u<1?Math.sin(u*34)*amp*.65*(1-u):0}\n// Stück zeigen: a..z, Einflug von oben (from) oder Pop, Ausflug in den letzten .18 s\nfunction pc(id,a,z,x,y,r,o={}){const el=$(id);el.style.zIndex=o.z||8;if(t_<a||t_>=z){el.style.opacity=0;return false}\n  const u=o.instant?1:back(sg(t_,a,a+(o.d||.45)));el.style.opacity=o.op===undefined?1:o.op;\n  let dx=0,dy=0,sc=o.sc||1;\n  if(o.pop)sc*=L(o.pop===true?.2:o.pop,1,u);else if(o.fromX!==undefined)dx=L(o.fromX,0,u);else if(o.from!==\'none\')dy=L(o.from||-700,0,u);\n  if(o.out){const v=eio(sg(t_,z-.3,z));if(o.out===\'left\')dx-=v*1300;else if(o.out===\'up\')dy-=v*1500;else if(o.out===\'down\')dy+=v*1500;else{sc*=1-v;el.style.opacity=1-v}}\n  el.style.transform=`translate(${x+dx}px,${y+dy}px) rotate(${r}deg) scale(${sc})`;return true}\nfunction fig(id,x,yb,s,o={}){const el=$(id);if(s<=0){el.style.opacity=0;return}el.style.opacity=o.op===undefined?1:o.op;el.style.zIndex=o.z||7;\n  el.style.transform=`translate(${x-130}px,${yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${s*(o.sx||1)},${s*(o.sy||1)})`;\n  el.querySelector(\'.pup\').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;\n  el.querySelector(\'.eyes\').style.transform=`scaleY(${1-(o.blink||0)*.92})`;el.querySelector(\'.brow\').style.opacity=o.brow||0}\nfunction hop(t,a,d,h){const u=sg(t,a,a+d);if(u<=0||u>=1){const ld=sg(t,a+d,a+d+.18),sq=ld>0&&ld<1?Math.sin(ld*Math.PI)*.15:0;return [0,1+sq,1-sq]}\n  const st=u<.15?(.15-u)/.15*.18:.07;return [-4*h*u*(1-u),1-st*.6,1+st]}\nfunction confetti(t,a,cx,cy,sp){document.querySelectorAll(\'.cf\').forEach((e,i)=>{const u=t-a;if(u<0||u>2.2){e.style.opacity=0;return}\n  const ang=RNG(i)*Math.PI*2,v=sp*(.5+RNG(i+9)),x=cx+Math.cos(ang)*v*u,y=cy+Math.sin(ang)*v*u*.8+700*u*u;e.style.opacity=u>1.8?(2.2-u)/.4:1;\n  e.style.transform=`translate(${x}px,${y}px) rotate(${u*600*(RNG(i+3)-.5)}deg)`})}\n'


# ---------- Elemente Reel EN „Underdog“ ----------
def crown(i): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 8px 6px rgba(0,0,0,.35));font-size:110px;line-height:1">👑</div>'
def badge(i, txt, col=INK): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 6px 5px rgba(0,0,0,.3))"><div style="background:{PAPER};border:5px solid {col};border-radius:14px;padding:4px 16px;font:700 44px/1.2 Oswald;text-transform:uppercase;color:{col};white-space:nowrap">{txt}</div></div>'
def emo(i, e): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 6px 5px rgba(0,0,0,.3));font-size:96px;line-height:1">{e}</div>'
def block(i, n, w, h): return f'''<div class="piece" id="{i}" style="width:{w}px;height:{h}px"><div class="paper" style="height:100%;text-align:center;border-radius:6px 6px 0 0">
 <div style="font:700 {min(140, int(h*.72))}px/1.05 Oswald;color:{RED if n == 1 else INK};padding-top:8px">{n}</div></div></div>'''
WATCH = f'''<div class="piece" id="sw" style="width:440px;height:520px"><svg width="440" height="520" viewBox="0 0 440 520"><g filter="url(#cut)">
 <rect x="190" y="0" width="60" height="50" rx="8" fill="{PAPER}"/><rect x="170" y="40" width="100" height="26" rx="8" fill="{RED}"/>
 <circle cx="220" cy="300" r="210" fill="{PAPER}"/><circle cx="220" cy="300" r="180" fill="none" stroke="#d3ccbe" stroke-width="26"/>
 <circle id="swr" cx="220" cy="300" r="180" fill="none" stroke="{RED}" stroke-width="26" stroke-dasharray="1131" stroke-dashoffset="0" transform="rotate(-90 220 300)"/>
 <line id="swh" x1="220" y1="300" x2="220" y2="160" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><circle cx="220" cy="300" r="16" fill="{INK}"/></g>
 <text x="220" y="390" text-anchor="middle" style="font:700 90px Oswald;fill:{INK}">15 SEC</text></svg></div>'''
GAME = bon('gm', 640, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell</span><span>Round 4</span></div>
 <div class="sm" style="text-align:center;margin-top:12px;color:{RED}">Minigame</div>
 <div style="font:700 100px/1.2 Oswald;text-transform:uppercase;text-align:center">Emoji Movies</div>''')
PICKS = [('Emma', 'Jake'), ('Mia', 'Tyler'), ('Chris', 'Jake')]
SLIPS = ''.join(f'''<div class="piece" id="tp{k}" style="width:190px"><div class="paper" style="padding:10px 8px 14px;text-align:center"><div class="sm" style="font-size:16px">{a} picks</div>
 <div style="font:700 58px/1.2 Oswald;text-transform:uppercase;color:{RED if b == 'Tyler' else INK}">{b}</div></div>{D.teeth(190, 14)}</div>''' for k, (a, b) in enumerate(PICKS))
CHIPS = ''.join(f'<div class="piece chip" id="c{s}{k}" style="filter:none;width:200px;height:40px"><div style="width:200px;height:40px;border-radius:50%;background:{RED if s == "b" else MUTE};border:5px solid {PAPER};box-shadow:0 6px 0 rgba(0,0,0,.35)"></div></div>' for s in 'ab' for k in range(14))
LABELS = zet('la', 300, f'<div style="text-align:center;font:700 52px/1.15 Oswald;text-transform:uppercase">Winner</div>') + zet('lb', 380, f'<div style="text-align:center;font:700 52px/1.15 Oswald;text-transform:uppercase;color:{RED}">Only right<br>pick</div>')
CNT = f'<div class="piece" id="na" style="filter:none;font:700 120px/1 Oswald;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35)">5</div><div class="piece" id="nb" style="filter:none;font:700 120px/1 Oswald;color:{GOLD};text-shadow:0 6px 0 rgba(0,0,0,.35)">12</div>'
RULES = zet('rl', 820, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell App</span><span>How to play</span></div>
 <div style="font:700 84px/1.2 Oswald;text-transform:uppercase;margin:10px 0 6px">The rules</div>
 <div style="font:700 50px/1.2 Oswald;text-transform:uppercase;color:{MUTE};margin-bottom:14px">The bonus pool</div>
 <div style="font:500 36px/1.55 'IBM Plex Mono'"><span class="mk" id="mk1">Every round, 12 points go into the bonus pool.</span> Everyone who picked right shares them: the fewer who got it right, the more each one gets.
 <span class="mk" id="mk2">The duel winner gets 5 points.</span></div>''', '22px 40px 30px')
END2 = zet('end', 700, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">The new game</div>
 <div style="font:700 170px/1.1 Oswald;text-transform:uppercase">Du<span style="color:{RED}">ell</span></div>
 <div style="font:700 54px/1.2 Oswald;text-transform:uppercase">Two get drawn.<br>Everyone picks.</div>{D.barcode(13, 560, 56)}</div>''')
APP = f'''<div class="piece" id="app" style="filter:none;width:700px;display:flex;align-items:center;gap:24px;justify-content:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:130px;height:130px;border-radius:30px;box-shadow:0 12px 20px rgba(0,0,0,.4)">
 <div style="color:{PAPER};text-shadow:0 4px 0 rgba(0,0,0,.35)"><div style="font:700 70px/1.15 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:6px">Link in bio</div></div></div>'''
CONF = ''.join(f'<i class="cf" style="background:{c};width:{14+k%3*6}px;height:{8+k%2*6}px"></i>' for k, c in enumerate([PAPER, RED, SAND, PAPER, RED, GOLD] * 9))
EXTRA_CSS = f""".mk{{background-image:linear-gradient({GOLD},{GOLD});background-repeat:no-repeat;background-size:0% 100%;background-position:0 0;padding:0 4px}}
</style>"""
BODY_HTML = f"""<div class="safe"><div id="stage">
 {block('p2', 2, 250, 230)}{block('p1', 1, 280, 330)}{block('p3', 3, 250, 150)}
 {figure('jake', INK)}{figure('mia', RED)}{figure('emma', BROWN)}{figure('tyler', NAVY)}{figure('chris', SAND)}{crown('crn')}
 {badge('bj','3 wins')}{badge('bm','0 wins', RED)}{badge('be','1 win')}{stamp('last','Dead last',90)}
 {WATCH}{stamp('vs','VS',110)}{GAME}{SLIPS}{CHIPS}{LABELS}{CNT}{stamp('nope','Nope',130)}{RULES}{stamp('rst','From the rules',64)}
 {stamp('shot','1 shot',100)}{stamp('wrg','Wrong',80)}{emo('e1','🫵')}{emo('e2','😂')}{emo('e3','😂')}{END2}{APP}{CONF}
 <div id="dim"></div><div id="flash"></div></div>
 <div id="cap"></div>
</div><div id="grain"></div>
"""
SCENE_JS = r"""
const CAM=[[-1,540,760,1.25],[R.andthat-.1,540,760,1.2],[R.andthat+.5,540,430,1.5],[R.trick+.5,540,430,1.5],[R.you-.1,540,720,1.2],
 [R.and4-.15,540,720,1.2],[R.and4+.35,540,640,1.3],[R.every-.15,540,640,1.3],[R.every,540,720,1.2],
 [R.never-.3,540,720,1.2],[R.never+.3,640,800,1.35],[R.send-.15,640,800,1.35],[R.send,540,720,1.2]];
function cam(t){let k=0;CAM.forEach((c,i)=>{if(t>=c[0])k=i});const a=CAM[k],b=CAM[Math.min(k+1,CAM.length-1)];const u=b===a?1:eio(sg(t,a[0],b[0]));
  return [L(a[1],b[1],u),L(a[2],b[2],u),L(a[3],b[3],u)]}
function arc(t,a,d,x0,y0,x1,y1,h){const u=eio(sg(t,a,a+d));return [L(x0,x1,u),L(y0,y1,u)-Math.sin(u*Math.PI)*h,u]}
window.setT=function(t){t_=t;
  let wx=0,bl=0;CUTS.slice(1,-1).forEach(c=>{if(t>=c-.18&&t<c){const v=eio(sg(t,c-.18,c));wx=-v*240;bl=v*9}else if(t>=c&&t<c+.3){const v=1-eo(sg(t,c,c+.3));wx=v*240;bl=v*9}});
  const sh=shk(t,.02,8)+shk(t,R.still+.5,10)+shk(t,R.dead+.3,14)+shk(t,R.nope,14)+shk(t,R.twelve,10)+shk(t,R.rules,8)+shk(t,R.worse,14)+shk(t,R.wrong,12);
  const cm=cam(t);const st=$('stage');st.style.transformOrigin='0 0';st.style.transform=`translate(${540-cm[0]*cm[2]+sh+wx}px,${960-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;st.style.filter=bl>.5?`blur(${bl}px)`:'none';
  ['jake','mia','emma','tyler','chris'].forEach(f=>$(f).style.opacity=0);['bj','bm','be','crn'].forEach(f=>$(f).style.opacity=0);
  // 1 Podest: Jake oben mit 3 Siegen, Mia unten mit 0. Bei "still win" tauschen sie, bei "dead last" fällt Jake runter
  if(t<CUTS[1]){pc('p2',-1,CUTS[1],170,920,0,{instant:true,from:'none',z:5});pc('p1',-1,CUTS[1],400,820,0,{instant:true,from:'none',z:5});pc('p3',-1,CUTS[1],660,1000,0,{instant:true,from:'none',z:5});
    // Jake
    let jx=540,jy=820,jo={look:1,up:1};
    if(t<R.still){[jo.hy,jo.sx,jo.sy]=hop(t,-.1,.4,70)}
    if(t>=R.still){const a=arc(t,R.still,.7,540,820,785,1000,120);jx=a[0];jy=a[1];jo={look:-1,up:0}}
    if(t>=R.dead){const u=eo(sg(t,R.dead,R.dead+.5));jx=L(785,905,u);jy=L(1000,1150,u*u);jo.rot=L(0,22,u);jo.blink=.5}
    fig('jake',jx,jy,.9,jo);pc('bj',-1,CUTS[1],jx-90,jy-387-90,-3,{instant:true,from:'none',z:9});
    // Mia
    let mx=785,my=1000,mo={look:-1,up:0,blink:t>=R.lose&&t<R.still?.35:0};
    if(t>=R.still){const a=arc(t,R.still,.7,785,1000,540,820,160);mx=a[0];my=a[1];mo={look:1,up:1};if(a[2]>=1){const h=hop(t,R.win+.2,.4,50);mo.hy=h[0];mo.sx=h[1];mo.sy=h[2]}}
    fig('mia',mx,my,.9,mo);const bmu=t>=R.lose&&t<R.still?1+.15*Math.sin(sg(t,R.lose,R.lose+.4)*Math.PI):1;
    pc('bm',-1,CUTS[1],mx-90,my-387-90+(mo.hy||0),3,{instant:true,from:'none',z:9,sc:bmu});
    if(t>=R.win){const u=back(sg(t,R.win,R.win+.45));pc('crn',R.win,CUTS[1],mx-55,L(200,my-387-200,u)+(mo.hy||0),-8,{instant:true,from:'none',z:10})}
    // Emma
    fig('emma',285,920,.9,{look:1,up:0});pc('be',-1,CUTS[1],285-80,920-387-90,2,{instant:true,from:'none',z:9});
    pc('last',R.dead+.35,CUTS[1],10,205,-6,{pop:1.6,z:10,d:.35,sc:.85})}
  else{['p1','p2','p3','last'].forEach(i=>$(i).style.opacity=0)}
  if(t>=R.still+.6&&t<R.still+2.6)confetti(t,R.still+.6,540,500,700);
  // 2 Stoppuhr
  if(pc('sw',CUTS[1],CUTS[2],320,280,0,{pop:.5,z:9})){const u=sg(t,R.fifteen,CUTS[2]);$('swr').setAttribute('stroke-dashoffset',1131*u);const a=u*Math.PI*2;
    $('swh').setAttribute('x2',220+Math.sin(a)*140);$('swh').setAttribute('y2',300-Math.cos(a)*140)}
  // 3 Zwei werden gezogen, alle anderen tippen
  if(t>=CUTS[2]&&t<CUTS[3]){const pull=eio(sg(t,R.two,R.two+.6));
    const row=[['emma',170],['jake',355],['mia',540],['tyler',725],['chris',910]];
    const tgt={emma:[300,600,.55],mia:[540,600,.55],chris:[780,600,.55],jake:[330,1185,.9],tyler:[750,1185,.9]};
    row.forEach((r,k)=>{const a=CUTS[2]+k*.08;if(t<a)return;const g=tgt[r[0]];const o={look:r[0]==='jake'?1:(r[0]==='tyler'?-1:0),up:0};
      const h=hop(t,a,.3,30);o.hy=h[0];o.sx=h[1];o.sy=h[2];
      if(['emma','mia','chris'].includes(r[0])&&t>=R.everyone){const k2=['emma','mia','chris'].indexOf(r[0]);const h2=hop(t,R.everyone-.1+k2*.17,.35,40);o.hy=h2[0];o.up=1}
      const dimmed=t>=R.andthat&&r[0]!=='mia';const gone=t>=R.andthat&&['jake','tyler'].includes(r[0]);if(gone&&t>=R.andthat+.35)return;fig(r[0],L(r[1],g[0],pull),L(1100,g[1],pull),L(.7,g[2],pull),Object.assign(o,{op:gone?L(.4,0,sg(t,R.andthat,R.andthat+.35)):(dimmed?.4:1),z:['jake','tyler'].includes(r[0])?8:6}))});
    pc('vs',R.two+.5,R.andthat+.3,455,960,-5,{pop:1.6,z:9,d:.35,out:true});
    pc('gm',R.minigame-.15,R.everyone-.1,220,70,-1,{from:-900,z:9,out:'up'});
    [[300,'emma'],[540,'mia'],[780,'chris']].forEach((p,k)=>{const on=pc('tp'+k,R.everyone-.1+k*.17,CUTS[3],p[0]-95,185,[-4,3,-3][k],{from:-600,z:9});
      if(on&&t>=R.andthat&&k!==1)$('tp'+k).style.opacity=L(1,.35,sg(t,R.andthat,R.andthat+.3))})}
  else{['vs','gm','tp0','tp1','tp2'].forEach(i=>$(i).style.opacity=0)}
  // 4 Punkte-Stapel
  if(t>=CUTS[3]&&t<CUTS[4]){pc('la',CUTS[3],CUTS[4],150,945,-1,{from:600,z:8});pc('lb',CUTS[3]+.1,CUTS[4],590,945,1,{from:600,z:8});
    let na=0;if(t<R.nope){na=Math.floor(14*eo(sg(t,R.cleans-.1,R.cleans+.6)))}else if(t<R.five){na=0}else na=Math.min(5,Math.floor((t-R.five+.05)/.12)+1);
    const nb=t<R.twelve-.2?0:Math.min(12,Math.floor((t-R.twelve+.2)/.07)+1);
    for(let k=0;k<14;k++){const ea=$('ca'+k),eb=$('cb'+k);
      if(t>=R.nope&&t<R.nope+.7&&k<14){const u=sg(t,R.nope,R.nope+.7);ea.style.opacity=1-u;ea.style.zIndex=7;ea.style.transform=`translate(${200+(k%2?1:-1)*u*(80+k*12)}px,${900-k*36+u*u*500}px) rotate(${(k%2?1:-1)*u*70}deg)`}
      else{ea.style.opacity=k<na?1:0;ea.style.zIndex=7;ea.style.transform=`translate(200px,${900-k*36}px)`}
      eb.style.opacity=k<nb?1:0;eb.style.zIndex=7;eb.style.transform=`translate(680px,${900-k*36}px)`}
    if(t>=R.five){$('na').textContent=na;pc('na',R.five,CUTS[4],265,900-na*36-150,0,{instant:true,from:'none',z:9})}else $('na').style.opacity=0;
    if(t>=R.twelve-.2){$('nb').textContent=nb;pc('nb',R.twelve-.2,CUTS[4],715,900-nb*36-150,0,{instant:true,from:'none',z:9})}else $('nb').style.opacity=0}
  else{['la','lb','na','nb'].forEach(i=>$(i).style.opacity=0);for(let k=0;k<14;k++){$('ca'+k).style.opacity=0;$('cb'+k).style.opacity=0}}
  pc('nope',R.nope,R.five-.1,280,330,-10,{pop:1.8,z:10,d:.35,out:true});
  if(t>=R.twelve+.6&&t<R.twelve+2.6)confetti(t,R.twelve+.6,780,500,650);
  // 5 Regeln und "it gets worse"
  if(pc('rl',CUTS[4],CUTS[5],130,230,-1,{from:-1100,z:8})){$('mk1').style.backgroundSize=100*eo(sg(t,R.not_+.2,R.not_+.95))+'% 100%';$('mk2').style.backgroundSize=100*eo(sg(t,R.not_+.85,R.not_+1.6))+'% 100%'}
  pc('rst',R.rules-.05,CUTS[5],250,905,-5,{pop:1.7,z:9,d:.35});
  if(t>=R.and4-.05&&t<CUTS[5]){$('dim').style.opacity=.55*sg(t,R.and4-.05,R.and4+.2);$('flash').style.opacity=.3*(1-sg(t,R.worse,R.worse+.5))}else{$('flash').style.opacity=0;if(!(t>=CUTS[1]&&t<CUTS[2]))$('dim').style.opacity=0}
  // 6 Spieleabend: einer tippt falsch, alle lachen
  if(t>=CUTS[5]&&t<CUTS[6]){const F=[['mia',200],['emma',420],['chris',640],['jake',860]];
    F.forEach((f,k)=>{const a=CUTS[5]+k*.12;if(t<a)return;const o={look:0,up:0};const h=hop(t,a,.3,30);o.hy=h[0];o.sx=h[1];o.sy=h[2];
      if(t>=R.never&&f[0]!=='chris'){o.look=f[1]<640?1:-1;const h2=hop(t,R.never+k*.1,.3,40);o.hy=h2[0]}
      if(f[0]==='chris'&&t>=R.wrong){o.blink=.6;o.rot=Math.sin(t*16)*3-4}
      fig(f[0],f[1],1150,.8,o)});
    pc('shot',R.one-.1,CUTS[6],350,240,-4,{pop:1.7,z:9,d:.35});
    pc('wrg',R.wrong-.05,CUTS[6],525,600,-8,{pop:1.8,z:10,d:.35});
    pc('e1',R.never-.05,CUTS[6],465,470,10,{pop:.3,z:10,d:.35});pc('e2',R.never+.15,CUTS[6],130,520,-10,{pop:.3,z:10,d:.35});pc('e3',R.never+.3,CUTS[6],800,520,10,{pop:.3,z:10,d:.35})}
  else['shot','wrg','e1','e2','e3'].forEach(i=>$(i).style.opacity=0);
  // 7 Ende
  pc('end',CUTS[6]+.02,R.END+1,190,170,-1,{from:-1100,z:10});
  pc('app',R.group,R.END+1,190,880,0,{pop:.5,z:10});
  if(t>=R.exposed)confetti(t,R.exposed,540,480,850);else if(!(t>=R.still+.6&&t<R.still+2.6)&&!(t>=R.twelve+.6&&t<R.twelve+2.6))confetti(t,-9,0,0,0);
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD.replace('</style>', EXTRA_CSS) + BODY_HTML + (JS_HELP + SCENE_JS).replace('__R__', json.dumps(R)).replace('__CAP__', json.dumps(CAPS, ensure_ascii=False)).replace('__CUTS__', json.dumps(CUTS))

async def main(mode, args):
    html = os.path.join(OUT, 'page.html'); open(html, 'w').write(HTML)
    errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': W, 'height': H})
        pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file://' + html); await pg.wait_for_timeout(1200)
        await pg.evaluate('document.fonts.ready')
        if mode == 'frames':
            for a in args:
                t = float(a); await pg.evaluate(f'setT({t})')
                await pg.screenshot(path=f'{OUT}/f_{t:05.2f}.jpg', type='jpeg', quality=85)
        else:
            idx = [int(x) for x in args] if args else list(range(len(CUTS) - 1))
            for i in idx:
                a, z = CUTS[i], CUTS[i + 1]; n0, n1 = round(a * FPS), round(z * FPS)
                tmp = f'{OUT}/s{i:02d}.part.mp4'
                ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(FPS), '-i', '-',
                                       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
                for f in range(n0, n1):
                    await pg.evaluate(f'setT({f / FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
                ff.stdin.close()
                if ff.wait() != 0: raise SystemExit('ffmpeg')
                os.replace(tmp, f'{OUT}/s{i:02d}.mp4'); print('Szene', i, flush=True)
            with open(f'{OUT}/list.txt', 'w') as f:
                for i in range(len(CUTS) - 1): f.write(f"file 's{i:02d}.mp4'\n")
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/list.txt', '-c', 'copy', f'{OUT}/video.mp4'], check=True)
        await b.close()
    print('Fehler:', errs, 'DUR', DUR)

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1], sys.argv[2:]))
