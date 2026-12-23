import json as _json
_T = _json.load(open('/home/claude/work/reel34/timeline.json'))
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 2) or n >= 3 or (nxt and nxt[1] - t > .8):
        GROUPS.append(n); n = 0
HL = {"Weihnachtsspiel", "gegen", "dich", "Duell.", "zwei", "Minigame", "Reaktion.", "Bluffen.", "Wissen.", "gerissener", "Tabelle", "unten.",
      "schwerer", "alles", "Keiner", "tippen,", "leer", "aus.", "aus,", "ganzen", "Tisch.", "auf", "dich.", "Gewinnst", "sie.", "nie", "App", "Store."}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.0)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 19)}
for k in range(1, 19): R[f'c{k}'] = R[f's{k}'] - .15
R['c19'] = DUR + 1
R.update({'freunde': W_('Freunde', 1), 'gegen1': W_('gegen', 1), 'welcher': W_('welcher', 1), 'tippen1': W_('tippen', 1), 'um1': W_('um', 1), 'abz': W_('abzuräumen.', 1),
          'duell': W_('Duell.', 2), 'zwei': W_('zwei', 3), 'gruppe': W_('Gruppe.', 3), 'tisch4': W_('Tisch', 4), 'minigame4': W_('Minigame', 4),
          'reak': W_('Reaktion.', 5), 'bluff': W_('Bluffen.', 5), 'wissen': W_('Wissen.', 5), 'geriss': W_('gerissener', 6),
          'tabelle': W_('Tabelle', 7), 'unten': W_('unten.', 7), 'schwerer': W_('schwerer', 8), 'alles': W_('ändert.', 9), 'keiner': W_('Keiner', 10),
          'tippen11': W_('tippen,', 11), 'verliert12': W_('verliert', 12), 'leer12': W_('leer', 12), 'problem': W_('Problem', 13),
          'aufdich': W_('auf', 14), 'gegen14': W_('gegen', 14), 'gewinnst': W_('Gewinnst', 15), 'leer15': W_('leer', 15),
          'dann': W_('Dann', 16), 'gegen16': W_('gegen', 16), 'nie': W_('nie', 17), 'END': DUR})
RJSON = _json.dumps(R)

PURPLE = '#6B4E71'; GREEN = '#4E6E58'; GOLD = '#F2C14E'
HAT = f'''<g filter="url(#cut)"><path d="M48,62 Q70,-30 150,-18 Q215,-8 238,-46 Q236,10 214,62 Z" fill="{RED}"/>
<rect x="38" y="44" width="186" height="34" rx="17" fill="{PAPER}"/><circle cx="240" cy="-44" r="20" fill="{PAPER}"/></g>'''
CROWN = f'<g class="crown" filter="url(#cut)"><path d="M70,-20 L90,-80 L115,-40 L130,-95 L145,-40 L170,-80 L190,-20 Z" fill="{GOLD}"/><rect x="66" y="-24" width="128" height="20" rx="4" fill="#D9A93A"/></g>'
HORNS = f'<g class="horns" filter="url(#cut)"><path d="M40,30 Q-10,-40 20,-110 Q50,-30 100,10 Z" fill="#6E1A12" stroke="{PAPER}" stroke-width="6"/><path d="M220,30 Q270,-40 240,-110 Q210,-30 160,10 Z" fill="#6E1A12" stroke="{PAPER}" stroke-width="6"/></g>'
FIGS = [('du', RED, 'Du'), ('lena', PURPLE, None), ('tim', NAVY, None), ('mia', SAND, None), ('jonas', BROWN, None), ('ben', GREEN, None)]
def figs():
    out = ''
    for f, c, nm in FIGS:
        h = figure(f, c, nm)
        out += h.replace(' </svg>', HAT + CROWN + HORNS + ' </svg>', 1)
    return out

