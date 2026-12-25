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
HL = {"verändert", "besten", "Freund", "Runde.", "fünfzehn", "Sekunden:", "Zwei", "zufällig", "Song", "Emojis?", "blind", "stoppen?", "verarscht", "erfundenen",
      "tippen", "Favoriten.", "Showdown,", "gewinnt", "gewinnst", "auch.", "angeblich", "bester", "gegen", "dich.", "zögern.", "Schick", "getippt"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.2)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
# Schlüssel wie im Original-Reel 02 (s2 = "So geht's" ... s11 = CTA), plus h1/h2 für den neuen Hook
MAP = {'h1': 1, 'h2': 2, 's2': 3, 's3': 5, 's4': 6, 's5': 7, 's6': 8, 's7': 9, 's8': 10, 's9': 11, 's10': 12, 's11': 13}
R = {k: SEG[f's{v}']['start'] for k, v in MAP.items()}
R.update({'two': W_('Zwei', 4), 'thrown': W_('geschickt.', 4), 'three': W_('drei', 5), 'emojis': W_('Emojis?', 5),
          'wave': W_('stoppen?', 6), 'blind': W_('blind', 6), 'name5': W_('verarscht', 7), 'begr': W_('Begriff?', 7), 'pick6': W_('tippen', 8), 'showdown': W_('Showdown,', 9),
          'wins': W_('gewinnt', 10), 'win8': W_('gewinnst', 10), 'picks9': W_('tippt', 11), 'zoegern': W_('zögern.', 12), 'runde': W_('Runde.', 2), 'END': DUR})
RJSON = _json.dumps(R)
GREEN = '#4E6E58'; GOLD = '#F2C14E'

HAT = f'''<g filter="url(#cut)"><path d="M48,62 Q70,-30 150,-18 Q215,-8 238,-46 Q236,10 214,62 Z" fill="{RED}"/>
<rect x="38" y="44" width="186" height="34" rx="17" fill="{PAPER}"/><circle cx="240" cy="-44" r="20" fill="{PAPER}"/></g>'''
CROWN = f'<g class="crown" style="opacity:0" filter="url(#cut)"><path d="M70,-20 L90,-80 L115,-40 L130,-95 L145,-40 L170,-80 L190,-20 Z" fill="{GOLD}"/><rect x="66" y="-24" width="128" height="20" rx="4" fill="#D9A93A"/></g>'
FIGS = [('k0', SAND, None), ('du', RED, 'Du'), ('max', NAVY, 'Max'), ('k3', BROWN, None), ('tom', INK, 'Tom'), ('k1', MUTE, None)]
def figs():
    out = ''
    for f, c, nm in FIGS:
        h = figure(f, c, nm)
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
EMO = '<div style="display:flex;justify-content:center;gap:30px;margin-top:14px;height:140px">' + ''.join(f'<span class="emo" style="font-size:130px;line-height:1;opacity:0">{e}</span>' for e in ['👨‍🚀', '🚀', '🌌']) + '</div>'
SCALE = f'''<div style="position:relative;height:200px;margin-top:6px"><div id="sw" style="font:700 150px/1.2 'IBM Plex Mono';letter-spacing:-.02em">00,00</div>
 <div id="swres" style="position:absolute;left:0;right:0;top:30px;display:flex;justify-content:center;gap:50px;opacity:0;font:700 64px/1.1 Oswald;text-transform:uppercase">
 <div><span style="color:{RED}">Du</span><br>9,87</div><div><span>Tom</span><br>10,42</div></div></div>'''
