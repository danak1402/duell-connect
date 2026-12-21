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
HL = {"game", "round,", "believe", "two", "randomly", "one-on-one.", "movie", "emojis?", "wavelength?", "capitals", "watch.", "pick", "favorites.",
      "showdown", "wins,", "win", "too.", "so-called", "best", "friend", "against", "reason", "Send", "definitely"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.2)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 12)}
R.update({'believe': W_('believe', 1), 'two': W_('two', 2), 'thrown': W_('thrown', 2), 'three': W_('three', 3), 'emojis': W_('emojis?', 3),
          'wave': W_('wavelength?', 4), 'name5': W_('name', 5), 'they1': W_('They', 6, 0), 'pick6': W_('pick', 6), 'showdown': W_('showdown', 7),
          'wins': W_('wins,', 8), 'win8': W_('win', 8), 'best': W_('best', 9), 'picks9': W_('picks', 9), 'END': DUR})
RJSON = _json.dumps(R)
GREEN = '#4E6E58'; GOLD = '#F2C14E'

FIGS = [('k0', SAND, None), ('du', RED, 'You'), ('max', NAVY, 'Max'), ('k3', BROWN, None), ('tom', INK, 'Tom'), ('k1', MUTE, None)]
def figs(): return ''.join(figure(f, c, nm) for f, c, nm in FIGS)
BUNT = '<svg width="1080" height="90" viewBox="0 0 1080 90">' + ''.join(
    f'<path d="M{i*60},0 L{i*60+60},0 L{i*60+30},70 Z" fill="{[PAPER, RED, INK, SAND][i % 4]}" opacity=".92"/>' for i in range(18)) + '</svg>'
SOFA = sofa()
def card(i, label, title, inner, w=780):
    return f'''<div class="piece" id="{i}" style="width:{w}px">{D.edge(w,"top")}<div class="paper" style="padding:14px 26px 22px;text-align:center">
 <div class="sm" style="color:{RED}">{label}</div><div style="font:700 70px/1.05 Oswald;text-transform:uppercase;margin-top:6px">{title}</div>{inner}</div>{D.edge(w,"bottom")}</div>'''
EMO = '<div style="display:flex;justify-content:center;gap:30px;margin-top:14px;height:140px">' + ''.join(f'<span class="emo" style="font-size:130px;line-height:1;opacity:0">{e}</span>' for e in ['🦁', '👑', '🌅']) + '</div>'
SCALE = f'''<div style="position:relative;margin:30px 20px 10px;height:90px"><div style="position:absolute;left:0;right:0;top:40px;height:6px;background:{INK}"></div>''' + \
    ''.join(f'<div style="position:absolute;left:{(k-1)*11.1}%;top:52px;width:40px;margin-left:-20px;text-align:center;font:500 26px \'IBM Plex Mono\'">{k}</div><div style="position:absolute;left:{(k-1)*11.1}%;top:32px;width:4px;height:22px;background:{INK}"></div>' for k in range(1, 11)) + \
    f'<div id="mk1" style="position:absolute;top:0;width:0;height:0;border-left:18px solid transparent;border-right:18px solid transparent;border-top:30px solid {RED};margin-left:-18px"></div><div id="mk2" style="position:absolute;top:0;width:0;height:0;border-left:18px solid transparent;border-right:18px solid transparent;border-top:30px solid {INK};margin-left:-18px"></div></div>'
CAPS = ['Paris', 'Rome', 'Vienna', 'Madrid', 'Oslo', 'Prague', 'Bern']
CAPW = '<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:4px 22px;margin-top:12px;min-height:130px">' + ''.join(f'<span class="cw" style="font:700 60px/1.2 Oswald;text-transform:uppercase;color:{RED if k % 2 == 0 else INK};opacity:0">{c}</span>' for k, c in enumerate(CAPS)) + '</div>'
CARDS = card('c1', 'Emoji Movies', 'Which movie?', EMO) + card('c2', 'Wavelength', 'How good is pineapple pizza?', SCALE) + card('c3', 'Name More', 'European capitals', CAPW)
BUB = f'''<div class="piece" id="bub" style="width:380px"><div class="paper" style="border-radius:28px;padding:16px 20px;text-align:center;font:700 50px/1 Oswald;text-transform:uppercase;color:{RED}">The Lion King!</div>
 <svg width="50" height="44" style="position:absolute;left:40px;bottom:-40px"><path d="M0,0 L50,0 L0,44 Z" fill="{PAPER}"/></svg></div>'''
