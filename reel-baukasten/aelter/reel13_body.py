random.seed(5)
conf = ''.join(f'<i class="cf" style="background:{random.choice([PAPER,PAPER,RED,SAND])};width:{random.randint(14,26)}px;height:{random.randint(8,14)}px"></i>' for _ in range(56))
import json as _json
FIGS = [('k0', SAND, None, 1), ('k1', MUTE, None, 1), ('max', NAVY, 'Max', None), ('k3', BROWN, None, 1), ('tom', INK, 'Tom', None), ('du', RED, 'Du', 1)]
_W = _json.load(open('/home/claude/work/reel13/words.json'))
WORDS = [(w['text'], w['start']) for w in _W]
# Zahlen fürs Bild: "zehn Komma null zwei." -> "10,02." usw.
DISP = []; i = 0
while i < len(WORDS):
    w, t = WORDS[i]
    if w == 'zehn' and i + 1 < len(WORDS) and WORDS[i+1][0] == 'Komma': DISP.append(('10,02.', t)); i += 4; continue
    if w == 'sieben' and WORDS[i+1][0] == 'Komma': DISP.append(('7,4.', t)); i += 3; continue
    DISP.append((w, t)); i += 1
GROUPS = [5,5,4,5,4,2,1,3,2,4,4,4,3,6,5,4,4,3,3,4,4,3,4,6]
assert sum(GROUPS) == len(DISP), (sum(GROUPS), len(DISP))
HL = {"Spiel","tippt.","Max,","blind.","gewinnt.","schnell.","10,02.","7,4.","Punkte.","los.","heimlich"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = DISP[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
CAPS_[14]['w'][-1][2] = True  # "Tom." beim eigenen Tipp
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = (CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else 35.8
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def T_(word, n=0): return [t for w, t in WORDS if w == word][n]
R = {'app': T_('Die'), 'max': T_('Max,'), 'freund': T_('besten'), 'tom': T_('Tom.'), 'mg': T_('Minigame:'), 'augen': T_('Augen'), 'tippen': T_('tippen', 0),
     'weisst': T_('weißt:'), 'also': T_('Also'), 'flip': T_('Tom.', 1), 'schaut': T_('schaut'), 'stopp': T_('stoppt'), 'tomzeit': T_('zwei.'),
     'maxzeit': T_('Max', 2), 'recht': T_('hattest'), 'punkte': T_('Punkte.'), 'aber': T_('Aber'), 'los': T_('los.'), 'schick': T_('Schick')}
RJSON = _json.dumps(R)
def tipp(w, inner, pad='18px 22px 22px'):
    return f'<div class="paper" style="padding:{pad}">{inner}</div>{D.teeth(w,16)}'
def clock(cid, name):
    return f'<div class="piece" id="{cid}" style="width:420px">{tipp(420, f"<div class=sm>{name}</div><div class=num style=\"font:700 140px/1 Oswald;margin-top:6px\">0,00</div><div class=sm style=\"margin-top:4px\">Sekunden</div>")}</div>'

HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#1F4D3A;font-family:'IBM Plex Mono';color:{INK}}}
#felt{{position:absolute;inset:0;background:url('file://{A}/felt/felt-tanne.png');background-size:cover}}
#stage{{position:absolute;inset:0}}
#rug{{position:absolute;left:40px;top:1110px;width:1000px;height:270px;border-radius:50%;background:rgba(0,0,0,.16);box-shadow:inset 0 0 0 12px rgba(243,240,232,.07)}}
#sofa{{position:absolute;left:40px;top:430px;filter:drop-shadow(10px 16px 12px rgba(0,0,0,.3))}}
.fig{{position:absolute;left:0;top:0;width:260px;height:430px;transform-origin:50% 100%;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.32))}}
.tag{{position:absolute;left:50%;bottom:-62px;width:180px;margin-left:-90px;transform:rotate(-3deg)}}
.tip{{position:absolute;left:35px;top:-200px;width:190px;opacity:0;transform-origin:50% 100%;filter:drop-shadow(6px 10px 8px rgba(0,0,0,.3))}}
.paper{{background:{PAPER};position:relative}}
.piece{{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.3))}}
.sm{{font:500 22px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.red{{color:{RED}}}
#cap{{position:absolute;left:50px;right:50px;top:1430px;text-align:center;font:700 90px/1.05 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3);z-index:20}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:#F2C14E}}
.cf{{position:absolute;left:0;top:0;display:block}}
#spot{{position:absolute;inset:0;pointer-events:none;opacity:0}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(0,0,0,.5) 100%);pointer-events:none}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none}}
#foot{{position:absolute;left:0;right:0;top:820px;display:flex;justify-content:center;align-items:center;gap:26px;color:{PAPER};opacity:0}}
#foot img{{width:120px;height:120px;border-radius:28px;box-shadow:0 10px 24px rgba(0,0,0,.4)}}
#foot b{{display:block;font:700 64px/1 'Oswald';text-transform:uppercase}}
#foot span{{display:block;font:500 30px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;margin-top:8px}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
</defs></svg>
<div id="felt"></div>
<div id="stage">
 <div id="sofa">{sofa()}</div>
 <div id="rug"></div>
 {''.join(figure(f, c, n, tp) for f, c, n, tp in FIGS)}
 <div class="piece" id="bf" style="width:250px"><div class="paper" style="padding:10px 12px;text-align:center;font:700 36px/1 Oswald;text-transform:uppercase;color:{RED}">Bester Freund</div></div>
 <div class="piece" id="hook" style="width:900px">{zet(900, '<div style="font:700 112px/1.02 Oswald;text-transform:uppercase;text-align:center">Fang <span class="red">nie</span><br>dieses Spiel an.</div>', pad='34px 30px 34px')}</div>
 <div class="piece" id="mg" style="width:700px">{tipp(700, '<div class=sm>Minigame</div><div style="font:700 84px/1.02 Oswald;text-transform:uppercase;margin-top:8px">10 Sekunden blind</div><div class=sm style="margin-top:10px;text-transform:none;letter-spacing:.04em;font-size:26px">Augen zu. Bei genau 10 stoppen.</div>')}</div>
 {clock('cwM','Max')}
 {clock('cwT','Tom')}
 <div class="piece" id="tkL" style="width:330px"><div class="paper" style="padding:22px 0 22px 30px;font:700 76px/1 Oswald;text-transform:uppercase;color:{RED};text-align:right">Beste&nbsp;</div></div>
 <div class="piece" id="tkR" style="width:380px"><div class="paper" style="padding:22px 30px 22px 0;font:700 76px/1 Oswald;text-transform:uppercase;color:{RED}">Freunde</div></div>
 <div class="piece" id="logo" style="width:700px"><div class="paper" style="padding:40px 44px 60px"><div class="sm" style="display:flex;justify-content:space-between"><span>Nr. 0006</span><span>Heimlich getippt</span></div><div style="font:700 230px/1 Oswald;margin-top:24px;text-align:center">DUELL</div><div style="border-top:4px dashed {INK};margin:18px 0 22px"></div><div style="text-align:center">{D.barcode(13,580,96)}</div></div>{D.edge(700,'bottom')}</div>
 {conf}
</div>
<div id="spot"></div>
<div id="foot"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div><b>Duell App</b><span>Jetzt im App Store</span></div></div>
<div id="cap"></div>
<div id="vig"></div><div id="grain"></div>
<script>
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),seg=(t,a,b)=>cl((t-a)/(b-a)),L=(a,b,u)=>a+(b-a)*u;
const eo=x=>1-Math.pow(1-x,3),eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
function hop(t,a,d,h){{const u=seg(t,a,a+d);if(u<=0||u>=1){{const ld=seg(t,a+d,a+d+.18),sq=ld>0&&ld<1?Math.sin(ld*Math.PI)*.15:0;return [0,1+sq,1-sq]}}
  const st=u<.15?(.15-u)/.15*.18:.07;return [-4*h*u*(1-u),1-st*.6,1+st]}}
function hops(t,a,z,period,h){{if(t<a||t>=z)return [0,1,1];const k=Math.floor((t-a)/period);return hop(t,a+k*period,period*.85,h)}}
function fig(id,x,yb,s,o){{const e=$(id);
  e.style.transform=`translate(${{x-130}}px,${{yb-430}}px) rotate(${{o.rot||0}}deg) scale(${{s*(o.sx||1)}},${{s*(o.sy||1)}})`;
  e.querySelector('.pup').style.transform=`translate(${{(o.look||0)*9}}px,${{(o.up||0)*-4}}px)`;
  e.querySelector('.eyes').style.transform=`scaleY(${{1-(o.blink||0)*.92}})`}}
const mv=(a,b,u)=>[L(a[0],b[0],u),L(a[1],b[1],u),L(a[2],b[2],u)];
const R={RJSON};
const LINE={{k0:[110,1250,.66],du:[280,1250,.66],max:[450,1250,.66],k3:[630,1250,.66],tom:[800,1250,.66],k1:[970,1250,.66]}};
const FRONT={{max:[300,1250,1.15],tom:[780,1250,1.15]}};
const SOFA={{k0:[110,725,.62],du:[290,712,.62],k3:[790,712,.62],k1:[970,725,.62]}};
const TIPS={{k0:'Max',k1:'Tom',k3:'Max',du:'?'}};
const CAP={CAPJSON};
let ck=-1;
function caption(t){{const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$('cap');
  if(k!==ck){{ck=k;el.innerHTML=k<0?'':CAP[k].w.map(w=>`<span class="${{w[2]?'hl':''}}">${{w[0]}}</span>`).join(' ')}}
  if(k<0)return;el.querySelectorAll('span').forEach((s,i)=>{{const a=CAP[k].w[i][1]-.04,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${{u<1?L(1.35,1,eo(u)):1}})`}})}}
function shakeAt(t,a,amp){{const u=seg(t,a,a+.28);return u>0&&u<1?Math.sin(u*38)*amp*(1-u):0}}
function side(id,t,a,z,x,y,r,dir){{const e=$(id);if(t<a||t>=z){{e.style.opacity=0;return}}const u=back(seg(t,a,a+.32)),o=eio(seg(t,z-.22,z));
  e.style.opacity=1;e.style.transform=`translate(${{L(dir*-1200,x,u)+o*dir*1200}}px,${{y}}px) rotate(${{r}}deg)`}}
const fmt=v=>v.toFixed(2).replace('.',',');
window.setT=function(t){{
  const sh=shakeAt(t,R.flip,12)+shakeAt(t,R.maxzeit,12)+shakeAt(t,R.los,16);
  $('stage').style.transform=`translate(${{sh}}px,${{sh*.4}}px)`;
  // Abdunkeln immer über das ganze Bild
  let so=0,sx=540,sy=1050,rx=320,ry=440;
  if(t>=R.app&&t<R.max){{so=.55*eo(seg(t,R.app,R.app+.3));const u=eio(seg(t,R.app+.2,R.max-.1)),P=[110,970,630,450];const f=u*(P.length-1),i=Math.min(P.length-2,Math.floor(f));sx=L(P[i],P[i+1],eio(f-i))}}
  if(t>=R.max&&t<R.tom){{so=.55;sx=L(450,300,eio(seg(t,R.max,R.max+.5)));rx=L(320,360,eio(seg(t,R.max,R.max+.5)));ry=520}}
  if(t>=R.tom&&t<R.mg+.4){{so=.55*(1-seg(t,R.mg,R.mg+.4));sx=L(300,540,eio(seg(t,R.tom,R.tom+.4)));rx=L(360,620,eio(seg(t,R.tom,R.tom+.4)));ry=560}}
  if(t>=R.schaut-.1&&t<R.stopp){{so=.6*eo(seg(t,R.schaut-.1,R.schaut+.3))*(1-seg(t,R.stopp-.25,R.stopp));sx=300;sy=880;rx=300;ry=640}}
  $('spot').style.opacity=so;$('spot').style.background=`radial-gradient(ellipse ${{rx}}px ${{ry}}px at ${{sx}}px ${{sy}}px,rgba(0,0,0,0) 0%,rgba(0,0,0,.6) 100%)`;
  const ids=['k0','k1','max','k3','tom','du'];
  ids.forEach((id,idx)=>{{const duo=id==='max'||id==='tom';let p=LINE[id].slice();
    if(id==='max')p=mv(p,FRONT.max,eio(seg(t,R.max,R.max+.55)));
    if(id==='tom')p=mv(p,FRONT.tom,eio(seg(t,R.tom,R.tom+.55)));
    if(!duo)p=mv(p,SOFA[id],eio(seg(t,R.tom+.2,R.tom+.9)));
    let [x,y,s]=p;let look=Math.sin(t*1.7+idx)*.5,up=0,blink=0,rot=0,hy=0,hsx=1,hsy=1,op=1;const bob=Math.sin(t*4+idx*1.7)*3;
    if(t<R.app){{look=id==='du'?0:(x<540?.6:-.6);if(t>=2.9&&t<4.2){{look=0;up=0}}}}
    if(t>=R.app&&t<R.max)look=Math.sin(t*5+idx)*.8;
    if(id==='max'&&t>=R.max&&t<R.max+.6)[hy,hsx,hsy]=hop(t,R.max,.55,100);
    if(id==='tom'&&t>=R.tom&&t<R.tom+.6)[hy,hsx,hsy]=hop(t,R.tom,.55,100);
    if(duo&&t>=R.tom+.6)look=id==='max'?1:-1;
    if(duo&&((t>=R.augen&&t<R.tippen-.1)||(t>=R.stopp&&t<R.tomzeit+.1)))blink=1;
    if(!duo&&t>=R.tom+.9)look=x<540?.7:-.7;
    if(!duo&&t>=R.tippen&&t<R.tippen+.9){{look=0;[hy,hsx,hsy]=hop(t,R.tippen+idx*.06,.4,40)}}
    if(id==='du'&&t>=R.weisst&&t<R.flip){{look=.3;up=-1}}
    if(id==='du'&&t>=R.flip&&t<R.flip+.5)[hy,hsx,hsy]=hop(t,R.flip,.45,50);
    if(id==='max'&&t>=R.schaut-.05&&t<R.stopp){{look=-.2;up=1}}
    if(id==='du'&&t>=R.schaut&&t<R.stopp){{look=.2;up=-1;blink=.35}}
    if(!duo&&id!=='du'&&t>=R.schaut&&t<R.stopp)op=.6;
    if(id==='tom'&&t>=R.tomzeit&&t<R.aber)[hy,hsx,hsy]=hops(t,R.tomzeit+.05,R.maxzeit+1.2,.45,70);
    if(id==='k1'&&t>=R.tomzeit&&t<R.maxzeit+1)[hy,hsx,hsy]=hops(t,R.tomzeit+.1,R.maxzeit+1,.42,40);
    if(id==='max'&&t>=R.maxzeit&&t<R.aber){{hsy=L(1,.86,eo(seg(t,R.maxzeit,R.maxzeit+.3)));hsx=1/hsy;look=-1;up=-1}}
    if((id==='k0'||id==='k3')&&t>=R.maxzeit&&t<R.schick){{look=-1;up=-1}}
    if(id==='du'&&t>=R.recht&&t<R.aber)[hy,hsx,hsy]=hops(t,R.recht,R.aber,.42,55);
    if(id==='du'&&t>=R.aber&&t<R.schick){{look=.4;up=-1}}
    if(id==='max'&&t>=R.aber&&t<R.schick){{look=-.2;up=1;hsy=.9;hsx=1/.9;
      if(t>=R.los-.1){{rot=L(0,-10,eio(seg(t,R.los-.1,R.los+.3)));look=-1;up=0;blink=.5}}}}
    if(t>=R.schick)op=1-seg(t,R.schick,R.schick+.35);
    if(!blink&&Math.abs(((t+idx*.83)%3.1)-1.5)<.05)blink=1;
    fig(id,x,y+bob*(duo?0:1)+hy,s,{{sx:hsx,sy:hsy,look,up,rot,blink}});$(id).style.opacity=op;
    if(TIPS[id]){{const tp=$('tip_'+id),tt=tp.querySelector('.tt');const a=R.tippen+{{k0:0,k1:.36,k3:.24,du:.12}}[id];const u=back(seg(t,a,a+.32));
      let vis=t>=a&&t<R.aber;let txt=TIPS[id],col='#2a2622',fs='54px',ts=L(.3,1,u)*1.35;
      if(id==='du'){{if(t>=R.flip){{txt='Tom';col='#B3341F';ts*=1+.35*Math.sin(seg(t,R.flip,R.flip+.4)*Math.PI)}}else if(t>=R.weisst)ts*=1+.06*Math.sin(t*9);
        if(t>=R.schaut&&t<R.stopp)ts*=1.15;
        if(t>=R.punkte-.05){{txt='+2 Pkt.';fs='46px';col='#2a2622';ts*=1.25+.15*Math.sin(seg(t,R.punkte,R.punkte+.35)*Math.PI)}}}}
      if(t>=R.schaut&&t<R.stopp&&id!=='du')vis=vis&&true,tp.style.filter='brightness(.75)';else tp.style.filter='';
      if(id==='k1'&&t>=R.tomzeit&&t<R.aber){{txt='+2 Pkt.';fs='46px'}}
      tt.textContent=txt;tt.style.color=col;tt.style.fontSize=fs;tp.style.opacity=vis?1-seg(t,R.aber-.3,R.aber):0;tp.style.transform=`rotate(${{Math.sin(t*3+idx)*4}}deg) scale(${{ts}})`}}
  }});
  // Hook-Zettel sofort sichtbar
  {{const e=$('hook'),o=1-eio(seg(t,R.app-.25,R.app+.1));e.style.opacity=t<R.app+.1?1:0;const u=eo(seg(t,0,.25));
    e.style.transform=`translate(90px,${{L(200,230,u)-o*0+(1-o)*-700}}px) rotate(-1.2deg) scale(${{L(1.06,1,u)}})`}}
  {{const e=$('bf'),on=t>=R.freund&&t<R.schick;const u=back(seg(t,R.freund,R.freund+.3));e.style.opacity=on?1:0;
    const mx=L(450,300,eio(seg(t,R.max,R.max+.55)));e.style.transform=`translate(${{mx-125}}px,1060px) rotate(-4deg) scale(${{L(.3,1,u)}})`}}
  side('mg',t,R.mg,R.tippen,190,190,-1.2,1);
  // Stoppuhren
  [['cwM',90,7.40,R.stopp+.95,1.4],['cwT',570,10.02,R.tomzeit-.05,-1.8]].forEach(([id,x,v,te,r])=>{{const e=$(id),num=e.querySelector('.num');
    const on=t>=R.stopp-.25&&t<R.recht+.3;e.style.opacity=on?1-seg(t,R.recht,R.recht+.3):0;const u=back(seg(t,R.stopp-.25,R.stopp+.1));
    const cur=v*cl((t-R.stopp)/(te-R.stopp));num.textContent=fmt(t<R.stopp?0:cur);
    let sc=1;if(id==='cwT'&&t>=R.tomzeit)sc=1+.12*Math.sin(seg(t,R.tomzeit,R.tomzeit+.35)*Math.PI);
    if(id==='cwM'&&t>=R.maxzeit){{num.style.color='#B3341F';sc=1+.12*Math.sin(seg(t,R.maxzeit,R.maxzeit+.35)*Math.PI)}}else num.style.color='';
    if(id==='cwT'&&t>=R.tomzeit)num.style.color='#2a2622';
    e.style.transform=`translate(${{x}}px,${{L(-500,170,u)}}px) rotate(${{r}}deg) scale(${{sc}})`}});
  // Beste Freunde reißt
  ['tkL','tkR'].forEach((id,i)=>{{const e=$(id),sg=i?1:-1,on=t>=R.aber&&t<R.schick;const u=back(seg(t,R.aber,R.aber+.3)),tr=eo(seg(t,R.los,R.los+.5));
    e.style.opacity=on?1-seg(t,R.los+.5,R.schick):0;
    e.style.transform=`translate(${{(i?540:210)+sg*tr*90}}px,${{L(-300,300,u)+tr*120}}px) rotate(${{-1.6+sg*tr*14}}deg)`}});
  const lu=back(seg(t,R.schick,R.schick+.45));$('logo').style.opacity=t>=R.schick?1:0;$('logo').style.transform=`translate(${{L(1300,190,lu)}}px,170px) rotate(-2.4deg)`;
  const fu=eo(seg(t,R.schick+.6,R.schick+1));$('foot').style.opacity=t>=R.schick+.6?fu:0;$('foot').style.transform=`translateY(${{L(40,0,fu)}}px)`;
  $('sofa').style.opacity=t>=R.schick?1-seg(t,R.schick,R.schick+.35):1;
  const bursts=[R.tomzeit,R.punkte];document.querySelectorAll('.cf').forEach((c,i)=>{{const r1=(i*97%100)/100,r2=(i*61%100)/100,r3=(i*37%100)/100;
    const bb=bursts.find(a=>t>=a&&t<a+1.6);if(bb===undefined){{c.style.opacity=0;return}}const u=(t-bb)/1.6;c.style.opacity=1;
    c.style.transform=`translate(${{r1*1080+Math.sin(t*3+i)*30}}px,${{L(-60-r2*400,1750+r3*300,u)}}px) rotate(${{t*220*(r3-.5)+i*40}}deg)`}});
  $('stage').style.opacity=t>=35.7?L(1,0,seg(t,35.7,36)):1;
  caption(t);
}};
setT(0);
</script></body></html>"""