OPTS = ['Gastrofonie', 'Borborygmus', 'Knurrose']
CAPW = '<div style="margin-top:14px;min-height:240px">' + ''.join(f'<div class="cw" style="font:700 60px/1.25 Oswald;text-transform:uppercase;opacity:0">{o}<span class="ok" style="color:{GREEN};opacity:0"> ✓</span></div>' for o in OPTS) + '</div>'
CARDS = card('c1', 'Emoji-Song', 'Welcher Song?', EMO) + card('c2', 'Sekunden blind', 'Stopp bei 10,00', SCALE) + card('c3', 'Begriff erfinden', 'Fachbegriff für Magenknurren?', CAPW)
BUB = f'''<div class="piece" id="bub" style="width:360px"><div class="paper" style="border-radius:28px;padding:16px 20px;text-align:center;font:700 46px/1 Oswald;text-transform:uppercase;color:{RED};white-space:nowrap">Major Tom!</div>
 <svg width="50" height="44" style="position:absolute;left:40px;bottom:-40px"><path d="M0,0 L50,0 L0,44 Z" fill="{PAPER}"/></svg></div>'''
def slip(i, txt, col):
    return f'''<div class="piece" id="{i}" style="width:150px"><div class="paper" style="padding:6px 6px 8px;text-align:center"><div class="sm" style="font-size:15px">Tipp</div>
 <b class="sl" style="font:700 40px/1 Oswald;text-transform:uppercase;color:{col}">{txt}</b><div class="pts" style="font:700 30px/1 Oswald;color:{GREEN};height:0;overflow:hidden">+2 Pkt</div></div>{D.teeth(150,12)}</div>'''
