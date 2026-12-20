import json as _json, re as _re
_T = _json.load(open('/home/claude/work/reel30/timeline.json'))
WORDS = [(w['text'], w['t']) for w in _T['words']]
SEGS_ = [w['seg'] for w in _T['words']]
SEG = {s['file']: s for s in _T['segs']}
GROUPS = []; n = 0
for k, (w, t) in enumerate(WORDS):
    n += 1
    nxt = WORDS[k+1] if k+1 < len(WORDS) else None
    if nxt is None or SEGS_[k+1] != SEGS_[k] or (w[-1] in '.,:?!' and n >= 2) or n >= 5 or (nxt and nxt[1] - t > .9):
        GROUPS.append(n); n = 0
HL = {"Monopoly", "Stunden,", "zerstören.", "dreißig", "Sekunden.", "zwei", "Minigame", "Reaktion.", "Wissen.", "Gedächtnis.", "Gefühl.",
      "nicht", "anderen.", "tippen,", "Punkte.", "Falsch", "Verlierer", "bester", "Freund", "Loyalität", "Abend.", "Mitbewohner.", "Geschwister.",
      "Bündnisse", "zerbrechen.", "jeden.", "Duell.", "zuerst?"}
CAPS_ = []; i = 0
for n in GROUPS:
    ws = WORDS[i:i+n]; i += n; CAPS_.append({'w': [[w, t, w in HL] for w, t in ws]})
for k, c in enumerate(CAPS_):
    c['a'] = c['w'][0][1] - .05; c['z'] = min((CAPS_[k+1]['w'][0][1] - .07) if k+1 < len(CAPS_) else DUR - .2, c['w'][-1][1] + 1.3)
CAPJSON = _json.dumps(CAPS_, ensure_ascii=False)
def W_(txt, seg):
    return [w['t'] for w in _T['words'] if w['text'] == txt and w['seg'] == seg][0]
R = {f's{k}': SEG[f's{k}']['start'] for k in range(1, 11)}
R.update({'drei': W_('drei', 1), 'zerst': W_('zerstören.', 1), 'spiel2': W_('Spiel', 2), 'dreissig': W_('dreißig', 2),
          'app': W_('Die', 3), 'wuerfelt': W_('würfelt', 3), 'zwei': W_('zwei', 3), 'minigame': W_('Minigame', 3),
          'wissen': W_('Wissen.', 4), 'gedae': W_('Gedächtnis.', 4), 'gefuehl': W_('Gefühl.', 4),
          'problem1': W_('Problem.', 5), 'dasP': W_('Das', 5), 'alle5': W_('alle', 5),
          'tippen6': W_('tippen,', 6), 'richtig': W_('Richtig', 6), 'punkte6': W_('Punkte.', 6), 'falsch': W_('Falsch', 6), 'du6': W_('Du', 6),
          'bester': W_('bester', 7), 'wahl': W_('Wahl:', 7), 'loyal': W_('Loyalität', 7), 'punkte7': W_('Punkte.', 7), 'tippst': W_('Tippst', 7), 'hoerst': W_('hörst', 7),
          'mitb': W_('Mitbewohner.', 8), 'beim5': W_('Beim', 8), 'gesch': W_('Geschwister.', 8),
          'entst': W_('entstehen.', 9), 'zerbr': W_('zerbrechen.', 9), 'amEnde': W_('Am', 9), 'beschuldigt': W_('beschuldigt', 9),
          'spiel10': W_('Spiel', 10), 'duell': W_('Duell.', 10), 'also': W_('Also:', 10), 'gegen10': W_('Gegen', 10), 'zuerst': W_('zuerst?', 10), 'END': DUR})
_beim = [w['t'] for w in _T['words'] if w['text'] == 'Beim' and w['seg'] == 8]
R['beim5'] = _beim[1]
RJSON = _json.dumps(R)

# echte App-Screens
SCR = _json.load(open('/home/claude/work/reel26/screens.json'))
G2 = _json.load(open('/home/claude/work/app/games2.json'))
BL = _json.load(open('/home/claude/work/app/blind.json'))
def clean(h):
    h = _re.sub(r'<div class="top">.*?</div>', '', h, count=1, flags=_re.S)
    i = h.rfind('</section>')
    h = h[:i+10] if i > 0 else h
    return h.replace('<span>Einzelspieler</span>', '<span>Minigame</span>')
GAMES = [clean(G2['schnapp']), clean(SCR['game'][3]), clean(G2['zahlen']), clean(BL['run'])]
APPCSS = open('/home/claude/work/reel26/app.css').read() + """
:host{all:initial;display:block;width:390px;font-family:'IBM Plex Mono',monospace;font-size:15px;line-height:1.45;color:var(--ink);-webkit-font-smoothing:antialiased}
*{box-sizing:border-box} .ticket{margin:0} button{font-family:inherit}
"""
SJS = _json.dumps({'games': GAMES}, ensure_ascii=False)
CSSJS = _json.dumps(APPCSS)