def bubble(i, txt, w, fs, tail='left', col=INK):
    tx = 70 if tail == 'left' else w - 150
    return f'''<div class="piece" id="{i}" style="width:{w}px"><div class="paper" style="border-radius:44px;padding:26px 30px 30px;text-align:center;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col};white-space:nowrap">{txt}</div>
 <svg width="80" height="64" style="position:absolute;left:{tx}px;bottom:-56px"><path d="M0,0 L80,0 L{20 if tail=='left' else 60},64 Z" fill="{PAPER}"/></svg></div>'''
def say(i, txt, fs=96):
    return f'<div class="piece" id="{i}" style="filter:none;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{PAPER};white-space:nowrap;text-shadow:0 6px 0 rgba(0,0,0,.4),0 0 18px rgba(0,0,0,.35)">{txt}</div>'
def stampd(sid, txt, fs, col=RED):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:10px solid {col};border-radius:18px;padding:8px 30px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'
def icon(i, emo, lab):
    return f'''<div class="piece" id="{i}" style="width:250px"><div class="paper" style="width:250px;height:250px;border-radius:50%;text-align:center;padding-top:30px">
 <div style="font-size:110px;line-height:1">{emo}</div><div style="font:700 40px/1 Oswald;text-transform:uppercase;margin-top:12px">{lab}</div></div></div>'''
def tip(i, col, name):
    return f'''<div class="piece" id="{i}" style="width:170px"><div class="paper" style="padding:8px 6px 10px;text-align:center"><div class="sm" style="font-size:15px">Tipp</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:8px;margin-top:4px"><i style="display:inline-block;width:22px;height:22px;border-radius:50%;background:{col}"></i><b style="font:700 40px/1 Oswald;text-transform:uppercase">{name}</b></div></div>{D.teeth(170,12)}</div>'''
def zero(i, txt='+0', fs=96):
    return f'<div class="piece" id="{i}" style="filter:none;font:700 {fs}px/1 Oswald;color:{RED};text-shadow:0 6px 0 rgba(0,0,0,.35);white-space:nowrap">{txt}</div>'
def bang(i):
    return f'<div class="piece" id="{i}" style="width:110px"><div style="width:110px;height:110px;border-radius:50%;background:{RED};color:{PAPER};text-align:center;font:700 86px/110px Oswald;box-shadow:0 0 0 7px {PAPER}">!</div></div>'

TABLE = f'''<svg width="1000" height="360" viewBox="0 0 1000 360"><g filter="url(#cut)"><ellipse cx="500" cy="200" rx="490" ry="150" fill="#6E4A30"/>
 <ellipse cx="500" cy="170" rx="490" ry="150" fill="{BROWN}"/><ellipse cx="500" cy="170" rx="400" ry="110" fill="{RED}" opacity=".85"/>
 <ellipse cx="500" cy="170" rx="400" ry="110" fill="none" stroke="{PAPER}" stroke-width="6" stroke-dasharray="4 18" stroke-linecap="round"/></g></svg>'''
CHAIR = f'<svg width="200" height="300" viewBox="0 0 200 300"><g filter="url(#cut)"><rect x="20" y="0" width="160" height="150" rx="14" fill="{PURPLE}"/><rect x="0" y="140" width="200" height="40" rx="10" fill="#7E5E85"/><rect x="18" y="170" width="20" height="130" fill="{PURPLE}"/><rect x="162" y="170" width="20" height="130" fill="{PURPLE}"/></g></svg>'
CHAIRS = ''.join(f'<div class="piece chair" id="ch{k}">{CHAIR}</div>' for k in range(4))
XMARK = f'<svg width="300" height="300" viewBox="0 0 330 330"><circle cx="165" cy="165" r="140" fill="none" stroke="{RED}" stroke-width="22"/><path d="M75,75 L255,255 M255,75 L75,255" stroke="{RED}" stroke-width="26" stroke-linecap="round"/></svg>'
CLAW = f'''<div class="str" style="position:absolute;left:57px;bottom:96px;width:6px;background:{INK}"></div><svg width="120" height="110" viewBox="0 0 120 110" style="position:absolute;left:0;bottom:0"><g filter="url(#cut)">
 <rect x="35" y="0" width="50" height="34" rx="8" fill="{INK}"/><path d="M42,30 Q8,50 22,100" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/>
 <path d="M78,30 Q112,50 98,100" stroke="{INK}" stroke-width="12" fill="none" stroke-linecap="round"/></g></svg>'''
