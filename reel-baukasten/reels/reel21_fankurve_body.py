import json as _json, re as _re
_T = _json.load(open('/home/claude/work/reel31/timeline.json'))
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 2) or n >= 4 or (nxt and nxt[1] - t > .9):
        GROUPS.append(n); n = 0
HL = {"Partyspiel", "zwei", "zufällig", "eins", "25", "Minispielen", "Twist!", "Tempo,", "Bluffen,", "Köpfchen.", "nicht", "spaßige", "Twist:",
      "Chaos.", "tippen,", "gewinnt.", "Fankurve.", "unter.", "Punkte.", "Sofa", "lacht", "Grund,", "alle"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .05, c['w'][-1][1] + 1.3)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 8)}
R.update({'zwei': W_('zwei', 1), 'gezogen': W_('gezogen', 1), 'eins': W_('eins', 1), 'n25': W_('25', 1), 'mini': W_('Minispielen', 1),
          'twist2': W_('Twist!', 2), 'alles': W_('alles:', 3), 'tempo': W_('Tempo,', 3), 'bluff': W_('Bluffen,', 3), 'koepf': W_('Köpfchen.', 3),
          'spass': W_('spaßige', 4), 'hier': W_('Hier', 4), 'twist4': W_('Twist:', 4), 'der4': W_('Der', 4), 'chaos': W_('Chaos.', 4),
          'tippen': W_('tippen,', 5), 'gewinnt': W_('gewinnt.', 5), 'und5': W_('Und', 5), 'fank': W_('Fankurve.', 5),
          'unter': W_('unter.', 6), 'keine': W_('Keine', 6), 'und6': W_('Und', 6), 'lacht': W_('lacht', 6),
          'grund': W_('Grund,', 7), 'dieses': W_('dieses', 7), 'party7': W_('Partyspiel', 7), 'END': DUR})
RJSON = _json.dumps(R)

SCR = _json.load(open('/home/claude/work/reel26/screens.json'))
G2 = _json.load(open('/home/claude/work/app/games2.json'))
BF = _json.load(open('/home/claude/work/app/bluff.json'))
def clean(h):
    h = _re.sub(r'<div class="top">.*?</div>', '', h, count=1, flags=_re.S)
    i = h.rfind('</section>')
    h = h[:i+10] if i > 0 else h
    return h.replace('<span>Einzelspieler</span>', '<span>Minigame</span>')
GAMES = [clean(G2['schnapp']), clean(BF['vote']), clean(SCR['game'][3])]
APPCSS = open('/home/claude/work/reel31/app13.css').read().replace(':root', ':host') + """
:host{all:initial;display:block;width:390px;font-family:'IBM Plex Mono',monospace;font-size:15px;line-height:1.45;color:var(--ink);-webkit-font-smoothing:antialiased}
*{box-sizing:border-box} .ticket{margin:0} button{font-family:inherit}
"""
SJS = _json.dumps({'games': GAMES}, ensure_ascii=False)
CSSJS = _json.dumps(APPCSS)

PURPLE = '#6B4E71'; GREEN = '#4E6E58'; GREY = '#7A8C99'
# links: l1 l2 du l3 / rechts: r1 bf r2 r3
FIGS = [('l1', SAND), ('l2', PURPLE), ('du', RED), ('l3', BROWN), ('r1', GREEN), ('bf', NAVY), ('r2', SAND), ('r3', GREY)]
def figs():
    return ''.join(figure(f, c, None, False) for f, c in FIGS)

def otxt(i, t, w=860, fs=84):
    return f'<div class="piece ost" id="{i}" style="width:{w}px">{zet(w, f"<div style=\'text-align:center;font:700 {fs}px/1.02 Oswald;text-transform:uppercase\'>{t}</div>", pad="16px 20px 22px")}</div>'
OST = [('oTw', 'Warte auf den <span class=red>Twist!</span>'), ('oTw2', 'Der <span class=red>Twist:</span>'), ('oTipp', 'Alle <span class=red>tippen</span>')]
ost_html = ''.join(otxt(i, t) for i, t in OST)

