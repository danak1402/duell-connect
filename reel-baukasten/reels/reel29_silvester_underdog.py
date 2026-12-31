"""Reel 29 „Silvester-Underdog“ – Papier auf Filz.
python3 reel39.py frames t1 t2 ...   |   python3 reel39.py render [szenen...]"""
import asyncio, sys, os, subprocess, json
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright

W, H, FPS = 1080, 1920, 30
A = '/home/claude/duell-connect/assets'
OUT = '/home/claude/work/reel39'; os.makedirs(OUT, exist_ok=True)
INK, PAPER, RED, MUTE, SAND, NAVY, BROWN, GOLD = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D', '#C4B498', '#1C2638', '#7A5C3E', '#F2C14E'
TL = json.load(open(f'{OUT}/timeline.json'))
WORDS = [(w['text'], w['t']) for w in TL['words']]
def Wt(txt, n=0): return [t for w, t in WORDS if w == txt][n]
R = dict(diesem=Wt('diesem'), verlieren=Wt('verlieren'), trotzdem=Wt('trotzdem'), gewinnen=Wt('gewinnen.'), und1=Wt('Und'), freund=Wt('Freund,'),
         ende=Wt('Ende'), haenden=Wt('Händen'), so=Wt('So'), fuenf=Wt('fünfzehn'), die=Wt('Die'), zwei=Wt('zwei'), euch=Wt('euch'), minigame=Wt('Minigame.'),
         alle=Wt('Alle'), tippen=Wt('tippen,'), genau=Wt('genau'), trick=Wt('Trick.'), du=Wt('Du'), sieger1=Wt('Sieger'), raeumt=Wt('räumt'), falsch=Wt('Falsch.'),
         sieger2=Wt('Sieger', 1), fuenfp=Wt('fünf'), einziger=Wt('Einziger'), zwoelf=Wt('zwölf.'), kein=Wt('Kein'), regeln=Wt('Regeln.'),
         und3=Wt('Und', 2), gemein=Wt('gemein.'), heute=Wt('Heute'), silvester=Wt('Silvester.'), zusammen=Wt('zusammen.'), wer1=Wt('Wer', 1),
         mitternacht=Wt('Mitternacht'), koenig=Wt('König'), jahr1=Wt('Jahr.'), hinten=Wt('hinten'), witz=Wt('Witz.'), schick=Wt('Schick'), gruppe=Wt('Gruppe.'),
         heute2=Wt('Heute', 1), abgerechnet=Wt('abgerechnet.'))
DUR = round(TL['words'][-1]['e'] + 2.4, 2); R['END'] = DUR
CUTS = [0, R['trotzdem'] - .1, R['so'] - .1, R['die'] - .1, R['du'] - .1, R['kein'] - .1, R['heute'] - .1, R['schick'] - .1, DUR]
# Untertitel
HL = {'verlieren', 'gewinnen.', 'Händen', 'fünfzehn', 'Minigame.', 'tippen,', 'Trick.', 'Falsch.', 'fünf', 'Einziger', 'zwölf.', 'Regeln.', 'gemein.', 'Silvester.', 'Mitternacht', 'König', 'Witz.', 'Gruppe.', 'abgerechnet.'}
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

# ---------- Elemente Reel 29 ----------
def crown(i): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 8px 6px rgba(0,0,0,.35));font-size:120px;line-height:1">👑</div>'
def hat(i): return f'''<div class="piece" id="{i}" style="width:120px;height:150px"><svg width="120" height="150" viewBox="0 0 120 150"><g filter="url(#cut)">
 <path d="M60,8 L108,140 L12,140 Z" fill="{RED}"/><path d="M36,74 L84,74 M24,108 L96,108" stroke="{PAPER}" stroke-width="10"/><circle cx="60" cy="10" r="14" fill="{GOLD}"/></g></svg></div>'''
