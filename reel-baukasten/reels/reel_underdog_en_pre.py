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
#th{{position:absolute;left:40px;right:40px;top:30px;text-align:center;white-space:nowrap;font:700 80px/1.1 Oswald;text-transform:uppercase;color:{PAPER};text-shadow:0 8px 0 rgba(0,0,0,.4),0 0 24px rgba(0,0,0,.35);z-index:41;opacity:0}}
#th b{{color:{GOLD}}}
#cap{{position:absolute;left:30px;right:30px;top:140px;text-align:center;font:700 104px/1.2 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3);z-index:40}}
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

