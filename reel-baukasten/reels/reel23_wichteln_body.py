import json as _json
_T = _json.load(open('/home/claude/work/reel33/timeline.json'))
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 2) or n >= 3 or (nxt and nxt[1] - t > .8):
        GROUPS.append(n); n = 0
HL = {"langweilig.", "Duell.", "ganzen", "Tisch.", "zwei", "gezogen.", "Minigame.", "Flaggen-Blitz.", "Emoji-Song.", "Wort", "Farbe.",
      "kommt's.", "tippen,", "Punkte", "bester", "Freund", "Ja.", "falsch.", "Wichtel-Gruppe.", "App", "Store."}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.0)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 15)}
R.update({'lw': W_('langweilig.', 1), 'duell': W_('Duell.', 2), 'ein3': W_('Ein', 3), 'spiel3': W_('Spiel', 3), 'fuer3': W_('für', 3), 'ganzen': W_('ganzen', 3),
          'gezogen': W_('gezogen.', 4), 'minigame': W_('Minigame.', 4), 'flag': W_('Flaggen-Blitz.', 5), 'emoji': W_('Emoji-Song.', 6),
          'wort': W_('Wort', 7), 'kommts': W_("kommt's.", 8), 'tippen': W_('tippen,', 9), 'punkte': W_('Punkte', 10),
          'ja': W_('Ja.', 12), 'falsch': W_('falsch.', 12), 'END': DUR})
RJSON = _json.dumps(R)

PURPLE = '#6B4E71'; GREEN = '#4E6E58'; GOLD = '#F2C14E'
HAT = f'''<g filter="url(#cut)"><path d="M48,62 Q70,-30 150,-18 Q215,-8 238,-46 Q236,10 214,62 Z" fill="{RED}"/>
<rect x="38" y="44" width="186" height="34" rx="17" fill="{PAPER}"/><circle cx="240" cy="-44" r="20" fill="{PAPER}"/></g>'''
FIGS = [('du', RED, None), ('bf', GREEN, 'Bester Freund'), ('lena', PURPLE, 'Lena'), ('tim', NAVY, 'Tim'), ('mia', SAND, 'Mia'), ('jonas', BROWN, 'Jonas')]
def figs():
    out = ''
    for f, c, nm in FIGS:
        h = figure(f, c, nm)
        h = h.replace(' </svg>', HAT + ' </svg>', 1)
        if nm == 'Bester Freund':
            h = h.replace('font:700 44px/1 Oswald;text-transform:uppercase">Bester Freund', 'font:700 34px/.95 Oswald;text-transform:uppercase">Bester<br>Freund')
        out += h
    return out

def otxt(i, t, w=860, fs=84):
    return f'<div class="piece" id="{i}" style="width:{w}px">{zet(w, f"<div style=\'text-align:center;font:700 {fs}px/1.02 Oswald;text-transform:uppercase\'>{t}</div>", pad="14px 20px 20px")}</div>'
def stampd(sid, txt, fs, col=RED):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:10px solid {col};border-radius:18px;padding:8px 30px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'

STOCK = ''.join(f'<g transform="translate({90+i*150},150) rotate({(-1)**i*4})"><path d="M0,0 h62 v120 q0,40 -40,40 h-40 q-30,0 -30,-28 q0,-28 30,-28 h18 Z" fill="{c}"/><rect x="-6" y="-6" width="74" height="26" rx="6" fill="{PAPER}"/></g>'
                for i, c in enumerate([RED, GREEN, GOLD, PURPLE]))
BRICKS = ''.join(f'<rect x="{30+(r%2)*40+c*80}" y="{190+r*44}" width="74" height="38" rx="4" fill="#8C3A2A"/>' for r in range(10) for c in range(9) if 30+(r%2)*40+c*80 < 760)
FIRE = f'''<svg width="820" height="720" viewBox="0 0 820 720"><g filter="url(#cut)">
 <rect x="20" y="180" width="780" height="540" fill="#A8473A"/>{BRICKS}
 <rect x="0" y="120" width="820" height="70" rx="10" fill="{BROWN}"/>
 <rect x="230" y="380" width="360" height="340" rx="16" fill="#1a1512"/>
 <path d="M300,720 Q290,560 360,520 Q350,600 410,560 Q400,470 470,440 Q470,560 520,540 Q560,620 520,720 Z" fill="#E8822F"/>
 <path d="M350,720 Q350,620 400,600 Q410,650 450,630 Q470,680 480,720 Z" fill="{GOLD}"/></g>{STOCK}</svg>'''