ROWS = ['Lena', 'Tim', 'Mia', 'Jonas']
def board():
    rows = ''.join(f'<div class="brow" data-k="{k}" style="position:absolute;left:30px;right:30px;height:92px;display:flex;align-items:center;gap:26px;font:700 58px/1 Oswald;text-transform:uppercase"><span class="bn" style="width:50px;color:{MUTE}"></span><span>{n}</span></div>' for k, n in enumerate(ROWS))
    du = f'<div id="brdu" style="position:absolute;left:18px;right:18px;height:92px;display:flex;align-items:center;gap:26px;font:700 58px/1 Oswald;text-transform:uppercase;background:{RED};color:{PAPER};padding-left:12px;border-radius:8px"><span style="width:50px" id="brdun">1</span><span>Du</span></div>'
    inner = f'<div class="sm" style="text-align:center;padding-top:16px">Tabelle</div><div style="position:relative;height:500px;margin-top:10px">{rows}{du}</div>'
    return f'<div class="piece" id="board" style="width:700px">{zet(700, inner, pad="6px 0 20px")}</div>'
GAUGE = f'''<svg width="520" height="300" viewBox="0 0 520 300"><g filter="url(#cut)"><path d="M40,270 A220,220 0 0,1 480,270" fill="none" stroke="{PAPER}" stroke-width="70"/>
 <path d="M40,270 A220,220 0 0,1 150,80" fill="none" stroke="{GREEN}" stroke-width="50"/><path d="M150,80 A220,220 0 0,1 370,80" fill="none" stroke="{GOLD}" stroke-width="50"/>
 <path d="M370,80 A220,220 0 0,1 480,270" fill="none" stroke="{RED}" stroke-width="50"/></g>
 <g id="needle"><path d="M252,270 L260,90 L268,270 Z" fill="{INK}"/><circle cx="260" cy="270" r="22" fill="{INK}"/></g></svg>'''
DROP = f'<svg width="70" height="100" viewBox="0 0 70 100"><path d="M35,0 Q70,55 60,75 A28,28 0 0,1 10,75 Q0,55 35,0 Z" fill="#8EC5E8" stroke="{PAPER}" stroke-width="5"/></svg>'
ZZZ = ''.join(f'<div class="piece zz" id="zz{k}" style="filter:none;font:700 64px/1 Oswald;color:{PAPER}">Zzz</div>' for k in range(4))
TIPS = ''.join(tip(f'tp{k}', c, n) for k, (c, n) in enumerate([(PURPLE, 'Lena'), (PURPLE, 'Lena'), (NAVY, 'Tim'), (NAVY, 'Tim'),
                                                                   (RED, 'Du'), (RED, 'Du'), (BROWN, 'Jonas'), (BROWN, 'Jonas'), (SAND, 'Mia')]))
END = f'''<div class="piece" id="end" style="width:600px;filter:none"><div style="text-align:center">
 <img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:380px;height:380px;border-radius:88px;box-shadow:0 24px 50px rgba(0,0,0,.5)">
 <div style="font:700 150px/1 Oswald;text-transform:uppercase;color:{PAPER};margin-top:40px;text-shadow:0 6px 0 rgba(0,0,0,.35)">Duell</div>
 <div style="font:700 64px/1 Oswald;text-transform:uppercase;color:{PAPER};margin-top:18px">Jetzt im App Store</div>
 <div style="font:700 70px/1 Oswald;text-transform:uppercase;color:{GOLD};margin-top:40px">Link in der Bio</div></div></div>'''