def slip(i, txt, col):
    return f'''<div class="piece" id="{i}" style="width:150px"><div class="paper" style="padding:6px 6px 8px;text-align:center"><div class="sm" style="font-size:15px">Pick</div>
 <b class="sl" style="font:700 40px/1 Oswald;text-transform:uppercase;color:{col}">{txt}</b><div class="pts" style="font:700 30px/1 Oswald;color:{GREEN};height:0;overflow:hidden">+2 PTS</div></div>{D.teeth(150,12)}</div>'''
SLIPS = slip('sl0', 'You', RED) + slip('sl1', 'You', RED) + slip('sl2', '?', MUTE) + slip('sl3', 'Tom', INK)
END = f'''<div class="piece" id="end" style="width:700px">{D.edge(700,"top")}<div class="paper" style="padding:18px 40px 26px;text-align:center">
 <div style="display:flex;justify-content:space-between" class="sm"><span>No. 0002</span><span>Now live</span></div>
 <div style="font:700 190px/1 Oswald;letter-spacing:.02em;margin-top:6px">DUELL</div>{D.barcode(7, 600, 80)}</div>{D.edge(700,"bottom")}
 <div style="display:flex;align-items:center;gap:22px;justify-content:center;margin-top:40px"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:120px;height:120px;border-radius:28px">
 <div style="text-align:left;color:{PAPER}"><div style="font:700 64px/1 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:8px">Now on the App Store</div></div></div></div>'''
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
#cap{{position:absolute;left:40px;right:40px;top:1560px;text-align:center;font:700 104px/1.02 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3)}}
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
 {CARDS}{BUB}{SLIPS}{END}{CONF}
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
  el.style.transform=`translate(${x}px,${y+dy}px) rotate(${r}deg) scale(${(o.sc||1)*(o.pop?L(.2,1,u):1)})`;return true}
