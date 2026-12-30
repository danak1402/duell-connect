"""Reel 28 „Daily-Liga“ – Papier auf Filz.
python3 reel38.py frames t1 t2 ...   |   python3 reel38.py render [szenen...]"""
import asyncio, sys, os, subprocess, json
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright

W, H, FPS = 1080, 1920, 30
A = '/home/claude/duell-connect/assets'
OUT = '/home/claude/work/reel38en'; os.makedirs(OUT, exist_ok=True)
INK, PAPER, RED, MUTE, SAND, NAVY, BROWN, GOLD = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D', '#C4B498', '#1C2638', '#7A5C3E', '#F2C14E'
TL = json.load(open(f'{OUT}/timeline.json'))
WORDS = [(w['text'], w['t']) for w in TL['words']]
def Wt(txt, n=0): return [t for w, t in WORDS if w == txt][n]
R = dict(du=Wt('You'), gegen=Wt('against'), ganze=Wt('whole'), welt=Wt('world.'), jeden1=Wt('Every'), challenge=Wt('challenge,'), versuch1=Wt('shot,'),
         tabelle=Wt('leaderboard'), fehler=Wt('forgives'), verzeiht=Wt('nothing.'), ab=Wt('Starting'), januar=Wt('January'), zaehlt=Wt('every'), tag=Wt('counts.'),
         schlecht=Wt('ones.'), so=Wt("Here's"), liga1=Wt('Daily'), fuenf=Wt('fifteen'), jeden2=Wt('Every', 1), welt2=Wt('world'),
         dasselbe=Wt('same'), minigame=Wt('minigame.'), du2=Wt('You', 1), versuch2=Wt('shot.'), kein=Wt('No'), klingt=Wt('Sounds'),
         jetzt=Wt('Now'), ernst=Wt('serious.'), mit=Wt('With'), liga2=Wt('Daily', 1), perf=Wt('performance'), ranking=Wt('ranking.'),
         eine=Wt('One'), schlechte=Wt('bad', 1), leistung=Wt('game,'), rest=Wt('everyone'), vorbei=Wt('you.'), jeden3=Wt('Every', 2),
         monat=Wt('month,'), champion=Wt('champion'), hast=Wt('Do'), zeug=Wt('takes?'), schick=Wt('Send'), staub=Wt('eat'), kann=Wt('dust.'))
DUR = round(TL['words'][-1]['e'] + 2.6, 2); R['END'] = DUR
CUTS = [0, R['jeden1'] - .1, R['ab'] - .1, R['so'] - .1, R['jeden2'] - .1, R['klingt'] - .1, R['mit'] - .1, R['eine'] - .1, R['jeden3'] - .1, R['schick'] - .1, DUR]
# Untertitel
HL = {'world.', 'shot,', 'leaderboard', 'nothing.', 'January', 'ones.', 'League', 'fifteen', 'same', 'exactly', 'restart.', 'serious.', 'performance',
      'bad', 'passes', 'champion', 'takes?', 'dust.'}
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

# Weltkugel aus Papier
CONT = ['M40,170 Q90,110 160,140 Q200,170 175,230 Q140,270 150,330 Q120,380 90,320 Q60,260 40,230 Z',
        'M230,110 Q290,80 330,120 Q350,170 300,190 Q270,200 250,170 Z',
        'M260,230 Q320,220 340,280 Q350,350 310,410 Q280,430 270,370 Q250,310 260,230 Z',
        'M370,140 Q450,110 500,160 Q510,220 450,240 Q420,280 390,240 Q360,200 370,140 Z',
        'M420,330 Q470,320 480,370 Q460,400 425,385 Z']
