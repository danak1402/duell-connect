import json as _json, math
_T = _json.load(open(OUT + '/timeline.json'))
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 1 and SEGS_[k] == 4) or (w[-1] in '.,:?!' and n >= 2) or n >= 4 or (nxt and nxt[1] - t > .8):
        GROUPS.append(n); n = 0
HL = {"fight.", "Duell.", "two", "one-v-one", "minigames:", "bluffing,", "speed,", "reflexes,", "memory,", "more.", "fights.", "picks",
      "win.", "die-hard", "fans.", "loser", "nothing.", "Alliances", "form,", "grudges", "start,", "pure", "chaos."}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.2)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg, n=0):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][n]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 10)}
R.update({'unless': W_('unless', 1), 'fight': W_('fight.', 1), 'duell': W_('Duell.', 2), 'two': W_('two', 3), 'go': W_('go', 3), 'v': W_('one-v-one', 3),
          'mg': W_('minigames:', 3), 'bluff': W_('bluffing,', 4), 'speed': W_('speed,', 4), 'refl': W_('reflexes,', 4), 'mem': W_('memory,', 4),
          'more': W_('and', 4), 'fights': W_('fights.', 5), 'picks': W_('picks', 6), 'win6': W_('win.', 6), 'crowd': W_('crowd', 7),
          'loser': W_('loser', 8), 'everyone8': W_('everyone', 8), 'nothing': W_('nothing.', 8), 'all': W_('Alliances', 9), 'grudges': W_('grudges', 9),
          'and9': W_('and', 9), 'pure': W_('pure', 9), 'END': DUR})
RJSON = _json.dumps(R)
GREEN = '#4E6E58'; GOLD = '#F2C14E'; PURPLE = '#6B4E71'

FIGS = [('george', GREEN, 'George'), ('nick', NAVY, 'Nick'), ('elena', SAND, 'Elena'), ('maria', RED, 'Maria'), ('tom', PURPLE, 'Tom')]
def figs(): return ''.join(figure(f, c, nm) for f, c, nm in FIGS)
def zt(i, html, w, fs, col=INK):
    return f'<div class="piece" id="{i}" style="width:{w}px">{zet(w, f"<div style=\'text-align:center;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col}\'>{html}</div>", pad="14px 20px 20px")}</div>'
def stampd(sid, txt, fs, col=RED):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:10px solid {col};border-radius:18px;padding:8px 26px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{col};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'
TITLE = f'<div class="piece" id="title" style="width:820px">{zet(820, "<div style=\'text-align:center;font:700 250px/1 Oswald;letter-spacing:.02em\'>DUELL</div>" + D.barcode(3, 600, 60).replace("<svg", "<svg style=\'display:block;margin:6px auto 0\'"), pad="10px 20px 24px")}</div>'
def mcard(i, name, icon):
    return f'''<div class="piece" id="{i}" style="width:820px"><div class="paper" style="padding:40px 40px 60px;text-align:center;height:880px">
 <div class="sm" style="color:{RED};font-size:28px">Minigame</div><div style="font:700 130px/1 Oswald;text-transform:uppercase;margin-top:10px">{name}</div>
 <div style="height:3px;background:{INK};margin:26px 40px 0;opacity:.25"></div>
 <div style="height:560px;display:flex;align-items:center;justify-content:center">{icon}</div></div>{D.teeth(820,18)}</div>'''
