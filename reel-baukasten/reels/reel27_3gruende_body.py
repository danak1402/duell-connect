import json as _json
_T = _json.load(open(OUT + '/timeline.json'))
DUR = round(_T['segs'][-1]['end'] + 2.0, 2)
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 2) or n >= 4 or (nxt and nxt[1] - t > .8):
        GROUPS.append(n); n = 0
HL = {"Drei", "Gründe,", "verrückteste.", "sechsundzwanzig", "langweilig.", "zwei", "Starr-Duell,", "Emoji-Kino", "blind.", "keine",
      "Jeder", "gefragt.", "tippen", "Punkte.", "Beobachter.", "Freundschaften", "drei.", "entscheiden.", "sieht,", "gegen", "bester", "Freund.", "Schick"}
SHOW = {"sechsundzwanzig": "26"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[SHOW.get(w, w), t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.2)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 16)}
R.update({'letzte': W_('letzte', 2), 'zwei4': W_('zwei', 4), 'lost': W_('lost', 4), 'starr': W_('Starr-Duell,', 4), 'emoji': W_('Emoji-Kino', 4),
          'blind': W_('blind.', 4), 'keine': W_('keine', 5), 'andere5': W_('andere.', 5), 'tippen7': W_('tippen', 7), 'gewinnt7': W_('gewinnt,', 7),
          'punkte': W_('Punkte.', 7), 'harmlos': W_('harmlos,', 9), 'freund9': W_('Freundschaften', 9), 'drei10': W_('drei.', 10),
          'zwischen': W_('zwischen', 11), 'sieht': W_('sieht,', 12), 'gezogen': W_('gezogen', 13), 'genau': W_('genau,', 13),
          'freunden13': W_('Freunden', 13), 'gegen13': W_('gegen', 13), 'bester': W_('bester', 14), 'schick': W_('Schick', 15), 'END': DUR})
RJSON = _json.dumps(R)
GREEN = '#4E6E58'; GOLD = '#F2C14E'; LENA = '#8A9A5B'

FIGS = [('k0', SAND, None), ('du', RED, 'Du'), ('max', NAVY, 'Max'), ('tom', INK, 'Tom'), ('lena', LENA, 'Lena'), ('k1', BROWN, None)]
def figs():
    out = ''
    for f, c, nm in FIGS:
        h = figure(f, c, nm)
        if f == 'max':
            h = h.replace('font:700 44px/1 Oswald;text-transform:uppercase\">Max', 'font:700 34px/1 Oswald;text-transform:uppercase\">Bester Freund')
        out += h
    return out

def bonrow(n, txt, rid):
    return f'''<div style="display:flex;align-items:baseline;gap:26px;padding:14px 0;border-top:3px dashed {MUTE}">
 <span style="font:700 64px/1 Oswald;color:{RED}">{n}</span><span id="{rid}" style="font:700 60px/1.05 Oswald;text-transform:uppercase">{txt}</span></div>'''
BON = f'''<div class="piece" id="bon" style="width:780px"><div class="paper" style="padding:26px 44px 20px">
 <div style="display:flex;justify-content:space-between" class="sm"><span>Nr. 0027</span><span>Spieleabend</span></div>
 <div style="font:700 150px/1 Oswald;letter-spacing:.02em;text-align:center;margin:8px 0 4px">DUELL</div>
 <div style="font:700 56px/1 Oswald;text-transform:uppercase;text-align:center;margin-bottom:18px">3 Gründe</div>
 {bonrow('01', '???', 'r1')}{bonrow('02', '???', 'r2')}<div id="row3" style="position:relative">{bonrow('03', '???', 'r3')}<div id="geh" style="position:absolute;right:0;top:12px;opacity:0;transform:rotate(-6deg);border:7px solid {RED};border-radius:14px;padding:4px 18px;font:700 46px/1 Oswald;text-transform:uppercase;color:{RED}">Geheim</div></div>
 {D.barcode(27, 690, 60)}</div>{D.edge(780, "bottom")}</div>'''
def stampd(sid, txt, fs, col=RED):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:9px solid {col};border-radius:16px;padding:6px 24px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'
BOX = f'''<div class="piece" id="box" style="width:520px;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.35))"><svg width="520" height="330" viewBox="0 0 520 330"><g filter="url(#cut)">
 <rect x="0" y="0" width="520" height="330" rx="10" fill="{BROWN}"/><rect x="0" y="0" width="520" height="70" rx="10" fill="#5f4730"/>
 <rect x="30" y="100" width="460" height="140" rx="8" fill="{SAND}"/></g>
 <text x="260" y="200" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="92" fill="{INK}" letter-spacing="6">SPIEL</text>
 <text x="260" y="292" text-anchor="middle" font-family="IBM Plex Mono" font-size="26" fill="{PAPER}" letter-spacing="4">AB 8 JAHREN</text></svg></div>'''