PURPLE = '#6B4E71'; GREEN = '#4E6E58'
FIGS = [('a1', SAND, None), ('du', RED, 'Du'), ('a2', NAVY, None), ('a3', BROWN, None), ('bf', GREEN, 'Bester Freund'), ('a4', PURPLE, None)]
def figs():
    out = ''
    for f, c, n in FIGS:
        h = figure(f, c, n, False)
        if n == 'Bester Freund':
            h = h.replace('font:700 44px/1 Oswald;text-transform:uppercase">Bester Freund', 'font:700 34px/.95 Oswald;text-transform:uppercase">Bester<br>Freund')
        out += h
    return out

def otxt(i, t, w=860, fs=84):
    return f'<div class="piece ost" id="{i}" style="width:{w}px">{zet(w, f"<div style=\'text-align:center;font:700 {fs}px/1.02 Oswald;text-transform:uppercase\'>{t}</div>", pad="16px 20px 22px")}</div>'
OST = [('oA1', '3 <span class=red>Stunden</span>'), ('oA2', '30 <span class=red>Sekunden</span>'), ('oB', 'So geht&rsquo;s'),
       ('oC1', 'Reaktion'), ('oC2', 'Wissen'), ('oC3', 'Gedächtnis'), ('oC4', 'Gefühl'),
       ('oE', 'Alle <span class=red>tippen</span>'), ('oF1', 'Bester Freund <span class=red>gezogen</span>'), ('oF2', 'Loyalität oder <span class=red>Punkte?</span>'),
       ('m3', 'Minigame 3'), ('m5', 'Minigame 5'), ('oH1', 'Bündnisse'), ('oH2', '<span class=red>Chaos.</span>'), ('oMk', 'Markier <span class=red>ihn.</span>')]
ost_html = ''.join(otxt(i, t) for i, t in OST)

def stampd(sid, txt, fs):
    return f'<div class="piece" id="{sid}" style="filter:none"><div style="border:9px solid {RED};border-radius:16px;padding:10px 30px;font:700 {fs}px/1 Oswald;text-transform:uppercase;color:{RED};white-space:nowrap;background:rgba(243,240,232,.95)">{txt}</div></div>'
STAMPS = stampd('vs1', 'VS', 96) + stampd('vs2', 'VS', 80) + stampd('vs3', 'VS', 80) + stampd('stNP', 'Nicht das Problem', 84) + stampd('stDP', 'Das Problem', 96) \
    + stampd('stM', 'Gegen Mitbewohner', 76) + stampd('stG', 'Gegen Geschwister', 76)

# Brettspiel (ohne Marke), Uhr, Stoppuhr, Würfel
def board():
    sq = ''
    cols = [PAPER, SAND, RED, PAPER, NAVY, SAND, PAPER, GREEN, SAND]
    k = 0
    for i in range(9):
        for j in range(9):
            if i in (0, 8) or j in (0, 8):
                sq += f'<rect x="{12+j*50}" y="{12+i*50}" width="48" height="48" fill="{cols[k%9]}" stroke="{INK}" stroke-width="2"/>'; k += 1
    return f'''<svg width="480" height="480" viewBox="0 0 474 474"><g filter="url(#cut)"><rect x="0" y="0" width="474" height="474" rx="10" fill="{PAPER}"/>
 <rect x="0" y="0" width="474" height="474" rx="10" fill="url(#shade)"/>{sq}
 <rect x="150" y="180" width="80" height="80" rx="14" fill="#fff" stroke="{INK}" stroke-width="4" transform="rotate(-14 190 220)"/>
 <circle cx="175" cy="205" r="8" fill="{INK}" transform="rotate(-14 190 220)"/><circle cx="205" cy="235" r="8" fill="{INK}" transform="rotate(-14 190 220)"/>
 <rect x="250" y="210" width="80" height="80" rx="14" fill="#fff" stroke="{INK}" stroke-width="4" transform="rotate(12 290 250)"/>
 <circle cx="290" cy="250" r="8" fill="{INK}" transform="rotate(12 290 250)"/>
 <rect x="110" y="320" width="110" height="70" fill="{SAND}" stroke="{INK}" stroke-width="3" transform="rotate(-8 165 355)"/>
 <rect x="270" y="110" width="110" height="70" fill="{RED}" stroke="{INK}" stroke-width="3" transform="rotate(10 325 145)"/></g></svg>'''