GIFT = f'''<svg width="230" height="200" viewBox="0 0 230 200"><g filter="url(#cut)"><rect x="10" y="60" width="210" height="140" fill="{RED}"/><rect x="0" y="40" width="230" height="40" fill="#C9453A"/>
 <rect x="100" y="40" width="30" height="160" fill="{GOLD}"/><path d="M115,40 Q60,-10 70,30 Q80,45 115,40 Q170,-10 160,30 Q150,45 115,40" fill="{GOLD}"/></g></svg>'''
XMARK = f'<svg width="330" height="330" viewBox="0 0 330 330"><circle cx="165" cy="165" r="140" fill="none" stroke="{RED}" stroke-width="22"/><path d="M75,75 L255,255 M255,75 L75,255" stroke="{RED}" stroke-width="26" stroke-linecap="round"/></svg>'
WINDOW = f'''<svg width="380" height="330" viewBox="0 0 380 330"><g filter="url(#cut)"><rect x="0" y="0" width="380" height="330" rx="10" fill="{PAPER}"/>
 <rect x="22" y="22" width="336" height="286" fill="#1C2638"/></g><g id="wsnow"></g>
 <rect x="183" y="22" width="14" height="286" fill="{PAPER}"/><rect x="22" y="158" width="336" height="14" fill="{PAPER}"/></svg>'''
TREE = f'''<svg width="300" height="560" viewBox="0 0 300 560"><g filter="url(#cut)"><rect x="128" y="470" width="44" height="80" fill="{BROWN}"/>
 <path d="M150,40 L270,250 L210,250 L290,480 L10,480 L90,250 L30,250 Z" fill="#2E6B47"/>
 <circle cx="120" cy="230" r="13" fill="{RED}"/><circle cx="190" cy="300" r="13" fill="{GOLD}"/><circle cx="100" cy="400" r="13" fill="{GOLD}"/><circle cx="210" cy="420" r="13" fill="{RED}"/><circle cx="160" cy="160" r="11" fill="{PAPER}"/>
 <path d="M150,0 L162,30 L194,30 L168,48 L178,78 L150,60 L122,78 L132,48 L106,30 L138,30 Z" fill="{GOLD}"/></g></svg>'''
_BY = [46, 58, 64, 62, 54, 44, 36, 30, 28, 30, 33, 38, 42, 46, 48]
LIGHTS = f'<svg width="1080" height="110" viewBox="0 0 1080 110"><path d="M0,20 Q270,80 540,30 Q810,-10 1080,40" stroke="{INK}" stroke-width="4" fill="none"/>' + \
    ''.join(f'<circle class="bulb" cx="{30+i*70}" cy="{_BY[i]+14}" r="13" fill="{[RED,GOLD,GREEN,PAPER][i%4]}"/>' for i in range(15)) + '</svg>'
SOFA = sofa()
def claw():
    return f'''<div class="str" style="position:absolute;left:57px;bottom:96px;width:6px;background:{INK}"></div><svg width="120" height="110" viewBox="0 0 120 110" style="position:absolute;left:0;bottom:0"><g filter="url(#cut)">
 <rect x="35" y="0" width="50" height="34" rx="8" fill="{INK}"/><path d="M42,30 Q8,50 22,100" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>
 <path d="M78,30 Q112,50 98,100" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/></g></svg>'''
def sign(i, a, b, c):
    return f'''<div class="piece" id="{i}" style="width:860px;transform-origin:50% -120px"><div style="position:absolute;left:428px;top:-140px;width:4px;height:140px;background:{INK}"></div>
 <div style="background:{RED};color:{PAPER};padding:22px 30px 28px;text-align:center;border-radius:6px;box-shadow:0 0 0 8px {PAPER} inset">
 <div style="font:600 30px 'IBM Plex Mono';letter-spacing:.18em;text-transform:uppercase;color:{GOLD}">Minigame</div>
 <div style="font:700 96px/1 Oswald;text-transform:uppercase;margin-top:8px">{a} <span style="font-size:60px;color:{GOLD}">gegen</span> {b}</div>
 <div style="font:700 70px/1 Oswald;text-transform:uppercase;margin-top:12px">{c}</div></div></div>'''