ICON = f'<div class="piece" id="appic" style="filter:none"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:420px;height:420px;border-radius:96px;box-shadow:0 24px 50px rgba(0,0,0,.5)"></div>'
SIGN = f'''<div class="piece" id="sign" style="width:620px;transform-origin:50% -120px"><div style="position:absolute;left:308px;top:-140px;width:4px;height:140px;background:{INK}"></div>
 <div style="background:{RED};color:{PAPER};padding:20px 30px 26px;text-align:center;border-radius:6px;box-shadow:0 0 0 8px {PAPER} inset">
 <div style="font:700 96px/1 Oswald;text-transform:uppercase">Minigame</div></div></div>'''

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
 <div id="snow"></div>
 <div class="piece" id="table">{TABLE}</div>
 {CHAIRS}
 {figs()}
 <div class="piece" id="cl1" style="width:120px;height:600px;filter:none">{CLAW}</div><div class="piece" id="cl2" style="width:120px;height:600px;filter:none">{CLAW}</div>
 {''.join(say(f'q{k}', '?', 100) for k in (1,2,3))}
 {say('b1', 'Niemals du')}{say('b2', 'Hahaha')}{say('b3', 'WTF?')}{say('b4', 'Ich wusste es')}{say('b5', 'Sei du leise')}
 {bang('bgdu')}<div class="piece" id="drop1" style="filter:none">{DROP}</div><div class="piece" id="drop2" style="filter:none">{DROP}</div>
 {ICON}{stampd('stD', 'Duell', 150)}{stampd('vs', 'VS', 110)}{SIGN}
 {icon('ic1', '⚡', 'Reaktion')}{icon('ic2', '🃏', 'Bluffen')}{icon('ic3', '💡', 'Wissen')}{icon('ic4', '😏', 'Gerissen')}{bubble('qg', '?', 130, 90, 'right')}
 {board()}<div class="piece" id="gauge">{GAUGE}</div>
 {ZZZ}<div class="piece" id="xm" style="filter:none">{XMARK}</div>
 {TIPS}{zero('z1')}{zero('z2')}{zero('z3')}{zero('z4')}{zero('x0', '×0', 160)}
 {''.join(bang(f'bg{k}') for k in range(6))}
 {END}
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
// Flug eines Tippscheins von (x0,y0) nach (x1,y1)
function fly(id,a,z,x0,y0,x1,y1,r){const el=$(id);el.style.zIndex=9;if(t_<a||t_>=z){el.style.opacity=0;return}
  const u=eio(seg(t_,a,a+.55));el.style.opacity=1;const arc=-Math.sin(u*Math.PI)*160;
  el.style.transform=`translate(${L(x0,x1,u)-85}px,${L(y0,y1,u)+arc}px) rotate(${L(0,r,u)+Math.sin(u*Math.PI)*25}deg) scale(${L(.4,1,eo(Math.min(1,u*2)))})`}
