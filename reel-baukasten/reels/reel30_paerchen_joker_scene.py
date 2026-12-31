
# ---------- Elemente Reel 30 „Pärchen-Joker“ ----------
def tag(n): return f'<div class="piece" id="t_{n.lower()}" style="filter:drop-shadow(3px 5px 4px rgba(0,0,0,.3));transform-origin:0 0"><div style="background:{PAPER};border-radius:10px;padding:2px 16px;font:700 40px/1.2 Oswald;text-transform:uppercase;color:{INK};white-space:nowrap">{n}</div></div>'
def crown(i): return f'<div class="piece" id="{i}" style="filter:drop-shadow(4px 8px 6px rgba(0,0,0,.35));font-size:100px;line-height:1">👑</div>'
HEART_D = 'M80,140 C20,100 0,70 0,42 C0,16 20,0 42,0 C60,0 72,10 80,24 C88,10 100,0 118,0 C140,0 160,16 160,42 C160,70 140,100 80,140 Z'
def heart_half(i, side, w=160):
    cp = 'polygon(0 0,52% 0,44% 30%,56% 55%,46% 100%,0 100%)' if side == 'l' else 'polygon(52% 0,100% 0,100% 100%,46% 100%,56% 55%,44% 30%)'
    return f'<div class="piece" id="{i}" style="width:{w}px;height:{int(w*.88)}px;clip-path:{cp}"><svg width="{w}" height="{int(w*.88)}" viewBox="0 0 160 140"><path d="{HEART_D}" fill="{RED}" stroke="{PAPER}" stroke-width="8" filter="url(#cut)"/></svg></div>'
def heart(i, w): return f'<div class="piece" id="{i}" style="width:{w}px;height:{int(w*.88)}px"><svg width="{w}" height="{int(w*.88)}" viewBox="0 0 160 140"><path d="{HEART_D}" fill="{RED}" stroke="{PAPER}" stroke-width="8" filter="url(#cut)"/></svg></div>'
SLIP = f'''<div class="piece" id="slip" style="width:230px"><div class="paper" style="padding:12px 10px 16px;text-align:center"><div class="sm" style="font-size:18px">Lea tippt</div>
 <div id="slipn" style="font:700 74px/1.2 Oswald;text-transform:uppercase;color:{RED}">Tom</div></div>{D.teeth(230, 14)}</div>'''
JOKER = f'''<div class="piece" id="jk" style="width:170px"><div style="background:{RED};border:7px solid {PAPER};border-radius:18px;padding:14px 6px 16px;text-align:center;color:{PAPER};box-shadow:0 10px 18px rgba(0,0,0,.35)">
 <div style="font:700 34px/1.1 Oswald;letter-spacing:.08em">JOKER</div><div style="font:700 96px/1 Oswald">x2</div></div></div>'''
TABLE = f'<div class="piece" id="tbl" style="width:880px;height:80px"><div class="paper" style="height:100%;border-radius:12px;background:#d8cdb8"></div></div>'
SCORE = zet('sb', 520, f'''<div style="text-align:center"><div class="sm" style="font-size:26px">Pärchenabend</div><div style="font:700 110px/1.15 Oswald;text-transform:uppercase">Punkte</div>
 <div style="font:700 80px/1.1 'IBM Plex Mono'">0 : 0</div></div>''')
WATCH = f'''<div class="piece" id="sw" style="width:440px;height:520px"><svg width="440" height="520" viewBox="0 0 440 520"><g filter="url(#cut)">
 <rect x="190" y="0" width="60" height="50" rx="8" fill="{PAPER}"/><rect x="170" y="40" width="100" height="26" rx="8" fill="{RED}"/>
 <circle cx="220" cy="300" r="210" fill="{PAPER}"/><circle cx="220" cy="300" r="180" fill="none" stroke="#d3ccbe" stroke-width="26"/>
 <circle id="swr" cx="220" cy="300" r="180" fill="none" stroke="{RED}" stroke-width="26" stroke-dasharray="1131" stroke-dashoffset="0" transform="rotate(-90 220 300)"/>
 <line id="swh" x1="220" y1="300" x2="220" y2="160" stroke="{INK}" stroke-width="14" stroke-linecap="round"/><circle cx="220" cy="300" r="16" fill="{INK}"/></g>
 <text x="220" y="390" text-anchor="middle" style="font:700 84px Oswald;fill:{INK}">10 SEK.</text></svg></div>'''