def stampd(sid, txt, fs, col=RED):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:9px solid {col};border-radius:16px;padding:10px 30px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'
STAMPS = stampd('vs1', 'VS', 96) + stampd('st0', '0 Punkte', 80) + stampd('stChaos', 'Chaos', 170)

# Wimpelkette
def bunting():
    cols = [RED, PAPER, SAND, NAVY, PAPER, RED, SAND, GREEN, PAPER, RED, SAND, NAVY]
    tri = ''.join(f'<path d="M{20+i*88},22 L{100+i*88},22 L{60+i*88},110Z" fill="{cols[i%len(cols)]}"/>' for i in range(12))
    return f'<svg width="1080" height="130" viewBox="0 0 1080 130"><path d="M0,14 Q540,40 1080,14" stroke="{INK}" stroke-width="5" fill="none"/><g filter="url(#cut)">{tri}</g></svg>'
def rug():
    return f'''<svg width="960" height="320" viewBox="0 0 960 320"><g filter="url(#cut)"><ellipse cx="480" cy="160" rx="470" ry="150" fill="{SAND}"/>
 <ellipse cx="480" cy="160" rx="470" ry="150" fill="url(#shade)"/><ellipse cx="480" cy="160" rx="420" ry="118" fill="none" stroke="#B5A487" stroke-width="6" stroke-dasharray="22 16"/></g></svg>'''
def sofa_s(i):
    return f'<div class="piece" id="{i}" style="width:520px;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.3))"><div style="transform:scale(.52);transform-origin:0 0;width:1000px;height:330px">{sofa()}</div></div>'
def bomb():
    return f'''<svg width="260" height="300" viewBox="0 0 260 300" style="overflow:visible"><g filter="url(#cut)">
 <path id="fuse" d="M160,70 Q200,20 230,30" stroke="{BROWN}" stroke-width="10" fill="none" stroke-linecap="round"/>
 <rect x="125" y="56" width="50" height="34" rx="8" fill="{INK}" transform="rotate(20 150 73)"/>
 <circle cx="130" cy="180" r="110" fill="{INK}"/><ellipse cx="95" cy="140" rx="26" ry="16" fill="#fff" opacity=".2"/>
 <rect x="40" y="160" width="180" height="56" rx="8" fill="{PAPER}" transform="rotate(-6 130 188)"/>
 <text x="130" y="203" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="{RED}" transform="rotate(-6 130 188)">CHAOS</text></g>
 <g id="spark"><circle cx="232" cy="28" r="14" fill="#F2C14E"/><circle cx="232" cy="28" r="7" fill="#fff"/></g></svg>'''
def fan_cards():
    names = ['Schnapp!', 'Flaggen-Blitz', 'Takt halten', 'Emoji-Song', 'Zeitstrahl', 'Begriff erfinden', 'Wort, nicht Farbe']
    out = ''
    for k, n in enumerate(names):
        out += f'<div class="piece fc" id="fc{k}" style="width:230px"><div class="paper" style="padding:18px 14px 22px;text-align:center"><div class="sm" style="font-size:15px">Minigame</div><div style="font:700 36px/1.05 Oswald;text-transform:uppercase;margin-top:8px">{n}</div></div>{D.teeth(230,14)}</div>'
    out += f'<div class="piece" id="fcMain" style="width:300px"><div class="paper" style="padding:22px 14px 26px;text-align:center"><div class="sm" style="font-size:18px">Minigames</div><div style="font:700 150px/1 Oswald;color:{RED}">25</div></div>{D.teeth(300,16)}</div>'
    return out
def tip(i, col, name):
    return f'''<div class="piece tip" id="{i}" style="width:150px"><div class="paper" style="padding:8px 6px 10px;text-align:center"><div class="sm" style="font-size:14px">Tipp</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:6px;margin-top:4px"><i style="display:inline-block;width:22px;height:22px;border-radius:50%;background:{col}"></i><b style="font:700 34px/1 Oswald;text-transform:uppercase">{name}</b></div></div>{D.teeth(150,12)}</div>'''
