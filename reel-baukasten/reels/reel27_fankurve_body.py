import json as _json
_T = _json.load(open(OUT + '/timeline.json'))
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 2) or n >= 4 or (nxt and nxt[1] - t > .8):
        GROUPS.append(n); n = 0
HL = {"ganzen", "Freunde", "hinter", "dir?", "bester", "Freund", "Rücken.", "fünfzehn", "Sekunden:", "Zwei", "zufällig", "harmlos?", "Film", "Emojis?", "blind", "stoppen?", "Hauptstädte",
      "tippen", "Favoriten.", "gewinnt", "gewinnst", "auch.", "keiner", "dich", "getippt.", "Schick", "Erster"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.2)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
# Schlüssel wie im Original-Reel 02 (s2 = "So geht's" ... s11 = CTA), plus h1/h2 für den neuen Hook
MAP = {'h1': 1, 'h2': 2, 's2': 3, 's3': 6, 's4': 7, 's5': 8, 's6': 9, 's7': 10, 's8': 10, 's9': 11, 's10': 11, 's11': 12}
R = {k: SEG[f's{v}']['start'] for k, v in MAP.items()}
R.update({'two': W_('Zwei', 4), 'thrown': W_('geschickt.', 4), 'mini': W_('harmlos?', 5), 'three': W_('drei', 6), 'emojis': W_('Emojis?', 6),
          'wave': W_('stoppen?', 7), 'blind': W_('blind', 7), 'name5': W_('zählt', 8), 'pick6': W_('tippen', 9), 'showdown': 999,
          'wins': W_('gewinnt', 10), 'win8': W_('gewinnst', 10), 'picks9': W_('gewinnst', 11), 'keiner': W_('keiner', 11),
          'ruecken': W_('Rücken.', 2), 'sogar': W_('sogar', 2), 'END': DUR})
RJSON = _json.dumps(R)
GREEN = '#4E6E58'; GOLD = '#F2C14E'

HAT = f'''<g filter="url(#cut)"><path d="M48,62 Q70,-30 150,-18 Q215,-8 238,-46 Q236,10 214,62 Z" fill="{RED}"/>
<rect x="38" y="44" width="186" height="34" rx="17" fill="{PAPER}"/><circle cx="240" cy="-44" r="20" fill="{PAPER}"/></g>'''
CROWN = f'<g class="crown" style="opacity:0" filter="url(#cut)"><path d="M70,12 L90,-48 L115,-8 L130,-63 L145,-8 L170,-48 L190,12 Z" fill="{GOLD}"/><rect x="66" y="8" width="128" height="20" rx="4" fill="#D9A93A"/></g>'
FIGS = [('k0', SAND, None), ('du', RED, 'Du'), ('max', NAVY, 'Max'), ('k3', BROWN, None), ('tom', INK, 'Tom'), ('k1', MUTE, None)]
def figs():
    out = ''
    for f, c, nm in FIGS:
        h = figure(f, c, nm)
        if f == 'du':
            h = h.replace(' </svg>', CROWN + ' </svg>', 1)
        if f == 'max':
            h = h.replace('font:700 44px/1 Oswald;text-transform:uppercase\">Max', 'font:700 34px/1 Oswald;text-transform:uppercase\">Bester Freund')
        out += h
    return out
BUNT = '<svg width="1080" height="90" viewBox="0 0 1080 90">' + ''.join(
    f'<path d="M{i*60},0 L{i*60+60},0 L{i*60+30},70 Z" fill="{[PAPER, RED, INK, SAND][i % 4]}" opacity=".92"/>' for i in range(18)) + '</svg>'
SOFA = sofa()
def card(i, label, title, inner, w=780):
    return f'''<div class="piece" id="{i}" style="width:{w}px">{D.edge(w,"top")}<div class="paper" style="padding:14px 26px 22px;text-align:center">
 <div class="sm" style="color:{RED}">{label}</div><div style="font:700 70px/1.05 Oswald;text-transform:uppercase;margin-top:6px">{title}</div>{inner}</div>{D.edge(w,"bottom")}</div>'''
EMO = '<div style="display:flex;justify-content:center;gap:30px;margin-top:14px;height:140px">' + ''.join(f'<span class="emo" style="font-size:130px;line-height:1;opacity:0">{e}</span>' for e in ['🦁', '👑', '🌅']) + '</div>'
SCALE = f'''<div style="position:relative;height:200px;margin-top:6px"><div id="sw" style="font:700 150px/1.2 'IBM Plex Mono';letter-spacing:-.02em">00,00</div>
 <div id="swres" style="position:absolute;left:0;right:0;top:30px;display:flex;justify-content:center;gap:50px;opacity:0;font:700 64px/1.1 Oswald;text-transform:uppercase">
 <div><span style="color:{RED}">Du</span><br>9,87</div><div><span>Tom</span><br>10,42</div></div></div>'''
