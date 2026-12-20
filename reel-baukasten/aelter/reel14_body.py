# Baukasten-Reel: Hook (0 bis 4,5 s) | fester Mittelteil "So geht's in 15 Sekunden" (4,5 bis 30,4 s) | Schluss (ab 30,4 s)
random.seed(5)
conf = ''.join(f'<i class="cf" style="background:{random.choice([PAPER,PAPER,RED,SAND])};width:{random.randint(14,26)}px;height:{random.randint(8,14)}px"></i>' for _ in range(56))
import json as _json
FIGS = [('k0', SAND, None, 1), ('k1', MUTE, None, 1), ('max', NAVY, 'Max', None), ('k3', BROWN, None, 1), ('tom', INK, 'Tom', None), ('du', RED, 'Du', 1)]
MS, MO, ES, EO = 4.5, 4.4, 30.4, 26.28   # Mittelteil-Start, Versatz Mittelteil-Take, Schluss-Start, Versatz Schluss-Take
_J = _json.load(open('/home/claude/work/reel14/words.json'))
WORDS = [(w['text'], w['start']) for w in _J['hookend'] if w['start'] < 4.3]
WORDS += [(w['text'], w['start'] + MO) for w in _J['main']]
WORDS += [(w['text'], w['start'] + EO) for w in _J['hookend'] if w['start'] >= 4.3]
GROUPS = [5,5,4, 5,7,6,7,4,5,6,5,6,5,5,3,4, 2,5,6,4,6]
assert sum(GROUPS) == len(WORDS), (sum(GROUPS), len(WORDS))
HL = {"Spiel","tippt.","15","zwei","25","Allgemeinwissen,","Skills","IQ.","entscheidende","tippen,","Showdown","Fanlagern.","Punkte.","getippt","heimlich"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = (CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else 37.8
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
m = {w['text']: w['start'] + MO for w in reversed(_J['main'])}  # erstes Vorkommen
e = {w['text']: w['start'] + EO for w in _J['hookend'] if w['start'] >= 4.3}
R = {'MS': MS, 'ES': ES, 'so': MO + .16, 'n15': m['15'], 'die': m['Die'], 'lost': m['lost'], 'gegen': m['gegeneinander'], 'rennen': m['Rennen.'],
     'eins': m['eins'], 'allg': m['Allgemeinwissen,'], 'skills': m['Skills'], 'iq': m['IQ.'], 'aber': m['Aber'], 'ent': m['entscheidende'],
     'alle': m['Alle'], 'tippen': m['tippen,'], 'so2': MO + 19.44, 'show': m['Showdown'], 'fan': m['Fanlagern.'], 'gewinnt': m['Gewinnt'], 'punkte': m['Punkte.'],
     'nur': e['Nur'], 'sieht': e['sieht,'], 'getippt': e['getippt'], 'hast': e['hast.'], 'schick': e['Schick']}
RJSON = _json.dumps(R)
SLOT = ['Wellenlänge', 'Takt halten', 'Emoji-Kino', 'Zahlen merken', 'Höher oder tiefer', 'Starr-Duell', 'Zeitstrahl', 'Schnapp!', '10 Sekunden blind', 'Buchstabensalat', 'Hauptstädte', 'Wissensfrage']
def tipp(w, inner, pad='18px 22px 22px'):
    return f'<div class="paper" style="padding:{pad}">{inner}</div>{D.teeth(w,16)}'
def banner(bid, txt):
    return f'<div class="piece" id="{bid}" style="width:400px">{zet(400, f"<div style=\"text-align:center;font:700 58px/1 Oswald;text-transform:uppercase\">{txt}</div>", pad="14px 10px 16px")}</div>'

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
 {banner('bnM','Team Max')}{banner('bnT','Team Tom')}
 <div class="piece" id="hook" style="width:900px">{zet(900, '<div style="font:700 112px/1.02 Oswald;text-transform:uppercase;text-align:center">Fang <span class="red">nie</span><br>dieses Spiel an.</div>', pad='34px 30px 34px')}</div>
 <div class="piece" id="timer" style="width:420px"><div class="paper" style="padding:20px 26px 30px;text-align:center"><div class="sm">So geht's</div><div id="tnum" style="font:700 170px/1 Oswald;margin-top:6px">0:15</div></div>{D.edge(420,'bottom')}</div>
 <div class="piece" id="mg" style="width:700px">{tipp(700, '<div class=sm id=mgl>Minigame</div><div id=mgt style="font:700 84px/1.02 Oswald;text-transform:uppercase;margin-top:8px">&nbsp;</div>')}</div>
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
function fig(id,x,yb,s,o){{const el=$(id);
  el.style.transform=`translate(${{x-130}}px,${{yb-430}}px) rotate(${{o.rot||0}}deg) scale(${{s*(o.sx||1)}},${{s*(o.sy||1)}})`;
  el.querySelector('.pup').style.transform=`translate(${{(o.look||0)*9}}px,${{(o.up||0)*-4}}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${{1-(o.blink||0)*.92}})`}}
const mv=(a,b,u)=>[L(a[0],b[0],u),L(a[1],b[1],u),L(a[2],b[2],u)];
const R={RJSON};
const SLOT={_json.dumps(SLOT, ensure_ascii=False)};
const LINE={{k0:[110,1250,.66],du:[280,1250,.66],max:[450,1250,.66],k3:[630,1250,.66],tom:[800,1250,.66],k1:[970,1250,.66]}};
const FRONT={{max:[300,1250,1.15],tom:[780,1250,1.15]}};
const SOFA={{k0:[100,725,.62],du:[310,712,.62],k3:[770,712,.62],k1:[980,725,.62]}};
const CAMP={{k0:[90,1250,.6],max:[275,1250,1.0],k3:[468,1250,.6],du:[620,1250,.6],tom:[812,1250,1.0],k1:[992,1250,.6]}};
const TIPS={{k0:'Max',k1:'Tom',k3:'Max',du:'Tom'}};
const CAP={CAPJSON};
let ck=-1;
function caption(t){{const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$('cap');
  if(k!==ck){{ck=k;el.innerHTML=k<0?'':CAP[k].w.map(w=>`<span class="${{w[2]?'hl':''}}">${{w[0]}}</span>`).join(' ')}}
  if(k<0)return;el.querySelectorAll('span').forEach((s,i)=>{{const a=CAP[k].w[i][1]-.04,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${{u<1?L(1.35,1,eo(u)):1}})`}})}}
function shakeAt(t,a,amp){{const u=seg(t,a,a+.28);return u>0&&u<1?Math.sin(u*38)*amp*(1-u):0}}
window.setT=function(t){{
  const sh=shakeAt(t,R.ent,10)+shakeAt(t,R.gewinnt,12)+shakeAt(t,R.hast,16);
  $('stage').style.transform=`translate(${{sh}}px,${{sh*.4}}px)`;
  // Abdunkeln immer über das ganze Bild
  let so=0,sx=540,sy=1050,rx=320,ry=460;
  if(t>=R.lost-.1&&t<R.gegen){{so=.55*eo(seg(t,R.lost-.1,R.lost+.2));const u=eio(seg(t,R.lost,R.gegen-.15)),P=[110,970,280,800,450];const f=u*(P.length-1),i=Math.min(P.length-2,Math.floor(f));sx=L(P[i],P[i+1],eio(f-i))}}
  if(t>=R.gegen&&t<R.rennen+.5){{so=.55*(1-seg(t,R.rennen,R.rennen+.5));sx=540;rx=L(320,640,eio(seg(t,R.gegen,R.gegen+.4)));ry=560}}
  if(t>=R.nur&&t<R.schick){{so=.5*eo(seg(t,R.nur,R.nur+.3))*(1-seg(t,R.schick-.3,R.schick));sx=450;sy=1050;rx=420;ry=480}}
  $('spot').style.opacity=so;$('spot').style.background=`radial-gradient(ellipse ${{rx}}px ${{ry}}px at ${{sx}}px ${{sy}}px,rgba(0,0,0,0) 0%,rgba(0,0,0,.6) 100%)`;
  const camp=eio(seg(t,R.so2,R.so2+.8));
  ['k0','k1','max','k3','tom','du'].forEach((id,idx)=>{{const duo=id==='max'||id==='tom';let p=LINE[id].slice();
    if(duo)p=mv(p,FRONT[id],eio(seg(t,R.gegen,R.gegen+.55)));else p=mv(p,SOFA[id],eio(seg(t,R.rennen-.2,R.rennen+.5)));
    p=mv(p,CAMP[id],camp);
    let [x,y,s]=p;let look=Math.sin(t*1.7+idx)*.5,up=0,blink=0,rot=0,hy=0,hsx=1,hsy=1,op=1;const bob=Math.sin(t*4+idx*1.7)*3;
    if(t<R.MS){{look=x<540?.5:-.5;if(t>=2.8)look=0}}
    if(t>=R.lost&&t<R.gegen)look=Math.sin(t*5+idx)*.8;
    if(duo&&t>=R.gegen&&t<R.gegen+.6)[hy,hsx,hsy]=hop(t,R.gegen+(id==='tom'?.08:0),.55,100);
    if(duo&&t>=R.gegen+.6&&t<R.so2)look=id==='max'?1:-1;
    if(duo&&t>=R.allg&&t<R.aber){{up=1;look=id==='max'?.5:-.5}}
    if(!duo&&t>=R.rennen+.5&&t<R.so2)look=x<540?.7:-.7;
    if(!duo&&t>=R.ent&&t<R.ent+.6)[hy,hsx,hsy]=hop(t,R.ent+idx*.05,.45,45);
    if(!duo&&t>=R.tippen-.1&&t<R.tippen+.8){{look=0;[hy,hsx,hsy]=hop(t,R.tippen+idx*.06,.4,40)}}
    if(t>=R.so2&&t<R.gewinnt){{look=(id==='k0'||id==='k3'||id==='max')?(id==='max'?1:(id==='k0'?1:-1)):(id==='tom'?-1:(id==='du'?1:-1));
      if(!duo)[hy,hsx,hsy]=hops(t,R.show+idx*.07,R.gewinnt,.4,38)}}
    if((id==='tom'||id==='du'||id==='k1')&&t>=R.gewinnt&&t<R.nur)[hy,hsx,hsy]=hops(t,R.gewinnt+(id==='tom'?0:.1+idx*.04),R.nur,.42,id==='tom'?80:55);
    if((id==='max'||id==='k0'||id==='k3')&&t>=R.gewinnt&&t<R.nur){{look=id==='k0'?1:-1;up=-1;if(id==='max'){{hsy=L(1,.86,eo(seg(t,R.gewinnt,R.gewinnt+.3)));hsx=1/hsy}}}}
    if(t>=R.nur&&t<R.schick){{op=(id==='max'||id==='du')?1:L(1,.45,seg(t,R.nur,R.nur+.3));
      if(id==='max'){{look=1;up=0;if(t>=R.sieht){{hsy=.92;hsx=1/.92}}if(t>=R.hast-.1){{rot=L(0,-10,eio(seg(t,R.hast-.1,R.hast+.3)));look=-1;blink=.5}}}}
      if(id==='du'){{look=t<R.sieht?-.3:(t<R.getippt?-1:.6);up=t>=R.getippt?-1:0}}}}
    if(t>=R.schick)op=1-seg(t,R.schick,R.schick+.35);
    if(!blink&&Math.abs(((t+idx*.83)%3.1)-1.5)<.05)blink=1;
    fig(id,x,y+bob*(duo?0:1)+hy,s,{{sx:hsx,sy:hsy,look,up,rot,blink}});$(id).style.opacity=op;
    if(TIPS[id]){{const tp=$('tip_'+id),tt=tp.querySelector('.tt');const a=R.tippen+{{k0:0,du:.12,k3:.24,k1:.36}}[id];const u=back(seg(t,a,a+.32));
      let vis=t>=a&&t<R.schick;let txt=TIPS[id],col='#2a2622',fs='54px',ts=L(.3,1,u)*1.5,o=1;
      if(t>=R.punkte-.05&&t<R.sieht&&(id==='du'||id==='k1')){{txt='+2 Pkt.';fs='46px';ts*=1.15+.15*Math.sin(seg(t,R.punkte,R.punkte+.35)*Math.PI)}}
      if(id==='du'&&t>=R.sieht){{col='#B3341F';ts*=1.3+.25*Math.sin(seg(t,R.sieht,R.sieht+.4)*Math.PI)}}
      if(id!=='du'&&t>=R.nur)o=1-seg(t,R.nur,R.nur+.3);
      tt.textContent=txt;tt.style.color=col;tt.style.fontSize=fs;tp.style.opacity=vis?o*(1-seg(t,R.schick-.3,R.schick)):0;tp.style.transform=`rotate(${{Math.sin(t*3+idx)*4}}deg) scale(${{ts}})`}}
  }});
  $('sofa').style.opacity=1-seg(t,R.so2,R.so2+.5);
  {{const el=$('hook');el.style.opacity=t<R.MS?1:0;const u=eo(seg(t,0,.25)),o=eio(seg(t,R.MS-.35,R.MS));
    el.style.transform=`translate(90px,${{L(200,230,u)-o*700}}px) rotate(-1.2deg) scale(${{L(1.06,1,u)}})`}}
  // Timer: zeigt 15 s, läuft über die ganze Erklärung
  {{const el=$('timer'),n=$('tnum');const on=t>=R.so-.05&&t<R.nur+.3;el.style.opacity=on?1-seg(t,R.nur,R.nur+.3):0;const u=back(seg(t,R.so-.05,R.so+.3));
    const p=seg(t,R.die,R.punkte),sec=Math.ceil(15*(1-p)-1e-6);n.textContent='0:'+String(sec).padStart(2,'0');n.style.color=sec===0?'#B3341F':'#2a2622';
    let sc=1;if(t>=R.n15&&t<R.n15+.4)sc=1+.12*Math.sin(seg(t,R.n15,R.n15+.4)*Math.PI);if(t>=R.punkte)sc=1+.15*Math.sin(seg(t,R.punkte,R.punkte+.4)*Math.PI);
    el.style.transform=`translate(330px,${{L(-500,70,u)}}px) rotate(1.4deg) scale(${{sc}})`}}
  // Minigame-Karte
  {{const el=$('mg'),on=t>=R.eins-.1&&t<R.aber+.2;const u=back(seg(t,R.eins-.1,R.eins+.25)),o=eio(seg(t,R.aber-.1,R.aber+.2));el.style.opacity=on?1:0;
    let lab='Eins von 25',txt=SLOT[Math.floor((t-R.eins)*9)%SLOT.length]||SLOT[0],ch=-1;
    if(t>=R.allg-.05){{lab='Allgemeinwissen';txt='Hauptstädte';ch=R.allg}}if(t>=R.skills-.05){{lab='Skills';txt='10 Sekunden blind';ch=R.skills}}if(t>=R.iq-.05){{lab='IQ';txt='Zahlen merken';ch=R.iq}}
    $('mgl').textContent=lab;$('mgt').textContent=txt;const b=ch>0?1+.08*Math.sin(seg(t,ch-.05,ch+.25)*Math.PI):1;
    el.style.transform=`translate(${{L(-1200,190,u)+o*1300}}px,320px) rotate(-1.2deg) scale(${{b}})`}}
  [['bnM',60,-1.8],['bnT',620,1.4]].forEach(([id,x,r],i)=>{{const el=$(id),a=R.show+i*.15,on=t>=a&&t<R.nur+.3;const u=back(seg(t,a,a+.3));el.style.opacity=on?1-seg(t,R.nur,R.nur+.3):0;
    el.style.transform=`translate(${{x}}px,${{L(-400,600,u)}}px) rotate(${{r}}deg)`}});
  ['tkL','tkR'].forEach((id,i)=>{{const el=$(id),sg=i?1:-1,on=t>=R.getippt&&t<R.schick;const u=back(seg(t,R.getippt,R.getippt+.3)),tr=eo(seg(t,R.hast,R.hast+.5));
    el.style.opacity=on?1-seg(t,R.hast+.5,R.schick):0;el.style.transform=`translate(${{(i?540:210)+sg*tr*90}}px,${{L(-300,280,u)+tr*120}}px) rotate(${{-1.6+sg*tr*14}}deg)`}});
  const lu=back(seg(t,R.schick,R.schick+.45));$('logo').style.opacity=t>=R.schick?1:0;$('logo').style.transform=`translate(${{L(1300,190,lu)}}px,170px) rotate(-2.4deg)`;
  const fu=eo(seg(t,R.schick+.6,R.schick+1));$('foot').style.opacity=t>=R.schick+.6?fu:0;$('foot').style.transform=`translateY(${{L(40,0,fu)}}px)`;
  const bursts=[R.punkte];document.querySelectorAll('.cf').forEach((c,i)=>{{const r1=(i*97%100)/100,r2=(i*61%100)/100,r3=(i*37%100)/100;
    const bb=bursts.find(a=>t>=a&&t<a+1.6);if(bb===undefined){{c.style.opacity=0;return}}const u=(t-bb)/1.6;c.style.opacity=1;
    c.style.transform=`translate(${{r1*1080+Math.sin(t*3+i)*30}}px,${{L(-60-r2*400,1750+r3*300,u)}}px) rotate(${{t*220*(r3-.5)+i*40}}deg)`}});
  $('stage').style.opacity=t>=37.7?L(1,0,seg(t,37.7,38)):1;
  caption(t);
}};
setT(0);
</script></body></html>"""