TIPS = ''.join(tip(f'tp_{f}', RED if f[0] == 'l' else NAVY, 'Rot' if f[0] == 'l' else 'Blau') for f in ['l1', 'l2', 'l3', 'r1', 'r2', 'r3'])
def banner(i, col, txt, flip=False):
    return f'''<div class="piece" id="{i}" style="width:420px;height:300px;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.3))">
 <div style="position:absolute;left:{'auto' if flip else '30px'};right:{'30px' if flip else 'auto'};top:0;width:12px;height:300px;background:{BROWN};border-radius:6px"></div>
 <div class="flag" style="position:absolute;{'right:42px' if flip else 'left:42px'};top:10px;width:340px;height:110px;background:{col};color:{PAPER};font:700 62px/110px Oswald;text-transform:uppercase;text-align:center;transform-origin:{'100%' if flip else '0'} 0">{txt}</div></div>'''
def finger(i, col):
    return f'''<div class="piece" id="{i}" style="width:120px"><svg width="120" height="200" viewBox="0 0 120 200"><g filter="url(#cut)">
 <rect x="42" y="0" width="36" height="90" rx="18" fill="{col}"/><rect x="10" y="70" width="100" height="110" rx="30" fill="{col}"/>
 <text x="60" y="145" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="46" fill="{PAPER}">#1</text></g></svg></div>'''
def cloud():
    return f'''<div class="piece" id="cloud" style="width:460px"><svg width="460" height="200" viewBox="0 0 460 200"><g filter="url(#cut)">
 <path d="M60,170 Q10,170 20,125 Q30,85 85,95 Q95,30 170,40 Q215,0 275,35 Q345,15 365,80 Q440,80 440,135 Q440,175 390,172 Z" fill="#8E8A82"/></g>
 <g stroke="{GREY}" stroke-width="6" stroke-linecap="round">{''.join(f'<line x1="{90+k*60}" y1="182" x2="{80+k*60}" y2="198"/>' for k in range(6))}</g></svg></div>'''
def haha(i, t):
    return f'<div class="piece" id="{i}" style="filter:none;font:700 64px/1 Oswald;color:{RED};text-shadow:0 4px 0 rgba(0,0,0,.35)">{t}</div>'
def xmark():
    return f'<svg id="xm" width="900" height="420" viewBox="0 0 900 420" style="position:absolute;left:0;top:0;opacity:0;z-index:11;overflow:visible"><path id="x1" d="M80,40 L820,380" stroke="{RED}" stroke-width="30" stroke-linecap="round" fill="none" stroke-dasharray="820" stroke-dashoffset="820"/><path id="x2" d="M820,40 L80,380" stroke="{RED}" stroke-width="30" stroke-linecap="round" fill="none" stroke-dasharray="820" stroke-dashoffset="820"/></svg>'

SHEETS = [('Tempo', RED, PAPER), ('Bluffen', INK, PAPER), ('Köpfchen', PAPER, INK)]