def globe():
    g = ''.join(f'<path d="{d}" fill="{SAND}"/>' for d in CONT)
    return f'''<div class="piece" id="globe" style="width:520px;height:520px"><svg width="520" height="520" viewBox="0 0 520 520"><defs><clipPath id="gc"><circle cx="260" cy="260" r="244"/></clipPath>
 <radialGradient id="gs" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient></defs>
 <g filter="url(#cut)"><circle cx="260" cy="260" r="256" fill="{PAPER}"/><circle cx="260" cy="260" r="244" fill="#3C5A73"/>
 <g clip-path="url(#gc)"><g id="cont">{g}<g transform="translate(520,0)">{g}</g></g>
 <path d="M16,260 H504 M40,160 Q260,130 480,160 M40,360 Q260,390 480,360" stroke="{PAPER}" stroke-width="3" fill="none" opacity=".35"/>
 <ellipse cx="260" cy="260" rx="110" ry="244" stroke="{PAPER}" stroke-width="3" fill="none" opacity=".3"/></g>
 <circle cx="260" cy="260" r="244" fill="url(#gs)"/></g></svg></div>'''
GAMES = ['Schnapp!', 'Zahlen merken', 'Takt halten', 'Buchstabensalat', 'Höher oder tiefer', 'Schätzfrage', 'Flaggen-Blitz']
CARD = f'''<div class="piece" id="ch" style="width:700px"><div class="paper" style="padding:22px 30px 30px;text-align:center">
 <div class="sm" style="display:flex;justify-content:space-between"><span>Daily Challenge</span><span>Today</span></div>
 <div style="border-top:3px dashed #c9c2b4;margin:14px 0 10px"></div>
 <div class="sm" style="color:{RED}">Minigame</div>
 <div id="gname" style="font:700 104px/1.2 Oswald;text-transform:uppercase;white-space:nowrap">Flag Rush</div>
 <div class="sm" style="margin-top:4px">Same for everyone</div></div>{D.teeth(700, 20)}</div>'''
NAMES = ['Lena', 'Tom', 'Du', 'Max', 'Jonas']
ROWS = ''.join(f'''<div class="row" id="row{n}" style="position:absolute;left:0;right:0;height:116px;display:flex;align-items:center;padding:0 34px;border-top:3px dashed #d3ccbe">
 <span class="rk" style="width:90px;font:700 60px/1 Oswald;color:{MUTE}">1</span><span class="crown" style="width:0;overflow:hidden;font-size:54px;line-height:1">👑</span>
 <span class="nm" style="flex:1;font:700 70px/1.2 Oswald;text-transform:uppercase;color:{RED if n == 'Du' else INK}">{ {'Lena':'Emma','Tom':'Jake','Du':'You','Max':'Tyler','Jonas':'Mia'}[n] }</span>
 <span class="pt" style="font:700 60px/1 'IBM Plex Mono';color:{INK}">0</span></div>''' for n in NAMES)
TABLE = zet('tb', 760, f'''<div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font:700 84px/1.2 Oswald;text-transform:uppercase">Daily <span style="color:{RED}">League</span></div>
 <div id="mon" class="sm" style="font-size:30px">January</div></div><div class="sm" style="display:flex;justify-content:space-between;margin-top:8px"><span>Rank &nbsp; Name</span><span>Points</span></div>
 <div style="position:relative;height:590px;margin-top:10px;overflow:hidden">{ROWS}</div>''', '18px 0 10px;padding-left:0')
TABLE = TABLE.replace('padding:18px 0 10px;padding-left:0', 'padding:18px 34px 10px')
CAL = f'''<div class="piece" id="cal" style="width:500px"><div style="background:{RED};padding:18px 0 14px;text-align:center;font:700 70px/1.2 Oswald;text-transform:uppercase;color:{PAPER};border-radius:10px 10px 0 0">January</div>
 <div class="paper" style="height:400px;text-align:center"><div id="calday" style="font:700 330px/1.2 Oswald">1</div></div>{D.edge(500,"bottom")}</div>'''
