import json as _json, re as _re
_T = _json.load(open('/home/claude/work/reel32/timeline.json'))
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 2) or n >= 4 or (nxt and nxt[1] - t > .9):
        GROUPS.append(n); n = 0
HL = {"Runde", "echten", "Freunde", "Duell.", "Freundesgruppe.", "Zwei", "gezogen", "Minigame", "bluffen,", "Flaggen", "Song", "Emojis",
      "nicht", "viral", "tippen", "Laut.", "bester", "Freund", "anderen", "verliert,", "unter.", "Bündnisse.", "Groll.", "Rache-Tipps.",
      "niemand", "irgendwem.", "immer", "tippen"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.3)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 11)}
R.update({'runde': W_('Runde', 1), 'duell': W_('Duell.', 2), 'und2': W_('Und', 2), 'gezogen': W_('gezogen', 3), 'gegen': W_('gegeneinander', 3),
          'bluff': W_('bluffen,', 4), 'flag': W_('Flaggen', 4), 'song': W_('Song', 4), 'tippen6': W_('tippen', 6), 'laut': W_('Laut.', 6),
          'bester': W_('bester', 6), 'anderen': W_('anderen', 6), 'verliert': W_('verliert,', 7), 'unter': W_('unter.', 7),
          'buend': W_('Bündnisse.', 8), 'groll': W_('Groll.', 8), 'rache': W_('Rache-Tipps.', 8), 'niemand': W_('niemand', 9), 'END': DUR})
RJSON = _json.dumps(R)

PURPLE = '#6B4E71'; GREEN = '#4E6E58'
FIGS = [('a1', SAND, None), ('du', RED, None), ('a2', PURPLE, None), ('bf', GREEN, 'Bester Freund'), ('gg', NAVY, None), ('a4', BROWN, None)]
def figs():
    out = ''
    for f, c, nm in FIGS:
        h = figure(f, c, nm, False)
        if nm == 'Bester Freund':
            h = h.replace('font:700 44px/1 Oswald;text-transform:uppercase">Bester Freund', 'font:700 34px/.95 Oswald;text-transform:uppercase">Bester<br>Freund')
        out += h
    return out

def otxt(i, t, w=860, fs=84):
    return f'<div class="piece" id="{i}" style="width:{w}px">{zet(w, f"<div style=\'text-align:center;font:700 {fs}px/1.02 Oswald;text-transform:uppercase\'>{t}</div>", pad="16px 20px 22px")}</div>'
def stampd(sid, txt, fs):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:9px solid {RED};border-radius:16px;padding:10px 30px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{RED};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'

# Freundschaftsbalken
BAR = f'''<div class="piece" id="bar" style="width:980px;filter:drop-shadow(6px 10px 8px rgba(0,0,0,.35))">{zet(980, f"""<div style="display:flex;justify-content:space-between;align-items:baseline">
 <div style="font:600 30px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase"><span id="bheart" style="color:{RED}">♥</span> Freundschaft</div>
 <div><span id="bdelta" style="font:700 40px Oswald;color:{RED};margin-right:16px;opacity:0"></span><span id="bpct" style="font:700 64px/1 Oswald">100 %</span></div></div>
 <div style="margin-top:12px;height:34px;background:#D9D3C6;border-radius:17px;overflow:hidden"><div id="bfill" style="height:100%;width:100%;background:{GREEN};border-radius:17px"></div></div>""", pad="18px 30px 24px")}</div>'''

def mgcard(i, name, icon):
    return f'''<div class="piece" id="{i}" style="width:640px"><div class="paper" style="padding:26px 30px 34px;text-align:center">
 <div class="sm" style="color:{RED}">Minigame</div><div style="font:700 92px/1 Oswald;text-transform:uppercase;margin-top:10px">{name}</div>
 <div style="margin-top:26px;display:flex;justify-content:center;align-items:center;height:250px">{icon}</div></div>{D.teeth(640,16)}</div>'''