CAPS = ['Paris', 'Rom', 'Wien', 'Madrid', 'Oslo', 'Prag', 'Bern']
CAPW = '<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:4px 22px;margin-top:12px;min-height:130px">' + ''.join(f'<span class="cw" style="font:700 60px/1.2 Oswald;text-transform:uppercase;color:{RED if k % 2 == 0 else INK};opacity:0">{c}</span>' for k, c in enumerate(CAPS)) + '</div>'
CARDS = card('c1', 'Emoji-Kino', 'Welcher Film?', EMO) + card('c2', 'Sekunden blind', 'Stopp bei 10,00', SCALE) + card('c3', 'Wer nennt mehr', 'Hauptstädte Europas', CAPW)
BUB = f'''<div class="piece" id="bub" style="width:470px"><div class="paper" style="border-radius:28px;padding:16px 20px;text-align:center;font:700 46px/1 Oswald;text-transform:uppercase;color:{RED};white-space:nowrap">König der Löwen!</div>
 <svg width="50" height="44" style="position:absolute;left:40px;bottom:-40px"><path d="M0,0 L50,0 L0,44 Z" fill="{PAPER}"/></svg></div>'''
def slip(i, txt, col):
    return f'''<div class="piece" id="{i}" style="width:150px"><div class="paper" style="padding:6px 6px 8px;text-align:center"><div class="sm" style="font-size:15px">Tipp</div>
 <b class="sl" style="font:700 40px/1 Oswald;text-transform:uppercase;color:{col}">{txt}</b><div class="pts" style="font:700 30px/1 Oswald;color:{GREEN};height:0;overflow:hidden">+2 Pkt</div></div>{D.teeth(150,12)}</div>'''
SLIPS = slip('sl0', 'Tom', INK) + slip('sl1', 'Tom', INK) + slip('sl2', 'Tom', INK) + slip('sl3', 'Tom', INK)
def say(i, txt, fs=96):
    return f'<div class="piece" id="{i}" style="filter:none;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{PAPER};white-space:nowrap;text-shadow:0 6px 0 rgba(0,0,0,.4),0 0 18px rgba(0,0,0,.35)">{txt}</div>'
def stampd(sid, txt, fs, col=RED):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:10px solid {col};border-radius:18px;padding:8px 30px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'
def emo(i, e, fs):
    return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 8px 6px rgba(0,0,0,.35));font-size:{fs}px;line-height:1">{e}</div>'
FLY = ''.join(f'''<div class="piece" id="fs{k}" style="width:110px"><div class="paper" style="padding:5px 4px 7px;text-align:center"><div class="sm" style="font-size:12px">Tipp</div>
 <b style="font:700 32px/1 Oswald;text-transform:uppercase;color:{RED if k % 2 else INK}">{'Du' if k % 2 else 'Tom'}</b></div>{D.teeth(110,9)}</div>''' for k in range(8))
def tslip(i, name, col):
    return f'''<div class="piece" id="{i}" style="width:200px"><div class="paper" style="padding:10px 8px 14px;text-align:center"><div style="font:700 30px/1 Oswald;letter-spacing:.12em;text-transform:uppercase;color:{MUTE}">Tipp</div>
 <b class="tn" style="display:block;font:700 72px/1.05 Oswald;text-transform:uppercase;color:{col}">{name}</b></div>{D.teeth(200,14)}</div>'''