I_BLUFF = ''.join(f'<div style="width:150px;height:210px;background:{c};color:{PAPER};font:700 120px/210px Oswald;border-radius:14px;margin:0 14px;transform:rotate({r}deg);box-shadow:5px 9px 0 rgba(0,0,0,.2)">{l}</div>' for l, c, r in [('A', INK, -8), ('?', RED, 0), ('C', INK, 8)])
I_FLAG = f'<div style="border:8px solid {INK};width:440px;height:330px;overflow:hidden"><img src="file:///home/claude/work/challenge/node_modules/flag-icons/flags/4x3/br.svg" style="width:100%;height:100%;display:block"></div>'
I_SNAP = f'<div style="font:700 230px/1 Oswald;color:{RED};transform:rotate(-6deg);text-shadow:8px 8px 0 rgba(0,0,0,.12)">SNAP!</div>'
I_DIG = ''.join(f'<div style="width:120px;height:160px;background:{INK};color:{PAPER};font:700 110px/160px Oswald;border-radius:12px;margin:0 10px">{d}</div>' for d in '4729')
MCARDS = mcard('m1', 'Bluff Word', I_BLUFF) + mcard('m2', 'Flag Rush', I_FLAG) + mcard('m3', 'Snap!', I_SNAP) + mcard('m4', 'Digit Recall', I_DIG)
FAN = '<div class="piece" id="fan" style="width:700px;filter:none"><div style="text-align:center;font:700 96px/1 Oswald;color:' + PAPER + ';text-transform:uppercase;text-shadow:0 6px 0 rgba(0,0,0,.35)">Minigames</div><div style="position:relative;height:260px;margin-top:30px">' + \
    ''.join(f'<div style="position:absolute;left:{170+k*95}px;top:{20+abs(k-1.5)*14}px;width:150px;height:200px;background:{PAPER};border-radius:12px;transform:rotate({(k-1.5)*10}deg);box-shadow:6px 10px 10px rgba(0,0,0,.3);font:700 90px/200px Oswald;text-align:center;color:{[RED,INK,RED,INK][k]}">{s}</div>' for k, s in enumerate(['?', '⚑', '!', '7'])) + '</div></div>'
SYM = ['?', '⚑', '!', '7', 'A', '♪', '★', '↺', '◎', '✦'.replace('✦', '#'), '½', '∞', 'Z', '⏱', '≈', '+', '9', '♣', '◇', '↑', 'B', '☺', '×', '△', '%']
RING = '<div class="piece" id="ring" style="width:1000px;height:1000px;filter:none">' + ''.join(
    f'<div class="rc" style="position:absolute;left:{500+380*math.cos(2*math.pi*k/25)-45:.0f}px;top:{500+380*math.sin(2*math.pi*k/25)-60:.0f}px;width:90px;height:120px;background:{PAPER};border-radius:10px;transform:rotate({360*k/25+90:.0f}deg);font:700 54px/120px Oswald;text-align:center;color:{RED if k%2 else INK};box-shadow:4px 7px 6px rgba(0,0,0,.3);opacity:0">{SYM[k]}</div>' for k in range(25)) + \
    f'<div style="position:absolute;left:0;right:0;top:350px;text-align:center;font:700 220px/1 Oswald;color:{GOLD};text-shadow:0 8px 0 rgba(0,0,0,.35)">25</div><div style="position:absolute;left:0;right:0;top:580px;text-align:center;font:700 64px/1 Oswald;letter-spacing:.08em;color:{PAPER};text-transform:uppercase">Minigames</div></div>'
DOTS = f'<div class="piece" id="dots" style="width:150px"><div class="paper" style="border-radius:40px;padding:6px 0;text-align:center;font:700 70px/.8 Oswald;letter-spacing:6px">···</div></div>'.replace('···', '...')
def slip(i, txt, col):
    return f'''<div class="piece" id="{i}" style="width:180px"><div class="paper" style="padding:8px 6px 10px;text-align:center"><div class="sm" style="font-size:16px">Pick</div>
 <b style="font:700 46px/1 Oswald;text-transform:uppercase;color:{col}">{txt}</b><div class="pts" style="font:700 34px/1 Oswald;height:0;overflow:hidden"></div></div>{D.teeth(180,12)}</div>'''
SLIPS = slip('p1', 'Maria', RED) + slip('p2', 'Nick', NAVY) + slip('p3', 'Maria', RED)
CROWD = '<div class="piece" id="crowd" style="width:1080px;height:420px;filter:none">' + ''.join(
    f'<svg class="cw" width="80" height="170" viewBox="0 0 80 170" style="position:absolute;left:{20+k*72 - (k%2)*20}px;top:{60+(k%2)*80}px;opacity:0"><line x1="62" y1="10" x2="62" y2="80" stroke="{INK}" stroke-width="4"/><rect x="62" y="10" width="36" height="24" fill="{[RED,NAVY][k%2]}"/><circle cx="40" cy="40" r="26" fill="{PAPER}"/><path d="M26,62 Q40,56 54,62 L66,160 L14,160 Z" fill="{PAPER}"/><rect x="18" y="112" width="44" height="14" fill="{[RED,NAVY][k%2]}"/><circle cx="33" cy="38" r="4" fill="{INK}"/><circle cx="47" cy="38" r="4" fill="{INK}"/></svg>'
    for k in range(15)) + '</div>'