ICON_BLUFF = ''.join(f'<div style="width:120px;height:170px;background:{c};color:{PAPER};font:700 90px/170px Oswald;border-radius:12px;margin:0 10px;transform:rotate({r}deg);box-shadow:4px 8px 0 rgba(0,0,0,.2)">{l}</div>' for l, c, r in [('A', INK, -8), ('?', RED, 0), ('C', INK, 8)])
ICON_FLAG = f'<div style="border:6px solid {INK};width:330px;height:220px;overflow:hidden"><img src="file:///home/claude/work/challenge/node_modules/flag-icons/flags/3x2/cl.svg" style="width:100%;height:100%;display:block"></div>'
ICON_SONG = f'<div style="font-size:150px;line-height:1;letter-spacing:10px">😮‍💨🏃‍♀️🌙</div>'
CARDS = mgcard('mg1', 'Begriff erfinden', ICON_BLUFF) + mgcard('mg2', 'Flaggen-Blitz', ICON_FLAG) + mgcard('mg3', 'Emoji-Song', ICON_SONG)

def tip(i, col, name):
    return f'''<div class="piece" id="{i}" style="width:170px"><div class="paper" style="padding:8px 6px 10px;text-align:center"><div class="sm" style="font-size:15px">Tipp</div>
 <div style="display:flex;align-items:center;justify-content:center;gap:8px;margin-top:4px"><i style="display:inline-block;width:24px;height:24px;border-radius:50%;background:{col}"></i><b style="font:700 38px/1 Oswald;text-transform:uppercase">{name}</b></div></div>{D.teeth(170,12)}</div>'''
TIPS = tip('tp_a1', RED, 'Rot') + tip('tp_bf', NAVY, 'Blau') + tip('tp_a2', NAVY, 'Blau') + tip('tp_a4', RED, 'Rot')
HEARTS = ''.join(f'<div class="piece" id="h{k}" style="filter:none;font-size:{s}px;color:{RED}">♥</div>' for k, s in enumerate([70, 50, 60]))
CROWN = f'<div class="piece" id="crown" style="filter:none"><svg width="160" height="110" viewBox="0 0 160 110"><path d="M10,100 L20,30 L55,65 L80,10 L105,65 L140,30 L150,100Z" fill="#F2C14E" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></svg></div>'
BOLT = f'<div class="piece" id="bolt" style="filter:none"><svg width="120" height="320" viewBox="0 0 120 320"><path d="M70,0 L20,150 L60,150 L30,320 L105,120 L62,120 L95,0Z" fill="#F2C14E" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></svg></div>'
PSST = f'<div class="piece" id="psst" style="width:220px"><div class="paper" style="border-radius:26px;padding:14px;text-align:center;font:700 52px/1 Oswald">psst …</div></div>'
QMS = ''.join(f'<div class="piece" id="q{k}" style="filter:none;font:700 90px/1 Oswald;color:{PAPER};opacity:0">?</div>' for k in range(6))
TITLES = ''.join(f'<div class="piece" id="{i}" style="filter:none;width:1000px;text-align:center;font:700 170px/1 Oswald;text-transform:uppercase;color:{c};text-shadow:0 8px 0 rgba(0,0,0,.35)">{t}</div>' for i, t, c in [('tiB', 'Bündnisse', PAPER), ('tiG', 'Groll', RED), ('tiR', 'Rache-Tipps', '#F2C14E')])
SLAM = f'<div class="piece" id="slam" style="width:300px"><div class="paper" style="padding:18px;text-align:center"><div class="sm">Tipp</div><div style="font:700 80px/1 Oswald;color:{RED}">GEGEN DICH!</div></div>{D.teeth(300,14)}</div>'
END = f'''<div class="piece" id="end" style="width:600px;filter:none"><div style="text-align:center">
 <img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:380px;height:380px;border-radius:88px;box-shadow:0 24px 50px rgba(0,0,0,.5)">
 <div style="font:700 150px/1 Oswald;text-transform:uppercase;color:{PAPER};margin-top:40px;text-shadow:0 6px 0 rgba(0,0,0,.35)">Duell</div>
 <div style="font:500 34px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:{PAPER};margin-top:14px">Jetzt im App Store</div>
 <div style="font:700 70px/1 Oswald;text-transform:uppercase;color:#F2C14E;margin-top:44px">Link in der Bio</div></div></div>'''