def clock(label, big=False):
    s = 300 if not big else 500
    face = f'<text x="150" y="{170 if big else 215}" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="{78 if big else 44}" fill="{RED if big else INK}">{label}</text>'
    hands = '' if big else f'<g id="hand" style="transform-origin:150px 150px"><rect x="146" y="62" width="8" height="92" rx="4" fill="{RED}"/></g><rect x="146" y="95" width="8" height="58" rx="4" fill="{INK}" transform="rotate(60 150 150)"/>'
    crown = f'<rect x="132" y="-6" width="36" height="34" rx="8" fill="{INK}"/><rect x="118" y="-18" width="64" height="18" rx="6" fill="{INK}"/>' if big else ''
    ticks = ''.join(f'<rect x="147" y="32" width="6" height="18" fill="{INK}" transform="rotate({a} 150 150)"/>' for a in range(0, 360, 30))
    return f'''<svg width="{s}" height="{s}" viewBox="0 -20 300 320" style="overflow:visible"><g filter="url(#cut)">{crown}<circle cx="150" cy="150" r="140" fill="{PAPER}" stroke="{INK}" stroke-width="10"/>
 <circle cx="150" cy="150" r="140" fill="url(#shade)"/>{ticks}{face}{hands}<circle cx="150" cy="150" r="10" fill="{INK}"/></g></svg>'''
def die():
    return f'''<svg width="220" height="220" viewBox="0 0 220 220"><g filter="url(#cut)"><rect x="10" y="10" width="200" height="200" rx="34" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>
 <circle cx="65" cy="65" r="18" fill="{RED}"/><circle cx="155" cy="155" r="18" fill="{RED}"/><circle cx="155" cy="65" r="18" fill="{INK}"/><circle cx="65" cy="155" r="18" fill="{INK}"/></g></svg>'''

# Tippscheine über den Zuschauern
def tip(i, col, name):
    inner = f'''<div style="text-align:center;padding:10px 8px 12px"><div class="sm" style="font-size:18px">Tipp</div>
 <div class="tv" style="display:flex;align-items:center;justify-content:center;gap:10px;margin-top:6px"><i style="display:inline-block;width:30px;height:30px;border-radius:50%;background:{col}"></i><b style="font:700 46px/1 Oswald;text-transform:uppercase">{name}</b></div>
 <div class="tr" style="display:none;font:700 46px/1 Oswald;text-transform:uppercase;margin-top:6px"></div></div>'''
    return f'<div class="piece tip" id="{i}" style="width:220px"><div class="paper">{inner}</div>{D.teeth(220,14)}</div>'
TIPS = tip('tp1', RED, 'Du') + tip('tp2', GREEN, 'BF') + tip('tp3', RED, 'Du') + tip('tp4', GREEN, 'BF')

def scale():
    return f'''<svg width="900" height="560" viewBox="0 0 900 560" style="overflow:visible"><g filter="url(#cut)">
 <rect x="436" y="120" width="28" height="380" fill="{BROWN}"/><rect x="330" y="490" width="240" height="40" rx="10" fill="{BROWN}"/>
 <g id="beam"><rect x="60" y="108" width="780" height="24" rx="10" fill="{INK}"/></g>
 <circle cx="450" cy="120" r="22" fill="{RED}"/>
 <g id="panL"><line x1="0" y1="0" x2="-110" y2="170" stroke="{INK}" stroke-width="5"/><line x1="0" y1="0" x2="110" y2="170" stroke="{INK}" stroke-width="5"/>
  <path d="M-150,170 L150,170 Q130,215 0,215 Q-130,215 -150,170Z" fill="{SAND}"/>
  <path d="M0,160 C-10,140 -70,110 -70,70 C-70,40 -40,25 -20,30 C-8,33 0,45 0,52 C0,45 8,33 20,30 C40,25 70,40 70,70 C70,110 10,140 0,160Z" fill="{RED}"/></g>
 <g id="panR"><line x1="0" y1="0" x2="-110" y2="170" stroke="{INK}" stroke-width="5"/><line x1="0" y1="0" x2="110" y2="170" stroke="{INK}" stroke-width="5"/>
  <path d="M-150,170 L150,170 Q130,215 0,215 Q-130,215 -150,170Z" fill="{SAND}"/>
  <rect x="-105" y="60" width="210" height="104" rx="6" fill="{PAPER}"/><text x="0" y="132" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="60" fill="{RED}">+2 PKT</text></g>
</g>
 <text x="150" y="555" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="{PAPER}">LOYALITÄT</text>
 <text x="750" y="555" text-anchor="middle" font-family="Oswald" font-weight="700" font-size="44" fill="{PAPER}">PUNKTE</text></svg>'''

def bubble(i, txt):
    return f'<div class="piece" id="{i}" style="width:300px"><div class="paper" style="border-radius:30px;padding:22px 18px;text-align:center;font:700 52px/1 Oswald;text-transform:uppercase">{txt}</div><svg width="300" height="40" style="display:block"><path d="M120,0 L180,0 L130,38Z" fill="{PAPER}"/></svg></div>'
BUBS = bubble('b1', 'Verräter!') + bubble('b2', 'Echt <span class=red>jetzt?</span>') + bubble('b3', 'Unfassbar.') + bubble('b4', '<span class=red>Verräter!</span>')

