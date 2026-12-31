
# ---------- Elemente Reel EN „Underdog“ ----------
def crown(i): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 8px 6px rgba(0,0,0,.35));font-size:110px;line-height:1">👑</div>'
def badge(i, txt, col=INK): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 6px 5px rgba(0,0,0,.3))"><div style="background:{PAPER};border:5px solid {col};border-radius:14px;padding:4px 16px;font:700 44px/1.2 Oswald;text-transform:uppercase;color:{col};white-space:nowrap">{txt}</div></div>'
def emo(i, e): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 6px 5px rgba(0,0,0,.3));font-size:96px;line-height:1">{e}</div>'
def block(i, n, w, h): return f'''<div class="piece" id="{i}" style="width:{w}px;height:{h}px"><div class="paper" style="height:100%;text-align:center;border-radius:6px 6px 0 0">
 <div style="font:700 {min(140, int(h*.72))}px/1.05 Oswald;color:{RED if n == 1 else INK};padding-top:8px">{n}</div></div></div>'''
WATCH = f'''<div class="piece" id="sw" style="width:440px;height:520px"><svg width="440" height="520" viewBox="0 0 440 520"><g filter="url(#cut)">
 <rect x="190" y="0" width="60" height="50" rx="8" fill="{PAPER}"/><rect x="170" y="40" width="100" height="26" rx="8" fill="{RED}"/>
 <circle cx="220" cy="300" r="210" fill="{PAPER}"/><circle cx="220" cy="300" r="180" fill="none" stroke="#d3ccbe" stroke-width="26"/>
 <circle id="swr" cx="220" cy="300" r="180" fill="none" stroke="{RED}" stroke-width="26" stroke-dasharray="1131" stroke-dashoffset="0" transform="rotate(-90 220 300)"/>
 <line id="swh" x1="220" y1="300" x2="220" y2="160" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><circle cx="220" cy="300" r="16" fill="{INK}"/></g>
 <text x="220" y="390" text-anchor="middle" style="font:700 90px Oswald;fill:{INK}">15 SEC</text></svg></div>'''
GAME = bon('gm', 640, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell</span><span>Round 4</span></div>
 <div class="sm" style="text-align:center;margin-top:12px;color:{RED}">Minigame</div>
 <div style="font:700 100px/1.2 Oswald;text-transform:uppercase;text-align:center">Emoji Movies</div>''')
PICKS = [('Emma', 'Jake'), ('Mia', 'Tyler'), ('Chris', 'Jake')]
SLIPS = ''.join(f'''<div class="piece" id="tp{k}" style="width:190px"><div class="paper" style="padding:10px 8px 14px;text-align:center"><div class="sm" style="font-size:16px">{a} picks</div>
 <div style="font:700 58px/1.2 Oswald;text-transform:uppercase;color:{RED if b == 'Tyler' else INK}">{b}</div></div>{D.teeth(190, 14)}</div>''' for k, (a, b) in enumerate(PICKS))
CHIPS = ''.join(f'<div class="piece chip" id="c{s}{k}" style="filter:none;width:200px;height:40px"><div style="width:200px;height:40px;border-radius:50%;background:{RED if s == "b" else MUTE};border:5px solid {PAPER};box-shadow:0 6px 0 rgba(0,0,0,.35)"></div></div>' for s in 'ab' for k in range(14))
LABELS = zet('la', 300, f'<div style="text-align:center;font:700 52px/1.15 Oswald;text-transform:uppercase">Winner</div>') + zet('lb', 380, f'<div style="text-align:center;font:700 52px/1.15 Oswald;text-transform:uppercase;color:{RED}">Only right<br>pick</div>')
CNT = f'<div class="piece" id="na" style="filter:none;font:700 120px/1 Oswald;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35)">5</div><div class="piece" id="nb" style="filter:none;font:700 120px/1 Oswald;color:{GOLD};text-shadow:0 6px 0 rgba(0,0,0,.35)">12</div>'
RULES = zet('rl', 820, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell App</span><span>How to play</span></div>
 <div style="font:700 84px/1.2 Oswald;text-transform:uppercase;margin:10px 0 6px">The rules</div>
 <div style="font:700 50px/1.2 Oswald;text-transform:uppercase;color:{MUTE};margin-bottom:14px">The bonus pool</div>
 <div style="font:500 36px/1.55 'IBM Plex Mono'"><span class="mk" id="mk1">Every round, 12 points go into the bonus pool.</span> Everyone who picked right shares them: the fewer who got it right, the more each one gets.
 <span class="mk" id="mk2">The duel winner gets 5 points.</span></div>''', '22px 40px 30px')