// Figuren-Plätze: [a,z,x,yb,s]
const C=k=>R['c'+k];
const BACK4=[200,420,660,880];
const P={
 du:[[0,C(2),540,1440,1.15],[C(9),C(11),BACK4[2],1240,.6],[C(11),C(13),BACK4[2],1360,.62],[C(13),C(14),540,1390,.62],[C(14),C(16),320,760,.72],[C(16),C(17),540,1380,.62]],
 lena:[[0,C(2),200,880,.8],[C(3),C(4),130,1330,.66],[C(9),C(11),BACK4[0],1240,.6],[C(11),C(13),BACK4[0],1360,.62],[C(13),C(14),300,1010,.58],[C(14),C(16),BACK4[0],1380,.6],[C(16),C(17),BACK4[0],1380,.6]],
 tim:[[0,C(2),420,840,.8],[C(3),C(4),300,1330,.66],[C(9),C(11),BACK4[1],1240,.6],[C(11),C(13),BACK4[1],1360,.62],[C(13),C(14),540,990,.58],[C(14),C(16),BACK4[1],1380,.6],[C(16),C(17),BACK4[3],1380,.6]],
 mia:[[0,C(2),660,840,.8],[C(3),C(4),470,1330,.66],[C(4),C(7),320,1250,.95],[C(7),C(9),0,0,0],[C(9),C(11),380,620,.5],[C(11),C(13),320,720,.62],[C(13),C(14),780,1010,.58],[C(14),C(16),BACK4[2],1380,.6],[C(16),C(17),760,760,.72]],
 jonas:[[0,C(2),880,880,.8],[C(3),C(4),640,1330,.66],[C(4),C(7),760,1250,.95],[C(9),C(11),700,620,.5],[C(11),C(13),760,720,.62],[C(13),C(14),260,1390,.62],[C(14),C(16),760,760,.72],[C(16),C(17),320,760,.72]],
 ben:[[C(3),C(4),810,1330,.66],[C(9),C(11),BACK4[3],1240,.6],[C(11),C(13),BACK4[3],1360,.62],[C(13),C(14),820,1390,.62],[C(14),C(16),BACK4[3],1380,.6],[C(17),C(18),540,1320,1.1]],
};
const ids=Object.keys(P);
function figState(id,t){const L_=P[id];const k=L_.findIndex(p=>t>=p[0]&&t<p[1]);if(k<0)return null;const p=L_[k];if(!p[4])return null;
  const prev=k>0?L_[k-1]:null;const cont=prev&&Math.abs(prev[1]-p[0])<.01&&prev[2]===p[2]&&prev[3]===p[3];
  const b=back(seg(t,p[0],p[0]+.3));return {x:p[2],yb:p[3]+(cont?0:L(500,0,b)),s:p[4]*(cont?1:L(.6,1,b))}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=1;el.style.zIndex=o.z||7;
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const tg=el.querySelector('.tag');if(tg)tg.style.opacity=o.tag?1:0;
  const cr=el.querySelector('.crown'),hr=el.querySelector('.horns');cr.style.opacity=o.crown?1:0;hr.style.opacity=o.horns?1:0;
  if(o.crown!==undefined&&o.crown<1){cr.style.opacity=o.crown}}
// Kopfposition einer Figur (oben Mitte)
function head(id,t){const s=figState(id,t);if(!s)return [0,0];return [s.x,s.yb-430*s.s]}
const NS=46;{let h='';for(let i=0;i<NS;i++)h+='<div class="sn"></div>';$('snow').innerHTML=h}
function snow(t){document.querySelectorAll('.sn').forEach((e,i)=>{const sp=90+RNG(i)*80,x=RNG(i+5)*1080+Math.sin(t*1.3+i)*20,y=((RNG(i+9)*2100+t*sp)%2100)-120;
  e.style.opacity=.75;e.style.zIndex=4;e.style.transform=`translate(${x}px,${y}px) scale(${.6+RNG(i+2)})`})}