HOOKP = emo('shh', '🤫', 130) + ''.join(f'<div class="piece" id="sc{k}" style="filter:drop-shadow(3px 5px 3px rgba(0,0,0,.35))"><svg width="96" height="34"><path d="M4,8 Q48,0 92,8 L88,26 Q48,18 8,26 Z" fill="{RED}"/><path d="M20,10 L20,24 M40,7 L40,22 M60,7 L60,22 M78,9 L78,24" stroke="{PAPER}" stroke-width="4" opacity=".55"/></svg></div>' for k in range(4))
HOOKP += f'<div class="piece" id="stamp" style="filter:none"><div style="border:10px solid {RED};border-radius:18px;padding:6px 22px;font:700 80px/1 Oswald;text-transform:uppercase;color:{RED};white-space:nowrap;background:rgba(243,240,232,.95)">Gewonnen</div></div>'
END = f'''<div class="piece" id="end" style="width:700px">{D.edge(700,"top")}<div class="paper" style="padding:18px 40px 26px;text-align:center">
 <div style="display:flex;justify-content:space-between" class="sm"><span>Nr. 0027</span><span>Jetzt live</span></div>
 <div style="font:700 190px/1 Oswald;letter-spacing:.02em;margin-top:6px">DUELL</div>{D.barcode(7, 600, 80)}</div>{D.edge(700,"bottom")}
 <div style="display:flex;align-items:center;gap:22px;justify-content:center;margin-top:40px"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:120px;height:120px;border-radius:28px">
 <div style="text-align:left;color:{PAPER}"><div style="font:700 64px/1 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:8px">Jetzt im App Store</div></div></div></div>'''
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
.tag{{position:absolute;left:50%;bottom:-62px;width:180px;margin-left:-90px;transform:rotate(-3deg)}}
.cf{{position:absolute;left:0;top:0;opacity:0;z-index:12}}
#dim{{position:absolute;left:-300px;top:-500px;width:1700px;height:2900px;background:rgba(0,0,0,.65);opacity:0;z-index:11}}
#cap{{position:absolute;left:40px;right:40px;top:1545px;text-align:center;font:700 104px/1.18 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3)}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:{GOLD}}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(0,0,0,.5) 100%);pointer-events:none;z-index:15}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:16}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div class="safe" style="z-index:5"><div id="stage">
 <div class="piece" id="bunt" style="filter:none">{BUNT}</div>
 <div class="piece" id="sofa">{SOFA}</div>
 {figs()}
 {CARDS}{BUB}{SLIPS}{HOOKP}{END}{CONF}
 </div><div id="dim"></div>
 <div id="cap"></div>
</div>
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
  el.style.transform=`translate(${x}px,${y+dy}px) rotate(${r}deg) scale(${(o.sc||1)*(o.pop?L(.2,1,u):1)})`;return true}
const ids=['k0','du','max','k3','tom','k1'];
const ROW={k0:115,du:285,max:455,k3:625,tom:795,k1:965};
const SOFAX={k0:170,max:360,k3:720,k1:910};

function hopY(t,per,ph,d,h){const a=Math.floor((t+ph)/per)*per-ph;return hop(t,a,d,h)[0]}
const FAN={k1:[450,990,-.3],k3:[330,870,.8],k0:[210,750,1.9],max:[90,630,0]};
function walkX(id,t){const f=FAN[id];if(!f)return null;const a=id==='max'?R.sogar+.1:f[2];return L(f[0],f[1],eio(seg(t,a,a+.8)))}
function walkA(id){return id==='max'?R.sogar+.1:FAN[id][2]}
const CAM=[[-1,540,1230,1.1],[2.9,540,1230,1.1],[3.6,230,1200,1.6],[R.sogar+.1,230,1200,1.6],[R.sogar+.9,560,1200,1.45],[R.ruecken-.05,560,1200,1.45],[R.ruecken+.1,640,1180,1.75],[R.ruecken+.4,620,1190,1.6],[R.ruecken+.9,300,1270,1.45],[R.two-.2,300,1270,1.45]];
function cam(t){if(t>=R.two-.1)return [540,960,1];let k=0;CAM.forEach((c,i)=>{if(t>=c[0])k=i});const a=CAM[k],b=CAM[Math.min(k+1,CAM.length-1)];
  const u=b===a?1:eio(seg(t,a[0],b[0]));return [L(a[1],b[1],u),L(a[2],b[2],u),L(a[3],b[3],u)]}