const ids=['k0','du','max','k3','tom','k1'];
const ROW={k0:115,du:285,max:455,k3:625,tom:795,k1:965};
const SOFAX={k0:170,max:360,k3:720,k1:910};
function row(){const o={};ids.forEach(i=>o[i]=[ROW[i],1400,.74]);return o}
function split(s){const o={};Object.keys(SOFAX).forEach(i=>o[i]=[SOFAX[i],880,.5]);o.du=[300,1450,s];o.tom=[780,1450,s];return o}
const SC=[[0,row()],[R.two-.05,split(.95)],[R.s9-.1,split(1.12)],[R.s10-.1,{du:[540,1400,1.1]}],[R.s11-.1,{du:[540,1450,.55]}]];
function figState(id,t){let k=0;SC.forEach((s,i)=>{if(t>=s[0])k=i});const c=SC[k][1][id];const p=k>0?SC[k-1][1][id]:null;
  if(!c&&!p)return null;const u=eio(seg(t,SC[k][0],SC[k][0]+.45));
  if(c&&!p){const b=back(seg(t,SC[k][0],SC[k][0]+.35));return {x:c[0],yb:c[1]+L(600,0,b),s:c[2],op:1}}
  if(!c){if(u>=1)return null;return {x:p[0],yb:p[1]+u*600,s:p[2],op:1-u}}
  return {x:L(p[0],c[0],u),yb:L(p[1],c[1],u),s:L(p[2],c[2],u),op:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=st.op;el.style.zIndex=o.z||(st.s>.8?7:5);
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const tg=el.querySelector('.tag');if(tg)tg.style.opacity=o.tag===false?0:1}
function confetti(t,a,cx,cy,sp){document.querySelectorAll('.cf').forEach((e,i)=>{const u=t-a;if(a<0||u<0||u>2.2){e.style.opacity=0;return}
  const ang=RNG(i)*Math.PI*2,v=sp*(.5+RNG(i+9)),x=cx+Math.cos(ang)*v*u,y=cy+Math.sin(ang)*v*u*.8+700*u*u;e.style.opacity=u>1.8?(2.2-u)/.4:1;
  e.style.transform=`translate(${x}px,${y}px) rotate(${u*600*(RNG(i+3)-.5)}deg)`})}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,R.two,8)+shakeAt(t,R.picks9,12);
  $('stage').style.transform=`translate(${sh}px,${sh*.4}px)`;
  pc('bunt',-1,R.END+1,0,10,0,{instant:true,z:2});
  // Sofa: zuerst hinter der Reihe, ab Split oben
  {const u=eio(seg(t,R.two-.05,R.two+.4));pc('sofa',-1,R.s10-.1,40,L(780,600,u),0,{instant:true,z:3});$('sofa').style.transform+=` scale(${L(1,.95,u)})`}
  // Dunkel bei "Here's how it works"
  {let o=0;if(t>=R.s2-.05&&t<R.thrown)o=.7*eo(seg(t,R.s2-.05,R.s2+.25))*(1-seg(t,R.two+.1,R.thrown));if(t>=R.showdown-.1&&t<R.s8-.1)o=.45*Math.min(seg(t,R.showdown-.1,R.showdown+.2),1-seg(t,R.s8-.35,R.s8-.1));$('dim').style.opacity=o}
  // Karten
  pc('c1',R.s3-.1,R.s4-.1,150,150,-1.5,{z:9,from:-700});
  $('c1').querySelectorAll('.emo').forEach((e,k)=>{const u=seg(t,R.three-.2+k*.18,R.three+.05+k*.18);e.style.opacity=u;e.style.display='inline-block';e.style.transform=`scale(${L(.3,1,back(u))})`});
  if(pc('bub',R.emojis+.25,R.s4-.1,390,935,3,{z:10,pop:true})){}
  pc('c2',R.s4-.1,R.s5-.1,150,150,1.5,{z:9,from:-700});
  {const u=eio(seg(t,R.s4+.1,R.wave+.6));$('mk1').style.left=L(10,77.7,u)+'%';$('mk2').style.left=L(95,66.6,u)+'%'}
  pc('c3',R.s5-.1,R.s6-.1,150,150,-1,{z:9,from:-700});
  $('c3').querySelectorAll('.cw').forEach((e,k)=>{const a=R.name5+k*.26,u=seg(t,a,a+.15);e.style.opacity=u;e.style.display='inline-block';e.style.transform=`scale(${L(1.6,1,eo(u))})`});
  // Tippzettel
  const SX=[170,360,720,910],SID=['sl0','sl1','sl2','sl3'];
  SID.forEach((id,k)=>{const a=R.pick6-.1+k*.1;if(pc(id,a,R.s10-.1,SX[k]-75,520,k%2?3:-3,{z:9,pop:true})){
    const el=$(id);const pts=el.querySelector('.pts');const right=(k<2);const pu=right?seg(t,R.wins-.05,R.wins+.25):0;pts.style.height=(pu*36)+'px';
    if(k===1){const f=seg(t,R.picks9-.1,R.picks9+.25);const sl=el.querySelector('.sl');el.style.transform+=` scaleX(${Math.abs(Math.cos(f*Math.PI))})`;
      if(f>.5){sl.textContent='Tom';sl.style.color='#2a2622';pts.style.height='0px';el.querySelector('.paper').style.outline='6px solid #B3341F'}else{sl.textContent='You';sl.style.color='#B3341F';el.querySelector('.paper').style.outline='none'}}}});
  // Konfetti
  if(t>=R.win8-.1&&t<R.win8+2.2)confetti(t,R.win8-.1,540,560,800);else if(t>=R.s11)confetti(t,R.s11,540,500,900);else confetti(t,-9,0,0,0);
  pc('end',R.s11-.1,R.END+1,190,150,0,{z:9,from:-900});
  // Figuren
  ids.forEach((id,i)=>{const st=figState(id,t);const o={};if(!st){fig(id,null,o);return}
    if(t<R.s2){o.look=Math.sin(t*1.7+i*1.3)>0?1:-1;if(t>=R.believe-.1){o.look=(ROW[id]<ROW.du)?1:(id==='du'?0:-1);if(id==='du'){o.blink=.4;o.up=0}}}
    else if(t<R.s6-.1){o.look=id==='du'?1:(id==='tom'?-1:0);o.up=st.s<.8?1:0;
      if(id==='du'&&t>=R.emojis+.2&&t<R.emojis+.6)[o.hy,o.sx,o.sy]=hop(t,R.emojis+.2,.35,40)}
    else if(t<R.s9-.1){o.up=1;o.look=Math.sin(t*2+i)*.8;if(st.s<.8&&t>=R.pick6-.1&&t<R.pick6+.6)[o.hy,o.sx,o.sy]=hop(t,R.pick6-.1+i*.07,.3,25);
      if((id==='du'||id==='tom')&&t>=R.showdown-.1){o.rot=Math.sin(t*40)*1.6;o.blink=.25;o.look=id==='du'?1:-1}
      if(st.s<.8&&id!=='k3'&&t>=R.win8-.1&&t<R.win8+.6)[o.hy,o.sx,o.sy]=hop(t,R.win8-.1+i*.05,.35,40)}
    else if(t<R.s10-.1){o.look=id==='du'?1:-1;if(id==='max'){o.look=1;o.up=1;if(t>=R.picks9){o.blink=.5;o.look=1}}
      if(id==='du'&&t>=R.picks9+.2){o.look=-1;o.blink=.4;o.up=1}}
    else{o.look=0;o.blink=t<R.s11?.35:0;if(t>=R.s11+.2&&t<R.s11+.7)[o.hy,o.sx,o.sy]=hop(t,R.s11+.2,.4,50)}
    fig(id,st,o)});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