GAME = bon('gm', 640, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell</span><span>Runde 4</span></div>
 <div class="sm" style="text-align:center;margin-top:12px;color:{RED}">Minigame</div>
 <div style="font:700 100px/1.2 Oswald;text-transform:uppercase;text-align:center">Emoji-Kino</div>''')
PICKS = [('Mia', 'Ben'), ('Lea', 'Tom'), ('Jan', 'Ben')]
SLIPS = ''.join(f'''<div class="piece" id="tp{k}" style="width:190px"><div class="paper" style="padding:10px 8px 14px;text-align:center"><div class="sm" style="font-size:16px">{a} tippt</div>
 <div style="font:700 58px/1.2 Oswald;text-transform:uppercase;color:{RED if b == 'Tom' else INK}">{b}</div></div>{D.teeth(190, 14)}</div>''' for k, (a, b) in enumerate(PICKS))
P24 = f'<div class="piece" id="p24" style="filter:none;font:700 230px/1 Oswald;color:{GOLD};text-shadow:0 10px 0 rgba(0,0,0,.35)">+24</div>'
CLOUD = f'''<div class="piece" id="cld" style="width:260px;height:230px"><svg width="260" height="230" viewBox="0 0 260 230"><g filter="url(#cut)">
 <path d="M50,120 a45,45 0 0,1 30,-75 a60,60 0 0,1 110,10 a40,40 0 0,1 30,65 Z" fill="#8f877b"/></g>
 <g id="rain" stroke="#bfb7aa" stroke-width="7" stroke-linecap="round"><line x1="80" y1="140" x2="70" y2="175"/><line x1="130" y1="140" x2="120" y2="175"/><line x1="180" y1="140" x2="170" y2="175"/>
 <line x1="105" y1="185" x2="95" y2="220"/><line x1="155" y1="185" x2="145" y2="220"/></g></svg></div>'''
END2 = zet('end', 700, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">Das neue Spiel</div>
 <div style="font:700 170px/1.1 Oswald;text-transform:uppercase">Du<span style="color:{RED}">ell</span></div>
 <div style="font:700 56px/1.2 Oswald;text-transform:uppercase">Zwei treten an.<br>Alle tippen.</div>{D.barcode(13, 560, 56)}</div>''')
APP = f'''<div class="piece" id="app" style="filter:none;width:700px;display:flex;align-items:center;gap:24px;justify-content:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:130px;height:130px;border-radius:30px;box-shadow:0 12px 20px rgba(0,0,0,.4)">
 <div style="color:{PAPER};text-shadow:0 4px 0 rgba(0,0,0,.35)"><div style="font:700 70px/1.15 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:6px">Link in der Bio</div></div></div>'''