END2 = zet('end', 700, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">The new game</div>
 <div style="font:700 170px/1.1 Oswald;text-transform:uppercase">Du<span style="color:{RED}">ell</span></div>
 <div style="font:700 54px/1.2 Oswald;text-transform:uppercase">Two get drawn.<br>Everyone picks.</div>{D.barcode(13, 560, 56)}</div>''')
APP = f'''<div class="piece" id="app" style="filter:none;width:700px;display:flex;align-items:center;gap:24px;justify-content:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:130px;height:130px;border-radius:30px;box-shadow:0 12px 20px rgba(0,0,0,.4)">
 <div style="color:{PAPER};text-shadow:0 4px 0 rgba(0,0,0,.35)"><div style="font:700 70px/1.15 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:6px">Link in bio</div></div></div>'''
CONF = ''.join(f'<i class="cf" style="background:{c};width:{14+k%3*6}px;height:{8+k%2*6}px"></i>' for k, c in enumerate([PAPER, RED, SAND, PAPER, RED, GOLD] * 9))
EXTRA_CSS = f""".mk{{background-image:linear-gradient({GOLD},{GOLD});background-repeat:no-repeat;background-size:0% 100%;background-position:0 0;padding:0 4px}}
</style>"""
BODY_HTML = f"""<div class="safe"><div id="stage">
 {block('p2', 2, 250, 230)}{block('p1', 1, 280, 330)}{block('p3', 3, 250, 150)}
 {figure('jake', INK)}{figure('mia', RED)}{figure('emma', BROWN)}{figure('tyler', NAVY)}{figure('chris', SAND)}{crown('crn')}
 {badge('bj','3 wins')}{badge('bm','0 wins', RED)}{badge('be','1 win')}{stamp('last','Dead last',90)}
 {WATCH}{stamp('vs','VS',110)}{GAME}{SLIPS}{CHIPS}{LABELS}{CNT}{stamp('nope','Nope',130)}{RULES}{stamp('rst','From the rules',64)}
 {stamp('shot','1 shot',100)}{stamp('wrg','Wrong',80)}{emo('e1','🫵')}{emo('e2','😂')}{emo('e3','😂')}{END2}{APP}{CONF}
 <div id="dim"></div><div id="flash"></div></div>
 <div id="th">You can lose<br>every single round<br>and <b>still win</b></div>
 <div id="cap"></div>
</div><div id="grain"></div>
"""
SCENE_JS = r"""
const CAM=[[-1,540,760,1.25],[R.andthat-.1,540,760,1.2],[R.andthat+.5,540,430,1.5],[R.trick+.5,540,430,1.5],[R.you-.1,540,720,1.2],
 [R.and4-.15,540,720,1.2],[R.and4+.35,540,640,1.3],[R.every-.15,540,640,1.3],[R.every,540,720,1.2],
 [R.never-.3,540,720,1.2],[R.never+.3,640,800,1.35],[R.send-.15,640,800,1.35],[R.send,540,720,1.2]];
function cam(t){let k=0;CAM.forEach((c,i)=>{if(t>=c[0])k=i});const a=CAM[k],b=CAM[Math.min(k+1,CAM.length-1)];const u=b===a?1:eio(sg(t,a[0],b[0]));
  return [L(a[1],b[1],u),L(a[2],b[2],u),L(a[3],b[3],u)]}
function arc(t,a,d,x0,y0,x1,y1,h){const u=eio(sg(t,a,a+d));return [L(x0,x1,u),L(y0,y1,u)-Math.sin(u*Math.PI)*h,u]}
window.setT=function(t){t_=t;
  let wx=0,bl=0;CUTS.slice(1,-1).forEach(c=>{if(t>=c-.18&&t<c){const v=eio(sg(t,c-.18,c));wx=-v*240;bl=v*9}else if(t>=c&&t<c+.3){const v=1-eo(sg(t,c,c+.3));wx=v*240;bl=v*9}});
  const sh=shk(t,.02,8)+shk(t,R.still+.5,10)+shk(t,R.dead+.3,14)+shk(t,R.nope,14)+shk(t,R.twelve,10)+shk(t,R.rules,8)+shk(t,R.worse,14)+shk(t,R.wrong,12);
  const cm=cam(t);const st=$('stage');st.style.transformOrigin='0 0';st.style.transform=`translate(${540-cm[0]*cm[2]+sh+wx}px,${960+260-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;st.style.filter=bl>.5?`blur(${bl}px)`:'none';
  ['jake','mia','emma','tyler','chris'].forEach(f=>$(f).style.opacity=0);['bj','bm','be','crn'].forEach(f=>$(f).style.opacity=0);
  // 1 Podest: Jake oben mit 3 Siegen, Mia unten mit 0. Bei "still win" tauschen sie, bei "dead last" fällt Jake runter
  if(t<CUTS[1]){pc('p2',-1,CUTS[1],170,920,0,{instant:true,from:'none',z:5});pc('p1',-1,CUTS[1],400,820,0,{instant:true,from:'none',z:5});pc('p3',-1,CUTS[1],660,1000,0,{instant:true,from:'none',z:5});
    // Jake
    let jx=540,jy=820,jo={look:1,up:1};
    if(t<R.still){[jo.hy,jo.sx,jo.sy]=hop(t,-.1,.4,70)}
    if(t>=R.still){const a=arc(t,R.still,.7,540,820,785,1000,120);jx=a[0];jy=a[1];jo={look:-1,up:0}}
    if(t>=R.dead){const u=eo(sg(t,R.dead,R.dead+.5));jx=L(785,905,u);jy=L(1000,1150,u*u);jo.rot=L(0,22,u);jo.blink=.5}
    fig('jake',jx,jy,.9,jo);pc('bj',-1,CUTS[1],jx-90,jy-387-90,-3,{instant:true,from:'none',z:9});
    // Mia
    let mx=785,my=1000,mo={look:-1,up:0,blink:t>=R.lose&&t<R.still?.35:0};
    if(t>=R.still){const a=arc(t,R.still,.7,785,1000,540,820,160);mx=a[0];my=a[1];mo={look:1,up:1};if(a[2]>=1){const h=hop(t,R.win+.2,.4,50);mo.hy=h[0];mo.sx=h[1];mo.sy=h[2]}}
    fig('mia',mx,my,.9,mo);const bmu=t>=R.lose&&t<R.still?1+.15*Math.sin(sg(t,R.lose,R.lose+.4)*Math.PI):1;
    pc('bm',-1,CUTS[1],mx-90,my-387-90+(mo.hy||0),3,{instant:true,from:'none',z:9,sc:bmu});
    if(t>=R.win){const u=back(sg(t,R.win,R.win+.45));pc('crn',R.win,CUTS[1],mx-55,L(200,my-387-200,u)+(mo.hy||0),-8,{instant:true,from:'none',z:10})}
    // Emma
    fig('emma',285,920,.9,{look:1,up:0});pc('be',-1,CUTS[1],285-80,920-387-90,2,{instant:true,from:'none',z:9});
    pc('last',R.dead+.35,CUTS[1],10,205,-6,{pop:1.6,z:10,d:.35,sc:.85})}
  else{['p1','p2','p3','last'].forEach(i=>$(i).style.opacity=0)}
  if(t>=R.still+.6&&t<R.still+2.6)confetti(t,R.still+.6,540,500,700);
  // 2 Stoppuhr
  if(pc('sw',CUTS[1],CUTS[2],320,280,0,{pop:.5,z:9})){const u=sg(t,R.fifteen,CUTS[2]);$('swr').setAttribute('stroke-dashoffset',1131*u);const a=u*Math.PI*2;
    $('swh').setAttribute('x2',220+Math.sin(a)*140);$('swh').setAttribute('y2',300-Math.cos(a)*140)}
  // 3 Zwei werden gezogen, alle anderen tippen
  if(t>=CUTS[2]&&t<CUTS[3]){const pull=eio(sg(t,R.two,R.two+.6));
    const row=[['emma',170],['jake',355],['mia',540],['tyler',725],['chris',910]];
    const tgt={emma:[300,600,.55],mia:[540,600,.55],chris:[780,600,.55],jake:[330,1185,.9],tyler:[750,1185,.9]};
    row.forEach((r,k)=>{const a=CUTS[2]+k*.08;if(t<a)return;const g=tgt[r[0]];const o={look:r[0]==='jake'?1:(r[0]==='tyler'?-1:0),up:0};
      const h=hop(t,a,.3,30);o.hy=h[0];o.sx=h[1];o.sy=h[2];
      if(['emma','mia','chris'].includes(r[0])&&t>=R.everyone){const k2=['emma','mia','chris'].indexOf(r[0]);const h2=hop(t,R.everyone-.1+k2*.17,.35,40);o.hy=h2[0];o.up=1}
      const dimmed=t>=R.andthat&&r[0]!=='mia';const gone=t>=R.andthat&&['jake','tyler'].includes(r[0]);if(gone&&t>=R.andthat+.35)return;fig(r[0],L(r[1],g[0],pull),L(1100,g[1],pull),L(.7,g[2],pull),Object.assign(o,{op:gone?L(.4,0,sg(t,R.andthat,R.andthat+.35)):(dimmed?.4:1),z:['jake','tyler'].includes(r[0])?8:6}))});
    pc('vs',R.two+.5,R.andthat+.3,455,960,-5,{pop:1.6,z:9,d:.35,out:true});
    pc('gm',R.minigame-.15,R.everyone-.1,220,70,-1,{from:-900,z:9,out:'up'});
    [[300,'emma'],[540,'mia'],[780,'chris']].forEach((p,k)=>{const on=pc('tp'+k,R.everyone-.1+k*.17,CUTS[3],p[0]-95,185,[-4,3,-3][k],{from:-600,z:9});
      if(on&&t>=R.andthat&&k!==1)$('tp'+k).style.opacity=L(1,.35,sg(t,R.andthat,R.andthat+.3))})}
  else{['vs','gm','tp0','tp1','tp2'].forEach(i=>$(i).style.opacity=0)}
  // 4 Punkte-Stapel
  if(t>=CUTS[3]&&t<CUTS[4]){pc('la',CUTS[3],CUTS[4],150,945,-1,{from:600,z:8});pc('lb',CUTS[3]+.1,CUTS[4],590,945,1,{from:600,z:8});
    let na=0;if(t<R.nope){na=Math.floor(14*eo(sg(t,R.cleans-.1,R.cleans+.6)))}else if(t<R.five){na=0}else na=Math.min(5,Math.floor((t-R.five+.05)/.12)+1);
    const nb=t<R.twelve-.2?0:Math.min(12,Math.floor((t-R.twelve+.2)/.07)+1);
    for(let k=0;k<14;k++){const ea=$('ca'+k),eb=$('cb'+k);
      if(t>=R.nope&&t<R.nope+.7&&k<14){const u=sg(t,R.nope,R.nope+.7);ea.style.opacity=1-u;ea.style.zIndex=7;ea.style.transform=`translate(${200+(k%2?1:-1)*u*(80+k*12)}px,${900-k*36+u*u*500}px) rotate(${(k%2?1:-1)*u*70}deg)`}
      else{ea.style.opacity=k<na?1:0;ea.style.zIndex=7;ea.style.transform=`translate(200px,${900-k*36}px)`}
      eb.style.opacity=k<nb?1:0;eb.style.zIndex=7;eb.style.transform=`translate(680px,${900-k*36}px)`}
    if(t>=R.five){$('na').textContent=na;pc('na',R.five,CUTS[4],265,900-na*36-150,0,{instant:true,from:'none',z:9})}else $('na').style.opacity=0;
    if(t>=R.twelve-.2){$('nb').textContent=nb;pc('nb',R.twelve-.2,CUTS[4],715,900-nb*36-150,0,{instant:true,from:'none',z:9})}else $('nb').style.opacity=0}
  else{['la','lb','na','nb'].forEach(i=>$(i).style.opacity=0);for(let k=0;k<14;k++){$('ca'+k).style.opacity=0;$('cb'+k).style.opacity=0}}
  pc('nope',R.nope,R.five-.1,280,330,-10,{pop:1.8,z:10,d:.35,out:true});
  if(t>=R.twelve+.6&&t<R.twelve+2.6)confetti(t,R.twelve+.6,780,500,650);
  // 5 Regeln und "it gets worse"
  if(pc('rl',CUTS[4],CUTS[5],130,230,-1,{from:-1100,z:8})){$('mk1').style.backgroundSize=100*eo(sg(t,R.not_+.2,R.not_+.95))+'% 100%';$('mk2').style.backgroundSize=100*eo(sg(t,R.not_+.85,R.not_+1.6))+'% 100%'}
  pc('rst',R.rules-.05,CUTS[5],250,905,-5,{pop:1.7,z:9,d:.35});
  if(t>=R.and4-.05&&t<CUTS[5]){$('dim').style.opacity=.55*sg(t,R.and4-.05,R.and4+.2);$('flash').style.opacity=.3*(1-sg(t,R.worse,R.worse+.5))}else{$('flash').style.opacity=0;if(!(t>=CUTS[1]&&t<CUTS[2]))$('dim').style.opacity=0}
  // 6 Spieleabend: einer tippt falsch, alle lachen
  if(t>=CUTS[5]&&t<CUTS[6]){const F=[['mia',200],['emma',420],['chris',640],['jake',860]];
    F.forEach((f,k)=>{const a=CUTS[5]+k*.12;if(t<a)return;const o={look:0,up:0};const h=hop(t,a,.3,30);o.hy=h[0];o.sx=h[1];o.sy=h[2];
      if(t>=R.never&&f[0]!=='chris'){o.look=f[1]<640?1:-1;const h2=hop(t,R.never+k*.1,.3,40);o.hy=h2[0]}
      if(f[0]==='chris'&&t>=R.wrong){o.blink=.6;o.rot=Math.sin(t*16)*3-4}
      fig(f[0],f[1],1150,.8,o)});
    pc('shot',R.one-.1,CUTS[6],350,240,-4,{pop:1.7,z:9,d:.35});
    pc('wrg',R.wrong-.05,CUTS[6],525,600,-8,{pop:1.8,z:10,d:.35});
    pc('e1',R.never-.05,CUTS[6],465,470,10,{pop:.3,z:10,d:.35});pc('e2',R.never+.15,CUTS[6],130,520,-10,{pop:.3,z:10,d:.35});pc('e3',R.never+.3,CUTS[6],800,520,10,{pop:.3,z:10,d:.35})}
  else['shot','wrg','e1','e2','e3'].forEach(i=>$(i).style.opacity=0);
  // 7 Ende
  pc('end',CUTS[6]+.02,R.END+1,190,170,-1,{from:-1100,z:10});
  pc('app',R.group,R.END+1,190,880,0,{pop:.5,z:10});
  if(t>=R.exposed)confetti(t,R.exposed,540,480,850);else if(!(t>=R.still+.6&&t<R.still+2.6)&&!(t>=R.twelve+.6&&t<R.twelve+2.6))confetti(t,-9,0,0,0);
  $('th').style.opacity=t<3.85?1:Math.max(0,1-(t-3.85)/.25);$('th').style.transform=`scale(${t<.25?L(1.25,1,eo(sg(t,0,.25))):1})`;$('cap').style.visibility=t<4.05?'hidden':'visible';caption(t);
};
setT(0);
</script></body></html>"""