HTML_HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#1F4D3A;font-family:'IBM Plex Mono';color:{INK}}}
#felt{{position:absolute;inset:0;background:url('file://{A}/felt/felt-tanne.png');background-size:cover}}
.safe{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;transform:translate(116px,207px) scale(.72)}}
#stage{{position:absolute;inset:0}}
.paper{{background:{PAPER};position:relative}}
.piece{{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.3))}}
.host{{position:absolute;left:0;top:0;width:390px;transform-origin:0 0;opacity:0;filter:drop-shadow(8px 14px 12px rgba(0,0,0,.35))}}
.sm{{font:500 22px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.red{{color:{RED}}}
.fig{{position:absolute;left:0;top:0;width:260px;height:430px;transform-origin:50% 100%;opacity:0;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.32))}}
#sheet{{position:absolute;inset:0;opacity:0;z-index:12}}
#cap{{position:absolute;left:50px;right:50px;top:1540px;text-align:center;font:700 108px/1.02 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3)}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:#F2C14E}}
.cf{{position:absolute;left:0;top:0;width:18px;height:30px;opacity:0}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(0,0,0,.5) 100%);pointer-events:none;z-index:15}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:16}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div class="safe" style="z-index:5"><div id="stage">
 <div class="piece" id="bunt" style="filter:none">{bunting()}</div>
 <div class="piece" id="rug" style="filter:none">{rug()}</div>
 {sofa_s('sofaL')}{sofa_s('sofaR')}
 {figs()}
 <div class="piece" id="appEnd" style="width:560px;filter:none"><div style="text-align:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:320px;height:320px;border-radius:74px;box-shadow:0 18px 40px rgba(0,0,0,.5)"><div style="font:700 104px/1 Oswald;text-transform:uppercase;color:{PAPER};margin-top:18px;text-shadow:0 6px 0 rgba(0,0,0,.35)">Duell</div></div></div>
 {fan_cards()}
 <div class="piece" id="bomb" style="filter:drop-shadow(8px 14px 10px rgba(0,0,0,.35))">{bomb()}</div>
 {TIPS}
 {banner('bnL', RED, 'Team Rot')}{banner('bnR', NAVY, 'Team Blau', True)}
 {finger('fgL', RED)}{finger('fgR', NAVY)}
 {cloud()}{haha('ha1', 'HA HA')}{haha('ha2', 'HAHA!')}{haha('ha3', 'HA!')}
 {ost_html}
 {STAMPS}
 <div id="xwrap" style="position:absolute;left:90px;top:960px;z-index:11">{xmark()}</div>
 <div id="cfw"></div>
</div></div>
<div id="sheet"></div>
<div class="safe" style="z-index:13"><div id="sheetC" style="position:absolute;inset:0;opacity:0">
 <div id="shW" style="position:absolute;left:0;right:0;top:130px;text-align:center;font:700 200px/1 Oswald;text-transform:uppercase"></div>
 <div class="host" id="hG" style="opacity:1"></div>
 <div class="fig2" id="sfL" style="position:absolute"></div>