def die(k):
    return f'<div class="piece" id="dz{k}" style="width:70px;height:70px;filter:drop-shadow(4px 6px 4px rgba(0,0,0,.35))"><svg width="70" height="70"><rect width="70" height="70" rx="12" fill="{PAPER}"/>' + \
        ''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>' for x, y in [(20, 20), (50, 50), (35, 35)][:1 + k % 3]) + '</svg></div>'
PIECES = ''.join(die(k) for k in range(4)) + ''.join(
    f'<div class="piece" id="mp{k}" style="filter:drop-shadow(4px 6px 4px rgba(0,0,0,.35))"><svg width="56" height="86"><circle cx="28" cy="20" r="17" fill="{c}"/><path d="M14,34 Q28,28 42,34 L50,80 Q28,88 6,80 Z" fill="{c}"/></svg></div>'
    for k, c in enumerate([RED, NAVY, GOLD, GREEN]))
def head(i, n, title):
    return f'''<div class="piece" id="{i}" style="width:760px">{zet(760, f'<div style="text-align:center;padding:6px 20px 10px"><div class="sm" style="color:{RED};font-size:26px">Grund {n}</div><div style="font:700 72px/1.05 Oswald;text-transform:uppercase;margin-top:4px;white-space:nowrap">{title}</div></div>')}</div>'''
HEADS = head('h1', '01', 'Nie langweilig') + head('h2', '02', 'Jeder ist gefragt') + head('h3', '03', 'Vor allen entscheiden')
SLOT = f'''<div class="piece" id="slot" style="width:640px">{D.edge(640,"top")}<div class="paper" style="padding:16px 30px 24px;text-align:center;overflow:hidden">
 <div class="sm" style="color:{RED}">Minigame</div><div id="sloti" style="font-size:120px;line-height:1.15;margin-top:8px">🎰</div>
 <div id="slott" style="font:700 72px/1.05 Oswald;text-transform:uppercase;margin-top:6px;white-space:nowrap">???</div></div>{D.edge(640,"bottom")}</div>'''
def tslip(i):
    return f'''<div class="piece" id="{i}" style="width:180px"><div class="paper" style="padding:8px 6px 10px;text-align:center"><div style="font:700 26px/1 Oswald;letter-spacing:.12em;text-transform:uppercase;color:{MUTE}">Tipp</div>
 <b class="tn" style="display:block;font:700 60px/1.05 Oswald;text-transform:uppercase;color:{MUTE}">?</b><div class="pts" style="font:700 30px/1 Oswald;color:{GREEN};height:0;overflow:hidden">+2 Pkt</div></div>{D.teeth(180,13)}</div>'''
SLIPS = ''.join(tslip(f'sl{k}') for k in range(4))
def banner(i, txt):
    return f'''<div class="piece" id="{i}" style="width:470px">{zet(470, f'<div class="bt" style="text-align:center;font:700 70px/1.1 Oswald;text-transform:uppercase;padding:2px 0 6px">{txt}</div>')}</div>'''
BANS = banner('banL', 'Team Lena') + banner('banR', 'Team Tom')
VS = stampd('vs', 'VS', 96)
GEHEIM = stampd('geheim', 'Geheim', 52)
EMO = '<div class="piece" id="point" style="filter:drop-shadow(4px 8px 6px rgba(0,0,0,.35));font-size:120px;line-height:1">🫵🏼</div>'
END = f'''<div class="piece" id="end" style="width:700px">{D.edge(700,"top")}<div class="paper" style="padding:18px 40px 26px;text-align:center">
 <div style="display:flex;justify-content:space-between" class="sm"><span>Nr. 0027</span><span>Jetzt live</span></div>
 <div style="font:700 190px/1 Oswald;letter-spacing:.02em;margin-top:6px">DUELL</div>{D.barcode(7, 600, 80)}</div>{D.edge(700,"bottom")}
 <div style="display:flex;align-items:center;gap:22px;justify-content:center;margin-top:40px"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:120px;height:120px;border-radius:28px">
 <div style="text-align:left;color:{PAPER}"><div style="font:700 64px/1 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:8px">Jetzt im App Store</div></div></div></div>'''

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
#cap{{position:absolute;left:40px;right:40px;top:1545px;text-align:center;font:700 104px/1.18 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3)}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:{GOLD}}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:16}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div class="safe" style="z-index:5"><div id="stage">
 {figs()}{BOX}{PIECES}{BON}{HEADS}{SLOT}{VS}{SLIPS}{BANS}{EMO}{END}
 </div>
 <div id="cap"></div>