NAMES4 = ['Max', 'Tom', 'Jonas', 'Lena']
SIEGE = {'Max': '3 Siege', 'Tom': '1 Sieg', 'Jonas': '1 Sieg', 'Lena': '0 Siege'}
ROWS = ''.join(f'''<div class="row" id="row{n}" style="position:absolute;left:0;right:0;height:116px;display:flex;align-items:center;padding:0 10px;border-top:3px dashed #d3ccbe;background:{PAPER}">
 <span class="rk" style="width:80px;font:700 60px/1 Oswald;color:{MUTE}">1</span>
 <span class="nm" style="font:700 70px/1.2 Oswald;text-transform:uppercase">{n}</span><span class="cr" style="font-size:52px;margin-left:10px;width:0;overflow:hidden;display:inline-block;line-height:1">👑</span>
 <span class="sg" style="flex:1;font:600 26px 'IBM Plex Mono';letter-spacing:.08em;text-transform:uppercase;color:{MUTE};margin-left:18px">{SIEGE[n]}</span>
 <span class="pt" style="font:700 60px/1 'IBM Plex Mono'">?</span></div>''' for n in NAMES4)
TABLE = zet('tb', 760, f'''<div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font:700 84px/1.2 Oswald;text-transform:uppercase">Endstand</div>
 <div class="sm" style="font-size:28px">Duell</div></div><div class="sm" style="display:flex;justify-content:space-between;margin-top:8px"><span>Platz &nbsp; Name</span><span>Punkte</span></div>
 <div style="position:relative;height:472px;margin-top:10px;overflow:hidden">{ROWS}</div>''')
TITLE = zet('ttl', 760, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">So geht das Spiel</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:30px;margin-top:10px"><svg width="150" height="150" viewBox="0 0 110 110"><circle cx="55" cy="55" r="44" stroke="#d3ccbe" stroke-width="12" fill="none"/>
 <circle id="ring" cx="55" cy="55" r="44" stroke="{RED}" stroke-width="12" fill="none" stroke-dasharray="276.5" stroke-dashoffset="0" transform="rotate(-90 55 55)"/></svg>
 <div style="font:700 150px/1.15 Oswald;text-transform:uppercase">15 <span style="color:{RED}">Sek.</span></div></div></div>''')
def win(i, w, fs):
    return f'<div style="width:{w}px;height:{int(fs*1.5)}px;border:4px solid {INK};border-radius:14px;overflow:hidden;display:flex;align-items:center;justify-content:center;background:#fff"><span id="{i}" style="font:700 {fs}px/1.2 Oswald;text-transform:uppercase;white-space:nowrap">?</span></div>'
SLOT = bon('sl', 700, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell App</span><span>Runde 4</span></div>
 <div style="font:700 60px/1.2 Oswald;text-transform:uppercase;text-align:center;margin:10px 0 14px">Die App zieht</div>
 <div style="display:flex;align-items:center;justify-content:space-between">{win('sn1', 270, 74)}<b style="font:700 60px Oswald;color:{RED}">VS</b>{win('sn2', 270, 74)}</div>
 <div class="sm" style="text-align:center;margin:18px 0 8px">Minigame</div><div style="display:flex;justify-content:center">{win('sg', 560, 66)}</div>''')
TIPS = [('Lena', 'Tom'), ('Jonas', 'Max'), ('Mia', 'Max'), ('Ben', 'Max')]
SLIPS = ''.join(f'''<div class="piece" id="tp{k}" style="width:200px"><div class="paper" style="padding:12px 10px 16px;text-align:center"><div class="sm" style="font-size:17px">{a} tippt</div>
 <div style="font:700 62px/1.2 Oswald;text-transform:uppercase;color:{RED if b == 'Tom' else INK}">{b}</div></div>{D.teeth(200, 14)}</div>''' for k, (a, b) in enumerate(TIPS))