</div></div>
<div class="safe" style="z-index:14"><div id="cap"></div></div>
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
function hops(t,a,z,period,h){if(t<a||t>=z)return [0,1,1];const k=Math.floor((t-a)/period);return hop(t,a+k*period,period*.85,h)}
const R=__R__;const CAP=__CAP__;const SC=__SC__;const CSS=__CSS__;
const RNG=i=>{let x=Math.sin(i*91.7)*43758.5;return x-Math.floor(x)};
let ck=-1;
function caption(t){const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$('cap');
  if(k!==ck){ck=k;el.innerHTML=k<0?'':CAP[k].w.map(w=>`<span class="${w[2]?'hl':''}">${w[0]}</span>`).join(' ')}
  if(k<0)return;el.querySelectorAll('span').forEach((s,i)=>{const a=CAP[k].w[i][1]-.04,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${u<1?L(1.35,1,eo(u)):1})`})}
const SR={};
function mk(id,html){const r=$(id).attachShadow({mode:'open'});r.innerHTML=`<style>${CSS}</style><div id="w">${html}</div>`;SR[id]=r}
function setH(id,html,key){const h=$(id);if(h.dataset.k===key)return;h.dataset.k=key;SR[id].getElementById('w').innerHTML=html}
mk('hG',SC.games[0]);
function shakeAt(t,a,amp){const u=seg(t,a,a+.3);return u>0&&u<1?Math.sin(u*38)*amp*(1-u):0}
let t_=0;
function pc(id,a,z,x,y,r,o={}){const el=$(id);el.style.zIndex=o.z||8;if(t_<a-.01||t_>=z+.3){el.style.opacity=0;return false}
  const u=o.instant?1:back(seg(t_,a,a+.28)),w=eio(seg(t_,z,z+.3));el.style.opacity=1;
  const dy=o.from==='none'?0:L(o.from||-700,0,u);
  el.style.transform=`translate(${x}px,${y+dy-w*900}px) rotate(${r}deg) scale(${o.sc||1})`;return true}
function stamp(id,a,z,x,y,r){const el=$(id);el.style.zIndex=10;if(t_<a||t_>=z){el.style.opacity=0;return}
  const u=seg(t_,a,a+.18);el.style.opacity=1;el.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${L(2.4,1,eo(u))})`}
// Sitzplätze
const SEAT={l1:125,l2:240,du:355,l3:470,r1:645,bf:760,r2:875,r3:990};const SY=835,SS=.46;
const RUGY=1330;const DUX=300,BFX=780;
function fig(id,x,yb,s,o){const el=$(id);el.style.opacity=o.op===undefined?1:o.op;el.style.zIndex=o.z||6;
  el.style.transform=`translate(${x-130}px,${yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${s*(o.sx||1)},${s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`}
// Konfetti
const NCF=60;{let h='';const cs=['#B3341F','#F3F0E8','#F2C14E','#2F4A6B','#4E6E58'];for(let i=0;i<NCF;i++)h+=`<div class="cf" style="background:${cs[i%5]}"></div>`;$('cfw').innerHTML=h}
function confetti(t,a,cx,cy,sp){const els=document.querySelectorAll('.cf');els.forEach((e,i)=>{const u=(t-a);if(u<0||u>2.2){e.style.opacity=0;return}
  const ang=RNG(i)*Math.PI*2,v=sp*(.5+RNG(i+9)),x=cx+Math.cos(ang)*v*u,y=cy+Math.sin(ang)*v*u*.8+700*u*u;e.style.opacity=u>1.8?(2.2-u)/.4:1;e.style.zIndex=12;
  e.style.transform=`translate(${x}px,${y}px) rotate(${u*600*(RNG(i+3)-.5)}deg)`})}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,R.zwei,6)+shakeAt(t,R.twist2,12)+shakeAt(t,R.chaos,22)+shakeAt(t,R.unter,10)+shakeAt(t,R.keine,8);
  $('stage').style.transform=`translate(${sh}px,${sh*.4}px)`;
  // ===== Raum
  pc('bunt',-1,R.END+1,0,40,0,{instant:true,z:2});
  pc('rug',-1,R.END+1,60,RUGY-180,0,{instant:true,z:2});
  pc('sofaL',-1,R.END+1,15,700,0,{instant:true,z:4});
  pc('sofaR',-1,R.END+1,545,700,0,{instant:true,z:4});
  // ===== Figuren
  const onRug=t>=R.zwei-.05&&t<R.grund+.2;
  Object.keys(SEAT).forEach((id,i)=>{let x=SEAT[id],yb=SY,s=SS,o={look:id[0]==='l'||id==='du'?.6:-.6};o.z=5;
    if(id==='du'||id==='bf'){const tx=id==='du'?DUX:BFX;
      if(onRug){const u=seg(t,R.zwei-.05,R.zwei+.45),e=eio(u);x=L(SEAT[id],tx,e);yb=L(SY,RUGY,e)-Math.sin(u*Math.PI)*260;s=L(SS,.82,e);o.z=9;o.look=id==='du'?1:-1}
      if(t>=R.grund-.2&&t<R.grund+.2){const u=eio(seg(t,R.grund-.2,R.grund+.2));x=L(tx,SEAT[id],u);yb=L(RUGY,SY,u)-Math.sin(u*Math.PI)*200;s=L(.82,SS,u)}
      if(onRug&&t>=R.mini&&t<R.s2)o.up=1;
      if(t>=R.s2&&t<R.twist2+.8){o.blink=.5}
      if(t>=R.eins&&t<R.n25)[o.hy,o.sx,o.sy]=hop(t,R.eins-.05+(id==='bf'?.15:0),.4,50);
      if(t>=R.s4&&t<R.hier){o.blink=.4;o.look=0}
      if(t>=R.der4&&t<R.chaos){o.look=0;o.up=-1;o.rot=Math.sin(t*20)*3*(id==='du'?1:-1)}
      if(t>=R.chaos&&t<R.s5)[o.hy,o.sx,o.sy]=hop(t,R.chaos+(id==='bf'?.1:0),.5,90);
      if(t>=R.s5&&t<R.s6){o.look=id==='du'?1:-1;o.blink=.35}
      if(t>=R.s6&&t<R.grund-.2){if(id==='bf'){const u=eio(seg(t,R.s6+.2,R.unter));o.rot=L(0,-78,u);o.hy=u*30;o.blink=.6}
        else{[o.hy,o.sx,o.sy]=hops(t,R.unter,R.grund-.2,.45,40);o.look=1;o.up=1}}
    } else {
      // Fans
      const left=id[0]==='l';o.look=left?.8:-.8;o.up=1;
      if(t>=R.zwei-.1&&t<R.zwei+.5)[o.hy,o.sx,o.sy]=hop(t,R.zwei-.05+RNG(i)*.2,.35,30);
      if(t>=R.chaos&&t<R.s5){[o.hy,o.sx,o.sy]=hop(t,R.chaos+RNG(i)*.25,.4,40);o.rot=(RNG(i+2)-.5)*14}
      if(t>=R.fank-.2&&t<R.s6)[o.hy,o.sx,o.sy]=hops(t,R.fank-.2+RNG(i)*.2,R.s6,.42,32);
      if(t>=R.s6&&t<R.grund-.2){if(!left){const u=eio(seg(t,R.unter-.1,R.unter+.4));o.hy=u*36;o.sy=L(1,.88,u);o.blink=.6;o.up=-1;o.look=0}
        else if(t>=R.und6-.1){[o.hy,o.sx,o.sy]=hops(t,R.und6-.1+RNG(i)*.15,R.grund-.2,.36,30);o.blink=.5;o.rot=Math.sin(t*14+i)*5;o.look=.8}}
      if(t>=R.grund-.2){o.look=0;o.up=0}
    }
    if(t>=R.grund+.2&&(id==='du'||id==='bf')){o.look=id==='du'?.6:-.6}
    fig(id,x,yb,s,o)});
  // ===== Szene 1
  {const el=$('appEnd');el.style.zIndex=7;const vin=t>=R.dieses-.05,vout=t<R.zwei-.2;
    if(vin||vout){const u=vin?back(seg(t,R.dieses-.05,R.dieses+.35)):1,w=vout&&!vin?eio(seg(t,R.zwei-.8,R.zwei-.2)):0;el.style.opacity=1-w;
      el.style.transform=`translate(260px,${L(-900,170,u)-w*600}px) rotate(-2deg) scale(${vin?L(.5,1,eo(seg(t,R.dieses-.05,R.dieses+.35))):1})`}else el.style.opacity=0}
  stamp('vs1',R.eins,R.s2-.05,455,1060,-6);
  {const pos=[[-330,40,-16],[-220,-20,-9],[-110,-50,-3],[110,-50,3],[220,-20,9],[330,40,16],[0,90,0]];
   for(let k=0;k<7;k++){const id='fc'+k,a=R.n25+.05+k*.06,z=R.alles+.6;const el=$(id);el.style.zIndex=7;
     if(t<a||t>=z+.3){el.style.opacity=0;continue}const u=back(seg(t,a,a+.3)),w=eio(seg(t,z,z+.3));el.style.opacity=1;
     const p=pos[k];el.style.transform=`translate(${425+p[0]*u}px,${260+p[1]*u-w*900}px) rotate(${p[2]*u}deg)`}
   pc('fcMain',R.n25-.05,R.alles+.6,390,230,-2,{z:8})}
  // ===== Twist
  pc('oTw',R.s2-.05,R.s3-.1,110,330,-2,{z:9});
  // ===== Szene Kategorien (Vollbild)
  {const b=[R.tempo-.05,R.bluff-.05,R.koepf-.05],end=R.s4-.15;let k=-1;b.forEach((x,i)=>{if(t>=x)k=i});
    const sh=$('sheet'),sc=$('sheetC');
    if(k>=0&&t<end){const S=[['Tempo','#B3341F','#F3F0E8'],['Bluffen','#2a2622','#F3F0E8'],['Köpfchen','#F3F0E8','#2a2622']][k];
      sh.style.opacity=1;sh.style.background=S[1];sc.style.opacity=1;$('shW').textContent=S[0];$('shW').style.color=S[2];
      const ph=eo(seg(t,b[k],b[k]+.25));$('shW').style.transform=`scale(${L(1.4,1,ph)})`;
      setH('hG',SC.games[k],'g'+k);const H=$('hG'),SCL=1.55;H.style.transform=`translate(${(1080-390*SCL)/2}px,${L(1500,420,back(seg(t,b[k],b[k]+.35)))}px) rotate(${k%2?1.2:-1.2}deg) scale(${SCL})`}
    else{sh.style.opacity=0;sc.style.opacity=0}}
  // ===== Rehook X
  {const svg=$('xm');if(t>=R.spass-.05&&t<R.hier){svg.style.opacity=1;$('x1').style.strokeDashoffset=820*(1-eo(seg(t,R.spass-.05,R.spass+.2)));$('x2').style.strokeDashoffset=820*(1-eo(seg(t,R.spass+.15,R.spass+.4)))}else svg.style.opacity=0}
  pc('oTw2',R.hier-.05,R.chaos-.05,110,330,1,{z:9});
  // Bombe
  {const el=$('bomb');el.style.zIndex=9;if(t>=R.twist4-.1&&t<R.chaos){const u=eo(seg(t,R.twist4-.1,R.der4+.2));el.style.opacity=1;
     const pulse=1+Math.sin(t*22)*.03*seg(t,R.der4,R.chaos);el.style.transform=`translate(${L(1100,410,u)}px,${1060}px) rotate(${L(360,0,u)}deg) scale(${pulse})`;
     $('spark').style.opacity=(Math.sin(t*40)>0)?1:.5}else el.style.opacity=0}
  stamp('stChaos',R.chaos,R.s5-.1,170,500,-6);
  confetti(t,R.chaos,540,1150,900);
  // ===== Tippen + Fankurve
  pc('oTipp',R.tippen-.1,R.und5-.05,110,250,-1,{z:9});
  ['l1','l2','l3','r1','r2','r3'].forEach((f,i)=>{pc('tp_'+f,R.tippen+i*.07,R.und5-.1,SEAT[f]-75,470,i%2?3:-3,{z:9})});
  {const on1=pc('bnL',R.und5-.05,R.grund-.3,40,300,-3,{z:7});const on2=pc('bnR',R.und5+.1,R.grund-.3,620,300,3,{z:7});
    $('bnL').querySelector('.flag').style.transform=`skewY(${Math.sin(t*5)*3}deg)`;
    const droop=eio(seg(t,R.unter-.1,R.unter+.4));$('bnR').querySelector('.flag').style.transform=`rotate(${-droop*62}deg) skewY(${Math.sin(t*5)*3*(1-droop)}deg)`;
    $('bnR').querySelector('.flag').style.filter=`grayscale(${droop*.7})`}
  pc('fgL',R.fank-.1,R.grund-.3,30,560,-10,{z:9});
  {const on=pc('fgR',R.fank,R.grund-.3,935,560,10,{z:9});if(on&&t>=R.unter){const u=eio(seg(t,R.unter,R.unter+.4));$('fgR').style.transform+=` translateY(${u*120}px) rotate(${u*60}deg)`;$('fgR').style.opacity=1-u*.7}}
  // ===== Verlieren
  pc('cloud',R.unter-.1,R.grund-.3,580,300,0,{z:8,from:-500});
  stamp('st0',R.keine,R.grund-.3,600,500,5);
  pc('ha1',R.lacht-.1,R.grund-.3,60,440,-8,{z:9,from:-200});
  pc('ha2',R.lacht+.1,R.grund-.3,270,380,6,{z:9,from:-200});
  pc('ha3',R.lacht+.3,R.grund-.3,180,520,-4,{z:9,from:-200});
  confetti(t+(t>=R.grund?0:-99),R.grund,540,600,700);
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON).replace('__SC__', SJS).replace('__CSS__', CSSJS)