SIGNS = sign('sg1', 'Lena', 'Tim', 'Flaggen-Blitz') + sign('sg2', 'Mia', 'Jonas', 'Emoji-Song') + sign('sg3', 'Tim', 'Mia', 'Wort nicht Farbe')
FLAG = f'<div class="piece" id="flagc" style="width:380px"><div class="paper" style="padding:22px"><img src="file:///home/claude/work/challenge/node_modules/flag-icons/flags/4x3/no.svg" style="width:336px;height:252px;display:block;border:4px solid {INK}"></div>{D.teeth(380,14)}</div>'
EMO = ''.join(f'<div class="piece" id="em{k}" style="filter:drop-shadow(6px 10px 6px rgba(0,0,0,.35));font-size:150px;line-height:1">{e}</div>' for k, e in enumerate(['⏪', '🎄', '❤️']))
WORDC = f'<div class="piece" id="wordc" style="width:420px"><div class="paper" style="padding:30px;text-align:center;font:700 180px/1 Oswald;color:#2F5FB3">ROT</div>{D.teeth(420,14)}</div>'
def tip(i, col, name):
    return f'''<div class="piece" id="{i}" style="width:170px"><div class="paper" style="padding:8px 6px 10px;text-align:center"><div class="sm" style="font-size:15px">Tipp</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:8px;margin-top:4px"><i style="display:inline-block;width:22px;height:22px;border-radius:50%;background:{col}"></i><b style="font:700 40px/1 Oswald;text-transform:uppercase">{name}</b></div></div>{D.teeth(170,12)}</div>'''
TIPS = tip('tp1', NAVY, 'Tim') + tip('tp2', SAND, 'Mia') + tip('tp3', NAVY, 'Tim') + tip('tp4', SAND, 'Mia')
STICK = f'<div class="piece" id="stick" style="width:840px"><div style="background:{GREEN};color:{PAPER};padding:24px 20px;text-align:center;white-space:nowrap;font:700 88px/1 Oswald;text-transform:uppercase;border:8px solid {PAPER}">Richtig getippt ✓</div></div>'
PLUS = f'<div class="piece" id="plus" style="filter:none;font:700 110px/1 Oswald;color:{GOLD};text-shadow:0 7px 0 rgba(0,0,0,.35);text-transform:uppercase;white-space:nowrap">+ Punkte</div>'
BUBBLE = f'''<div class="piece" id="bub" style="width:860px"><div class="paper" style="border-radius:40px;padding:34px 40px;text-align:center;font:700 82px/1.04 Oswald;text-transform:uppercase">Hat dein <span style="color:{RED}">bester Freund</span> gegen dich getippt?</div>
 <svg width="80" height="70" style="position:absolute;left:560px;bottom:-60px"><path d="M0,0 L80,0 L20,70 Z" fill="{PAPER}"/></svg></div>'''
MINI = ''.join(f'<g transform="translate({60+k*130},150)"><circle cx="50" cy="40" r="34" fill="{PAPER}"/><path d="M28,70 Q50,60 72,70 L84,150 L16,150 Z" fill="{PAPER}"/><rect x="16" y="112" width="68" height="20" fill="{c}"/><path d="M18,28 Q40,-20 86,-8 L72,22 Z" fill="{RED}"/><rect x="14" y="20" width="74" height="14" rx="7" fill="{PAPER}"/></g>' for k, c in enumerate([PURPLE, NAVY, SAND, BROWN]))
_HL = [(14+i*48, 300-(14+i*48)*260/350) if 14+i*48 <= 350 else (14+i*48, 40+((14+i*48)-350)*260/350) for i in range(15)]
HOUSE = f'''<svg width="700" height="720" viewBox="0 0 700 720"><g filter="url(#cut)"><path d="M0,300 L350,40 L700,300 Z" fill="#5A2C2A"/><rect x="60" y="290" width="580" height="430" fill="#6E3A33"/>
 <rect x="110" y="370" width="480" height="300" fill="{GOLD}"/><g transform="translate(0,370)">{MINI}</g><rect x="342" y="370" width="16" height="300" fill="#6E3A33"/></g>
 <path d="M0,300 L350,40 L700,300" stroke="{PAPER}" stroke-width="10" fill="none"/>''' + \
    ''.join(f'<circle class="bulb" cx="{x:.0f}" cy="{y:.0f}" r="13" fill="{[RED,GOLD,GREEN,PAPER][k%4]}"/>' for k, (x, y) in enumerate(_HL)) + '</svg>'