TITLE = zet('ttl', 760, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">How the</div>
 <div style="font:700 116px/1.15 Oswald;text-transform:uppercase;white-space:nowrap">Daily <span style="color:{RED}">League</span></div>
 <div style="display:flex;align-items:center;justify-content:center;gap:24px;margin-top:6px"><svg width="110" height="110" viewBox="0 0 110 110"><circle cx="55" cy="55" r="44" stroke="#d3ccbe" stroke-width="12" fill="none"/>
 <circle id="ring" cx="55" cy="55" r="44" stroke="{RED}" stroke-width="12" fill="none" stroke-dasharray="276.5" stroke-dashoffset="0" transform="rotate(-90 55 55)"/></svg>
 <div style="font:700 80px/1.2 Oswald;text-transform:uppercase">works in <span id="secs">15</span> s</div></div></div>''')
MINI = ''.join(f'''<div class="piece" id="mb{k}" style="width:190px"><div class="paper" style="padding:10px 8px 12px;text-align:center"><div class="sm" style="font-size:14px">Daily</div>
 <b style="font:700 34px/1.2 Oswald;text-transform:uppercase">Flag Rush</b></div>{D.teeth(190,12)}</div>''' for k in range(8))
RESTART = f'''<div class="piece" id="rs" style="width:300px;height:300px"><svg width="300" height="300" viewBox="0 0 300 300"><g filter="url(#cut)"><circle cx="150" cy="150" r="140" fill="{PAPER}"/>
 <path d="M150,70 A80,80 0 1,1 76,120" stroke="{INK}" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M50,92 L84,132 L110,86 Z" fill="{INK}"/></g>
 <g id="rx" style="opacity:0"><path d="M50,50 L250,250 M250,50 L50,250" stroke="{RED}" stroke-width="30" stroke-linecap="round"/></g></svg></div>'''
PERF = bon('pf', 620, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Receipt No. 0101</span><span>Daily</span></div>
 <div style="font:700 74px/1.2 Oswald;text-transform:uppercase;text-align:center;margin:14px 0 8px">Daily Performance</div>
 <div style="border-top:3px dashed #c9c2b4"></div>
 <div style="display:flex;justify-content:space-between;font:600 34px/2 'IBM Plex Mono'"><span>Flag Rush</span><span>20</span></div>
 <div style="display:flex;justify-content:space-between;font:600 34px/2 'IBM Plex Mono'"><span>Daily rank</span><span>#184</span></div>
 <div style="border-top:3px dashed #c9c2b4;margin-top:6px"></div>
 <div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px"><span class="sm" style="font-size:28px">League points</span><span id="lp" style="font:700 120px/1.2 Oswald;color:{RED}">+0</span></div>
 {D.barcode(3, 550, 60)}''')
GP = [(40, 330), (150, 300), (260, 250), (370, 265), (480, 190), (590, 150), (700, 95)]
GOOD = 'M' + ' L'.join(f'{x},{y}' for x, y in GP)
PLUNGE = f'M700,95 L760,380'
GRAPH_IN = f'''<div class="paper" style="width:820px;height:460px;padding:22px 30px"><div class="sm" style="display:flex;justify-content:space-between"><span>Your league points</span><span>January</span></div>
 <svg width="760" height="390" viewBox="0 0 800 400" style="margin-top:6px"><path d="M40,40 V360 H780" stroke="#c9c2b4" stroke-width="4" fill="none"/>
 <path d="M40,280 H780 M40,200 H780 M40,120 H780" stroke="#e0dacd" stroke-width="3" stroke-dasharray="10 10"/>
 <path class="gl" d="{GOOD}" pathLength="100" stroke="{INK}" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="100" stroke-dashoffset="100"/>
 <path class="gp" d="{PLUNGE}" pathLength="100" stroke="{RED}" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="100" stroke-dashoffset="100"/>
 <circle class="gd" cx="700" cy="95" r="16" fill="{INK}" style="opacity:0"/></svg></div>'''
CL = 'polygon(0 0,62% 0,56% 22%,66% 41%,57% 60%,65% 79%,59% 100%,0 100%)'
CR = 'polygon(62% 0,100% 0,100% 100%,59% 100%,65% 79%,57% 60%,66% 41%,56% 22%)'
GRAPH = f'''<div class="piece" id="gr" style="width:820px;height:460px"><div class="gh" id="grl" style="position:absolute;inset:0;clip-path:{CL}">{GRAPH_IN}</div>
 <div class="gh" id="grr" style="position:absolute;inset:0;clip-path:{CR}">{GRAPH_IN}</div></div>'''