BARS = zet('br', 760, f'''<div style="font:700 70px/1.2 Oswald;text-transform:uppercase;text-align:center">Wer holt mehr?</div>
 <div style="position:relative;height:640px;margin-top:20px;border-bottom:4px solid {INK}">
  <div id="b1" style="position:absolute;bottom:0;left:90px;width:200px;height:0;background:{MUTE};border-radius:12px 12px 0 0"></div>
  <div id="b2" style="position:absolute;bottom:0;right:90px;width:200px;height:0;background:{RED};border-radius:12px 12px 0 0"></div>
  <div id="v1" style="position:absolute;left:90px;width:200px;text-align:center;font:700 96px/1 Oswald;bottom:0;opacity:0">5</div>
  <div id="v2" style="position:absolute;right:90px;width:200px;text-align:center;font:700 96px/1 Oswald;color:{RED};bottom:0;opacity:0">12</div></div>
 <div style="display:flex;justify-content:space-between;padding:14px 50px 0;font:700 44px/1.15 Oswald;text-transform:uppercase;text-align:center">
  <span style="width:280px">Sieger<br><small class="sm" style="font-size:20px">gewinnt das Duell</small></span><span style="width:280px;color:{RED}">Einziger Tipp<br><small class="sm" style="font-size:20px">als Einziger richtig</small></span></div>''')
RULES = zet('rl', 820, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell App</span><span>Hilfe</span></div>
 <div style="font:700 84px/1.2 Oswald;text-transform:uppercase;margin:10px 0 6px">Spielregeln</div>
 <div style="font:700 50px/1.2 Oswald;text-transform:uppercase;color:{MUTE};margin-bottom:14px">2. Der Topf</div>
 <div style="font:500 36px/1.55 'IBM Plex Mono'"><span class="mk" id="mk1">Jede Runde liegen 12 Punkte im Topf.</span> Wer richtig getippt hat, teilt sie sich. Je weniger richtig liegen, desto mehr bekommt jeder.
 <span class="mk" id="mk2">Der Sieger des Duells bekommt 5 Punkte.</span></div>''', '22px 40px 30px')
CLOCK = zet('ck', 560, f'''<div style="text-align:center"><div class="sm" style="font-size:28px">31. Dezember</div>
 <div id="cktime" style="font:700 190px/1.15 Oswald">23:59</div><div class="sm" style="font-size:26px;color:{RED}">Silvester</div></div>''')
END2 = zet('end', 700, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">Das neue Spiel</div>
 <div style="font:700 170px/1.1 Oswald;text-transform:uppercase">Du<span style="color:{RED}">ell</span></div>
 <div style="font:700 56px/1.2 Oswald;text-transform:uppercase">Zwei treten an.<br>Alle tippen.</div>{D.barcode(13, 560, 56)}</div>''')
APP = f'''<div class="piece" id="app" style="filter:none;width:700px;display:flex;align-items:center;gap:24px;justify-content:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:130px;height:130px;border-radius:30px;box-shadow:0 12px 20px rgba(0,0,0,.4)">
 <div style="color:{PAPER};text-shadow:0 4px 0 rgba(0,0,0,.35)"><div style="font:700 70px/1.15 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:6px">Link in der Bio</div></div></div>'''