function hook(){return {du:[200,1480,1.0],tom:[790,1480,1.0],k0:[210,1200,.72],k3:[330,1200,.72],k1:[450,1200,.72],max:[90,1200,.72]}}
function row(){const o={};ids.forEach(i=>o[i]=[ROW[i],1400,.74]);return o}
function split(s){const o={};Object.keys(SOFAX).forEach(i=>o[i]=[SOFAX[i],880,.5]);o.du=[300,1450,s];o.tom=[780,1450,s];return o}
const SC=[[-1,hook()],[R.two-.05,split(.95)],[R.s9-.1,(()=>{const o=split(.95);delete o.tom;o.du=[540,1460,1.05];return o})()],[R.s11-.1,{du:[540,1450,.55]}]];
function figState(id,t){let k=0;SC.forEach((s,i)=>{if(t>=s[0])k=i});const c=SC[k][1][id];const p=k>0?SC[k-1][1][id]:null;
  if(!c&&!p)return null;const u=eio(seg(t,SC[k][0],SC[k][0]+.45));
  if(c&&!p){const b=back(seg(t,SC[k][0],SC[k][0]+.35));return {x:c[0],yb:c[1]+L(600,0,b),s:c[2],op:1}}
  if(!c){if(u>=1)return null;return {x:p[0],yb:p[1]+u*600,s:p[2],op:1-u}}
  return {x:L(p[0],c[0],u),yb:L(p[1],c[1],u),s:L(p[2],c[2],u),op:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=st.op;el.style.zIndex=o.z||(st.s>.8?7:5);
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const cr=el.querySelector('.crown');if(cr)cr.style.opacity=o.crown||0;
    const tg=el.querySelector('.tag');if(tg){tg.style.opacity=o.tag===false?0:1;
    tg.style.transform='rotate(-3deg)'}}
function confetti(t,a,cx,cy,sp){document.querySelectorAll('.cf').forEach((e,i)=>{const u=t-a;if(a<0||u<0||u>2.2){e.style.opacity=0;return}
  const ang=RNG(i)*Math.PI*2,v=sp*(.5+RNG(i+9)),x=cx+Math.cos(ang)*v*u,y=cy+Math.sin(ang)*v*u*.8+700*u*u;e.style.opacity=u>1.8?(2.2-u)/.4:1;
  e.style.transform=`translate(${x}px,${y}px) rotate(${u*600*(RNG(i+3)-.5)}deg)`})}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,0,8)+shakeAt(t,R.ruecken,16)+shakeAt(t,R.two,8)+shakeAt(t,R.picks9,12);
  const cm=cam(t);$('stage').style.transformOrigin='0 0';$('stage').style.transform=`translate(${540-cm[0]*cm[2]+sh}px,${960-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;
  pc('bunt',R.two-.1,R.END+1,0,10,0,{instant:true,z:2});
  // Hook: die Fankurve läuft rüber, jeder lässt seinen roten Schal fallen, zuletzt der beste Freund
  {const z=R.two-.1;
   [0,1,2,3].forEach(k=>$('sc'+k).style.opacity=0);
   $('shh').style.opacity=0}










  // Sofa: ab der Rückblende hinter der Reihe, ab Split oben
  {const u=eio(seg(t,R.two-.05,R.two+.4));pc('sofa',R.two-.05,R.s11-.1,40,L(780,600,u),0,{z:3,from:900});if(t>=R.two-.05&&t<R.s11-.1)$('sofa').style.transform+=` scale(${L(1,.95,u)})`}
  // Dunkel bei "So geht das Spiel"
  {let o=0;if(t>=R.s2-.05&&t<R.thrown)o=.7*eo(seg(t,R.s2-.05,R.s2+.25))*(1-seg(t,R.two+.1,R.thrown));if(t>=R.showdown-.1&&t<R.s8-.1)o=.45*Math.min(seg(t,R.showdown-.1,R.showdown+.2),1-seg(t,R.s8-.35,R.s8-.1));$('dim').style.opacity=o}
  // Karten
  pc('c1',R.s3-.1,R.s4-.1,150,150,-1.5,{z:9,from:-700});
  $('c1').querySelectorAll('.emo').forEach((e,k)=>{const u=seg(t,R.three-.2+k*.18,R.three+.05+k*.18);e.style.opacity=u;e.style.display='inline-block';e.style.transform=`scale(${L(.3,1,back(u))})`});
  pc('bub',R.emojis+.25,R.s4-.1,330,935,3,{z:10,pop:true});
  pc('c2',R.s4-.1,R.s5-.1,150,150,1.5,{z:9,from:-700});
  {const run=seg(t,R.s4+.1,R.s4+.9),fade=seg(t,R.s4+.7,R.s4+1.1),res=seg(t,R.blind-.05,R.blind+.2);
   const hid=fade>=.5;$('sw').textContent=hid?'??,??':(run*3).toFixed(2).replace('.',',').padStart(5,'0');$('sw').style.opacity=(hid?L(0,1,seg(fade,.5,1)):1-fade*2)*(1-res);$('swres').style.opacity=res}
  pc('c3',R.s5-.1,R.s6-.1,150,150,-1,{z:9,from:-700});
  $('c3').querySelectorAll('.cw').forEach((e,k)=>{const a=R.name5+k*.26,u=seg(t,a,a+.15);e.style.opacity=u;e.style.display='inline-block';e.style.transform=`scale(${L(1.6,1,eo(u))})`});
  // Tippscheine: alle tippen auf Tom; bei der Pointe gibt es 0 Punkte
  const SX=[170,360,720,910],SID=['sl0','sl1','sl2','sl3'];
  SID.forEach((id,k)=>{const a=R.pick6-.1+k*.1;if(pc(id,a,R.s11-.1,SX[k]-75,520,k%2?3:-3,{z:9,pop:true})){
    const el=$(id),pts=el.querySelector('.pts');const pu=seg(t,R.wins-.05+k*.06,R.wins+.25+k*.06);pts.style.height=(pu*36)+'px';
    if(t>=R.keiner+k*.12){pts.textContent='0 Pkt';pts.style.color='#B3341F';el.querySelector('.paper').style.outline='6px solid #B3341F';el.style.transform+=` rotate(${Math.sin(t*30+k)*2}deg)`}else{pts.textContent='+2 Pkt';pts.style.color='';el.querySelector('.paper').style.outline='none'}}});
  pc('stamp',R.picks9+.1,R.s11-.1,655,1160,-6,{z:10,pop:true});



  // Konfetti
  if(t>=R.win8-.1&&t<R.win8+2.2)confetti(t,R.win8-.1,540,560,800);else if(t>=R.picks9&&t<R.picks9+2.2)confetti(t,R.picks9,540,900,950);else if(t>=R.s11)confetti(t,R.s11,540,500,900);else confetti(t,-9,0,0,0);
  pc('end',R.s11-.1,R.END+1,190,150,0,{z:9,from:-900});
  // Figuren
  ids.forEach((id,i)=>{const st=figState(id,t);const o={};if(!st){fig(id,null,o);return}
    if(t>=R.two-.05&&FAN[id])$(id).querySelector('svg rect').setAttribute('fill','#2a2622');
    if(t<R.two-.05){
      if(id==='du'){o.look=1;o.up=0;o.blink=t<2?0:(t<R.ruecken?.25:.5);if(t>=R.ruecken&&t<R.ruecken+.5)o.rot=Math.sin(t*40)*2}
      else if(id==='tom'){o.look=-1;o.up=1;['k1','k3','k0','max'].forEach(w=>{const ar=walkA(w)+.8;if(t>=ar&&t<ar+.4)[o.hy,o.sx,o.sy]=hop(t,ar,.3,35)})}
      else{const a=walkA(id),x=walkX(id,t);st.x=x;$(id).querySelector('svg rect').setAttribute('fill',x>540?'#2a2622':'#B3341F');
        if(t>=a&&t<a+.8){o.look=1;o.up=1;o.rot=7;if(id==='max')o.z=8;[o.hy,o.sx,o.sy]=hop(t,a+Math.floor((t-a)/.2)*.2,.18,26)}
        else if(t>=a+.8){o.look=-1;o.up=1}
        else if(id==='max'&&t>=2.9){const ph=Math.floor((t-2.9)/.55)%2;o.look=ph?1:-1;o.blink=.15;o.rot=ph?2:-2}
        else{o.look=1;o.up=1}}}



    else if(t<R.s6-.1){o.look=id==='du'?1:(id==='tom'?-1:0);o.up=st.s<.8?1:0;
      if(id==='du'&&t>=R.emojis+.2&&t<R.emojis+.6)[o.hy,o.sx,o.sy]=hop(t,R.emojis+.2,.35,40)}
    else if(t<R.s9-.1){o.up=1;o.look=Math.sin(t*2+i)*.8;if(st.s<.8&&t>=R.pick6-.1&&t<R.pick6+.6)[o.hy,o.sx,o.sy]=hop(t,R.pick6-.1+i*.07,.3,25);
      if((id==='du'||id==='tom')&&t>=R.showdown-.1){o.rot=Math.sin(t*40)*1.6;o.blink=.25;o.look=id==='du'?1:-1}
      if(st.s<.8&&id!=='k3'&&t>=R.win8-.1&&t<R.win8+.6)[o.hy,o.sx,o.sy]=hop(t,R.win8-.1+i*.05,.35,40)}
    else if(t<R.s11-.1){if(id==='du'){o.look=0;o.up=1;o.crown=eo(seg(t,R.picks9+.1,R.picks9+.4));if(t>=R.picks9)[o.hy,o.sx,o.sy]=hop(t,R.picks9,.4,70)}
      else{o.look=1;o.up=0;o.blink=t>=R.keiner?.45:0}}


    else{o.look=0;o.crown=1;o.blink=0;if(t>=R.s11+.2&&t<R.s11+.7)[o.hy,o.sx,o.sy]=hop(t,R.s11+.2,.4,50)}
    fig(id,st,o)});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