const GRAB=1050;
function clawS(t){const a=C(3),g=R.zwei+.1,m=R.gruppe+.1,z=C(4);if(t<a||t>=z)return null;
  if(t<g)return {cy:L(200,GRAB,eio(seg(t,a,g))),dy:0,hold:false};
  const dy=L(0,-260,eio(seg(t,g,g+.5)));return {cy:GRAB+dy,dy,hold:true}}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,R.gegen1,8)+shakeAt(t,R.duell,14)+shakeAt(t,R.keiner,12)+shakeAt(t,R.verliert12+.1,8)+shakeAt(t,R.gewinnst+.1,10)+shakeAt(t,R.problem,10);
  $('stage').style.transform=`translate(${sh}px,${sh*.4}px)`;
  snow(t);
  // 1 Hook
  pc('q1',.15,R.welcher,170,350,-6,{pop:true,z:9});pc('q2',.3,R.welcher,620,320,6,{pop:true,z:9});pc('q3',.45,R.welcher,850,350,-4,{pop:true,z:9});
  pc('b1',R.welcher,C(2),100,150,-5,{pop:true,z:10});
  pc('b2',R.freunde,C(2),700,20,4,{pop:true,z:10});
  pc('b3',R.gegen1,C(2),780,160,-3,{pop:true,z:10});
  pc('b4',R.tippen1+.15,C(2),40,10,3,{pop:true,z:10});
  pc('b5',R.um1,C(2),290,290,-2,{pop:true,z:10});
  pc('bgdu',R.gegen1,C(2),290,990,-8,{pop:true,z:10});
  if(pc('drop1',R.gegen1+.15,C(2),680,980,0,{pop:true,z:10}))$('drop1').style.transform+=` translateY(${seg(t,R.gegen1+.3,R.gegen1+1.6)*60}px)`;
  // 2 App
  {const d=$('dim');let o=0;if(t>=C(2)&&t<C(3))o=.7*eo(seg(t,C(2),C(2)+.2));d.style.opacity=o}
  pc('appic',C(2),C(3),330,330,0,{pop:true,z:12});
  stamp('stD',R.duell,C(3),300,860,-6);
  // 3 Greifzangen
  const CS=clawS(t);[['cl1',470],['cl2',640]].forEach(([id,x])=>{const el=$(id);if(!CS){el.style.opacity=0;return}el.style.opacity=1;el.style.zIndex=8;
    el.style.transform=`translate(${x-60}px,${CS.cy-600}px)`;el.querySelector('.str').style.height=`${Math.max(0,CS.cy-96-200)}px`;
    const sv=el.querySelector('svg');sv.style.transformOrigin='60px 110px';sv.style.transform=`scale(${CS.hold?1.25:1.6},1.6)`});
  // 4 Tisch, VS, Minigame
  pc('table',C(4),C(7),40,1120,0,{z:3,from:400})||pc('table',C(13),C(14),40,1090,0,{z:3,from:400,sc:1});
  stamp('vs',C(4)+.25,C(7),440,640,-6);
  pc('sign',R.minigame4-.1,C(5),230,200,0,{z:9,swing:true,from:-500});
  // 5 Icons
  pc('ic1',R.reak-.05,C(6),90,200,-4,{pop:true,z:9});pc('ic2',R.bluff-.05,C(6),415,170,3,{pop:true,z:9});pc('ic3',R.wissen-.05,C(6),740,200,-2,{pop:true,z:9});
  // 6 Gerissen
  pc('ic4',C(6)+.05,C(7),415,170,0,{pop:true,z:9});pc('qg',R.geriss+.1,C(7),800,640,4,{pop:true,z:10});
  // 7/8 Tabelle
  pc('board',C(7),C(9),190,140,-1,{z:9});
  {const u=eio(seg(t,R.tabelle,R.unten+.3)),pos=L(0,4,u);$('brdu').style.top=`${pos*100}px`;$('brdun').textContent=Math.round(pos)+1;
   document.querySelectorAll('.brow').forEach((r,k)=>{const slot=k<Math.round(pos)?k:k+1;const cur=r.style.top?parseFloat(r.style.top):(k+1)*100;r.style.top=`${slot*100}px`;r.querySelector('.bn').textContent=slot+1})}
  if(pc('gauge',C(8),C(9),280,880,0,{pop:true,z:9})){const u=eo(seg(t,R.schwerer-.2,R.schwerer+.5));$('needle').setAttribute('transform',`rotate(${L(-70,62,u)+Math.sin(t*30)*u*3} 260 270)`)}
  // 9/10 Stuehle
  [0,1,2,3].forEach(k=>{if(pc('ch'+k,C(9),R.keiner+.2,BACK4[k]-100,1080,0,{z:6,from:300})&&t>R.keiner){const u=seg(t,R.keiner,R.keiner+.2);$('ch'+k).style.opacity=1-u}
    if(pc('zz'+k,C(9)+.2+k*.15,R.keiner,BACK4[k]-40,820-((t*40+k*30)%60),8,{pop:true,z:10}))$('zz'+k).style.opacity=.6+.4*Math.sin(t*4+k)});
  stamp('xm',R.keiner,C(11),390,650,-6);
  if(t>=C(9)&&t<C(11)){pc('vs',C(9),C(11),425,470,-6,{pop:true,sc:.55,z:12})}
  // 11/12 Tipps auf die beiden
  const TA=R.tippen11-.1;
  fly('tp0',TA,C(13),BACK4[0],1080,250,760,-6);fly('tp2',TA+.1,C(13),BACK4[1],1080,400,790,5);
  fly('tp4',TA+.2,C(13),BACK4[2],1080,680,760,-4);fly('tp6',TA+.3,C(13),BACK4[3],1080,840,790,6);
  // Inhalte der Scheine: Lena, Tim -> Mia(links); Mia?, Ben -> Jonas(rechts). Beschriftung per Ziel
  pc('z1',R.leer12,C(13),BACK4[2]-55,960,-4,{pop:true,z:10});pc('z2',R.leer12+.1,C(13),BACK4[3]-55,960,4,{pop:true,z:10});
  // 13 Tisch-Problem
  ['lena','tim','mia','jonas','ben','du'].forEach((id,k)=>{});
  // 14/15/16
  const TB=R.aufdich-.15,TG=R.gegen14-.1;
  fly('tp1',TB,C(16),BACK4[0],1100,220,800,-6);fly('tp3',TB+.12,C(16),BACK4[1],1100,420,830,5);
  fly('tp5',TG,C(16),BACK4[2],1100,660,830,-4);fly('tp7',TG+.12,C(16),BACK4[3],1100,860,800,6);
  pc('z3',R.leer15,C(16),BACK4[2]-55,970,-4,{pop:true,z:10});pc('z4',R.leer15+.1,C(16),BACK4[3]-55,970,4,{pop:true,z:10});
  fly('tp8',R.gegen16-.15,C(17),540,1100,760,830,-5);
  // 17 CTA
  if(pc('drop2',C(17)+.4,C(18),680,860,0,{pop:true,z:10}))$('drop2').style.transform+=` translateY(${seg(t,C(17)+.5,C(18))*80}px)`;
  pc('x0',R.nie,C(18),120,960,-6,{pop:true,z:10});
  // 18 Ende
  pc('end',C(18),R.END+1,240,300,0,{z:9,pop:true});
  // Figuren
  ids.forEach((id,i)=>{let st=figState(id,t);const o={};if(!st){fig(id,null,o);return}
    if(t<C(2)){o.look=id==='du'?(Math.sin(t*2)>0?1:-1):(st.x<540?1:-1);if(id!=='du'){o.look=(540-st.x)/300;o.up=.6}
      if(id==='du'&&t>=R.gegen1){o.up=1;[o.hy,o.sx,o.sy]=hop(t,R.gegen1,.3,30);o.tag=true}
      if(id!=='du'&&t>=R.freunde)[o.hy,o.sx,o.sy]=hop(t,R.freunde+i*.08,.3,26);
      if(id==='du')o.tag=t>=.4}
    else if(t<C(4)){o.look=Math.sin(t*2+i)>0?1:-1;
      if(CS&&CS.hold&&(id==='mia'||id==='jonas'))st={x:st.x,yb:st.yb+CS.dy,s:st.s};
      if((id==='mia'||id==='jonas')&&t>=R.zwei){o.up=1;o.sy=1.05;o.look=0}}
    else if(t<C(7)){o.look=st.x<540?1:-1;if(t<C(4)+.6)[o.hy,o.sx,o.sy]=hop(t,C(4)+.2+(st.x<540?0:.12),.32,40);
      if(t>=C(6)&&id==='mia'){o.blink=.45}
      if(t>=C(6)&&id==='jonas'){o.look=-1;o.up=1}}
    else if(t<C(11)){const top=st.yb<800;if(top){o.look=st.x<540?1:-1}else{o.blink=t<R.keiner?1:0;o.up=t>=R.keiner?1:0;
        if(t>=R.keiner)[o.hy,o.sx,o.sy]=hop(t,R.keiner+.05+i*.05,.35,60)}}
    else if(t<C(13)){const top=st.yb<800;if(top){o.look=st.x<540?1:-1;
        if(id==='jonas'&&t>=R.verliert12+.1){const u=eio(seg(t,R.verliert12+.1,R.verliert12+.5));o.rot=L(0,80,u);o.blink=.6}}
      else{o.up=1;o.look=(id==='du'||id==='ben')?.8:-.8;if(t>=TA&&t<TA+.7)[o.hy,o.sx,o.sy]=hop(t,TA+i*.1-.1,.3,26);
        if((id==='du'||id==='ben')&&t>=R.leer12){o.rot=L(0,id==='du'?-14:14,eo(seg(t,R.leer12,R.leer12+.3)));o.blink=.5}}}
    else if(t<C(14)){o.look=Math.sin(t*3+i)*.8;o.up=1;if(t>=R.problem-.05)[o.hy,o.sx,o.sy]=hop(t,R.problem+i*.06,.3,40)}
    else if(t<C(16)){const top=st.yb<900;if(top){o.look=id==='du'?1:-1;if(id==='du')o.tag=true;
        if(id==='jonas'&&t>=R.gewinnst+.1){const u=eio(seg(t,R.gewinnst+.1,R.gewinnst+.5));o.rot=L(0,80,u);o.blink=.6}
        if(id==='du'&&t>=R.gewinnst+.1){o.crown=eo(seg(t,R.gewinnst+.25,R.gewinnst+.5));[o.hy,o.sx,o.sy]=hop(t,R.gewinnst+.15,.35,60)}}
      else{o.up=1;o.look=(id==='mia'||id==='ben')?.8:-.8;if(t>=TB&&t<TG+.8)[o.hy,o.sx,o.sy]=hop(t,(id==='lena'||id==='tim'?TB:TG)+(i%2)*.12-.05,.3,26);
        if((id==='mia'||id==='ben')&&t>=R.leer15){o.rot=L(0,id==='mia'?-14:14,eo(seg(t,R.leer15,R.leer15+.3)));o.blink=.5}}}
    else if(t<C(17)){if(id==='du'){o.tag=true;o.look=1;o.up=1;if(t>=R.dann){o.horns=true;[o.hy,o.sx,o.sy]=hop(t,R.dann,.3,40)}}else{o.look=st.x<540?1:-1}}
    else{o.look=Math.sin(t*1.5);o.blink=.25}
    fig(id,st,o)});
  // Tippschein-Beschriftung: gleiche Scheine, Name passend zum Ziel
  [['tp0','Mia'],['tp2','Mia'],['tp4','Jonas'],['tp6','Jonas'],['tp1','Du'],['tp3','Du'],['tp5','Jonas'],['tp7','Jonas'],['tp8','Mia']].forEach(([id,n])=>{const b=$(id).querySelector('b');if(b.textContent!==n)b.textContent=n;
    const c={Mia:'#C4B498',Jonas:'#7A5C3E',Du:'#B3341F'}[n];$(id).querySelector('i').style.background=c});
  // Ausrufezeichen ueber allen am Tisch
  ['lena','tim','mia','jonas','ben','du'].forEach((id,k)=>{const el=$('bg'+k);if(t<R.problem-.05+k*.06||t>=C(14)){el.style.opacity=0;return}const s=figState(id,t);if(!s){el.style.opacity=0;return}
    const u=back(seg(t,R.problem-.05+k*.06,R.problem+.25+k*.06));el.style.opacity=1;el.style.zIndex=10;const fr=s.yb>1200;el.style.transform=`translate(${fr?s.x+92:s.x-55}px,${fr?s.yb-430*s.s+70:s.yb-430*s.s-150}px) scale(${L(.2,1,u)}) rotate(${(k%2?6:-6)}deg)`});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