SLIPS = slip('sl0', 'Du', RED) + slip('sl1', 'Du', RED) + slip('sl2', '?', MUTE) + slip('sl3', 'Tom', INK)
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
HOOKP = emo('shh', '🤫', 130) + tslip('ts0', '?', MUTE) + tslip('ts1', '?', MUTE) + tslip('ts2', '?', MUTE) + tslip('ts3', '?', MUTE)
END = f'''<div class="piece" id="end" style="width:700px">{D.edge(700,"top")}<div class="paper" style="padding:18px 40px 26px;text-align:center">
 <div style="display:flex;justify-content:space-between" class="sm"><span>Nr. 0026</span><span>Jetzt live</span></div>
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
const HX=[170,400,650,900];
const CAM=[[-1,170,980,1.5],[.55,170,980,1.5],[.85,400,980,1.5],[1.45,400,980,1.5],[1.75,650,980,1.5],[2.35,650,980,1.5],[3.2,900,1010,1.75],[3.4,900,1010,1.95],[3.6,900,1010,1.8],[3.8,900,1010,1.8],[4.3,535,1010,1.15],[5.2,535,1010,1.15],[5.55,900,1030,1.6],[6.2,900,1030,1.6],[6.5,535,1010,1.15]];
function cam(t){if(t>=R.two-.1)return [540,960,1];let k=0;CAM.forEach((c,i)=>{if(t>=c[0])k=i});const a=CAM[k],b=CAM[Math.min(k+1,CAM.length-1)];
  const u=b===a?1:eio(seg(t,a[0],b[0]));return [L(a[1],b[1],u),L(a[2],b[2],u),L(a[3],b[3],u)]}
function hook(){return {k0:[170,1250,.62],k3:[400,1250,.62],k1:[650,1250,.62],max:[900,1250,.62]}}
function row(){const o={};ids.forEach(i=>o[i]=[ROW[i],1400,.74]);return o}
function split(s){const o={};Object.keys(SOFAX).forEach(i=>o[i]=[SOFAX[i],880,.5]);o.du=[300,1450,s];o.tom=[780,1450,s];return o}
const SC=[[-1,hook()],[R.two-.05,split(.95)],[R.s9-.1,split(1.12)],[R.s10-.1,{max:[540,1400,1.15]}],[R.s11-.1,{du:[540,1450,.55]}]];
function figState(id,t){let k=0;SC.forEach((s,i)=>{if(t>=s[0])k=i});const c=SC[k][1][id];const p=k>0?SC[k-1][1][id]:null;
  if(!c&&!p)return null;const u=eio(seg(t,SC[k][0],SC[k][0]+.45));
  if(c&&!p){const b=back(seg(t,SC[k][0],SC[k][0]+.35));return {x:c[0],yb:c[1]+L(600,0,b),s:c[2],op:1}}
  if(!c){if(u>=1)return null;return {x:p[0],yb:p[1]+u*600,s:p[2],op:1-u}}
  return {x:L(p[0],c[0],u),yb:L(p[1],c[1],u),s:L(p[2],c[2],u),op:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=st.op;el.style.zIndex=o.z||(st.s>.8?7:5);
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
    const tg=el.querySelector('.tag');if(tg){tg.style.opacity=o.tag===false?0:1;
    if(id==='max'&&t_>=R.runde-.1&&t_<R.two-.05){const u=seg(t_,R.runde-.1,R.runde+.4);tg.style.transform=`translateY(${u*u*260}px) rotate(${-3+u*40}deg)`}else tg.style.transform='rotate(-3deg)'}}
function confetti(t,a,cx,cy,sp){document.querySelectorAll('.cf').forEach((e,i)=>{const u=t-a;if(a<0||u<0||u>2.2){e.style.opacity=0;return}
  const ang=RNG(i)*Math.PI*2,v=sp*(.5+RNG(i+9)),x=cx+Math.cos(ang)*v*u,y=cy+Math.sin(ang)*v*u*.8+700*u*u;e.style.opacity=u>1.8?(2.2-u)/.4:1;
  e.style.transform=`translate(${x}px,${y}px) rotate(${u*600*(RNG(i+3)-.5)}deg)`})}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,3.33,16)+shakeAt(t,R.runde,8)+shakeAt(t,R.runde,10)+shakeAt(t,R.two,8)+shakeAt(t,R.picks9,12);
  const cm=cam(t);$('stage').style.transformOrigin='0 0';$('stage').style.transform=`translate(${540-cm[0]*cm[2]+sh}px,${960-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;
  pc('bunt',R.two-.1,R.END+1,0,10,0,{instant:true,z:2});
  // Hook: Sprüche der Gruppe, schon im ersten Frame
  // Hook: Tippscheine werden nacheinander aufgedeckt, ganz rechts der beste Freund mit "Tom"
  {const z=R.two-.1,FT=[-.1,.75,1.65,3.05],FD=[.45,.45,.45,.5];
   HX.forEach((x,k)=>{let wob=0;if(k===3&&t>=2.7&&t<3.05)wob=Math.sin(t*40)*4*seg(t,2.7,3.0);
     if(pc('ts'+k,-1,z,x-100,760,[-3,2,-2,3][k]+wob,{instant:true,z:9})){
     const f=seg(t,FT[k],FT[k]+FD[k]),el=$('ts'+k),tn=el.querySelector('.tn'),pap=el.querySelector('.paper');
     el.style.transform+=` scaleX(${Math.max(.04,Math.abs(Math.cos(f*Math.PI)))})`;
     if(f<.5){tn.textContent='?';tn.style.color='#5E584D';pap.style.outline='none'}
     else if(k<3){tn.textContent='Du';tn.style.color='#B3341F';pap.style.outline='none'}
     else{tn.textContent='Tom';tn.style.color='#2a2622';pap.style.outline='8px solid #B3341F';const u=seg(t,3.3,3.55);el.style.transform+=` scale(${u<1?L(1.35,1,eo(u)):1})`}}});
   if(t>=R.picks9-.1&&t<R.s11-.1){pc('shh',R.picks9+.1,R.s11-.1,R.s10-.1<=t?700:430,R.s10-.1<=t?820:420,0,{pop:true,z:10})}else $('shh').style.opacity=0}
  // Sofa: ab der Rückblende hinter der Reihe, ab Split oben
  {const u=eio(seg(t,R.two-.05,R.two+.4));pc('sofa',R.two-.05,R.s10-.1,40,L(780,600,u),0,{z:3,from:900});if(t>=R.two-.05&&t<R.s10-.1)$('sofa').style.transform+=` scale(${L(1,.95,u)})`}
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
  $('c3').querySelectorAll('.cw').forEach((e,k)=>{const a=R.name5+k*.45,u=seg(t,a,a+.15);e.style.opacity=u;e.style.transform=`scale(${L(1.4,1,eo(u))})`;e.querySelector('.ok').style.opacity=k===1?seg(t,R.begr+.1,R.begr+.3):0;if(k!==1)e.style.opacity=u*(1-.6*seg(t,R.begr+.1,R.begr+.3))});
  // Tippzettel: erst gemischt, bei "Die ganze Runde tippt gegen dich" drehen alle auf Tom
  const SX=[170,360,720,910],SID=['sl0','sl1','sl2','sl3'];
  SID.forEach((id,k)=>{const a=R.pick6-.1+k*.1;if(pc(id,a,R.s10-.1,SX[k]-75,520,k%2?3:-3,{z:9,pop:true})){
    const el=$(id);const pts=el.querySelector('.pts');const pu=k<2?seg(t,R.wins-.05,R.wins+.25):0;pts.style.height=(pu*36)+'px';
    if(k===1){const f=seg(t,R.picks9-.1,R.picks9+.25);const sl=el.querySelector('.sl');el.style.transform+=` scaleX(${Math.abs(Math.cos(f*Math.PI))})`;
      if(f>.5){sl.textContent='Tom';sl.style.color='#2a2622';pts.style.height='0px';el.querySelector('.paper').style.outline='6px solid #B3341F'}else{sl.textContent='Du';sl.style.color='#B3341F';el.querySelector('.paper').style.outline='none'}}}});
  // Konfetti
  if(t>=R.win8-.1&&t<R.win8+2.2)confetti(t,R.win8-.1,540,560,800);else if(t>=R.s11)confetti(t,R.s11,540,500,900);else confetti(t,-9,0,0,0);
  pc('end',R.s11-.1,R.END+1,190,150,0,{z:9,from:-900});
  // Figuren
  ids.forEach((id,i)=>{const st=figState(id,t);const o={};if(!st){fig(id,null,o);return}
    if(t<R.two-.05){const turn=t>=3.55;
      if(id==='max'){o.up=1;o.look=0;if(t>=3.3){o.blink=.3;o.rot=-4;o.look=-1}}
      else{const k=['k0','k3','k1'].indexOf(id),ft=[-.1,.75,1.65][k];o.up=1;o.look=turn?1:0;
        if(t>=ft+.25&&t<ft+.7)[o.hy,o.sx,o.sy]=hop(t,ft+.25,.3,30);if(turn&&t<4.3)[o.hy,o.sx,o.sy]=hop(t,3.55+k*.05,.3,40)}}
    else if(t<R.s6-.1){o.look=id==='du'?1:(id==='tom'?-1:0);o.up=st.s<.8?1:0;
      if(id==='du'&&t>=R.emojis+.2&&t<R.emojis+.6)[o.hy,o.sx,o.sy]=hop(t,R.emojis+.2,.35,40)}
    else if(t<R.s9-.1){o.up=1;o.look=Math.sin(t*2+i)*.8;if(st.s<.8&&t>=R.pick6-.1&&t<R.pick6+.6)[o.hy,o.sx,o.sy]=hop(t,R.pick6-.1+i*.07,.3,25);
      if((id==='du'||id==='tom')&&t>=R.showdown-.1){o.rot=Math.sin(t*40)*1.6;o.blink=.25;o.look=id==='du'?1:-1}
      if(st.s<.8&&id!=='k3'&&t>=R.win8-.1&&t<R.win8+.6)[o.hy,o.sx,o.sy]=hop(t,R.win8-.1+i*.05,.35,40)}
    else if(t<R.s10-.1){o.look=id==='du'?1:-1;if(id==='max'){o.look=1;o.up=1;if(t>=R.picks9){o.blink=.5;o.look=1}}
      if(id==='du'&&t>=R.picks9+.2){o.look=-1;o.blink=.4;o.up=1}}
    else if(t<R.s11-.1){o.look=Math.sin(t*3)>0?1:-1;o.up=1;[o.hy,o.sx,o.sy]=hop(t,R.zoegern-.25,.3,30);o.rot=Math.sin(t*6)*4}
    else{o.look=0;o.blink=.35;if(t>=R.s11+.2&&t<R.s11+.7)[o.hy,o.sx,o.sy]=hop(t,R.s11+.2,.4,50)}
    fig(id,st,o)});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