</div>
<div id="grain"></div>
"""

JS = r"""
<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,u)=>a+(b-a)*u;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,ei=x=>x*x*x;
const back=x=>{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
function hop(t,a,d,h){const u=seg(t,a,a+d);if(u<=0||u>=1){const ld=seg(t,a+d,a+d+.18),sq=ld>0&&ld<1?Math.sin(ld*Math.PI)*.15:0;return [0,1+sq,1-sq]}
  const st=u<.15?(.15-u)/.15*.18:.07;return [-4*h*u*(1-u),1-st*.6,1+st]}
const R=__R__;const CAP=__CAP__;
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
const ids=['k0','du','max','tom','lena','k1'];
// Phasen: Figuren-Positionen [x, Fusslinie, Skala]
const BY=1450,BS=.62;
function bys(a){const o={};const X=[150,400,680,930];a.forEach((id,k)=>o[id]=[X[k],BY,BS]);return o}
const PH_HOOK={k0:[130,1450,.62],du:[330,1450,.62],max:[540,1450,.62],tom:[750,1450,.62],lena:[950,1450,.62]};
const PH_G1=Object.assign({du:[290,1180,.85],tom:[790,1180,.85]},(()=>{const o={};[['k0',120],['max',390],['lena',690],['k1',960]].forEach(([i,x])=>o[i]=[x,1470,.45]);return o})());
const PH_G2=Object.assign({du:[290,780,.7],tom:[790,780,.7]},bys(['k0','max','lena','k1']));
const PH_G3A=Object.assign({lena:[270,800,.7],tom:[810,800,.7]},bys(['du','max','k0','k1']));
const PH_G3B=Object.assign({du:[270,800,.7],tom:[810,800,.7]},bys(['lena','max','k0','k1']));
const SC=[[-1,PH_HOOK],[R.s3-.1,PH_G1],[R.s6-.1,PH_G2],[R.s9-.1,{}],[R.s11-.1,PH_G3A],[R.gezogen-.15,PH_G3B],[R.s15-.1,{}]];
function figState(id,t){let k=0;SC.forEach((s,i)=>{if(t>=s[0])k=i});const c=SC[k][1][id];const p=k>0?SC[k-1][1][id]:null;
  if(!c&&!p)return null;const u=eio(seg(t,SC[k][0],SC[k][0]+.45));
  if(c&&!p){const b=back(seg(t,SC[k][0],SC[k][0]+.35));return {x:c[0],yb:c[1]+L(700,0,b),s:c[2],op:1}}
  if(!c){if(u>=1)return null;return {x:p[0],yb:p[1]+u*700,s:p[2],op:1-u}}
  return {x:L(p[0],c[0],u),yb:L(p[1],c[1],u)-Math.sin(u*Math.PI)*(Math.abs(p[1]-c[1])>200?160:0),s:L(p[2],c[2],u),op:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=st.op;el.style.zIndex=o.z||(st.s>.66?7:6);
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const tg=el.querySelector('.tag');if(tg){tg.style.opacity=o.tag===false?0:1}}
const posOf=(id,t)=>{const s=figState(id,t);return s?s.x:540};
// Kamera
function cam(t){let tx=540,ty=960,s=1;
  if(t>=R.freund9-.3&&t<R.s11-.1){const u=eio(seg(t,R.freund9-.3,R.freund9+.3))*(1-eio(seg(t,R.s11-.4,R.s11-.1)));tx=L(540,540,u);ty=L(960,1010,u);s=L(1,1.3,u)}
  else if(t>=R.bester-.25&&t<R.s15-.1){const u=eio(seg(t,R.bester-.25,R.bester+.15))*(1-eio(seg(t,R.s15-.4,R.s15-.1)));tx=L(540,420,u);ty=L(960,1080,u);s=L(1,1.45,u)}
  else{const P=[0,R.s3-.1,R.s6-.1,R.s9-.1,R.s11-.1,R.s13-.1,R.s15-.1,R.END];let k=0;P.forEach((p,i)=>{if(t>=p)k=i});const u=seg(t,P[k],P[k+1]||R.END);s=1+.035*u}
  return [tx,ty,s]}
const SLOTN=[['👀','Starr-Duell'],['🎬','Emoji-Kino'],['⏱️','10 Sek. blind'],['⚡','Schnapp!'],['🧠','Wissensfrage'],['📏','Schätzfrage'],['🕰️','Zeitstrahl'],['🔁','Rückwärts'],['🎨','Farbe, nicht Wort'],['🧳','Kofferpacken'],['➕','Kopfrechnen'],['📈','Höher oder tiefer']];
window.setT=function(t){t_=t;
  const sh=shakeAt(t,.55,16)+shakeAt(t,R.zwei4,8)+shakeAt(t,R.drei10,12)+shakeAt(t,R.bester+.1,16)+shakeAt(t,R.sieht,6);
  const cm=cam(t);$('stage').style.transformOrigin='0 0';$('stage').style.transform=`translate(${540-cm[0]*cm[2]+sh}px,${960-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;
  // Hook: alte Spielschachtel fliegt schon im ersten Bild vom Tisch
  {const u=seg(t,-.45,.75);if(t<.8){const e=ei(u);const el=$('box');el.style.opacity=1;el.style.zIndex=9;
     el.style.transform=`translate(${L(280,-1100,e)}px,${L(560,260,e)-Math.sin(u*Math.PI)*120}px) rotate(${L(-4,-70,e)}deg) scale(1.15)`}else $('box').style.opacity=0;
   const P=[['dz0',-1,-1.3],['dz1',.4,-1.6],['dz2',1,-1.1],['dz3',-.4,-1.8],['mp0',-.9,-1.9],['mp1',.7,-2],['mp2',1.3,-1.5],['mp3',-1.4,-1.2]];
   P.forEach(([id,vx,vy],k)=>{const el=$(id),v=t+.32;if(v<1.1){el.style.opacity=v<.9?1:(1.1-v)/.2;el.style.zIndex=10;
     el.style.transform=`translate(${540+vx*900*v-35}px,${700+vy*900*v+1500*v*v}px) rotate(${(k%2?1:-1)*700*v}deg)`}else el.style.opacity=0})}
  // Bon "3 Gruende": knallt rein, kommt zum Rehook zurueck
  {const z1=R.s3-.1,a2=R.s9-.1,z2=R.s11-.1;let on=false;
   if(t<z1){on=pc('bon',.3,z1,150,180,-1.2,{z:8,from:-1100});if(t>=z1-.25){$('bon').style.transform+=` translateY(${-ei(seg(t,z1-.25,z1))*1400}px)`}}
   else if(t>=a2&&t<z2){on=pc('bon',a2,z2,150,300,1,{z:8,from:-1300})}else $('bon').style.opacity=0;
   const r1=$('r1'),r2=$('r2'),r3=$('r3');const back2=t>=a2;
   r1.textContent=back2?'Nie langweilig':'???';r2.textContent=back2?'Jeder ist gefragt':'???';
   const rv=t>=R.drei10;r3.textContent=rv?'Vor allen entscheiden':'???';r3.style.color=(t>=R.letzte-.05&&t<z1)||rv?'#B3341F':'#2a2622';
   const w=(t>=R.harmlos&&t<R.drei10)?Math.sin(t*44)*4*seg(t,R.harmlos,R.harmlos+.6):0;const ru=seg(t,R.drei10-.08,R.drei10+.12);
   $('row3').style.transform=`translateX(${w}px) scaleY(${Math.max(.05,Math.abs(Math.cos(ru*Math.PI)))})`;
   {const g=$('geh');let o=0,sc=1;if(t>=R.letzte&&t<z1){const u=seg(t,R.letzte,R.letzte+.25);o=1;sc=u<1?L(2,1,eo(u)):1}
    else if(t>=a2&&t<R.drei10)o=1;else if(t>=R.drei10&&t<R.drei10+.4){const u=seg(t,R.drei10,R.drei10+.4);o=1-u;sc=1+u*.6}
    g.style.opacity=o;g.style.transform=`rotate(-6deg) scale(${sc})`}}
  // Kopfzettel
  pc('h1',R.s3-.1,R.s6-.1,160,30,-1,{z:9,from:-500});pc('h2',R.s6-.1,R.s9-.1,160,30,1,{z:9,from:-500});pc('h3',R.s11-.1,R.s15-.1,160,30,-1,{z:9,from:-500});
  // Grund 1: VS und Slot
  {const g1=t>=R.s3-.1&&t<R.s6-.1,g2=t>=R.s6-.1&&t<R.s9-.1,g3=t>=R.s11-.1&&t<R.s15-.1;
   if(g1)pc('vs',R.zwei4,R.s6-.1,450,920,-4,{z:9,pop:true});else if(g2)pc('vs',R.s6-.1,R.s9-.1,455,520,-4,{z:9,instant:true});else if(g3)pc('vs',R.s11,R.s15-.1,455,560,3,{z:9,pop:true});else $('vs').style.opacity=0}
  if(pc('slot',R.lost-.1,R.s6-.1,220,300,1,{z:9,from:-700})){let k,flick=0;
    if(t<R.starr-.05){k=Math.floor(t*14)%SLOTN.length;flick=1}else if(t<R.emoji-.05)k=0;else if(t<R.blind-.15)k=1;else if(t<R.keine-.1)k=2;
    else{const u=seg(t,R.keine-.1,R.andere5+.1);const steps=Math.floor(28*(1-Math.pow(1-u,2.2)));k=u>=1?3:(2+steps)%SLOTN.length;flick=u<1?1:0}
    $('sloti').textContent=SLOTN[k][0];$('slott').textContent=SLOTN[k][1];
    const ks=[R.starr,R.emoji,R.blind-.1];let pop=1;ks.forEach(a=>{const u=seg(t,a-.05,a+.15);if(u>0&&u<1)pop=L(1.18,1,eo(u))});
    $('slot').style.transform+=` scale(${pop})`;$('sloti').style.transform=`translateY(${flick?Math.sin(t*90)*10:0}px)`;
    if(t>=R.s6-.35)$('slot').style.transform+=` translateY(${-ei(seg(t,R.s6-.35,R.s6-.1))*1200}px)`}
  // Tippscheine
  {const g2=t>=R.s6-.1&&t<R.s9-.1,g3a=t>=R.s11-.1&&t<R.gezogen-.15,g3b=t>=R.gezogen-.15&&t<R.s15-.1;
   const OWN=g2?['k0','max','lena','k1']:g3a?['du','max','k0','k1']:['lena','max','k0','k1'];
   for(let k=0;k<4;k++){const id='sl'+k,el=$(id),tn=el.querySelector('.tn'),pts=el.querySelector('.pts'),pap=el.querySelector('.paper');
     if(!(g2||g3a||g3b)){el.style.opacity=0;continue}
     const st=figState(OWN[k],t);const x=(st?st.x:540)-90,y=g2?860:930;
     const a=g2?R.tippen7-.1+k*.12:g3a?R.s11+.1+k*.1:R.gezogen+.1+k*.08;
     let txt='?',col='#5E584D',out=false,flip=-1;
     if(g2){const reveal=R.gewinnt7-.05+k*.06;flip=reveal;if(t>=reveal){txt=k%2?'Tom':'Du';col=k%2?'#2a2622':'#B3341F'}
       const pu=k%2?0:seg(t,R.punkte-.05,R.punkte+.25);pts.style.height=(pu*36)+'px'}
     else if(g3a){pts.style.height='0px';const reveal=R.sieht-.1+k*.1;flip=reveal;if(t>=reveal){txt=['Lena','Tom','Lena','Tom'][k];col=k%2?'#2a2622':'#5A6B3A'}}
     else{pts.style.height='0px';const RV=[R.genau-.1,R.bester-.05,R.freunden13-.1,R.gegen13];flip=RV[k];
       if(t>=RV[k]){txt=['Du','Tom','Du','Tom'][k];col=k%2?'#2a2622':'#B3341F';out=k===1}}
     pc(id,a,9999,x,y,[-3,2,-2,3][k],{z:9,pop:true});
     const f=seg(t,flip-.1,flip+.12);el.style.transform+=` scaleX(${Math.max(.04,Math.abs(Math.cos(f*Math.PI)))})`;
     if(f<.5&&f>0){txt='?';col='#5E584D';out=false}
     let wob=0;if(g3a&&k===0&&t>=R.zwischen-.2&&t<R.sieht-.1)wob=Math.sin(t*9)*9;
     el.style.transform+=` rotate(${wob}deg)`;
     if(out){const u=seg(t,R.bester+.05,R.bester+.3);el.style.transform+=` scale(${u<1?L(1.45,1.12,eo(u)):1.12})`;el.style.zIndex=12}
     tn.textContent=txt;tn.style.color=col;pap.style.outline=out?'8px solid #B3341F':'none';
     if(g2&&t>=R.s9-.35)el.style.transform+=` translateY(${ei(seg(t,R.s9-.35,R.s9-.1))*900}px)`}}
  // Banner
  {const on=t>=R.s11-.1&&t<R.s15-.1;pc('banL',R.s11-.1,R.s15-.1,40,255,-1.5,{z:9,from:-600});pc('banR',R.s11-.1,R.s15-.1,570,255,1.5,{z:9,from:-600});
   const f=seg(t,R.gezogen-.15,R.gezogen+.1);$('banL').querySelector('.bt').textContent=f<.5?'Team Lena':'Team Du';
   if(on)$('banL').style.transform+=` scaleY(${Math.max(.05,Math.abs(Math.cos(f*Math.PI)))})`}
  pc('point',R.bester+.15,R.s15-.1,470,800,-10,{z:12,pop:true});
  pc('end',R.s15-.1,R.END+1,190,150,0,{z:9,from:-900});
  // Figuren
  ids.forEach((id,i)=>{const st=figState(id,t);const o={};if(!st){fig(id,null,o);return}
    if(t<R.s3-.1){o.up=1;o.look=(st.x<540?1:-1)*.6;o.rot=(st.x<540?1:-1)*L(0,5,seg(t,.6,1.1));
      if(t<1.2)[o.hy,o.sx,o.sy]=hop(t,-.12+i*.07,.4,60);
      if(t>=R.letzte&&t<R.letzte+.5)[o.hy,o.sx,o.sy]=hop(t,R.letzte+i*.04,.3,25)}
    else if(t<R.s6-.1){o.up=1;o.look=id==='du'?1:(id==='tom'?-1:0);
      if((id==='du'||id==='tom')&&t>=R.zwei4-.15&&t<R.zwei4+.4)[o.hy,o.sx,o.sy]=hop(t,R.zwei4-.15,.35,45);
      if(st.s<.6){o.look=Math.sin(t*2+i)*.8;if(t>=R.keine&&t<R.andere5+.4)[o.hy,o.sx,o.sy]=hop(t,R.keine+i*.08,.3,25)}
      if((id==='du'||id==='tom')&&t>=R.starr&&t<R.emoji-.1){o.blink=0;o.look=id==='du'?1:-1;o.sx=1.04}}
    else if(t<R.s9-.1){o.up=1;o.look=id==='du'?1:(id==='tom'?-1:Math.sin(t*2+i)*.8);
      if(st.s<.66&&t>=R.tippen7-.1&&t<R.tippen7+.6)[o.hy,o.sx,o.sy]=hop(t,R.tippen7-.1+['k0','max','lena','k1'].indexOf(id)*.12,.3,30);
      if(id==='du'&&t>=R.gewinnt7&&t<R.gewinnt7+.5)[o.hy,o.sx,o.sy]=hop(t,R.gewinnt7,.4,50);
      if(t>=R.s8&&t<R.s9-.1){[o.hy,o.sx,o.sy]=hop(t,R.s8+((i*.23)%0.6)+Math.floor((t-R.s8)/0.9)*0.9,.35,40);o.rot=Math.sin(t*5+i)*4}}
    else if(t<R.gezogen-.15){o.up=1;
      if(id==='du'){o.look=Math.sin(t*5)>0?1:-1;o.up=1}else o.look=st.x<posOf('du',t)?1:-1;
      if(t>=R.sieht&&id!=='du'){o.look=-1}
      if(id==='du'&&t>=R.sieht){o.blink=.3}}
    else if(t<R.s15-.1){o.up=1;o.look=id==='du'?1:-.5;
      if(st.s<.66&&id!=='max'&&t>=R.genau&&t<R.genau+.5)[o.hy,o.sx,o.sy]=hop(t,R.genau+i*.06,.3,25);
      if(t>=R.bester+.1){o.look=st.x>posOf('max',t)?-1:1;if(id==='max'){o.look=0;o.blink=.55;o.rot=-5}
        if(id!=='max'&&t<R.bester+.6)[o.hy,o.sx,o.sy]=hop(t,R.bester+.1+i*.04,.3,35);if(id==='du'){o.blink=.45;o.rot=Math.sin(t*40)*2}}}
    fig(id,st,o)});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
CUTS = [0, R['s3']-.1, R['s6']-.1, R['s9']-.1, R['s11']-.1, R['s13']-.1, R['s15']-.1, DUR]