DUST = ''.join(f'<div class="piece" id="dp{k}" style="filter:none;width:{90+k%3*40}px;height:{90+k%3*40}px;border-radius:50%;background:{SAND};opacity:0"></div>' for k in range(10))
END = zet('end', 700, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">New in Duell</div>
 <div style="font:700 112px/1.15 Oswald;text-transform:uppercase;white-space:nowrap">Daily <span style="color:{RED}">League</span></div>
 <div style="font:700 90px/1.2 Oswald;text-transform:uppercase">starts Jan 1</div>{D.barcode(11, 560, 60)}</div>''')
APP = f'''<div class="piece" id="app" style="filter:none;width:700px;display:flex;align-items:center;gap:24px;justify-content:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:130px;height:130px;border-radius:30px;box-shadow:0 12px 20px rgba(0,0,0,.4)">
 <div style="color:{PAPER};text-shadow:0 4px 0 rgba(0,0,0,.35)"><div style="font:700 70px/1.15 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:6px">Link in bio</div></div></div>'''
CONF = ''.join(f'<i class="cf" style="background:{c};width:{14+k%3*6}px;height:{8+k%2*6}px"></i>' for k, c in enumerate([PAPER, RED, SAND, PAPER, RED, GOLD] * 9))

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
<div class="safe"><div id="stage">
 {figure('du', RED)}{figure('tom', INK)}{globe()}{stamp('vs','VS',150)}{CARD}{stamp('v1','1 Shot',96)}{TABLE}{CAL}{stamp('m50','−50',150)}
 {TITLE}{MINI}{RESTART}{PERF}{GRAPH}{stamp('champ','League Champion',88)}{DUST}{END}{APP}{CONF}
 <div id="dim"></div><div id="flash"></div></div>
 <div id="cap"></div>
</div><div id="grain"></div>
"""
JS = r"""<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,u)=>a+(b-a)*u;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const R=__R__,CAP=__CAP__,CUTS=__CUTS__;
const RNG=i=>{let x=Math.sin(i*91.7)*43758.5;return x-Math.floor(x)};
let t_=0,ck=-1;
function caption(t){const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$('cap');
  if(k!==ck){ck=k;el.innerHTML=k<0?'':CAP[k].w.map(w=>`<span class="${w[2]?'hl':''}">${w[0]}</span>`).join(' ')}
  if(k<0)return;el.querySelectorAll('span').forEach((s,i)=>{const a=CAP[k].w[i][1]-.04,u=sg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${u<1?L(1.35,1,eo(u)):1})`})}
function shk(t,a,amp){const u=sg(t,a,a+.32);return u>0&&u<1?Math.sin(u*40)*amp*(1-u):0}
// Stück zeigen: a..z, Einflug von oben (from) oder Pop, Ausflug in den letzten .18 s
function pc(id,a,z,x,y,r,o={}){const el=$(id);el.style.zIndex=o.z||8;if(t_<a||t_>=z){el.style.opacity=0;return false}
  const u=o.instant?1:back(sg(t_,a,a+(o.d||.3)));el.style.opacity=o.op===undefined?1:o.op;
  let dx=0,dy=0,sc=o.sc||1;
  if(o.pop)sc*=L(o.pop===true?.2:o.pop,1,u);else if(o.fromX!==undefined)dx=L(o.fromX,0,u);else if(o.from!=='none')dy=L(o.from||-700,0,u);
  if(o.out){const v=eio(sg(t_,z-.2,z));if(o.out==='left')dx-=v*1300;else if(o.out==='up')dy-=v*1500;else if(o.out==='down')dy+=v*1500;else{sc*=1-v;el.style.opacity=1-v}}
  el.style.transform=`translate(${x+dx}px,${y+dy}px) rotate(${r}deg) scale(${sc})`;return true}
function fig(id,x,yb,s,o={}){const el=$(id);if(s<=0){el.style.opacity=0;return}el.style.opacity=o.op===undefined?1:o.op;el.style.zIndex=o.z||7;
  el.style.transform=`translate(${x-130}px,${yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${s*(o.sx||1)},${s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;el.querySelector('.brow').style.opacity=o.brow||0}
function hop(t,a,d,h){const u=sg(t,a,a+d);if(u<=0||u>=1){const ld=sg(t,a+d,a+d+.18),sq=ld>0&&ld<1?Math.sin(ld*Math.PI)*.15:0;return [0,1+sq,1-sq]}
  const st=u<.15?(.15-u)/.15*.18:.07;return [-4*h*u*(1-u),1-st*.6,1+st]}
function confetti(t,a,cx,cy,sp){document.querySelectorAll('.cf').forEach((e,i)=>{const u=t-a;if(u<0||u>2.2){e.style.opacity=0;return}
  const ang=RNG(i)*Math.PI*2,v=sp*(.5+RNG(i+9)),x=cx+Math.cos(ang)*v*u,y=cy+Math.sin(ang)*v*u*.8+700*u*u;e.style.opacity=u>1.8?(2.2-u)/.4:1;
  e.style.transform=`translate(${x}px,${y}px) rotate(${u*600*(RNG(i+3)-.5)}deg)`})}
// Kamera
const CAM=[[-1,330,880,1.6],[R.gegen-.05,330,880,1.6],[R.gegen+.25,540,720,1.2],[R.ganze-.05,540,720,1.2],[R.ganze+.1,600,740,1.32],[R.welt+.4,540,720,1.2],
 [R.verzeiht,540,720,1.2],[R.verzeiht+.4,540,660,1.3],[R.ab-.15,540,660,1.3],[R.ab,540,720,1.2],[R.schlecht,540,720,1.2],[R.schlecht+.15,540,700,1.3],[R.so-.15,540,700,1.3],[R.so,540,720,1.2],
 [R.klingt,540,820,1.2],[R.jetzt-.05,540,820,1.2],[R.jetzt+.15,540,880,1.5],[R.mit-.15,540,880,1.5],[R.mit,540,720,1.2],
 [R.schick,540,720,1.2]];
function cam(t){let k=0;CAM.forEach((c,i)=>{if(t>=c[0])k=i});const a=CAM[k],b=CAM[Math.min(k+1,CAM.length-1)];const u=b===a?1:eio(sg(t,a[0],b[0]));
  return [L(a[1],b[1],u),L(a[2],b[2],u),L(a[3],b[3],u)]}
// Tabelle
const NAMES=['Lena','Tom','Du','Max','Jonas'];const DISP={Lena:'Emma',Tom:'Jake',Du:'You',Max:'Tyler',Jonas:'Mia'};
const P=[[-9,{Lena:412,Du:398,Tom:376,Max:350,Jonas:301}],[R.fehler,{Lena:412,Du:348,Tom:376,Max:350,Jonas:301}],
 [R.mit,{Lena:160,Tom:142,Max:131,Du:118,Jonas:97}],[R.ranking+.4,{Lena:160,Tom:142,Max:131,Du:197,Jonas:97}],
 [R.rest,{Lena:198,Tom:183,Max:166,Du:147,Jonas:97}]];
function isDu0(n){return n==='Du'}
function ranks(p){return Object.keys(p).sort((a,b)=>p[b]-p[a])}
function table(t){let k=0;P.forEach((p,i)=>{if(t>=p[0])k=i});const cur=P[k][1],prev=k>0?P[k-1][1]:cur,u=k>0&&P[k][0]>P[k-1][0]+1?eio(sg(t,P[k][0],P[k][0]+.7)):1;
  const rc=ranks(cur),rp=ranks(prev);const champ=t>=R.champion-.05;
  NAMES.forEach(n=>{const el=$('row'+n),mv=rp.indexOf(n)!==rc.indexOf(n)&&u<1,y=L(rp.indexOf(n),rc.indexOf(n),u)*118;el.style.transform=`translateY(${y}px) scale(${mv?1+.05*Math.sin(u*Math.PI):1})`;el.style.zIndex=isDu0(n)&&mv?4:(mv&&rc.indexOf(n)<rp.indexOf(n)?3:(mv?2:1));el.style.boxShadow=mv?'0 10px 18px rgba(0,0,0,.25)':'none';
    const pts=Math.round(L(prev[n],cur[n],eo(u)));el.querySelector('.pt').textContent=pts;
    const r=rc.indexOf(n);el.querySelector('.rk').textContent=(u>.5?r:rp.indexOf(n))+1;
    const drop=(t>=R.fehler&&t<R.mit)||(t>=R.rest&&t<R.jeden3);const isDu=n==='Du';
    el.style.background=isDu&&drop&&u>.3?'#EBD3CC':(champ&&r===0?'#F3DDA0':'#F3F0E8');
    el.querySelector('.crown').style.width=champ&&r===0?L(0,64,eo(sg(t,R.champion,R.champion+.3)))+'px':'0';
    const nm=el.querySelector('.nm');if(champ&&r===0){nm.textContent=t>=R.hast?'You?':'???';nm.style.color=t>=R.hast?'#B3341F':'#2a2622'}else{nm.textContent=DISP[n];nm.style.color=isDu?'#B3341F':'#2a2622'}
    if(champ&&r===0){el.querySelector('.pt').textContent='';const pu=sg(t,R.hast,R.hast+.3);nm.style.transform=`scale(${1+.25*Math.sin(pu*Math.PI)})`;nm.style.display='inline-block';nm.style.transformOrigin='0 50%'}else nm.style.transform='none';});
  $('mon').textContent=t>=R.monat&&t<R.monat+.5?['February','March','April'][Math.min(2,Math.floor((t-R.monat)/.17))]:'January'}
window.setT=function(t){t_=t;
  // Whip-Schnitte zwischen den Szenen
  let wx=0,bl=0;CUTS.slice(1,-1).forEach(c=>{if(t>=c-.1&&t<c){const v=eio(sg(t,c-.1,c));wx=-v*320;bl=v*18}else if(t>=c&&t<c+.16){const v=1-eo(sg(t,c,c+.16));wx=v*320;bl=v*18}});
  const sh=shk(t,R.ganze,14)+shk(t,R.verzeiht,10)+shk(t,R.schlecht,14)+shk(t,R.kein,12)+shk(t,R.jetzt,10)+shk(t,R.leistung,16)+shk(t,R.champion,10);
  const cm=cam(t);const st=$('stage');st.style.transformOrigin='0 0';st.style.transform=`translate(${540-cm[0]*cm[2]+sh+wx}px,${960-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;st.style.filter=bl>.5?`blur(${bl}px)`:'none';
  // 1 Hook: Du gegen die Welt
  {const on=t<CUTS[1];let o={look:1,up:0};if(t<R.gegen){[o.hy,o.sx,o.sy]=hop(t,-.15,.35,60)}if(t>=R.ganze){o.look=1;o.up=1;o.brow=1;o.rot=Math.sin(t*30)*1.2}
   if(on)fig('du',300,1150,1.3,o);
   pc('vs',R.gegen,CUTS[1],400,330,-4,{pop:true,z:9});
   if(pc('globe',R.ganze-.05,CUTS[1],520,560,0,{pop:2.2,z:6,d:.32}))$('cont').setAttribute('transform',`translate(${-((t*90)%520)},0)`)}
  // 2 Challenge, Versuch, Tabelle
  pc('ch',CUTS[1]+.02,R.tabelle-.05,190,300,-1.5,{from:-900,z:8,out:'left'});
  pc('v1',R.versuch1-.05,R.tabelle-.05,330,820,-6,{pop:true,z:9,out:'left'});
  const tabOn=(t>=R.tabelle-.05&&t<CUTS[2])||(t>=R.ranking+.25&&t<R.eine-.1)||(t>=R.rest-.15&&t<CUTS[9]);
  if(tabOn){let a=R.tabelle-.05,z=CUTS[2],fx=1300,out='left';if(t>=R.mit){if(t<R.eine){a=R.ranking+.25;z=R.eine-.1}else{a=R.rest-.15;z=CUTS[9];out=null}}
    pc('tb',a,z,160,250,0,{fromX:fx,z:8,out:out,d:.35});table(t)}else $('tb').style.opacity=0;
  // 3 Kalender
  if(pc('cal',R.ab-.1,CUTS[3],290,230,-2,{from:-1100,z:8})){const d=t<R.zaehlt?1:Math.min(31,1+Math.floor((t-R.zaehlt)/.07));$('calday').textContent=d;}
  // 4 Titel
  if(pc('ttl',R.so-.1,CUTS[4],160,560,1,{pop:.6,z:9})){const u=sg(t,R.fuenf,CUTS[4]);$('ring').setAttribute('stroke-dashoffset',276.5*u);$('secs').textContent=15}
  $('dim').style.opacity=t>=R.so-.1&&t<CUTS[4]?.45*eo(sg(t,R.so-.1,R.so+.2)):0;
  // 5 Ganze Welt, dasselbe Minigame
  if(t>=CUTS[4]&&t<R.du2-.1){const u=eio(sg(t,R.minigame-.1,R.minigame+.35));pc('globe',CUTS[4],R.du2-.1,280,L(330,120,u),0,{pop:.4,z:6,sc:L(1,.6,u)});$('cont').setAttribute('transform',`translate(${-((t*90)%520)},0)`)}
  else if(t>=CUTS[1])$('globe').style.opacity=0;
  const MP=[[40,330,-6],[40,640,4],[40,950,-3],[850,330,5],[850,640,-4],[850,950,3],[300,1000,-2],[590,1000,3]];
  MP.forEach((p,k)=>{const a=R.dasselbe-.15+k*.06,el=$('mb'+k);if(t<a||t>=R.minigame+.2){el.style.opacity=0;return}
    const u=eo(sg(t,a,a+.35)),v=eio(sg(t,R.minigame-.15,R.minigame+.2));el.style.opacity=1;el.style.zIndex=7;
    const x=L(L(445,p[0],u),445,v),y=L(L(560,p[1],u),760,v);el.style.transform=`translate(${x}px,${y}px) rotate(${p[2]*u}deg) scale(${L(.3,1,u)*L(1,.2,v)})`});
  if(t>=R.minigame-.1&&t<CUTS[5]){const mv=eio(sg(t,R.du2-.1,R.du2+.3));pc('ch',R.minigame-.1,CUTS[5],190,L(700,250,mv),1,{pop:true,z:8});
    const k=Math.floor(sg(t,R.minigame-.1,R.minigame+.55)*6.99);$('gname').textContent=['Snap!','Digit Recall','Keep the Beat','Word Scramble','Higher or Lower','Best Guess','Flag Rush'][k]}
  else if(t>=CUTS[4]&&t<CUTS[5])$('ch').style.opacity=0;
  if(t<R.minigame-.1)$('gname').textContent='Flag Rush';
  // 6 Ein Versuch, kein Neustart
  if(t>=CUTS[4])pc('v1',R.versuch2-.05,CUTS[5],330,700,-6,{pop:true,z:9});
  if(pc('rs',R.kein-.1,CUTS[5],400,850,0,{pop:true,z:9,sc:.9}))$('rx').style.opacity=t>=R.kein+.25?1:0;
  if(t>=R.kein+.25&&t<CUTS[5])$('rs').style.transform+=` rotate(${Math.sin(t*50)*3}deg)`;
  // 7 Klingt fair? Jetzt wird's ernst
  if(t>=CUTS[5]&&t<CUTS[6]){const o={look:t<R.jetzt?(Math.floor(t*2.2)%2?1:-1):0,up:t<R.jetzt?1:0};if(t<R.jetzt)[o.hy,o.sx,o.sy]=hop(t,R.klingt+.25,.35,40);else{o.brow=1;o.blink=.35}
    fig('du',540,1150,1.25,o)}else if(t>=CUTS[1])$('du').style.opacity=0;
  $('flash').style.opacity=t>=R.jetzt&&t<R.mit?.35*(1-sg(t,R.jetzt,R.jetzt+.5))+.12:0;
  if(t>=R.jetzt&&t<CUTS[6])$('dim').style.opacity=.35;
  // 8 Performance: Graph steigt, Bon druckt, Punkte zählen
  const gOn=(t>=CUTS[6]&&t<R.ranking+.25)||(t>=CUTS[7]&&t<R.rest-.15);
  if(gOn){const a=t<CUTS[7]?CUTS[6]:CUTS[7],z=t<CUTS[7]?R.ranking+.25:R.rest-.15,big=t>=CUTS[7];
    pc('gr',a,z,130,big?300:50,big?0:-1,{from:-900,z:8,out:big?'down':'left'});
    const draw=big?1:eo(sg(t,R.liga2-.1,R.perf+.6));document.querySelectorAll('#gr .gl').forEach(e=>e.setAttribute('stroke-dashoffset',100-100*draw));
    const pl=big?eo(sg(t,R.schlechte-.1,R.schlechte+.25)):0;document.querySelectorAll('#gr .gp').forEach(e=>e.setAttribute('stroke-dashoffset',100-100*pl));
    document.querySelectorAll('#gr .gd').forEach(e=>{e.style.opacity=draw>.98&&pl<.05?1:0});
    const br=big?sg(t,R.leistung,R.leistung+.6):0,bb=eo(br);
    $('grl').style.opacity=$('grr').style.opacity=1-cl((bb-.45)/.4);$('grr').style.clipPath=br>0?'polygon(62% 0,100% 0,100% 100%,59% 100%,65% 79%,57% 60%,66% 41%,56% 22%)':'none';if(br<=0)$('grl').style.opacity=0;$('grl').style.transform=`translate(${-bb*60}px,${bb*bb*260}px) rotate(${-bb*9}deg)`;$('grr').style.transform=`translate(${bb*70}px,${bb*bb*320}px) rotate(${bb*12}deg)`}
  else $('gr').style.opacity=0;
  if(pc('pf',R.perf-.15,R.ranking+.25,230,500,1.5,{from:'none',z:8,out:'left',sc:.86})){const pr=eo(sg(t,R.perf-.15,R.perf+.45));$('pf').style.clipPath=`inset(0 0 ${100-pr*100}% 0)`;
    $('pf').style.transform+=` translateY(${(1-pr)*120}px)`;const c=Math.round(79*eo(sg(t,R.perf+.25,R.perf+.85)));$('lp').textContent='+'+c}
  if(t>=R.schlecht&&t<CUTS[3])pc('m50',R.schlecht,CUTS[3],350,870,-8,{pop:2.4,z:9,d:.22});
  else if(t>=R.leistung+.25&&t<R.rest-.15)pc('m50',R.leistung+.25,R.rest-.15,350,860,-8,{pop:2.4,z:9,d:.22,out:true});
  else $('m50').style.opacity=0;
  // 10 Champion
  pc('champ',R.champion+.1,CUTS[9],235,95,-5,{pop:2.2,z:9,d:.22});
  if(t>=R.champion&&t<R.champion+2.2)confetti(t,R.champion,540,500,900);else if(t>=R.kann+.2&&t<R.kann+2.4)confetti(t,R.kann+.2,540,520,850);else confetti(t,-9,0,0,0);
  // 11 Staub fressen
  if(t>=CUTS[9]){const run=eio(sg(t,R.staub-.25,R.staub+.45));const od={look:1,up:0,brow:t<R.staub?1:0};if(run>0&&run<1){od.rot=12;[od.hy,od.sx,od.sy]=hop(t,R.staub-.25+Math.floor((t-R.staub+.25)/.15)*.15,.14,30)}
    fig('du',L(650,1500,run),1150,1.0,od);
    const ot={look:1,up:0,blink:t>=R.staub+.15?.55:0};if(t>=R.staub+.15&&t<R.staub+1.2)ot.rot=Math.sin(t*36)*3;
    const ev=eio(sg(t,R.kann+.15,R.kann+.6));fig('tom',330,L(1150,2300,ev),1.0,ot);
    for(let k=0;k<10;k++){const a=R.staub-.15+k*.05,el=$('dp'+k),u=sg(t,a,a+.7);if(t<a||u>=1){el.style.opacity=0;continue}
      el.style.opacity=(1-u)*.9;el.style.zIndex=k%2?9:6;const x=L(650,1500,eio(sg(a,R.staub-.25,R.staub+.45)))-60-u*(220+k*30),y=1070-k%3*60-u*(60+k%4*30);el.style.transform=`translate(${x}px,${y}px) scale(${L(.4,1.5,eo(u))})`}}
  else{$('tom').style.opacity=0;for(let k=0;k<10;k++)$('dp'+k).style.opacity=0}
  pc('end',R.kann+.1,R.END+1,190,170,-1,{from:-1100,z:10});
  pc('app',R.kann+.45,R.END+1,190,800,0,{pop:.5,z:10});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', json.dumps(R)).replace('__CAP__', json.dumps(CAPS, ensure_ascii=False)).replace('__CUTS__', json.dumps(CUTS))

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