CROWN = f'<div class="piece" id="crown" style="filter:none"><svg width="150" height="100" viewBox="0 0 160 110"><path d="M10,100 L20,30 L55,65 L80,10 L105,65 L140,30 L150,100Z" fill="{GOLD}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></svg></div>'
HEART = f'<div class="piece" id="heart" style="filter:none;font-size:120px;color:{RED}">♥</div>'
ZIG = f'<div class="piece" id="zig" style="filter:none"><svg width="260" height="80" viewBox="0 0 260 80"><path d="M0,40 L30,10 L60,70 L90,10 L120,70 L150,10 L180,70 L210,10 L240,70 L260,40" fill="none" stroke="{RED}" stroke-width="10" stroke-linejoin="round"/></svg></div>'
NOTE = f'<div class="piece" id="note" style="width:640px">{zet(640, "<div style=\'text-align:center;font:600 44px IBM Plex Mono\'>he picked against Nick</div>", pad="12px 16px 16px")}</div>'
TAG = f'''<div class="piece" id="tagl" style="width:1000px;filter:none;text-align:center;color:{PAPER}"><div style="font:700 58px/1.1 Oswald;text-transform:uppercase;white-space:nowrap">Face-offs. Picks. Chaos. Pure fun.</div>
 <div style="font:500 30px 'IBM Plex Mono';letter-spacing:.1em;text-transform:uppercase;margin-top:14px;color:{SAND}">1 phone, 3 to 10 players, 25 minigames</div></div>'''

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
.ringl{{position:absolute;left:0;top:0;width:220px;height:60px;border-radius:50%;border:12px solid {GOLD};opacity:0;z-index:4}}
#lines{{position:absolute;left:0;top:0;z-index:6}}
#dim{{position:absolute;left:-300px;top:-500px;width:1700px;height:2900px;background:rgba(0,0,0,.6);opacity:0;z-index:11}}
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
 <div class="ringl" id="rg1"></div><div class="ringl" id="rg2"></div>
 {CROWD}
 <svg id="lines" width="1080" height="1920"></svg>
 {figs()}
 {TITLE}{FAN}{MCARDS}{RING}{DOTS}{SLIPS}{CROWN}{HEART}{ZIG}{NOTE}{TAG}
 {zt('tStar', 'Staring Contest', 760, 86)}{zt('tAll', 'Alliances', 620, 110, GREEN)}{zt('tGru', 'Grudges', 560, 110, RED)}
 {stampd('vs', 'VS', 110)}{stampd('lock', '🔒 Picks locked', 70, INK)}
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
function stamp(id,a,z,x,y,r){const el=$(id);el.style.zIndex=13;if(t_<a||t_>=z){el.style.opacity=0;return}
  const u=seg(t_,a,a+.16);el.style.opacity=1;el.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${L(2.6,1,eo(u))})`}
const ids=['george','nick','elena','maria','tom'];
const ROWX={george:150,nick:330,elena:540,maria:750,tom:930};
function row(yb,s){const o={};ids.forEach(i=>o[i]=[ROWX[i],yb,s]);return o}
const SC=[
 [0,{george:[170,1360,.78],nick:[390,1330,.9],maria:[640,1330,.9],elena:[850,1370,.78],tom:[1000,1400,.7]}],
 [R.s2-.1,{nick:[360,1420,.95],maria:[720,1420,.95]}],
 [R.s3-.1,row(1080,.62)],
 [R.go-.05,{george:[150,880,.5],elena:[540,860,.5],tom:[930,880,.5],nick:[330,1430,.95],maria:[750,1430,.95]}],
 [R.s4-.15,{}],
 [R.s5-.1,{nick:[430,720,.55],maria:[650,720,.55],george:[290,1420,.85],elena:[540,1420,.85],tom:[790,1420,.85]}],
 [R.s7-.1,{nick:[360,1380,1],maria:[720,1380,1]}],
 [R.s9-.1,{george:[420,1380,1],tom:[660,1380,1]}],
 [R.grudges-.1,{nick:[300,1380,1],tom:[780,1380,1]}],
 [R.and9-.1,{george:[0,0,.7],nick:[0,0,.7],elena:[0,0,.7],maria:[0,0,.7],tom:[0,0,.7]}],
 [R.pure-.1,row(1170,.5)],
];
function figState(id,t){let k=0;SC.forEach((s,i)=>{if(t>=s[0])k=i});const c=SC[k][1][id];const p=k>0?SC[k-1][1][id]:null;
  if(!c&&!p)return null;const u=eio(seg(t,SC[k][0],SC[k][0]+.4));
  if(c&&k===9){const i=ids.indexOf(id),a=t*2.4+i*2*Math.PI/5;return {x:540+Math.cos(a)*330,yb:1180+Math.sin(a)*120,s:.62+Math.sin(a)*.08,op:1}}
  if(c&&(!p||k===10||SC[k][0]>=R.s5-.1&&!p)){const b=back(seg(t,SC[k][0],SC[k][0]+.35));return {x:c[0],yb:c[1]+L(600,0,b),s:c[2],op:1}}
  if(!c){if(u>=1)return null;return {x:p[0],yb:p[1]+u*600,s:p[2],op:1-u}}
  return {x:L(p[0],c[0],u),yb:L(p[1],c[1],u),s:L(p[2],c[2],u),op:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=st.op;el.style.zIndex=o.z||7;
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${o.rot||0}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const tg=el.querySelector('.tag');if(tg)tg.style.opacity=o.tag?1:0}
window.setT=function(t){t_=t;
  const sh=shakeAt(t,R.fight,14)+shakeAt(t,R.duell,10)+shakeAt(t,R.fights,10)+shakeAt(t,R.loser,12)+shakeAt(t,R.grudges,12);
  $('stage').style.transform=`translate(${sh}px,${sh*.4}px)`;
  // Ringe + VS
  [['rg1','nick'],['rg2','maria']].forEach(([r,f])=>{const el=$(r);if(t>=R.two&&t<R.go+.3){const u=back(seg(t,R.two,R.two+.3));el.style.opacity=1-seg(t,R.go,R.go+.3);el.style.transform=`translate(${ROWX[f]-110}px,${1080-30}px) scale(${u})`}else el.style.opacity=0});
  stamp('vs',R.v,R.s4-.15,465,1200,-6);
  // Minigames
  pc('fan',R.mg-.15,R.bluff-.1,190,420,0,{z:9,pop:true});
  pc('m1',R.bluff-.1,R.speed-.08,130,190,-1.5,{z:10,from:-1100});
  pc('m2',R.speed-.08,R.refl-.08,130,190,1.2,{z:10,from:1100});
  pc('m3',R.refl-.08,R.mem-.08,130,190,-1,{z:10,from:-1100});
  pc('m4',R.mem-.08,R.more-.05,130,190,1.5,{z:10,from:1100});
  if(pc('ring',R.more-.05,R.s5-.1,40,250,0,{z:9,instant:true})){$('ring').style.transform+=` rotate(${(t-R.more)*14}deg)`;document.querySelectorAll('.rc').forEach((e,k)=>{e.style.opacity=seg(t,R.more-.05+k*.025,R.more+.1+k*.025)})}
  // Tuscheln, Tipps
  pc('dots',R.s5+.2,R.s6-.1,190,1000,-4,{z:9,pop:true});
  const PX=[290,540,790];['p1','p2','p3'].forEach((id,k)=>{const show=pc(id,R.picks-.1+k*.12,R.s7-.1,PX[k]-90,900,k%2?3:-3,{z:9,pop:true})||pc(id,R.loser+.2+k*.12,R.s9-.1,PX[k]-90,620,k%2?3:-3,{z:9,pop:true});
    const pts=$(id).querySelector('.pts');if(t>=R.loser){const right=k!==1;pts.textContent=right?'+3 PTS':'0 PTS';pts.style.color=right?'#4E6E58':'#B3341F';pts.style.height=(seg(t,right?R.loser+.5:R.nothing-.1,(right?R.loser+.5:R.nothing-.1)+.25)*40)+'px'}else pts.style.height='0px'});
  {let h='';if(t>=R.picks&&t<R.s7-.1){const u=eo(seg(t,R.picks,R.picks+.5));[[290,'#B3341F',650],[540,'#1C2638',430],[790,'#B3341F',650]].forEach(([x,c,tx])=>{h+=`<path d="M${x},${900} Q${(x+tx)/2},${780} ${tx},${720}" fill="none" stroke="${c}" stroke-width="7" stroke-dasharray="18 14" opacity="${u}"/>`})}$('lines').innerHTML=h}
  stamp('lock',R.win6,R.s7-.1,250,320,-4);
  // Starr-Duell
  pc('tStar',R.s7-.1,R.s8-.1,160,170,-1.5,{z:9});
  if(t>=R.crowd-.1&&t<R.s8-.1){const el=$('crowd');el.style.opacity=1;el.style.zIndex=3;el.style.transform='translate(0px,620px)';el.querySelectorAll('.cw').forEach((e,k)=>{const u=seg(t,R.crowd-.1+k*.04,R.crowd+.15+k*.04);e.style.opacity=u;e.style.transform=`translateY(${L(80,0,back(u))+Math.sin(t*9+k)*6}px)`})}else $('crowd').style.opacity=0;
  pc('crown',R.loser,R.s9-.1,645,880,-8,{z:9,from:-300});
  // Bündnisse, Groll
  pc('tAll',R.all-.1,R.grudges-.1,230,200,-1.5,{z:9});
  pc('heart',R.all+.3,R.grudges-.1,485,780,0,{z:9,pop:true});
  pc('tGru',R.grudges-.1,R.and9-.1,260,200,1.5,{z:9});
  pc('note',R.grudges+.1,R.and9-.1,220,560,-2,{z:9,pop:true});
  pc('zig',R.grudges,R.and9-.1,410,1060,0,{z:9,pop:true});
  // Schluss
  if(t>=R.pure-.1)pc('title',R.pure-.1,R.END+1,130,200,0,{z:9,from:-900});else pc('title',R.duell-.1,R.s3-.1,130,250,-1.5,{z:9,from:-900});
  pc('tagl',R.pure+.3,R.END+1,40,1230,0,{z:9,pop:true});
  // Figuren
  ids.forEach((id,i)=>{const st=figState(id,t);const o={};if(!st){fig(id,null,o);return}
    if(t<R.s2-.1){o.look=(id==='nick')?1:(id==='maria'?-1:Math.sin(t*2+i)>0?1:-1);
      if((id==='nick'||id==='maria')&&t>=R.unless){const u=eio(seg(t,R.unless,R.fight));o.rot=(id==='nick'?1:-1)*L(0,10,u);o.blink=.3*u;if(t>=R.fight)[o.hy,o.sx,o.sy]=hop(t,R.fight,.3,30)}}
    else if(t<R.s3-.1){o.look=id==='nick'?1:-1;o.blink=.3}
    else if(t<R.s4-.15){o.tag=true;o.look=Math.sin(t*2+i)*.8;if((id==='nick'||id==='maria')&&t>=R.two&&t<R.two+.5)[o.hy,o.sx,o.sy]=hop(t,R.two,.35,40);if(t>=R.go&&(id==='nick'||id==='maria'))o.look=id==='nick'?1:-1}
    else if(t<R.s7-.1){o.tag=st.s>.7;o.up=st.s>.7?1:0;o.look=(id==='george'||id==='tom')&&t<R.s6?(id==='george'?1:-1):(st.x<540?1:-1);
      if(st.s>.7&&t>=R.picks-.1&&t<R.picks+.6)[o.hy,o.sx,o.sy]=hop(t,R.picks-.1+i*.08,.3,25)}
    else if(t<R.s9-.1){o.look=id==='nick'?1:-1;o.blink=t<R.loser?Math.min(.6,(t-R.s7)*.15):0;if(t>=R.crowd)o.rot=Math.sin(t*30)*1.2;
      if(t>=R.loser&&id==='nick'){const u=eio(seg(t,R.loser,R.loser+.45));o.rot=L(0,-82,u);o.blink=.6}
      if(t>=R.loser&&id==='maria')[o.hy,o.sx,o.sy]=hop(t,R.loser+.1,.35,60)}
    else if(t<R.and9-.1){if(t<R.grudges-.1){o.rot=(id==='george'?8:-8);o.look=id==='george'?1:-1;o.blink=.4}else{o.look=id==='nick'?1:-1;o.blink=.45;o.rot=Math.sin(t*30)*2}}
    else if(t<R.pure-.1){o.look=Math.sin(t*5+i)>0?1:-1;o.rot=Math.sin(t*6+i)*8}
    else{o.look=0;if(t>=R.pure&&t<R.pure+.8)[o.hy,o.sx,o.sy]=hop(t,R.pure+i*.07,.35,40)}
    fig(id,st,o)});
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON)