END = f'''<div class="piece" id="end" style="width:600px;filter:none"><div style="text-align:center">
 <img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:380px;height:380px;border-radius:88px;box-shadow:0 24px 50px rgba(0,0,0,.5)">
 <div style="font:700 150px/1 Oswald;text-transform:uppercase;color:{PAPER};margin-top:40px;text-shadow:0 6px 0 rgba(0,0,0,.35)">Duell</div>
 <div style="font:700 64px/1 Oswald;text-transform:uppercase;color:{PAPER};margin-top:18px">Jetzt im App Store</div>
 <div style="font:700 70px/1 Oswald;text-transform:uppercase;color:{GOLD};margin-top:40px">Link in der Bio</div></div></div>'''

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
.red{{color:{RED}}}
.fig{{position:absolute;left:0;top:0;width:260px;height:430px;transform-origin:50% 100%;opacity:0;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.32))}}
.tag{{position:absolute;left:50%;bottom:-62px;width:180px;margin-left:-90px;transform:rotate(-3deg)}}
#spot{{position:absolute;left:140px;top:300px;width:800px;height:1150px;opacity:0;clip-path:polygon(40% 0,60% 0,100% 100%,0 100%);background:linear-gradient(180deg,rgba(255,250,230,.0),rgba(255,250,230,.2));z-index:12}}
#dim{{position:absolute;left:-300px;top:-500px;width:1700px;height:2900px;background:rgba(0,0,0,.7);opacity:0;z-index:11}}
#cap{{position:absolute;left:50px;right:50px;top:1560px;text-align:center;font:700 110px/1.02 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3)}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:{GOLD}}}
.sn{{position:absolute;left:0;top:0;width:12px;height:12px;border-radius:50%;background:#fff;opacity:0}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(0,0,0,.5) 100%);pointer-events:none;z-index:15}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:16}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div class="safe" style="z-index:5"><div id="stage">
 <div class="piece" id="lights" style="filter:none">{LIGHTS}</div>
 <div class="piece" id="win">{WINDOW}</div>
 <div class="piece" id="tree">{TREE}</div>
 <div class="piece" id="fire">{FIRE}</div>
 <div class="piece" id="gift">{GIFT}</div>
 <div class="piece" id="xm" style="filter:none">{XMARK}</div>
 <div class="piece" id="sofa">{SOFA}</div>
 <div class="piece" id="house">{HOUSE}</div>
 <div id="snow"></div>
 <div id="spot"></div>
 {figs()}
 <div class="piece" id="cl1" style="width:120px;height:600px;filter:none">{claw()}</div><div class="piece" id="cl2" style="width:120px;height:600px;filter:none">{claw()}</div>
 {SIGNS}{FLAG}{EMO}{WORDC}{TIPS}{STICK}{PLUS}{BUBBLE}{END}
 {otxt('h1', 'Wichteln ist <span class=red>langweilig.</span>', 900, 92)}
 {otxt('h2', '<span style="white-space:nowrap">Dieses Jahr …</span>', 700, 92)}
 {otxt('h3', 'Für den <span class=red>ganzen</span> Tisch.', 820, 88)}
 {otxt('h4', '<span class=red>Zwei</span> werden gezogen.', 860, 88)}
 {otxt('h5', 'Aber …', 420, 120)}
 {otxt('h6', 'Schick das in eure <span class=red>Wichtel-Gruppe.</span>', 900, 82)}
 {stampd('stD', 'Duell', 200)}{stampd('stJa', 'Ja.', 130, INK)}{stampd('stF', 'Falsch', 130)}
 <div id="dim"></div>
 <div id="cap"></div>
</div></div>
<div id="vig"></div><div id="grain"></div>
"""

JS = r"""
<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,u)=>a+(b-a)*u;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
function hop(t,a,d,h){const u=seg(t,a,a+d);if(u<=0||u>=1){const ld=seg(t,a+d,a+d+.18),sq=ld>0&&ld<1?Math.sin(ld*Math.PI)*.15:0;return [0,1+sq,1-sq]}
  const st=u<.15?(.15-u)/.15*.18:.07;return [-4*h*u*(1-u),1-st*.6,1+st]}
const R=__R__;const CAP=__CAP__;
const RNG=i=>{let x=Math.sin(i*91.7)*43758.5;return x-Math.floor(x)};
let ck=-1;
function caption(t){const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$('cap');el.style.zIndex=20;
  if(k!==ck){ck=k;el.innerHTML=k<0?'':CAP[k].w.map(w=>`<span class="${w[2]?'hl':''}">${w[0]}</span>`).join(' ')}
  if(k<0)return;el.querySelectorAll('span').forEach((s,i)=>{const a=CAP[k].w[i][1]-.04,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${u<1?L(1.35,1,eo(u)):1})`})}
function shakeAt(t,a,amp){const u=seg(t,a,a+.3);return u>0&&u<1?Math.sin(u*38)*amp*(1-u):0}
let t_=0;
function pc(id,a,z,x,y,r,o={}){const el=$(id);el.style.zIndex=o.z||8;if(t_<a||t_>=z){el.style.opacity=0;return false}
  const u=o.instant?1:back(seg(t_,a,a+.28));el.style.opacity=1;
  const dy=o.from==='none'||o.pop?0:L(o.from||-600,0,u);
  el.style.transform=`translate(${x}px,${y+dy}px) rotate(${r+(o.swing?Math.sin((t_-a)*7)*6*Math.exp(-(t_-a)*2.2):0)}deg) scale(${(o.sc||1)*(o.pop?L(.2,1,u):1)})`;return true}
function stamp(id,a,z,x,y,r){const el=$(id);el.style.zIndex=13;if(t_<a||t_>=z){el.style.opacity=0;return}
  const u=seg(t_,a,a+.16);el.style.opacity=1;el.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${L(2.6,1,eo(u))})`}
const ids=['du','bf','lena','tim','mia','jonas'];
const GRAB=1085;
function clawS(t){const a=R.s4,g=R.gezogen-.15,m=R.minigame,z=R.s5-.15;if(t<a||t>=z)return null;
  if(t<g)return {cy:L(340,GRAB,eio(seg(t,a,g))),dy:0,hold:false};
  if(t<m){const dy=L(0,-230,eio(seg(t,g,g+.45)));return {cy:GRAB+dy,dy,hold:true}}
  const dy=L(-230,0,eio(seg(t,m,m+.35)));if(t<m+.35)return {cy:GRAB+dy,dy,hold:true};
  return {cy:L(GRAB,340,eio(seg(t,m+.35,z))),dy:0,hold:false}}
const SOF={lena:230,tim:430,mia:650,jonas:850};
function sofa4(yb,s,del){const o={};Object.keys(SOF).forEach((k,i)=>o[k]=[SOF[k],yb,s,1,del?del[i]:0]);return o}
const SC=[
 [0,{du:[260,1350,.95,1,0]}],
 [R.s2-.1,{lena:[400,1300,.85,1,0],tim:[680,1300,.85,1,0]}],
 [R.duell-.05,sofa4(1330,.72)],
 [R.s3-.1,sofa4(1330,.72,[R.ein3,R.spiel3,R.fuer3,R.ganzen])],
 [R.s4-.1,sofa4(1330,.72)],
 [R.s5-.1,{lena:[320,1390,.95,1,0],tim:[760,1390,.95,1,0]}],
 [R.s6-.1,{mia:[320,1390,.95,1,0],jonas:[760,1390,.95,1,0]}],
 [R.s7-.1,{tim:[320,1390,.95,1,0],mia:[760,1390,.95,1,0]}],
 [R.s8-.1,{}],
 [R.s9-.1,sofa4(1330,.72)],
 [R.s11-.1,{du:[320,1390,1,1,0],bf:[760,1390,1,1,0]}],
 [R.s13-.1,{}],
];
function figState(id,t){let k=0;SC.forEach((s,i)=>{if(t>=s[0])k=i});const c=SC[k][1][id];if(!c)return null;
  const a=c[4]?c[4]-.05:SC[k][0];if(t<a)return null;const b=back(seg(t,a,a+.28));
  const p=k>0?SC[k-1][1][id]:null;const cont=p&&p[0]===c[0]&&p[1]===c[1]&&!c[4];
  return {x:c[0],yb:c[1]+(cont?0:L(500,0,b)),s:c[2]*(cont?1:L(.6,1,b)),op:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=st.op*(o.op===undefined?1:o.op);el.style.zIndex=o.z||7;
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const tg=el.querySelector('.tag');if(tg)tg.style.opacity=o.tag?1:0}
const NS=46;{let h='';for(let i=0;i<NS;i++)h+='<div class="sn"></div>';$('snow').innerHTML=h;
  let w='';for(let i=0;i<26;i++)w+=`<circle class="ws" r="4" fill="#fff"/>`;$('wsnow').innerHTML=w}
function snow(t,on){document.querySelectorAll('.sn').forEach((e,i)=>{if(!on){e.style.opacity=0;return}const sp=90+RNG(i)*80,x=RNG(i+5)*1080+Math.sin(t*1.3+i)*20,y=((RNG(i+9)*2100+t*sp)%2100)-120;
  e.style.opacity=.85;e.style.zIndex=4;e.style.transform=`translate(${x}px,${y}px) scale(${.6+RNG(i+2)})`});
  document.querySelectorAll('.ws').forEach((e,i)=>{const x=26+RNG(i+30)*328,y=22+((RNG(i+40)*286+t*(40+RNG(i)*30))%286);e.setAttribute('cx',x);e.setAttribute('cy',y)})}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,R.lw+.12,10)+shakeAt(t,R.duell,14)+shakeAt(t,R.ja,10)+shakeAt(t,R.falsch,14)+shakeAt(t,R.s8,8);
  $('stage').style.transform=`translate(${sh}px,${sh*.4}px)`;
  const wide=(t>=R.s2-.1&&t<R.s4-.1)||(t>=R.s9-.1&&t<R.s10-.1);
  // Kamin
  pc('fire',-1,R.s2-.1,130,440,0,{instant:true,z:3});
  pc('gift',.25,R.s2-.1,560,1130,3,{z:6});
  pc('h1',0,R.s2-.1,90,150,-1.5,{z:9,instant:true});
  stamp('xm',R.lw+.12,R.s2-.1,510,1050,-8);
  // Raum
  pc('lights',R.s2-.1,R.s13-.1,0,20,0,{instant:true,z:2});
  if(t>=R.s9-.1&&t<R.s10-.1)pc('win',R.s9-.1,R.s10-.1,120,410,-1,{instant:true,z:3});else pc('win',R.s2-.1,R.s4-.1,120,410,-1,{instant:true,z:3});
  {const tr=$('tree');tr.style.zIndex=3;tr.style.transformOrigin='0 0';if(wide){tr.style.opacity=1;tr.style.transform='translate(830px,385px) scale(.68)'}else tr.style.opacity=0}
  pc('sofa',R.s2-.1,R.s13-.1,40,1150,0,{instant:true,z:4});
  {const d=$('dim');let o=0;if(t>=R.s2-.1&&t<R.duell)o=.75;if(t>=R.duell&&t<R.duell+.3)o=.75*(1-seg(t,R.duell,R.duell+.3));if(t>=R.s8-.1&&t<R.s9-.1)o=.8;d.style.opacity=o;
   const s=$('spot');s.style.opacity=(t>=R.s2-.05&&t<R.duell)?eo(seg(t,R.s2-.05,R.s2+.2)):0}
  pc('h2',R.s2,R.duell+.6,190,150,-1.5,{z:13});
  stamp('stD',R.duell,R.s3-.1,270,700,-8);
  pc('h3',R.s3,R.s4-.1,130,150,1,{z:9});
  pc('h4',R.s4,R.s5-.1,110,150,-1,{z:9});
  // Greifzangen
  const C=clawS(t);[['cl1',430],['cl2',650]].forEach(([id,x])=>{const el=$(id);if(!C){el.style.opacity=0;return}el.style.opacity=1;el.style.zIndex=8;
    el.style.transform=`translate(${x-60}px,${C.cy-600}px)`;el.querySelector('.str').style.height=`${Math.max(0,C.cy-96-340)}px`;
    const sv=el.querySelector('svg');sv.style.transformOrigin='60px 110px';sv.style.transform=`scale(${C.hold?1.25:1.6},1.6)`});
  // Minigames
  pc('sg1',R.s5-.05,R.s6-.1,110,200,0,{z:9,swing:true,from:-500});
  pc('flagc',R.flag-.1,R.s6-.1,350,570,-2,{z:9,pop:true});
  pc('sg2',R.s6-.05,R.s7-.1,110,200,0,{z:9,swing:true,from:-500});
  ['em0','em1','em2'].forEach((e,k)=>pc(e,R.emoji-.15+k*.12,R.s7-.1,250+k*210,650+(k%2)*30,(k-1)*8,{z:9,pop:true}));
  pc('sg3',R.s7-.05,R.s8-.1,110,200,0,{z:9,swing:true,from:-500});
  if(pc('wordc',R.wort-.1,R.s8-.1,330,560,0,{z:9,pop:true}))$('wordc').style.transform+=` rotate(${Math.sin(t*14)*4}deg)`;
  pc('h5',R.s8-.05,R.s9-.1,330,700,-3,{z:13,from:-900});
  // Tipps
  [['tp1',230],['tp2',430],['tp3',650],['tp4',850]].forEach(([id,x],k)=>pc(id,R.tippen-.1+k*.07,R.s11-.1,x-85,795,k%2?3:-3,{z:9,pop:true}));
  pc('stick',R.s10-.05,R.s11-.1,120,330,-4,{z:10,pop:true});
  if(pc('plus',R.punkte-.05,R.s11-.1,330,560,3,{z:10,pop:true}))$('plus').style.transform+=` translateY(${-seg(t,R.punkte,R.s11)*30}px)`;
  // Bester Freund
  pc('bub',R.s11-.05,R.s13-.1,110,160,1,{z:9,pop:true});
  stamp('stJa',R.ja,R.s13-.1,140,620,-8);
  stamp('stF',R.falsch,R.s13-.1,460,630,6);
  // Haus, Ende
  pc('house',R.s13-.1,R.s14-.05,190,440,0,{z:6,pop:true});
  pc('h6',R.s13,R.s14-.05,90,130,-1.5,{z:9});
  pc('end',R.s14-.05,R.END+1,240,340,0,{z:9,pop:true});
  snow(t,(t>=R.s3-.1&&t<R.s4-.1)||(t>=R.s9-.1&&t<R.s11-.1)||t>=R.s13-.1);
  document.querySelectorAll('.bulb').forEach((b,i)=>b.style.opacity=.55+.45*Math.sin(t*6+i*1.9));
  // Figuren
  ids.forEach((id,i)=>{let st=figState(id,t);const o={};if(!st){fig(id,null,o);return}
    if(C&&C.hold&&(id==='tim'||id==='mia'))st={x:st.x,yb:st.yb+C.dy,s:st.s,op:1};
    if(t<R.s2-.1){o.look=1;o.blink=t>=R.lw?.45:0;if(t>=R.lw+.12)[o.hy,o.sx,o.sy]=hop(t,R.lw+.12,.3,20)}
    else if(t<R.duell){o.look=id==='lena'?1:-1;o.up=1}
    else if(t<R.s5-.1){o.look=Math.sin(t*2+i)>0?1:-1;
      if((id==='tim'||id==='mia')&&t>=R.gezogen-.15){o.up=1;o.sy=1.05;o.look=0}
      if(t>=R.duell&&t<R.duell+.5)[o.hy,o.sx,o.sy]=hop(t,R.duell+i*.05,.35,40)}
    else if(t<R.s8-.1){o.tag=true;o.look=(st.x<540)?1:-1;const s0=[R.s5,R.s6,R.s7].filter(a=>t>=a-.1).pop();if(st.x<540)[o.hy,o.sx,o.sy]=hop(t,s0+.15,.3,30);else [o.hy,o.sx,o.sy]=hop(t,s0+.35,.3,30)}
    else if(t<R.s11-.1){o.up=1;o.look=Math.sin(t*3+i)*.8;if(t>=R.tippen-.1&&t<R.tippen+.6)[o.hy,o.sx,o.sy]=hop(t,R.tippen-.1+(i-2)*.07,.3,30);
      if(t>=R.s10-.05&&(id==='lena'||id==='jonas'))[o.hy,o.sx,o.sy]=hop(t,R.s10+(id==='lena'?0:.1),.35,60)}
    else{if(id==='du'){o.look=1;if(t>=R.falsch)[o.hy,o.sx,o.sy]=hop(t,R.falsch+.1,.32,70);else if(t>=R.ja){o.blink=.5}}
      if(id==='bf'){o.tag=true;o.look=-1;if(t>=R.ja&&t<R.falsch){o.look=0;o.up=1}
        if(t>=R.falsch){const u=eio(seg(t,R.falsch,R.falsch+.45));o.rot=L(0,80,u);o.blink=.6;o.tag=u<.3}}}
    fig(id,st,o)});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