CONF = ''.join(f'<i class="cf" style="background:{c};width:{14+k%3*6}px;height:{8+k%2*6}px"></i>' for k, c in enumerate([PAPER, RED, SAND, PAPER, RED, GOLD] * 9))
EXTRA_CSS = f"""#th{{position:absolute;left:40px;right:40px;top:30px;text-align:center;font:700 116px/1.08 Oswald;text-transform:uppercase;color:{PAPER};text-shadow:0 8px 0 rgba(0,0,0,.4),0 0 24px rgba(0,0,0,.35);z-index:41;opacity:0}}
#th b{{color:{GOLD}}}
</style>"""
BODY_HTML = f"""<div class="safe"><div id="stage">
 {figure('ben', NAVY)}{figure('lea', RED)}{figure('tom', INK)}{figure('mia', BROWN)}{figure('jan', SAND)}{figure('kim', GOLD)}
 {heart_half('hl','l')}{heart_half('hr','r')}{heart('h1',90)}{heart('h2',90)}{heart('h3',90)}{SLIP}{JOKER}{TABLE}{SCORE}{WATCH}{stamp('vs','VS',110)}{GAME}{SLIPS}
 {stamp('verl','Verloren',80)}{''.join(tag(n) for n in ['Ben','Lea','Tom','Mia','Jan'])}{P24}{crown('crn')}{CLOUD}{END2}{APP}{CONF}
 <div id="dim"></div><div id="flash"></div></div>
 <div id="th">Spiel das <b>nie</b> mit<br>deinem Partner</div>
 <div id="cap"></div>
</div><div id="grain"></div>
"""
SCENE_JS = r"""
const CAM=[[-1,590,1180,1.4],[CUTS[1]-.01,590,1180,1.4],[CUTS[1],540,1080,1.3],[CUTS[2]-.01,540,1080,1.3],[CUTS[2],590,1180,1.4],[R.wen-.3,590,1180,1.4],[R.tippt1+.2,680,1200,1.55],[R.klingt,680,1200,1.55],[R.pass_+.3,720,1200,1.65],[CUTS[3]-.01,720,1200,1.65],[CUTS[3],540,1000,1.2],[CUTS[4]-.01,540,1000,1.2],[CUTS[4],540,980,1.25],[CUTS[5]-.01,540,980,1.25],[CUTS[5],560,1180,1.4],[CUTS[7]-.01,560,1180,1.4],[CUTS[7],540,1000,1.2]];
function cam(t){let k=0;CAM.forEach((c,i)=>{if(t>=c[0])k=i});const a=CAM[k],b=CAM[Math.min(k+1,CAM.length-1)];const u=b===a?1:eio(sg(t,a[0],b[0]));
  return [L(a[1],b[1],u),L(a[2],b[2],u),L(a[3],b[3],u)]}
function figT(id,x,yb,s,o={}){fig(id,x,yb,s,o);const e=$('t_'+id);e.style.opacity=o.op===undefined?1:o.op;e.style.zIndex=(o.z||7)+1;e.style.transform=`translate(${x}px,${yb+8}px) scale(${s*.9}) translateX(-50%)`}
function couple(t,o1,o2){figT('ben',360,1500,1.15,o1);figT('lea',720,1500,1.15,o2)}
window.setT=function(t){t_=t;
  let wx=0,bl=0;CUTS.slice(1,-1).forEach(c=>{if(t>=c-.18&&t<c){const v=eio(sg(t,c-.18,c));wx=-v*240;bl=v*9}else if(t>=c&&t<c+.3){const v=1-eo(sg(t,c,c+.3));wx=v*240;bl=v*9}});
  const sh=shk(t,.02,8)+shk(t,R.niemals,10)+shk(t,R.joker1,12)+shk(t,R.punkte1,12)+shk(t,R.tippt1,14)+shk(t,R.pass_,8)+shk(t,R.mit2,10)+shk(t,R.verliere,14);
  const cm=cam(t);const st=$('stage');st.style.transformOrigin='0 0';st.style.transform=`translate(${540-cm[0]*cm[2]+sh+wx}px,${960-cm[1]*cm[2]+sh*.4}px) scale(${cm[2]})`;st.style.filter=bl>.5?`blur(${bl}px)`:'none';
  ['ben','lea','tom','mia','jan','kim'].forEach(f=>{$(f).style.opacity=0;const e=$('t_'+f);if(e)e.style.opacity=0});
  // Text-Hook oben, Untertitel darunter
  const thOn=t<2.75;$('th').style.opacity=thOn?1:Math.max(0,1-(t-2.75)/.25);$('th').style.transform=`scale(${t<.25?L(1.25,1,eo(sg(t,0,.25))):1})`;
  $('cap').style.top='140px';$('cap').style.visibility=t<3.0?'hidden':'visible';
  // 1 Hook: Pärchen, Herz reißt, Tippschein gegen ihn, Joker
  if(t<CUTS[1]){const ob={look:1,up:0},ol={look:-1,up:0};
    if(t>=R.getippt-.1){ob.look=1;ob.up=1;const h=hop(t,R.getippt,.3,30);ob.hy=h[0]}
    if(t>=R.joker1){ob.brow=1;ob.blink=.1;ol.look=1;ol.up=1}
    couple(t,ob,ol);
    const br=eo(sg(t,R.niemals,R.niemals+.9));
    pc('hl',-1,CUTS[1],460-br*40,830+br*br*380,-br*28,{instant:true,from:'none',z:6,op:1-cl((br-.6)/.4)});
    pc('hr',-1,CUTS[1],460+br*40,830+br*br*420,br*32,{instant:true,from:'none',z:6,op:1-cl((br-.6)/.4)});
    pc('slip',-.1,CUTS[1],735,1130,4,{from:-700,z:9,d:.35});$('slipn').textContent='Tom';
    pc('jk',R.joker1-.05,CUTS[1],760,1080,-10,{pop:2,z:10,d:.35})}
  else{['hl','hr'].forEach(i=>$(i).style.opacity=0)}
  // 2 Spiegel: drei Pärchen am Tisch, dann Punkte
  if(t>=CUTS[1]&&t<CUTS[2]){const F=[['ben',190],['lea',300],['tom',480],['mia',590],['jan',770],['kim',880]];
    F.forEach((f,k)=>{const a=CUTS[1]+k*.08;if(t<a)return;const o={look:k%2?-1:1,up:0};const h=hop(t,a,.3,30);o.hy=h[0];o.sx=h[1];o.sy=h[2];
      if(t>=R.punkte1){o.brow=1;o.look=0;o.up=1;const h2=hop(t,R.punkte1+k*.04,.25,20);o.hy=h2[0]}fig(f[0],f[1],1400,.62,Object.assign(o,{z:6}))});
    pc('tbl',CUTS[1],CUTS[2],100,1370,0,{from:500,z:8});
    [[220,'h1'],[510,'h2'],[800,'h3']].forEach((p,k)=>{const a=R.lieb-.1+k*.1;const fall=eo(sg(t,R.punkte1+.15,R.punkte1+.8));
      pc(p[1],a,CUTS[2],p[0],1030+fall*fall*300,fall*(k%2?30:-30),{pop:.3,z:7,d:.35,op:1-fall})});
    pc('sb',R.punkte1-.1,CUTS[2],280,520,-2,{pop:1.6,z:9,d:.35})}
  else{['tbl','h1','h2','h3','sb'].forEach(i=>$(i).style.opacity=0)}
  // 3 Whiplash: Pärchen groß, Tippschein deckt auf
  if(t>=CUTS[2]&&t<CUTS[3]){const ob={look:1,up:0},ol={look:-1,up:0};if(t>=R.tippt1){ob.brow=1;ol.look=1;ol.up=1;ob.blink=.15}
    couple(t,ob,ol);pc('slip',CUTS[2],CUTS[3],735,1130,4,{from:-700,z:9,d:.35});$('slipn').textContent=t>=R.tippt1?'Tom':'?';
    if(t>=R.tippt1&&t<R.tippt1+.3)$('slip').style.transform+=` scale(${1+.2*Math.sin(sg(t,R.tippt1,R.tippt1+.3)*Math.PI)})`;
    $('flash').style.opacity=t>=R.tippt1&&t<R.tippt1+.6?.35*(1-sg(t,R.tippt1,R.tippt1+.6)):0;
    $('dim').style.opacity=t>=R.klingt?.45*sg(t,R.klingt,R.klingt+.3):0}
  else{$('flash').style.opacity=0;$('dim').style.opacity=0}
  // 4 Stoppuhr
  if(pc('sw',CUTS[3],CUTS[4],320,560,0,{pop:.5,z:9})){const u=sg(t,R.fuenf,CUTS[4]);$('swr').setAttribute('stroke-dashoffset',1131*u);const a=u*Math.PI*2;
    $('swh').setAttribute('x2',220+Math.sin(a)*140);$('swh').setAttribute('y2',300-Math.cos(a)*140)}
  // 5 Ziehung, Tipps, Joker
  if(t>=CUTS[4]&&t<CUTS[5]){const pull=eio(sg(t,R.zwei,R.zwei+.6));
    const row=[['mia',170],['ben',355],['lea',540],['tom',725],['jan',910]];
    const tgt={mia:[220,1000,.55],lea:[540,1000,.55],jan:[860,1000,.55],ben:[330,1560,.9],tom:[750,1560,.9]};
    row.forEach((r,k)=>{const a=CUTS[4]+k*.08;if(t<a)return;const g=tgt[r[0]];const o={look:r[0]==='ben'?1:(r[0]==='tom'?-1:0),up:0};
      const h=hop(t,a,.3,30);o.hy=h[0];o.sx=h[1];o.sy=h[2];
      if(['mia','lea','jan'].includes(r[0])&&t>=R.alle){const k2=['mia','lea','jan'].indexOf(r[0]);const h2=hop(t,R.alle-.1+k2*.17,.35,40);o.hy=h2[0];o.up=1}
      const dimmed=t>=R.und1&&r[0]!=='lea'&&['mia','jan'].includes(r[0]);const tip=['mia','lea','jan'].includes(r[0]);const away=tip?Math.min(sg(t,R.minigame-.35,R.minigame-.15),1-sg(t,R.alle-.25,R.alle-.05)):0;if(tip&&away>=1)return;figT(r[0],L(r[1],g[0],pull),L(1450,g[1],pull)-away*60,L(.7,g[2],pull),Object.assign(o,{op:(dimmed?.45:1)*(1-away),z:['ben','tom'].includes(r[0])?8:6}))});
    pc('vs',R.zwei+.5,CUTS[5],455,1330,-5,{pop:1.6,z:9,d:.35});
    pc('gm',R.minigame-.15,R.alle-.1,220,560,-1,{from:-900,z:9,out:'up'});
    [[220,'mia'],[540,'lea'],[860,'jan']].forEach((p,k)=>{const on=pc('tp'+k,R.alle-.1+k*.17,CUTS[5],p[0]-95,590,[-4,3,-3][k],{from:-600,z:9});
      if(on&&t>=R.und1&&k!==1)$('tp'+k).style.opacity=L(1,.45,sg(t,R.und1,R.und1+.3))});
    if(pc('jk',R.joker2-.05,CUTS[5],622,800,-8,{pop:2,sc:.85,z:10,d:.35})){const pu=sg(t,R.doppelt-.1,R.doppelt+.4);if(pu>0&&pu<1)$('jk').style.transform+=` scale(${1+.25*Math.sin(pu*Math.PI)})`}}
  else{['vs','gm','tp0','tp1','tp2'].forEach(i=>$(i).style.opacity=0);if(!(t<CUTS[1])&&!(t>=CUTS[5]&&t<CUTS[6]))$('jk').style.opacity=0}
  // 6 Pointe: sie tippt gegen ihn, mit Joker, er verliert
  if(t>=CUTS[5]&&t<CUTS[6]){const ob={look:1,up:0},ol={look:-1,up:0};if(t>=R.verliere){ob.blink=.55;ob.rot=-6;ob.look=-1;ob.sy=.94}else if(t>=R.mit2){ob.brow=1;ob.up=1;ob.look=1}
    if(t>=R.mit2){ol.up=1;ol.look=1}
    figT('lea',360,1500,1.15,ol);figT('ben',720,1500,1.15,ob);
    pc('slip',CUTS[5],CUTS[6],245,820,-4,{from:-700,z:9,d:.35});$('slipn').textContent='Tom';
    pc('jk',R.mit2-.05,CUTS[6],500,790,8,{pop:2,z:10,d:.35});
    pc('verl',R.verliere-.05,CUTS[6],580,1240,-8,{pop:1.7,z:10,d:.35})}
  else{$('verl').style.opacity=0;if(!(t>=CUTS[2]&&t<CUTS[3])&&!(t<CUTS[1]))$('slip').style.opacity=0}
  // 7 +24, dann stiller Heimweg
  if(t>=CUTS[6]&&t<CUTS[7]){const walk=t>=R.und1&&t>=R.stiller-.9;const wk=sg(t,R.stiller-.9,CUTS[7]);
    if(!walk){figT('lea',360,1500,1.15,{look:1,up:1,hy:hop(t,R.vier+.6,.4,60)[0]});figT('ben',720,1500,1.15,{look:-1,blink:.5,rot:-6});
      const c=Math.round(24*eo(sg(t,R.vier,R.vier+1.0)));$('p24').textContent='+'+c;pc('p24',R.vier,R.stiller-.9,190,690,-4,{pop:.4,z:9,d:.35});
      if(t>=R.vier+.9){const u=back(sg(t,R.vier+.9,R.vier+1.3));pc('crn',R.vier+.9,CUTS[7],310,L(400,940,u),-8,{instant:true,from:'none',z:10})}}
    else{$('p24').style.opacity=0;const step=Math.sin(t*9);
      const lx=L(380,700,wk),bx=L(-60,260,wk);
      fig('lea',lx,1500,1.0,{look:-1,hy:-Math.abs(step)*14,rot:step*2});fig('ben',bx,1500,1.0,{look:0,blink:.5,hy:-Math.abs(step)*8,rot:step*1.5-4});
      pc('crn',CUTS[6],CUTS[7],lx-50,1500-430-90-Math.abs(step)*14,-8,{instant:true,from:'none',z:10});
      pc('cld',R.stiller-.6,CUTS[7],bx-130,820,0,{pop:.4,z:9,d:.4});$('rain').style.transform=`translateY(${(t*60)%20}px)`}
    if(t>=R.vier+.9&&t<R.vier+3)confetti(t,R.vier+.9,360,900,700);else confetti(t,-9,0,0,0)}
  else{['p24','cld'].forEach(i=>$(i).style.opacity=0);if(!(t>=CUTS[7]))$('crn').style.opacity=0}
  // 8 Ende
  if(t>=CUTS[7])$('crn').style.opacity=0;
  pc('end',CUTS[7]+.02,R.END+1,190,560,-1,{from:-1100,z:10});
  pc('app',R.schick+1.0,R.END+1,190,1260,0,{pop:.5,z:10});
  if(t>=R.traut)confetti(t,R.traut,540,800,850);else if(t>=CUTS[7])confetti(t,-9,0,0,0);
  caption(t);
};
setT(0);
</script></body></html>"""