CONF = ''.join(f'<i class="cf" style="background:{c};width:{14+k%3*6}px;height:{8+k%2*6}px"></i>' for k, c in enumerate([PAPER, RED, SAND, PAPER, RED, GOLD] * 9))
EXTRA_CSS = f""".mk{{background-image:linear-gradient({GOLD},{GOLD});background-repeat:no-repeat;background-size:0% 100%;background-position:0 0;padding:0 4px}}
</style>"""
BODY_HTML = f"""<div class="safe"><div id="stage">
 {figure('max', NAVY)}{figure('lena', RED)}{figure('tom', INK)}{figure('jonas', BROWN)}{crown('crn')}{hat('hat')}
 {stamp('gw0','Verloren',72)}{stamp('gw1','Verloren',72)}{stamp('gw2','Verloren',72)}
 {TABLE}{TITLE}{SLOT}{SLIPS}{BARS}{stamp('fal','Falsch',120)}{RULES}{stamp('rst','Spielregeln Duell',64)}{CLOCK}{END2}{APP}{CONF}
 <div id="dim"></div><div id="flash"></div></div>
 <div id="th">Du kannst jedes Minigame<br>verlieren und<br><b>trotzdem gewinnen</b></div>
 <div id="cap"></div>
</div><div id="grain"></div>
"""
SCENE_JS = r"""
const CAM=[[-1,500,780,1.4],[CUTS[1]-.12,500,780,1.4],[CUTS[1],540,720,1.2],[R.genau-.1,540,720,1.2],[R.genau+.55,330,880,1.55],[R.trick+.3,330,880,1.55],[R.du-.1,540,720,1.2],
 [R.gemein-.15,540,720,1.2],[R.gemein+.3,540,620,1.3],[R.heute-.15,540,620,1.3],[R.heute,540,720,1.2],
 [R.koenig-.3,540,720,1.2],[R.koenig+.3,360,820,1.4],[R.hinten-.3,360,820,1.4],[R.hinten+.3,720,820,1.4],[R.schick-.15,720,820,1.4],[R.schick,540,720,1.2]];
function cam(t){let k=0;CAM.forEach((c,i)=>{if(t>=c[0])k=i});const a=CAM[k],b=CAM[Math.min(k+1,CAM.length-1)];const u=b===a?1:eio(sg(t,a[0],b[0]));
  return [L(a[1],b[1],u),L(a[2],b[2],u),L(a[3],b[3],u)]}
// Tabelle: Stufe 0 nach Siegen, Stufe 1 Lena aufgedeckt, Stufe 2 alle aufgedeckt
const ST=[[-9,['Max','Tom','Jonas','Lena'],{}],[R.gewinnen,['Lena','Max','Tom','Jonas'],{Lena:46}],[R.ende,['Lena','Tom','Jonas','Max'],{Lena:46,Tom:31,Jonas:24,Max:19}]];
function table(t){let k=0;ST.forEach((s,i)=>{if(t>=s[0])k=i});const cur=ST[k],prev=ST[Math.max(0,k-1)],u=k>0?eio(sg(t,cur[0],cur[0]+.9)):1;
  ['Max','Tom','Jonas','Lena'].forEach(n=>{const el=$('row'+n),a=prev[1].indexOf(n),b=cur[1].indexOf(n),mv=a!==b&&u<1;
    el.style.transform=`translateY(${L(a,b,u)*118}px) scale(${mv?1+.05*Math.sin(u*Math.PI):1})`;el.style.zIndex=mv?(b<a?3:2):1;el.style.boxShadow=mv?'0 10px 18px rgba(0,0,0,.25)':'none';
    el.querySelector('.rk').textContent=(u>.5?b:a)+1;
    const p=cur[2][n];el.querySelector('.pt').textContent=p===undefined?'?':Math.round(p*eo(sg(t,cur[0],cur[0]+.9)));
    if(p===undefined&&prev[2][n]!==undefined)el.querySelector('.pt').textContent=prev[2][n];
    const top=(u>.5?b:a)===0;el.querySelector('.cr').style.width=top?'58px':'0';
    el.style.background=(n==='Max'&&t>=R.ende+.3)?'#EBD3CC':(n==='Lena'&&t>=R.gewinnen+.3?'#F3DDA0':'#F3F0E8');
    el.querySelector('.nm').style.color=(n==='Max'&&t>=R.ende+.3)?'#B3341F':'#2a2622'})}
function slotTxt(id,t,stop,list,fin){const el=$(id);if(t>=stop){el.textContent=fin;return}const k=Math.floor(t*8)%list.length;el.textContent=list[k]}
window.setT=function(t){t_=t;
  let wx=0,bl=0;CUTS.slice(1,-1).forEach(c=>{if(t>=c-.18&&t<c){const v=eio(sg(t,c-.18,c));wx=-v*240;bl=v*9}else if(t>=c&&t<c+.3){const v=1-eo(sg(t,c,c+.3));wx=v*240;bl=v*9}});
  const sh=shk(t,.02,10)+shk(t,R.gewinnen,12)+shk(t,R.ende,14)+shk(t,R.falsch,14)+shk(t,R.zwoelf,12)+shk(t,R.regeln,8)+shk(t,R.gemein,16)+shk(t,R.mitternacht,12)+shk(t,R.witz,10);
  const cm=cam(t);const st=$('stage');st.style.transformOrigin='0 0';st.style.transform=`translate(${540-cm[0]*cm[2]+sh+wx}px,${960+260-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;st.style.filter=bl>.5?`blur(${bl}px)`:'none';
  ['max','lena','tom','jonas'].forEach(f=>$(f).style.opacity=0);
  // 1 Hook: Max jubelt mit Krone und drei Gewonnen-Stempeln
  if(t<CUTS[1]){const o={look:1,up:0};[o.hy,o.sx,o.sy]=hop(t,-.1,.4,50);
    const hits=[0,.45,.9];hits.forEach(h=>{const u=sg(t,h,h+.25);if(u>0&&u<1){o.sy=(o.sy||1)*(1-.12*Math.sin(u*Math.PI));o.sx=(o.sx||1)*(1+.08*Math.sin(u*Math.PI))}});
    if(t>=.9){o.blink=.5;o.rot=-4;o.look=-1}else if(t>=.45){o.blink=.25}
    fig('lena',330,1150,1.3,o);$('crn').style.opacity=0;
    [[0,600,450,-6],[.45,630,660,4],[.9,600,870,-3]].forEach((g,k)=>pc('gw'+k,g[0],CUTS[1],g[1],g[2],g[3],{pop:1.4,z:9,d:.3}))}
  else{$('crn').style.opacity=0;[0,1,2].forEach(k=>$('gw'+k).style.opacity=0)}
  // 2 Tabelle
  if(pc('tb',CUTS[1],CUTS[2],160,250,0,{fromX:1300,z:8,d:.32}))table(t);
  // 3 Titel
  if(pc('ttl',CUTS[2],CUTS[3],160,480,1,{pop:.6,z:9}))$('ring').setAttribute('stroke-dashoffset',276.5*sg(t,R.fuenf,CUTS[3]));
  $('dim').style.opacity=t>=CUTS[2]&&t<CUTS[3]?.4:0;
  // 4 Slot und Tippscheine
  if(pc('sl',CUTS[3],CUTS[4],190,170,-1,{from:-1000,z:8})){const NN=['Lena','Jonas','Mia','Ben','Max','Tom'],GG=['Schnapp!','Zeitstrahl','Emoji-Kino','Kopfrechnen','Wer nennt mehr'];
    slotTxt('sn1',t,R.zwei,NN,'Max');slotTxt('sn2',t,R.euch,NN,'Tom');slotTxt('sg',t,R.minigame,GG,'Emoji-Kino')}
  for(let k=0;k<4;k++){const on=pc('tp'+k,R.alle-.15+k*.17,CUTS[4],110+k*220,760,[-4,3,-2,4][k],{from:900,z:8});
    if(on&&t>=R.genau-.1&&k>0)$('tp'+k).style.opacity=L(1,.35,sg(t,R.genau-.1,R.genau+.2))}
  // 5 Balken
  if(pc('br',CUTS[4],CUTS[5],160,200,0,{fromX:1300,z:8})){
    let h1=0;if(t<R.falsch)h1=L(0,560,eo(sg(t,R.sieger1,R.raeumt+.4)));else if(t<R.fuenfp)h1=L(560,0,eio(sg(t,R.falsch+.1,R.falsch+.65)));else h1=L(0,233,back(sg(t,R.fuenfp-.05,R.fuenfp+.75)));
    const h2=t<R.zwoelf-.1?0:L(0,560,back(sg(t,R.zwoelf-.15,R.zwoelf+.75)));
    $('b1').style.height=h1+'px';$('b2').style.height=h2+'px';
    $('v1').style.bottom=(h1+12)+'px';$('v1').style.opacity=t>=R.fuenfp?1:0;$('v1').textContent=t>=R.fuenfp?Math.round(5*eo(sg(t,R.fuenfp,R.fuenfp+.75))):'5';
    $('v2').style.bottom=(h2+12)+'px';$('v2').style.opacity=t>=R.zwoelf-.1?1:0;$('v2').textContent=Math.round(12*eo(sg(t,R.zwoelf-.15,R.zwoelf+.75)));
    $('b1').style.background=t<R.falsch?'#7A5C3E':'#5E584D'}
  pc('fal',R.falsch,R.sieger2-.1,260,500,-10,{pop:1.8,z:10,d:.35,out:true});
  if(t>=R.zwoelf&&t<R.zwoelf+2)confetti(t,R.zwoelf,740,420,700);
  // 6 Regeln und gemein
  if(pc('rl',CUTS[5],CUTS[6],130,230,-1,{from:-1100,z:8})){document.getElementById('mk1').style.backgroundSize=100*eo(sg(t,R.kein+.2,R.kein+.95))+'% 100%';
    document.getElementById('mk2').style.backgroundSize=100*eo(sg(t,R.kein+.85,R.kein+1.6))+'% 100%'}
  pc('rst',R.regeln-.05,CUTS[6],250,905,-5,{pop:1.7,z:9,d:.35});
  if(t>=R.und3-.05&&t<CUTS[6]){$('dim').style.opacity=.55*sg(t,R.und3-.05,R.und3+.2);$('flash').style.opacity=.3*(1-sg(t,R.gemein,R.gemein+.5))}else $('flash').style.opacity=0;
  // 7 Silvester
  if(pc('ck',CUTS[6],CUTS[7],260,170,1.5,{from:-1100,z:8})){$('cktime').textContent=t>=R.mitternacht+.15?'00:00':'23:59';$('cktime').style.color=t>=R.mitternacht+.15?'#B3341F':'#2a2622'}
  if(t>=CUTS[6]&&t<CUTS[7]){const F=[['lena',225],['tom',435],['jonas',645],['max',855]];
    F.forEach((f,k)=>{const a=R.zusammen-.4+k*.13;if(t<a)return;const o={look:k<2?1:-1,up:0};[o.hy,o.sx,o.sy]=hop(t,a,.3,40);
      if(f[0]==='lena'&&t>=R.koenig){const h2=hop(t,R.koenig+.1,.35,60);o.hy=h2[0];o.sx=h2[1];o.sy=h2[2];o.up=1}
      if(f[0]==='max'&&t>=R.hinten){o.blink=.55;o.rot=Math.sin(t*20)*2+6;o.look=-1}
      const dimmed=(t>=R.koenig&&(f[0]==='tom'||f[0]==='jonas'));fig(f[0],f[1],1150,.75,Object.assign(o,{op:dimmed?.35:1}))});
    if(t>=R.koenig-.1){const u=back(sg(t,R.koenig-.15,R.koenig+.45));pc('crn',R.koenig-.1,CUTS[7],170,L(200,700,u),L(-30,-8,u),{instant:true,from:'none',z:9})}
    if(t>=R.hinten){const u=eo(sg(t,R.hinten,R.hinten+.5));pc('hat',R.hinten,CUTS[7],L(800,820,u),L(500,762,u),L(-10,28,u),{instant:true,from:'none',z:9,sc:.9})}else $('hat').style.opacity=0;
    if(t>=R.mitternacht+.15&&t<R.koenig)confetti(t,R.mitternacht+.15,540,380,800);
    else if(t>=R.koenig&&t<R.koenig+2.2)confetti(t,R.koenig,225,700,700);else confetti(t,-9,0,0,0)}
  else{$('hat').style.opacity=0;if(!(t>=R.zwoelf&&t<R.zwoelf+2)&&!(t>=CUTS[7]))confetti(t,-9,0,0,0)}
  // 8 Ende
  pc('end',CUTS[7]+.02,R.END+1,190,170,-1,{from:-1100,z:10});
  pc('app',R.gruppe,R.END+1,190,880,0,{pop:.5,z:10});
  if(t>=R.abgerechnet)confetti(t,R.abgerechnet,540,480,850);
  $('th').style.opacity=t<4.0?1:Math.max(0,1-(t-4.0)/.25);$('th').style.transform=`scale(${t<.25?L(1.25,1,eo(sg(t,0,.25))):1})`;$('cap').style.visibility=t<4.25?'hidden':'visible';caption(t);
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