ICONBIG = f'<div class="piece" id="icon" style="filter:none"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:340px;height:340px;border-radius:78px;box-shadow:0 20px 44px rgba(0,0,0,.5)"></div>'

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
#spot{{position:absolute;left:140px;top:300px;width:800px;height:1150px;opacity:0;clip-path:polygon(40% 0,60% 0,100% 100%,0 100%);background:linear-gradient(180deg,rgba(255,250,230,.0),rgba(255,250,230,.18));z-index:3}}
#dim{{position:absolute;inset:0;background:rgba(0,0,0,.6);opacity:0;z-index:11}}
#cap{{position:absolute;left:50px;right:50px;top:1540px;text-align:center;font:700 108px/1.02 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3)}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:#F2C14E}}
.cf{{position:absolute;left:0;top:0;width:18px;height:30px;opacity:0}}
#line{{position:absolute;left:0;top:0;z-index:9;pointer-events:none}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(0,0,0,.5) 100%);pointer-events:none;z-index:15}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:16}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div class="safe" style="z-index:5"><div id="stage">
 <div id="spot"></div>
 {figs()}
 {HEARTS}{ICONBIG}{CARDS}{TIPS}{CROWN}{BOLT}{PSST}{QMS}{TITLES}{SLAM}{END}
 {otxt('oR1', 'Runde <span class=red>1</span>', 420, 90)}
 {stampd('vs', 'VS', 96)}
 <svg id="line" width="1080" height="1920"></svg>
 <div id="dim"></div>
 {BAR}
 <div id="cfw"></div>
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
function hops(t,a,z,period,h){if(t<a||t>=z)return [0,1,1];const k=Math.floor((t-a)/period);return hop(t,a+k*period,period*.85,h)}
const R=__R__;const CAP=__CAP__;
const RNG=i=>{let x=Math.sin(i*91.7)*43758.5;return x-Math.floor(x)};
let ck=-1;
function caption(t){const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$('cap');el.style.zIndex=20;
  if(k!==ck){ck=k;el.innerHTML=k<0?'':CAP[k].w.map(w=>`<span class="${w[2]?'hl':''}">${w[0]}</span>`).join(' ')}
  if(k<0)return;el.querySelectorAll('span').forEach((s,i)=>{const a=CAP[k].w[i][1]-.04,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${u<1?L(1.35,1,eo(u)):1})`})}
function shakeAt(t,a,amp){const u=seg(t,a,a+.3);return u>0&&u<1?Math.sin(u*38)*amp*(1-u):0}
let t_=0;
function pc(id,a,z,x,y,r,o={}){const el=$(id);el.style.zIndex=o.z||8;if(t_<a-.01||t_>=z+.3){el.style.opacity=0;return false}
  const u=o.instant?1:back(seg(t_,a,a+.28)),w=eio(seg(t_,z,z+.3));el.style.opacity=1;
  const dy=o.from==='none'?0:L(o.from||-700,0,u);
  el.style.transform=`translate(${x}px,${y+dy-w*(o.out||900)}px) rotate(${r}deg) scale(${(o.sc||1)*(o.pop?L(.3,1,u):1)})`;return true}
function stamp(id,a,z,x,y,r){const el=$(id);el.style.zIndex=10;if(t_<a||t_>=z){el.style.opacity=0;return}
  const u=seg(t_,a,a+.18);el.style.opacity=1;el.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${L(2.4,1,eo(u))})`}
// Szenen-Layouts: [x, yb, s, sichtbar]
const H=[], ROW={a1:115,du:285,a2:455,bf:625,gg:795,a4:965};
const ids=['a1','du','a2','bf','gg','a4'];
function lay(o){const r={};ids.forEach(i=>r[i]=o[i]||[ROW[i],1350,.6,0]);return r}
const SC=[
 [0, lay({du:[400,1250,1,1],bf:[680,1250,1,1]})],
 [R.und2, lay({du:[200,1350,.5,1],bf:[320,1350,.5,1],a1:[440,1350,.5,1],a2:[640,1350,.5,1],gg:[760,1350,.5,1],a4:[880,1350,.5,1]})],
 [R.s3-.1, lay(Object.fromEntries(ids.map(i=>[i,[ROW[i],1350,.6,1]])))],
 [R.gezogen, lay({du:[300,1380,.85,1],gg:[780,1380,.85,1]})],
 [R.s6-.1, lay({du:[330,840,.7,1],gg:[750,840,.7,1],a1:[170,1380,.65,1],bf:[420,1380,.65,1],a2:[660,1380,.65,1],a4:[910,1380,.65,1]})],
 [R.buend-.05, lay({a1:[430,1330,.95,1],a2:[650,1330,.95,1]})],
 [R.groll-.05, lay({du:[300,1330,.9,1],bf:[780,1330,.9,1]})],
 [R.rache-.05, lay({bf:[330,1330,.95,1]})],
 [R.s9-.05, lay({a1:[200,980,.55,1],du:[530,1060,.55,1],a2:[870,950,.55,1],bf:[300,1400,.55,1],gg:[640,1430,.55,1],a4:[930,1350,.55,1]})],
 [R.s10-.1, lay({})],
];
function figState(id,t){let k=0;SC.forEach((s,i)=>{if(t>=s[0])k=i});const c=SC[k][1][id],p=k>0?SC[k-1][1][id]:c;const u=eio(seg(t,SC[k][0],SC[k][0]+.4));
  if(!c[3]&&!p[3])return null;
  if(c[3]&&!p[3]){const b=back(seg(t,SC[k][0],SC[k][0]+.4));return {x:c[0],yb:c[1]+L(700,0,b),s:c[2],op:1}}
  if(!c[3]&&p[3]){if(u>=1)return null;return {x:p[0],yb:p[1]+u*700,s:p[2],op:1-u}}
  return {x:L(p[0],c[0],u),yb:L(p[1],c[1],u),s:L(p[2],c[2],u),op:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=(o.op===undefined?1:o.op)*st.op;el.style.zIndex=o.z||5;
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const tg=el.querySelector('.tag');if(tg)tg.style.opacity=o.tag?1:0}
const NCF=50;{let h='';const cs=['#B3341F','#F3F0E8','#F2C14E','#2F4A6B','#4E6E58'];for(let i=0;i<NCF;i++)h+=`<div class="cf" style="background:${cs[i%5]}"></div>`;$('cfw').innerHTML=h}
function confetti(t,a,cx,cy,sp){document.querySelectorAll('.cf').forEach((e,i)=>{const u=(t-a);if(u<0||u>2.2){e.style.opacity=0;return}
  const ang=RNG(i)*Math.PI*2,v=sp*(.5+RNG(i+9)),x=cx+Math.cos(ang)*v*u,y=cy+Math.sin(ang)*v*u*.8+700*u*u;e.style.opacity=u>1.8?(2.2-u)/.4:1;e.style.zIndex=12;
  e.style.transform=`translate(${x}px,${y}px) rotate(${u*600*(RNG(i+3)-.5)}deg)`})}
// Freundschaft
const BK=[[0,100],[R.anderen,61],[R.unter,44],[R.buend,30],[R.groll,18],[R.rache,7],[R.niemand,1]];
function friend(t){let v=100,prev=100,at=0;BK.forEach((b,i)=>{if(t>=b[0]){prev=i?BK[i-1][1]:100;v=b[1];at=b[0]}});
  const u=eo(seg(t,at,at+.45)),val=L(prev,v,u);$('bpct').textContent=Math.round(val)+' %';$('bfill').style.width=val+'%';
  const c=val>60?'#4E6E58':(val>25?'#C9A227':'#B3341F');$('bfill').style.background=c;$('bpct').style.color=val>60?'#2a2622':'#B3341F';
  const d=$('bdelta');if(at>0&&t-at<1.2){d.style.opacity=1-seg(t,at+.8,at+1.2);d.textContent='−'+(prev-v)}else d.style.opacity=0;
  $('bheart').textContent=val>60?'♥':'♡';return at}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,R.gegen,8)+shakeAt(t,R.unter,12)+shakeAt(t,R.groll,10)+shakeAt(t,R.rache,14)+shakeAt(t,R.anderen,8);
  $('stage').style.transform=`translate(${sh}px,${sh*.4}px)`;
  const at=friend(t);pc('bar',-1,R.END+1,50,40,0,{instant:true,z:14});
  if(t-at<.3&&at>0)$('bar').style.transform+=` scale(${1+.04*Math.sin(seg(t,at,at+.3)*Math.PI)})`;
  // Figuren
  ids.forEach((id,i)=>{const st=figState(id,t);let o={};
    if(!st){fig(id,null,o);return}
    if(t<R.s2){o.look=id==='du'?1:-1;o.up=1;if(t>=1.3)[o.hy,o.sx,o.sy]=hop(t,1.3+(id==='bf'?.15:0),.4,30)}
    if(t>=R.und2&&t<R.s3){o.look=i%3===1?0:(i%3===0?1:-1);[o.hy,o.sx,o.sy]=hops(t,R.und2+RNG(i)*.3,R.s3-.2,.5,26)}
    if(t>=R.s3&&t<R.s6-.1){if(id==='du'||id==='gg'){o.look=id==='du'?1:-1;if(t>=R.gezogen&&t<R.gezogen+.5)[o.hy,o.sx,o.sy]=hop(t,R.gezogen,.45,70);if(t>=R.s5){o.blink=.4;o.look=Math.sin(t*3)}}
      else{o.look=0;o.up=1}}
    if(t>=R.s6-.1&&t<R.buend-.05){
      if(id==='du'||id==='gg'){o.look=id==='du'?1:-1;o.z=6}
      else{o.up=1;o.look=(id==='a1'||id==='bf')?.6:-.6;if(id==='bf'){o.tag=true;if(t>=R.bester)o.look=1}
        if(t>=R.laut-.05&&t<R.laut+.5)[o.hy,o.sx,o.sy]=hop(t,R.laut-.05+RNG(i)*.1,.4,40)}
      if(t>=R.s7){if(id==='du')[o.hy,o.sx,o.sy]=hops(t,R.verliert+.1,R.buend,.42,40);
        if(id==='gg'){const u=eio(seg(t,R.verliert,R.verliert+.6));o.rot=L(0,82,u);o.blink=.6}
        if(id==='bf'){const u=eio(seg(t,R.unter-.15,R.unter+.45));o.rot=L(0,-80,u);o.blink=.6;o.tag=u<.3}}}
    if(t>=R.buend-.05&&t<R.s9-.05){if(id==='a1'||id==='a2'){o.look=id==='a1'?1:-1;o.blink=.35}
      if(id==='du'||id==='bf'){o.look=id==='du'?1:-1;o.blink=.45;o.rot=Math.sin(t*30)*2}
      if(t>=R.rache-.05&&id==='bf'){o.look=1;o.blink=.5;[o.hy,o.sx,o.sy]=hop(t,R.rache,.35,40)}}
    if(t>=R.s9-.05&&t<R.s10-.1){o.look=Math.sin(t*2.5+i*1.7)>0?1:-1;o.blink=.3;o.rot=Math.sin(t*3+i)*4}
    fig(id,st,o)});
  // Szene 1
  [[400,600,0],[560,520,.25],[700,620,.5]].forEach(([x,y,d],k)=>{const on=t<R.s2-.1&&t>=.2+d;const el=$('h'+k);el.style.zIndex=7;if(!on){el.style.opacity=0;return}
    const u=((t-.2-d)%1.6)/1.6;el.style.opacity=Math.sin(u*Math.PI);el.style.transform=`translate(${x+Math.sin(u*6)*12}px,${y-u*160}px)`});
  pc('oR1',R.runde-.1,R.s2-.1,330,250,-2,{z:9});
  // Szene 2: App
  {const el=$('icon');el.style.zIndex=9;if(t>=R.duell-.1&&t<R.s3-.1){const u=back(seg(t,R.duell-.1,R.duell+.25)),v=eio(seg(t,R.und2,R.und2+.4));el.style.opacity=1;
     el.style.transform=`translate(370px,${L(320,240,v)}px) scale(${L(.3,1,u)*L(1,.8,v)})`}else el.style.opacity=0}
  if(t>=R.duell&&t<R.duell+2.2)confetti(t,R.duell,540,520,800);else if(t>=R.unter&&t<R.unter+2.2)confetti(t,R.unter,330,700,700);else confetti(t,-9,0,0,0);
  // Szene 3: Spot, VS
  {const s=$('spot');const a=R.gezogen,z=R.s5;s.style.opacity=t>=a&&t<z?eo(seg(t,a,a+.3)):(t>=z&&t<R.s6-.1?Math.max(0,1-seg(t,z,z+.15)):0)}
  stamp('vs',R.gegen,R.s5-.05,445,1110,-6);
  // Szene 4: Minigame-Karten
  pc('mg1',R.bluff-.1,R.flag-.12,220,290,-2,{z:9});
  pc('mg2',R.flag-.1,R.song-.12,220,290,1.5,{z:9});
  pc('mg3',R.song-.1,R.s5-.1,220,290,-1,{z:9});
  // Szene 5: Dunkel
  {const d=$('dim');const a=R.s5+.05;d.style.opacity=t>=a&&t<R.s6-.05?.85*eo(seg(t,a,a+.3)):0}
  // Szene 6: Tippen
  [['tp_a1',170],['tp_bf',420],['tp_a2',660],['tp_a4',910]].forEach(([id,x],k)=>{pc(id,R.tippen6+k*.08,R.s7+.2,x-85,960,k%2?2:-2,{z:9})});
  {const svg=$('line');let h='';if(t>=R.anderen-.1&&t<R.s7+.3){const u=eo(seg(t,R.anderen-.1,R.anderen+.35));const x1=420,y1=1000,x2=750,y2=640;const len=520;
     h=`<path d="M${x1},${y1} Q${(x1+x2)/2+120},${(y1+y2)/2+60} ${x2},${y2}" fill="none" stroke="#B3341F" stroke-width="10" stroke-dasharray="26 18" stroke-dashoffset="0" style="opacity:${u}"/><circle cx="${x2}" cy="${y2}" r="16" fill="#B3341F" opacity="${u}"/>`}
    svg.innerHTML=h}
  // Szene 7: Sieger
  pc('crown',R.verliert,R.buend-.1,250,500,-6,{z:9,from:-300});
  // Szene 8
  pc('tiB',R.buend-.05,R.groll-.1,40,380,-2,{z:9,from:-300,pop:true});
  pc('psst',R.buend+.2,R.groll-.1,430,640,-4,{z:9,from:-200});
  pc('tiG',R.groll-.05,R.rache-.1,40,380,2,{z:9,from:-300,pop:true});
  pc('bolt',R.groll+.05,R.rache-.1,480,820,0,{z:9,from:-400});
  pc('tiR',R.rache-.05,R.s9-.1,40,380,-1,{z:9,from:-300,pop:true});
  pc('slam',R.rache+.15,R.s9-.1,580,800,8,{z:9,from:-900});
  // Szene 9: Fragezeichen
  ids.forEach((id,k)=>{const el=$('q'+k);const st=figState(id,t);if(t>=R.s9&&t<R.s10-.1&&st){const u=seg(t,R.s9+k*.12,R.s9+k*.12+.3);el.style.opacity=u;el.style.zIndex=9;
     el.style.transform=`translate(${st.x-25+Math.sin(t*4+k)*8}px,${st.yb-430*st.s-120-u*20}px) rotate(${Math.sin(t*3+k)*12}deg)`}else el.style.opacity=0});
  // Schluss
  pc('end',R.s10-.05,R.END+1,240,360,0,{z:9,from:-900});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