def ribbon(i, col, txt):
    half = lambda side, t: f'<div class="rh" id="{i}{side}" style="position:absolute;top:0;{"left:0" if side=="L" else "right:0"};width:240px;height:84px;background:{col};color:{PAPER};font:700 50px/84px Oswald;text-transform:uppercase;text-align:{"right" if side=="L" else "left"};overflow:hidden;clip-path:polygon({"0 0,100% 0,94% 30%,100% 55%,93% 80%,100% 100%,0 100%" if side=="L" else "0 0,100% 0,100% 100%,0 100%,7% 80%,0 55%,6% 30%"})">{t}</div>'
    a, b = txt[:len(txt)//2], txt[len(txt)//2:]
    return f'<div class="piece" id="{i}" style="width:480px;height:84px">{half("L", a)}{half("R", b)}</div>'
RIBS = ribbon('rb1', RED, 'Bündnis') + ribbon('rb2', INK, 'Bündnis')

HTML_HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:#1F4D3A;font-family:'IBM Plex Mono';color:{INK}}}
#felt{{position:absolute;inset:0;background:url('file://{A}/felt/felt-tanne.png');background-size:cover}}
#stage{{position:absolute;inset:0}}
.paper{{background:{PAPER};position:relative}}
.piece{{position:absolute;left:0;top:0;opacity:0;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.3))}}
.host{{position:absolute;left:0;top:0;width:390px;transform-origin:0 0;opacity:0;filter:drop-shadow(8px 14px 12px rgba(0,0,0,.35))}}
.sm{{font:500 22px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.red{{color:{RED}}}
.fig{{position:absolute;left:0;top:0;width:260px;height:430px;transform-origin:50% 100%;opacity:0;filter:drop-shadow(10px 16px 10px rgba(0,0,0,.32))}}
.tag{{position:absolute;left:50%;bottom:-62px;width:180px;margin-left:-90px;transform:rotate(-3deg)}}
#cap{{position:absolute;left:50px;right:50px;top:1560px;text-align:center;font:700 90px/1.05 'Oswald';text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.35),0 0 22px rgba(0,0,0,.3);z-index:20}}
#cap span{{display:inline-block;margin:0 .13em;opacity:0}} #cap .hl{{color:#F2C14E}}
#arcs{{position:absolute;left:0;top:0;z-index:9;pointer-events:none}}
#ring{{position:absolute;left:0;top:0;z-index:9;opacity:0}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(0,0,0,0) 42%,rgba(0,0,0,.5) 100%);pointer-events:none;z-index:15}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;pointer-events:none;z-index:16}}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
 <filter id="cut" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
 <linearGradient id="shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".14"/></linearGradient>
 <marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="{RED}"/></marker>
</defs></svg>
<div id="felt"></div>
<div id="stage">
 {figs()}
 <div class="piece" id="board">{board()}</div>
 <div class="piece" id="clk">{clock('3 STD.')}</div>
 <div class="piece" id="sw">{clock('0:30', True)}</div>
 <div class="piece" id="die">{die()}</div>
 <div class="host" id="hG"></div>
 <div class="piece" id="scale" style="filter:drop-shadow(8px 14px 10px rgba(0,0,0,.3))">{scale()}</div>
 <div class="piece" id="arrow" style="filter:none"><svg width="120" height="170" viewBox="0 0 120 170"><path d="M60,0 L60,120" stroke="{RED}" stroke-width="18" stroke-linecap="round"/><path d="M14,96 L60,160 L106,96" fill="none" stroke="{RED}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
 <div class="piece" id="appEnd" style="width:560px;filter:none"><div style="text-align:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:400px;height:400px;border-radius:92px;box-shadow:0 18px 40px rgba(0,0,0,.5)"><div style="font:700 120px/1 Oswald;text-transform:uppercase;color:{PAPER};margin-top:26px;text-shadow:0 6px 0 rgba(0,0,0,.35)">Duell</div></div></div>
 {TIPS}{BUBS}{RIBS}
 {ost_html}
 {STAMPS}
 <svg id="arcs" width="1080" height="1920"></svg>
 <svg id="ring" width="300" height="380" viewBox="0 0 300 380"><ellipse cx="150" cy="190" rx="132" ry="172" fill="none" stroke="{RED}" stroke-width="12" stroke-dasharray="980 40" transform="rotate(-6 150 190)"/></svg>
</div>
<div id="cap"></div>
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
const R=__R__;const CAP=__CAP__;const SC=__SC__;const CSS=__CSS__;
let ck=-1;
function caption(t){const k=CAP.findIndex(c=>t>=c.a&&t<c.z),el=$('cap');
  if(k!==ck){ck=k;el.innerHTML=k<0?'':CAP[k].w.map(w=>`<span class="${w[2]?'hl':''}">${w[0]}</span>`).join(' ')}
  if(k<0)return;el.querySelectorAll('span').forEach((s,i)=>{const a=CAP[k].w[i][1]-.04,u=seg(t,a,a+.12);s.style.opacity=u>0?1:0;s.style.transform=`scale(${u<1?L(1.35,1,eo(u)):1})`})}
const SR={};
function mk(id,html){const r=$(id).attachShadow({mode:'open'});r.innerHTML=`<style>${CSS}</style><div id="w">${html}</div>`;SR[id]=r}
function setH(id,html,key){const h=$(id);if(h.dataset.k===key)return;h.dataset.k=key;SR[id].getElementById('w').innerHTML=html}
mk('hG',SC.games[0]);
function shakeAt(t,a,amp){const u=seg(t,a,a+.3);return u>0&&u<1?Math.sin(u*38)*amp*(1-u):0}
let t_=0;
function pc(id,a,z,x,y,r,o={}){const el=$(id);el.style.zIndex=o.z||8;if(t_<a-.01||t_>=z+.3){el.style.opacity=0;return false}
  const u=o.instant?1:back(seg(t_,a,a+.28)),w=eio(seg(t_,z,z+.3));el.style.opacity=1;
  el.style.transform=`translate(${x}px,${y+L(-700,0,u)-w*900}px) rotate(${r}deg) scale(${o.sc||1})`;return true}
function stamp(id,a,z,x,y,r){const el=$(id);el.style.zIndex=10;if(t_<a||t_>=z){el.style.opacity=0;return}
  const u=seg(t_,a,a+.18);el.style.opacity=1;el.style.transform=`translate(${x}px,${y}px) rotate(${r}deg) scale(${L(2.4,1,eo(u))})`}
// Figuren: Keyframes [t, x, yb, s, sichtbar]
const ROW={a1:115,du:285,a2:455,a3:625,bf:795,a4:965};
const SPX={a1:165,a2:405,a3:645,a4:885};
const K={
 du:[[-1,300,1420,.8,0],[0,300,1420,.8,1],[R.s3-.1,300,1420,.8,0],[R.app,285,1300,.6,1],[R.zwei,300,1420,.85,1],[R.s4-.2,300,1420,.85,0],[R.s5-.1,300,1420,.85,1],[R.dasP-.1,300,1420,.85,0],
     [R.s6-.1,330,830,.62,1],[R.s7-.15,330,830,.62,0],[R.s7+.1,540,1420,.85,1],[R.s8-.15,540,1420,.85,0],[R.s8,285,1420,.6,1]],
 bf:[[-1,780,1420,.8,0],[0,780,1420,.8,1],[R.s3-.1,780,1420,.8,0],[R.app,795,1300,.6,1],[R.zwei,780,1420,.85,1],[R.s4-.2,780,1420,.85,0],[R.s5-.1,780,1420,.85,1],[R.dasP-.1,780,1420,.85,0],
     [R.s6-.1,750,830,.62,1],[R.s7-.15,750,830,.62,0],[R.s7+.1,330,830,.62,1],[R.wahl-.1,330,830,.62,0],[R.s8,795,1420,.6,1]],
};
['a1','a2','a3','a4'].forEach(id=>{K[id]=[[-1,ROW[id],1300,.6,0],[R.app,ROW[id],1300,.6,1],[R.zwei,ROW[id],1300,.6,0],[R.dasP-.05,SPX[id],1420,.72,1],[R.s7-.15,SPX[id],1420,.72,0]];
  if(id==='a4')K[id].push([R.s7+.1,750,830,.62,1],[R.wahl-.1,750,830,.62,0]);K[id].push([R.s8,ROW[id],1420,.6,1])});
function figState(id,t){const k=K[id];let i=-1;for(let j=0;j<k.length;j++)if(k[j][0]<=t)i=j;if(i<0)return null;
  const c=k[i],p=i>0?k[i-1]:c,u=seg(t,c[0],c[0]+.4);
  if(c[4]&&!p[4]){const b=back(u);return {x:c[1],yb:c[2]+L(800,0,b),s:c[3],vis:1}}
  if(!c[4]&&p[4]){const e=eio(u);if(e>=1)return null;return {x:p[1],yb:p[2]+e*900,s:p[3],vis:1}}
  if(!c[4])return null;const e=eio(u);return {x:L(p[1],c[1],e),yb:L(p[2],c[2],e),s:L(p[3],c[3],e),vis:1}}
function fig(id,st,o){const el=$(id);if(!st){el.style.opacity=0;return}el.style.opacity=1;el.style.zIndex=o.z||5;
  const fall=o.fall||0;
  el.style.transform=`translate(${st.x-130}px,${st.yb-430+(o.hy||0)}px) rotate(${(o.rot||0)+fall}deg) scale(${st.s*(o.sx||1)},${st.s*(o.sy||1)})`;
  el.querySelector('.pup').style.transform=`translate(${(o.look||0)*9}px,${(o.up||0)*-4}px)`;
  el.querySelector('.eyes').style.transform=`scaleY(${1-(o.blink||0)*.92})`;
  const tg=el.querySelector('.tag');if(tg)tg.style.opacity=st.s>.61?1:0}
const RNG=i=>{let x=Math.sin(i*91.7)*43758.5;return x-Math.floor(x)};
window.setT=function(t){t_=t;
  const sh=shakeAt(t,0,10)+shakeAt(t,R.dreissig,16)+shakeAt(t,R.problem1,8)+shakeAt(t,R.mitb,8)+shakeAt(t,R.gesch,8)+shakeAt(t,R.zerbr,10)+shakeAt(t,R.duell,8);
  $('stage').style.transform=`translate(${sh}px,${sh*.4}px)`;
  // ===== Figuren
  const ids=['a1','du','a2','a3','bf','a4'];
  ids.forEach(id=>{const st=figState(id,t);let o={};
    if(!st){fig(id,null,o);return}
    // Szene 1: Streit am Brett
    if(t<R.s3){const ang=t>=R.drei;o.look=id==='du'?1:-1;o.blink=ang?.45:0;
      if(t>=R.zerst-.1&&t<R.s2)o.rot=Math.sin(t*30)*4*(id==='du'?1:-1);
      if(t>=R.dreissig)[o.hy,o.sx,o.sy]=hops(t,R.dreissig+.05,R.s3,.42,46),o.rot=(id==='du'?6:-6)}
    // Szene 2: zwei werden gezogen
    if(t>=R.app&&t<R.s4){o.look=id==='du'?1:(id==='bf'?-1:0);if(t>=R.zwei&&t<R.zwei+.5&&(id==='du'||id==='bf'))[o.hy,o.sx,o.sy]=hop(t,R.zwei,.45,80);
      if(t>=R.minigame)o.blink=.35}
    // Szene 4: Problem
    if(t>=R.s5-.1&&t<R.s6-.1){if(id==='du'||id==='bf'){o.look=id==='du'?1:-1;if(t>=R.problem1)o.up=1}
      else{o.look=-1;if(t>=R.alle5-.1){const u=eo(seg(t,R.alle5-.1,R.alle5+.15));o.look=L(-1,1,u)*-1;o.look=u<.5?-1:1;[o.hy,o.sx,o.sy]=hop(t,R.alle5-.05,.35,30);o.up=1}}}
    // Szene 5: Tippen
    if(t>=R.s6-.1&&t<R.s7-.15){if(id==='du'||id==='bf'){o.look=id==='du'?1:-1;o.blink=.3;
        if(id==='bf'&&t>=R.du6){o.fall=L(0,-82,eo(seg(t,R.du6,R.du6+.5)))}
        if(id==='du'&&t>=R.du6)[o.hy,o.sx,o.sy]=hops(t,R.du6,R.s7,.45,40)}
      else{o.up=1;o.look=(id==='a1'||id==='a2')?1:-1;
        if((id==='a2'||id==='a4')&&t>=R.du6+.25){o.fall=L(0,id==='a2'?-84:84,eo(seg(t,R.du6+.25,R.du6+.75)))}
        if((id==='a1'||id==='a3')&&t>=R.punkte6&&t<R.falsch)[o.hy,o.sx,o.sy]=hops(t,R.punkte6,R.falsch,.4,34);
        if((id==='a1'||id==='a3')&&t>=R.du6)[o.hy,o.sx,o.sy]=hops(t,R.du6+.1,R.s7,.45,34)}}
    // Szene 6: bester Freund, Waage, Verräter
    if(t>=R.s7&&t<R.s8-.15){if(id==='du'){o.up=1;o.look=0;
        if(t>=R.loyal&&t<R.tippst)o.look=Math.sin((t-R.loyal)*3.2)>0?-1:1;
        if(t>=R.hoerst){const u=eo(seg(t,R.hoerst,R.hoerst+.4));o.sy=L(1,.86,u);o.sx=L(1,1.08,u);o.up=-1;o.blink=.4;o.look=Math.sin(t*9)}}
      else {o.look=id==='bf'?1:-1;if(id==='bf'&&t>=R.bester&&t<R.bester+.6)[o.hy,o.sx,o.sy]=hop(t,R.bester,.5,60)}}
    // Szene 7: Mitbewohner, Geschwister
    if(t>=R.s8&&t<R.s9){o.look=0;
      if(t>=R.mitb-.1&&t<R.beim5&&(id==='a2'||id==='a3')){o.look=id==='a2'?1:-1;o.blink=.45;o.rot=Math.sin(t*28)*3}
      if(t>=R.gesch-.1&&(id==='a1'||id==='du')){o.look=id==='a1'?1:-1;o.blink=.45;o.rot=Math.sin(t*28)*3}}
    // Szene 8: Bündnisse, Chaos
    if(t>=R.s9&&t<R.s10){const i=ids.indexOf(id);o.look=i<3?1:-1;
      if(t>=R.s9&&t<R.zerbr){o.look=i<3?(i==2?-1:1):(i==3?1:-1)}
      if(t>=R.zerbr&&t<R.amEnde){o.look=i<3?-1:1;o.blink=.4}
      if(t>=R.amEnde){const p=.32+RNG(i)*.18;[o.hy,o.sx,o.sy]=hops(t,R.amEnde+RNG(i+3)*.2,R.s10,p,40+RNG(i+7)*30);o.rot=Math.sin(t*6+i*2)*9;o.look=Math.sin(t*5+i*1.7)>0?1:-1;o.blink=.45}}
    // Szene 9: Schluss
    if(t>=R.s10){o.look=0;o.up=1;if(t>=R.zuerst+.2&&id==='a3'){o.up=-1;o.look=-.5;const u=eo(seg(t,R.zuerst+.2,R.zuerst+.6));o.sy=L(1,.9,u)}}
    fig(id,st,o)});
  // ===== Szene 1: Brett, Uhr, Stoppuhr
  pc('board',-.5,R.spiel2,80,320,-3,{z:6});
  if(pc('clk',.15,R.spiel2,690,420,4,{z:6})){$('hand').style.transform=`rotate(${t*360/1.2}deg)`}
  pc('sw',R.dreissig-.1,R.s3-.1,290,330,-3,{z:7});
  pc('oA1',R.drei-.1,R.s2-.05,110,90,-1);
  pc('oA2',R.dreissig-.1,R.s3-.05,110,90,1);
  // ===== Szene 2: So geht's
  pc('oB',R.s3,R.s4-.05,110,90,-1);
  {const el=$('die');el.style.zIndex=7;if(t>=R.wuerfelt-.1&&t<R.zwei+.5){const u=seg(t,R.wuerfelt-.1,R.zwei);const w=eio(seg(t,R.zwei+.15,R.zwei+.5));el.style.opacity=1-w;
    el.style.transform=`translate(${L(-260,430,eo(u))}px,${560+Math.abs(Math.sin(u*Math.PI*3))*-160*(1-u)}px) rotate(${L(-400,8,eo(u))}deg) scale(${1-w*.3})`}else el.style.opacity=0}
  stamp('vs1',R.minigame,R.s4-.2,445,1150,-6);
  // ===== Szene 3: echte Minigames
  {const el=$('hG');el.style.zIndex=7;const a=R.s4-.1,z=R.s5-.25;if(t>=a&&t<z+.3){const b=[R.s4,R.wissen,R.gedae,R.gefuehl];let k=0;b.forEach((x,i)=>{if(t>=x-.08)k=i});
      setH('hG',SC.games[k],'g'+k);const ph=seg(t,b[k]-.08,b[k]+.2),u=back(seg(t,a,a+.3)),w=eio(seg(t,z,z+.3));el.style.opacity=1;
      const S=2.2;el.style.transform=`translate(${(1080-390*S)/2+(k?L(90,0,eo(ph)):0)}px,${300+L(-900,0,u)+w*1500}px) rotate(${k%2?.8:-.8}deg) scale(${S})`}else el.style.opacity=0}
  ['oC1','oC2','oC3','oC4'].forEach((id,i)=>{const b=[R.s4,R.wissen,R.gedae,R.gefuehl,R.s5];pc(id,b[i]-.08,b[i+1]-.12,110,60,i%2?1:-1,{instant:i>0})});
  // ===== Szene 4: Problem
  stamp('stNP',R.problem1-.05,R.dasP-.1,150,720,-5);
  stamp('stDP',R.dasP,R.s6-.15,300,640,4);
  pc('arrow',R.alle5-.15,R.s6-.2,480,830,0,{z:9});
  // ===== Szene 5: Tippen
  pc('oE',R.s6-.05,R.s7-.15,110,90,-1);
  stamp('vs2',R.s6+.2,R.s7-.15,460,640,-5);
  const TPX={tp1:SPX.a1,tp2:SPX.a2,tp3:SPX.a3,tp4:SPX.a4};
  ['tp1','tp2','tp3','tp4'].forEach((id,i)=>{const a=R.tippen6+i*.12;const on=pc(id,a,R.s7-.2,TPX[id]-110,915,(i%2?2:-2),{z:9});
    if(!on)return;const el=$(id),right=(i===0||i===2);const tv=el.querySelector('.tv'),tr=el.querySelector('.tr');
    const flip=right?t>=R.punkte6-.05:t>=R.falsch;tv.style.display=flip?'none':'flex';tr.style.display=flip?'block':'none';
    tr.innerHTML=right?'<span style="color:#B3341F">+2 Punkte</span>':'<span style="color:#5E584D;text-decoration:line-through">0 Punkte</span>';
    if(!right&&t>=R.du6+.25){const u=eio(seg(t,R.du6+.25,R.du6+.8));el.style.transform+=` translateY(${u*260}px) rotate(${(i===1?-1:1)*u*40}deg)`;el.style.opacity=1-u}});
  // ===== Szene 6
  pc('oF1',R.s7,R.wahl-.1,110,90,1);
  stamp('vs3',R.s7+.4,R.wahl-.1,460,640,-5);
  pc('oF2',R.wahl-.05,R.tippst-.1,110,90,-1);
  if(pc('scale',R.wahl-.05,R.tippst-.1,90,380,0,{z:7})){let a=0;if(t>=R.loyal-.1)a=-9*eo(seg(t,R.loyal-.1,R.loyal+.3));
      if(t>=R.punkte7-.1)a=L(-9,9,eo(seg(t,R.punkte7-.1,R.punkte7+.3)));if(t>=R.punkte7+.4)a=9*Math.cos((t-R.punkte7-.4)*4.2);
      $('beam').setAttribute('transform',`rotate(${a} 450 120)`);const r=a*Math.PI/180;
      $('panL').setAttribute('transform',`translate(${450-390*Math.cos(r)},${120-390*Math.sin(r)})`);
      $('panR').setAttribute('transform',`translate(${450+390*Math.cos(r)},${120+390*Math.sin(r)})`)}
  [['b1',40,840,-4],['b2',740,840,4],['b3',20,1160,3],['b4',760,1160,-3]].forEach(([id,x,y,r],i)=>pc(id,R.hoerst+i*.18,R.s8-.2,x,y,r,{z:9}));
  // ===== Szene 7
  pc('m3',R.s8-.05,R.beim5-.1,110,240,-1);
  stamp('stM',R.mitb-.05,R.beim5-.1,140,620,-4);
  pc('m5',R.beim5-.05,R.s9-.1,110,240,1);
  stamp('stG',R.gesch-.05,R.s9-.1,150,620,4);
  // ===== Szene 8: Bündnisse, Chaos
  pc('oH1',R.s9-.05,R.amEnde-.1,110,90,-1);
  pc('oH2',R.amEnde-.05,R.s10-.1,110,90,1);
  [['rb1',40,R.s9+.15,-2],['rb2',560,R.entst+.1,2]].forEach(([id,x,a,r])=>{const on=pc(id,a,R.amEnde-.2,x,960,r,{z:9});if(!on)return;
    const u=eio(seg(t,R.zerbr-.05,R.zerbr+.5)),f=seg(t,R.zerbr+.3,R.amEnde-.2);
    $(id+'L').style.transform=`translate(${-u*40}px,${u*30+f*f*700}px) rotate(${-u*24}deg)`;$(id+'R').style.transform=`translate(${u*40}px,${u*50+f*f*700}px) rotate(${u*28}deg)`});
  {const svg=$('arcs');const pairs=[[0,3],[5,1],[2,4],[1,5],[3,0],[4,2],[0,5],[2,1]];let h='';
    if(t>=R.amEnde&&t<R.s10-.1){pairs.forEach((p,i)=>{const a=R.amEnde+.15+i*(i<4?.35:.3)+(i>=4?R.beschuldigt-R.amEnde-1.3:0);const u=eo(seg(t,a,a+.35));if(u<=0)return;
      const xs=Object.values(ROW),x1=xs[p[0]],x2=xs[p[1]],y=1150,h_=180+Math.abs(x2-x1)*.35,len=Math.abs(x2-x1)*1.6+400;
      h+=`<path d="M${x1},${y} Q${(x1+x2)/2},${y-h_*2} ${x2},${y}" fill="none" stroke="#B3341F" stroke-width="9" stroke-linecap="round" stroke-dasharray="${len}" stroke-dashoffset="${len*(1-u)}" marker-end="${u>.95?'url(#ah)':''}"/>`})}
    svg.innerHTML=h}
  // ===== Szene 9: App, Markieren
  {const el=$('appEnd');el.style.zIndex=8;if(t>=R.spiel10-.05){const u=back(seg(t,R.spiel10-.05,R.spiel10+.35));el.style.opacity=1;
    el.style.transform=`translate(260px,${L(-900,250,u)}px) rotate(${L(-12,-2,u)}deg) scale(${L(.5,1,eo(seg(t,R.spiel10-.05,R.spiel10+.35)))})`}else el.style.opacity=0}
  pc('oMk',R.zuerst-.05,R.END+1,190,900,-2,{z:9});
  {const el=$('ring');if(t>=R.gegen10&&t<R.END+1){const xs=[115,285,455,625,795,965],seq=[0,2,4,1,5,3,0,4,2,3];const per=(R.zuerst-R.gegen10)/seq.length;
      const k=Math.min(seq.length-1,Math.floor((t-R.gegen10)/per));const x=xs[seq[k]];el.style.opacity=1;
      const lock=t>=R.zuerst?eo(seg(t,R.zuerst,R.zuerst+.25)):0;el.style.transform=`translate(${x-150}px,${1100}px) scale(${L(.62,.66,lock)+(lock>0&&lock<1?Math.sin(lock*Math.PI)*.08:0)})`;el.style.transformOrigin='150px 190px'}else el.style.opacity=0}
  caption(t);
};
setT(0);
</script></body></html>"""
HTML = HTML_HEAD + JS.replace('__R__', RJSON).replace('__CAP__', CAPJSON).replace('__SC__', SJS).replace('__CSS__', CSSJS)
