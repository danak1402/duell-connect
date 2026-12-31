
# ---------- Reel 31 „QR-Panzer“: gezeichnete Wüste, dann Duell auf Filz ----------
import random
rnd = random.Random(7)
def qr_svg(seed, size):
    r = random.Random(seed); n = 21; cells = []
    for y in range(n):
        for x in range(n):
            fz = (x < 8 and y < 8) or (x > 12 and y < 8) or (x < 8 and y > 12)
            if not fz and r.random() < .5: cells.append(f'M{x},{y}h1v1h-1z')
    fp = ''.join(f'M{x},{y}h7v7h-7zM{x+1},{y+1}v5h5v-5zM{x+2},{y+2}h3v3h-3z' for x, y in [(0, 0), (14, 0), (0, 14)])
    return (f'<svg width="{size}" height="{size}" viewBox="-1.5 -1.5 24 24"><rect x="-1.5" y="-1.5" width="24" height="24" fill="#f4f2ec"/>'
            f'<path d="{"".join(cells)}{fp}" fill="#141414" fill-rule="evenodd"/></svg>')
# QR-Positionen auf dem Panzer (Panzer-Koordinaten 0..800 x 0..360, Panzer bei x 150, y 1040, Skala 1)
TX, TY = 150, 1040
zones = [(70, 172, 680, 58, 44), (130, 145, 560, 28, 26), (285, 78, 300, 56, 40)]
QRS = []
for (zx, zy, zw, zh, s) in zones:
    cols = int(zw // (s + 6)); rows = max(1, int(zh // (s + 4)))
    for ry in range(rows):
        for cx in range(cols):
            QRS.append((TX + zx + cx * (s + 6) + rnd.uniform(-3, 3), TY + zy + ry * (s + 4) + rnd.uniform(-2, 2), s, rnd.uniform(-9, 9)))
wheel_x = [110 + k * 96.5 for k in range(7)]
for wx in wheel_x: QRS.append((TX + wx - 13, TY + 272, 26, rnd.uniform(-20, 20)))
for bx in [-100, -40, 20, 80]: QRS.append((TX + bx, TY + 100, 20, rnd.uniform(-6, 6)))
first = min(range(len(QRS)), key=lambda k: abs(QRS[k][0] - (TX + 700)) + abs(QRS[k][1] - (TY + 180)))
order = [first] + [k for k in range(len(QRS)) if k != first]
rnd.shuffle(order[1:]) if False else None
QR_HTML = ''.join(f'<div class="wq" id="q{k}" style="left:{x:.0f}px;top:{y:.0f}px;transform:rotate({r:.1f}deg)">{qr_svg(k, s)}</div>' for k, (x, y, s, r) in enumerate(QRS))
QR_ORDER = order
TANK = f'''<svg id="w_tank" class="wl" style="left:{TX - 140}px;top:{TY - 70}px" width="960" height="460" viewBox="-140 -70 960 460">
<defs><linearGradient id="gh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cbb887"/><stop offset="1" stop-color="#8d7d52"/></linearGradient>
<linearGradient id="gt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d3c091"/><stop offset=".6" stop-color="#a8955f"/><stop offset="1" stop-color="#857447"/></linearGradient>
<radialGradient id="gw" cx=".4" cy=".35"><stop offset="0" stop-color="#7d7560"/><stop offset="1" stop-color="#34302a"/></radialGradient>
<filter id="bl"><feGaussianBlur stdDeviation="7"/></filter></defs>
<ellipse cx="400" cy="342" rx="420" ry="22" fill="rgba(40,20,5,.45)" filter="url(#bl)"/>
<rect x="38" y="228" width="724" height="104" rx="52" fill="#2b2823"/>
<g stroke="#46413a" stroke-width="5">{''.join(f'<line x1="{60 + k * 22}" y1="232" x2="{60 + k * 22}" y2="244"/><line x1="{60 + k * 22}" y1="318" x2="{60 + k * 22}" y2="328"/>' for k in range(31))}</g>
{''.join(f'<circle cx="{wx}" cy="285" r="40" fill="url(#gw)"/><circle cx="{wx}" cy="285" r="26" fill="none" stroke="#24211d" stroke-width="4"/><circle cx="{wx}" cy="285" r="11" fill="#22201c"/>' for wx in wheel_x)}
<path d="M18,240 L62,176 L762,176 L792,240 Z" fill="url(#gh)"/>
<rect x="55" y="168" width="702" height="70" fill="#a8955f"/><g stroke="#7a6b44" stroke-width="3">{''.join(f'<line x1="{55 + k * 117}" y1="168" x2="{55 + k * 117}" y2="238"/>' for k in range(1, 6))}</g>
<rect x="55" y="168" width="702" height="7" fill="#c9b684"/>
<path d="M72,168 L122,138 L702,138 L742,168 Z" fill="#c2ae7c"/>
<path d="M232,140 L272,70 L560,62 L604,100 L612,140 Z" fill="url(#gt)"/>
<path d="M272,70 L560,62 L568,74 L280,82 Z" fill="#dccb9d" opacity=".7"/>
<rect x="168" y="92" width="72" height="42" rx="6" fill="#8f7f55"/>
<rect x="-118" y="104" width="300" height="17" rx="3" fill="#7c6e4a"/><rect x="-132" y="98" width="30" height="28" rx="4" fill="#6b5f40"/>
<ellipse cx="470" cy="64" rx="38" ry="9" fill="#8a7a50"/><line x1="562" y1="64" x2="600" y2="-60" stroke="#3b372f" stroke-width="3"/>
<rect x="640" y="146" width="50" height="16" rx="3" fill="#8d7d52"/></svg>'''
SOLDIER = '''<svg id="w_sold" class="wl" width="200" height="360" viewBox="0 0 200 360">
<defs><linearGradient id="gs" x1="0" x2="1"><stop offset="0" stop-color="#5a6340"/><stop offset="1" stop-color="#3e452c"/></linearGradient></defs>
<ellipse cx="100" cy="352" rx="70" ry="9" fill="rgba(40,20,5,.4)"/>
<path d="M70,200 L64,345 L92,345 L100,240 L108,345 L136,345 L130,200 Z" fill="#454c31"/>
<rect x="60" y="345" width="34" height="12" rx="4" fill="#2a2620"/><rect x="106" y="345" width="34" height="12" rx="4" fill="#2a2620"/>
<path d="M58,110 Q100,92 142,110 L136,210 L64,210 Z" fill="url(#gs)"/>
<rect x="72" y="140" width="56" height="44" rx="6" fill="#4b5335"/>
<ellipse cx="100" cy="78" rx="27" ry="30" fill="#c99a74"/>
<path d="M66,72 Q66,36 100,34 Q134,36 134,72 L140,76 L60,76 Z" fill="#4d5634"/>
<g id="w_arm"><path d="M62,118 L30,190" stroke="#4a5233" stroke-width="22" stroke-linecap="round"/><circle cx="30" cy="192" r="11" fill="#c99a74"/></g>
<path d="M138,118 L150,200" stroke="#4a5233" stroke-width="22" stroke-linecap="round"/></svg>'''
DRONE = '''<svg id="w_drone" class="wl" width="300" height="140" viewBox="0 0 300 140">
<defs><linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d7176"/><stop offset="1" stop-color="#2e3134"/></linearGradient></defs>
<line x1="60" y1="52" x2="240" y2="52" stroke="#33363a" stroke-width="10"/><line x1="40" y1="44" x2="110" y2="62" stroke="#3a3d41" stroke-width="9"/><line x1="260" y1="44" x2="190" y2="62" stroke="#3a3d41" stroke-width="9"/>
<rect x="34" y="30" width="10" height="20" fill="#26282b"/><rect x="256" y="30" width="10" height="20" fill="#26282b"/>
<ellipse class="rot" cx="39" cy="28" rx="44" ry="5" fill="rgba(30,30,30,.45)"/><ellipse class="rot" cx="261" cy="28" rx="44" ry="5" fill="rgba(30,30,30,.45)"/>
<path d="M105,48 Q150,30 195,48 L188,82 Q150,94 112,82 Z" fill="url(#gd)"/>
<circle cx="150" cy="98" r="15" fill="#1d1f21"/><circle cx="150" cy="98" r="7" fill="#3b6b8f"/><circle cx="147" cy="95" r="2.5" fill="#cfe6ff"/>
<rect x="128" y="84" width="10" height="26" fill="#2a2c2f"/><rect x="162" y="84" width="10" height="26" fill="#2a2c2f"/></svg>'''
BG = '''<svg class="wl" style="left:-200px;top:-200px" width="1480" height="2900" viewBox="-200 -200 1480 2900">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6f9fc4"/><stop offset=".55" stop-color="#bcd3df"/><stop offset="1" stop-color="#f1dcb8"/></linearGradient>
<radialGradient id="sun" cx=".75" cy=".22" r=".35"><stop offset="0" stop-color="rgba(255,245,215,.9)"/><stop offset="1" stop-color="rgba(255,245,215,0)"/></radialGradient>
<linearGradient id="sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0b27c"/><stop offset=".4" stop-color="#cf9a62"/><stop offset="1" stop-color="#a86f3e"/></linearGradient>
<filter id="grainS"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .22  0 0 0 0 .1  0 0 0 .35 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="haze"><feGaussianBlur stdDeviation="3"/></filter></defs>
<rect x="-200" y="-200" width="1480" height="1380" fill="url(#sky)"/><rect x="-200" y="-200" width="1480" height="1380" fill="url(#sun)"/>
<path d="M-200,1010 L-60,1010 L-10,880 L170,870 L220,1010 L520,1010 L560,930 L700,925 L740,1010 L1280,1010 L1280,1180 L-200,1180 Z" fill="#c48a5a" opacity=".55" filter="url(#haze)"/>
<path d="M-200,1060 L780,1040 L830,955 L990,948 L1030,1045 L1280,1050 L1280,1180 L-200,1180 Z" fill="#b97e4e" opacity=".75" filter="url(#haze)"/>
<path d="M-200,1100 Q300,1060 700,1095 T1280,1090 L1280,2700 L-200,2700 Z" fill="url(#sand)"/>
<path d="M-200,1100 Q300,1060 700,1095 T1280,1090 L1280,2700 L-200,2700 Z" fill="#000" filter="url(#grainS)" opacity=".9"/>
<path d="M-200,1520 Q250,1460 640,1530 T1280,1500" fill="none" stroke="rgba(255,235,200,.25)" stroke-width="18"/>
<path d="M-200,1760 Q350,1700 760,1770 T1280,1740" fill="none" stroke="rgba(90,50,20,.18)" stroke-width="22"/>
<g fill="#7a8a4a" opacity=".8"><path d="M120,1560 l8,-30 l6,30 l10,-24 l2,26 z"/><path d="M880,1640 l8,-34 l6,34 l10,-26 l2,28 z"/><path d="M420,1820 l8,-30 l6,30 l10,-24 l2,26 z"/></g></svg>'''
SMOKE = ''.join(f'<div class="smk" id="sm{k}"></div>' for k in range(14))
# Drohnen-Cam: Panzer von oben
TOPQ = []
for c in range(3):
    for r in range(7): TOPQ.append((380 + c * 112 + rnd.uniform(-5, 5), 560 + r * 104 + rnd.uniform(-5, 5), 88, rnd.uniform(-8, 8)))
for (dx, dy) in [(-70, -60), (20, -70), (-60, 30), (30, 25)]: TOPQ.append((540 + dx, 920 + dy, 72, rnd.uniform(-10, 10)))
LOCK = 9
CAMQ = ''.join(f'<div class="wq" style="opacity:1;left:{x:.0f}px;top:{y:.0f}px;transform:rotate({r:.1f}deg)">{qr_svg(500 + k, s)}</div>' for k, (x, y, s, r) in enumerate(TOPQ))
LX, LY, LS = TOPQ[LOCK][0] + TOPQ[LOCK][2] / 2, TOPQ[LOCK][1] + TOPQ[LOCK][2] / 2, TOPQ[LOCK][2]
CAMVIEW = f'''<div id="w_cam"><div id="w_camworld">
<div style="position:absolute;inset:-300px;background:radial-gradient(ellipse at 50% 45%,#cfa673,#a77748);"></div>
<div style="position:absolute;inset:-300px;background:repeating-linear-gradient(115deg,rgba(255,240,210,.06) 0 40px,rgba(80,40,10,.05) 40px 90px)"></div>
<div style="position:absolute;left:300px;top:430px;width:480px;height:1000px;border-radius:40px;background:rgba(40,20,5,.35);filter:blur(16px);transform:translate(30px,30px)"></div>
<div style="position:absolute;left:300px;top:430px;width:90px;height:1000px;border-radius:30px;background:repeating-linear-gradient(0deg,#2b2823 0 18px,#46413a 18px 26px)"></div>
<div style="position:absolute;left:690px;top:430px;width:90px;height:1000px;border-radius:30px;background:repeating-linear-gradient(0deg,#2b2823 0 18px,#46413a 18px 26px)"></div>
<div style="position:absolute;left:360px;top:470px;width:360px;height:920px;border-radius:24px;background:linear-gradient(90deg,#9a8857,#c6b37f 45%,#a5925f)"></div>
<div style="position:absolute;left:520px;top:90px;width:40px;height:640px;border-radius:8px;background:linear-gradient(90deg,#6e6143,#8d7d55,#6e6143)"></div>
<div style="position:absolute;left:400px;top:780px;width:280px;height:280px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#d3c091,#9c8a5c)"></div>
{CAMQ}</div>
<div id="w_tint"></div><div id="w_scan"></div>
<div class="hud" style="left:60px;top:470px">● DROHNEN-CAM 07</div><div class="hud" style="right:60px;top:470px">ALT 42 M</div>
<div class="hud" style="left:60px;bottom:200px">ZOOM <span id="w_zoom">1.0</span>X</div><div class="hud" style="right:60px;bottom:200px">SCAN AKTIV</div>
<div id="w_cross"></div>
<div id="w_box"><i></i><i></i><i></i><i></i><b id="w_boxlbl">QR ERKANNT</b></div>
<div id="w_pop"><div class="hud" style="position:static;font-size:30px;color:#9fd6a0">Link wird geöffnet …</div>
<div style="font:600 64px 'IBM Plex Mono';color:#fff;margin:18px 0 22px">duell</div><div style="height:12px;background:#2f3a30;border-radius:6px;overflow:hidden"><div id="w_bar" style="height:100%;width:0;background:#7be07f"></div></div></div>
<div id="w_flash"></div></div>'''
WAR = f'''<div id="war"><div id="wscreen"><div id="wworld">{BG}{TANK}<div id="wqr">{QR_HTML}</div>{SOLDIER}{DRONE}<div id="beam"></div>{SMOKE}<div id="wfl"></div></div>{CAMVIEW}</div></div>'''

# ---------- Duell-Teil (Papier auf Filz) ----------
def tag(n): return f'<div class="piece" id="t_{n.lower()}" style="filter:drop-shadow(3px 5px 4px rgba(0,0,0,.3));transform-origin:0 0"><div style="background:{PAPER};border-radius:10px;padding:2px 16px;font:700 40px/1.2 Oswald;text-transform:uppercase;color:{INK};white-space:nowrap">{n}</div></div>'
LOGO = bon('logo', 700, f'''<div class="sm" style="text-align:center">Das neue Spiel</div>
 <div style="font:700 200px/1.05 Oswald;text-transform:uppercase;text-align:center">Du<span style="color:{RED}">ell</span></div>
 <div style="font:700 50px/1.2 Oswald;text-transform:uppercase;text-align:center">Dein neues Lieblingsspiel</div>
 <div class="sm" style="text-align:center;margin-top:8px">für die ganze Freundesgruppe</div>''')
GAMES = ['Flaggen', 'Höher oder tiefer', 'Takt halten', 'Zahlen merken', 'Wort, nicht Farbe', 'Pi mal Daumen', 'Emoji-Kino']
GAME = bon('gm', 660, f'''<div class="sm" style="display:flex;justify-content:space-between"><span>Duell</span><span>Minigame</span></div>
 <div style="height:120px;overflow:hidden;position:relative;margin-top:10px"><div id="gmlist" style="position:absolute;left:0;right:0;top:0">
 {''.join(f'<div style="height:120px;font:700 72px/120px Oswald;white-space:nowrap;text-transform:uppercase;text-align:center">{g}</div>' for g in GAMES)}</div></div>
 <div class="sm" style="text-align:center;margin-top:6px"><span id="gmn">1</span> von 26</div>''')
PICKS = [('Mia', 'Max'), ('Jan', 'Lena'), ('Kim', 'Max')]
SLIPS = ''.join(f'''<div class="piece" id="tp{k}" style="width:200px"><div class="paper" style="padding:10px 8px 14px;text-align:center"><div class="sm" style="font-size:16px">{a} tippt</div>
 <div style="font:700 60px/1.2 Oswald;text-transform:uppercase;color:{RED if b == 'Max' else INK}">{b}</div></div>{D.teeth(200, 14)}</div>''' for k, (a, b) in enumerate(PICKS))
CHIPS = ''.join(f'<div class="piece" id="ch{k}" style="filter:none;font:700 64px/1 Oswald;color:{GOLD};text-shadow:0 5px 0 rgba(0,0,0,.35)">+P</div>' for k in range(6))
PLUS = ''.join(f'<div class="piece" id="pl{k}" style="filter:none;font:700 44px/1 Oswald;color:{GOLD};text-transform:uppercase;text-shadow:0 4px 0 rgba(0,0,0,.35);white-space:nowrap">+ Punkte</div>' for k in range(2))
END2 = zet('end', 700, f'''<div style="text-align:center"><div class="sm" style="font-size:30px">Das neue Spiel</div>
 <div style="font:700 170px/1.1 Oswald;text-transform:uppercase">Du<span style="color:{RED}">ell</span></div>
 <div style="font:700 56px/1.2 Oswald;text-transform:uppercase">Zwei treten an.<br>Alle tippen.</div>{D.barcode(13, 560, 56)}</div>''')
APP = f'''<div class="piece" id="app" style="filter:none;width:700px;display:flex;align-items:center;gap:24px;justify-content:center"><img src="file:///home/claude/duell/assets/AppIcon-1024.png" style="width:130px;height:130px;border-radius:30px;box-shadow:0 12px 20px rgba(0,0,0,.4)">
 <div style="color:{PAPER};text-shadow:0 4px 0 rgba(0,0,0,.35)"><div style="font:700 70px/1.15 Oswald;text-transform:uppercase">Duell App</div><div style="font:500 30px 'IBM Plex Mono';letter-spacing:.12em;text-transform:uppercase;margin-top:6px">Link in der Bio</div></div></div>'''
CONF = ''.join(f'<i class="cf" style="background:{c};width:{14+k%3*6}px;height:{8+k%2*6}px"></i>' for k, c in enumerate([PAPER, RED, SAND, PAPER, RED, GOLD] * 9))
EXTRA_CSS = f"""#th{{position:absolute;left:40px;right:40px;top:30px;text-align:center;white-space:nowrap;font:700 80px/1.1 Oswald;text-transform:uppercase;color:{PAPER};text-shadow:0 8px 0 rgba(0,0,0,.45),0 0 24px rgba(0,0,0,.4);z-index:41;opacity:0}}
#th b{{color:{GOLD}}}
#war{{position:absolute;left:-161px;top:-287.5px;width:1500px;height:2667px;overflow:hidden;z-index:20}}
#wscreen{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform:scale(1.38889);transform-origin:0 0;overflow:hidden}}
#wworld{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}}
.wl{{position:absolute;left:0;top:0}} .wq{{position:absolute;box-shadow:2px 3px 4px rgba(0,0,0,.35);line-height:0;opacity:0}}
#beam{{position:absolute;left:0;top:0;width:520px;height:640px;clip-path:polygon(45% 0,55% 0,100% 100%,0 100%);background:linear-gradient(180deg,rgba(120,255,130,.55),rgba(120,255,130,.08));opacity:0;transform-origin:50% 0}}
.smk{{position:absolute;left:0;top:0;width:240px;height:240px;border-radius:50%;background:radial-gradient(circle at 45% 40%,rgba(92,86,80,1),rgba(52,48,45,.95) 55%,rgba(52,48,45,0) 72%);opacity:0}}
#wfl{{position:absolute;left:0;top:0;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle,rgba(255,230,160,1),rgba(255,140,40,.8) 35%,rgba(255,100,20,0) 70%);opacity:0}}
#w_cam{{position:absolute;inset:0;opacity:0;overflow:hidden;background:#a77748}}
#w_camworld{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0}}
#w_tint{{position:absolute;inset:0;background:rgba(50,90,50,.28);mix-blend-mode:multiply}}
#w_scan{{position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.12) 0 2px,rgba(0,0,0,0) 2px 5px)}}
.hud{{position:absolute;font:500 30px 'IBM Plex Mono';letter-spacing:.1em;color:#a6f0a8;text-shadow:0 0 8px rgba(80,255,90,.5)}}
#w_cross{{position:absolute;left:510px;top:930px;width:60px;height:60px;border:3px solid rgba(166,240,168,.8);border-radius:50%}}
#w_box{{position:absolute;left:0;top:0;width:200px;height:200px}}
#w_box i{{position:absolute;width:44px;height:44px;border:6px solid #8ff092}}
#w_box i:nth-child(1){{left:0;top:0;border-right:0;border-bottom:0}} #w_box i:nth-child(2){{right:0;top:0;border-left:0;border-bottom:0}}
#w_box i:nth-child(3){{left:0;bottom:0;border-right:0;border-top:0}} #w_box i:nth-child(4){{right:0;bottom:0;border-left:0;border-top:0}}
#w_boxlbl{{position:absolute;left:50%;top:100%;transform:translate(-50%,14px);font:600 30px 'IBM Plex Mono';color:#0d2a0e;background:#8ff092;padding:4px 14px;white-space:nowrap;opacity:0}}
#w_pop{{position:absolute;left:150px;top:1180px;width:780px;padding:34px 40px;background:rgba(10,18,12,.88);border:3px solid #7be07f;border-radius:18px;opacity:0}}
#w_flash{{position:absolute;inset:0;background:#fff;opacity:0}}
</style>"""
BODY_HTML = f"""<div class="safe">{WAR}<div id="stage">
 {''.join(figure(n, c) for n, c in [('lena', RED), ('max', NAVY), ('mia', BROWN), ('jan', SAND), ('kim', GOLD)])}{''.join(tag(n) for n in ['Lena', 'Max', 'Mia', 'Jan', 'Kim'])}
 {LOGO}{GAME}{stamp('vs', 'VS', 110)}{SLIPS}{stamp('won', 'Gewonnen', 80)}{CHIPS}{PLUS}{END2}{APP}{CONF}
 <div id="dim"></div><div id="flash"></div></div>
 <div id="th">Soldaten kleben jetzt<br><b>QR-Codes</b> auf Panzer</div>
 <div id="cap"></div>
</div><div id="grain"></div>
"""
SCENE_JS = r"""
const QO=__QO__,NQ=QO.length,QXY=__QXY__,LOCK=__LOCK__;
function figT(id,x,yb,s,o={}){fig(id,x,yb,s,o);const e=$('t_'+id);e.style.opacity=o.op===undefined?1:o.op;e.style.zIndex=(o.z||7)+1;e.style.transform=`translate(${x}px,${yb+8}px) scale(${s*.9}) translateX(-50%)`}
function place(id,x,y,o={}){const e=$(id);e.style.opacity=o.op===undefined?1:o.op;e.style.transform=`translate(${x}px,${y}px) rotate(${o.r||0}deg) scale(${o.s||1})`}
function qrCount(t){if(t<R.kleben+.25)return 0;if(t<R.unz)return 1;if(t<CUTS[1])return 1+Math.floor(sg(t,R.unz,CUTS[1])*14);if(t<R.ecke+.4)return 15+Math.floor(sg(t,CUTS[1],R.ecke+.4)*(NQ-15));return NQ}
window.setT=function(t){t_=t;
  let wx=0,bl=0;CUTS.slice(1,-1).forEach(c=>{if(t>=c-.18&&t<c){const v=eio(sg(t,c-.18,c));wx=-v*240;bl=v*9}else if(t>=c&&t<c+.3){const v=1-eo(sg(t,c,c+.3));wx=v*240;bl=v*9}});
  const war=t<CUTS[5];$('war').style.opacity=war?1:0;$('stage').style.opacity=war?0:1;
  $('th').style.opacity=t<4.05?1:Math.max(0,1-(t-4.05)/.25);$('th').style.transform=`scale(${t<.25?L(1.25,1,eo(sg(t,0,.25))):1})`;
  $('cap').style.visibility=t<4.3?'hidden':'visible';
  if(war){
    // Kamera Wüste
    let cx=540,cy=1200,s=1.0;const sh=shk(t,R.kleben+.25,8)+shk(t,R.erwischt,22)+shk(t,R.qr2,6);
    if(t<CUTS[1]){s=L(1.0,1.08,sg(t,0,CUTS[1]));cy=1220}
    else if(t<CUTS[2]){const u=eio(sg(t,R.ecke-.6,R.ecke+.4));s=L(1.25,1.7,u);cx=L(620,330,u);cy=L(1220,1330,u)}
    else if(t<CUTS[3]){s=L(.82,.9,sg(t,CUTS[2],CUTS[3]));cy=1060}
    else{s=L(.9,1.0,sg(t,CUTS[3],CUTS[4]));cy=1100}
    $('wworld').style.transform=`translate(${540-cx*s+wx+sh}px,${960-cy*s+sh*.5}px) scale(${s})`;$('wworld').style.filter=bl>.5?`blur(${bl}px)`:'none';
    // QR-Codes
    const before=t>=CUTS[2]&&t<CUTS[3];const n=before?0:(t>=CUTS[3]?NQ:qrCount(t));
    QO.forEach((k,i)=>{const e=$('q'+k);if(i>=n){e.style.opacity=0;return}const a=(i===0?R.kleben+.25:0);e.style.opacity=1;
      const born=i===0?R.kleben+.25:(i<15?L(R.unz,CUTS[1],(i-1)/14):L(CUTS[1],R.ecke+.4,(i-15)/(NQ-15)));const u=sg(t,born,born+.14);
      const base=e.dataset.r||(e.dataset.r=(e.style.transform.match(/-?[\d.]+/)||[0])[0]);e.style.transform=`rotate(${base}deg) scale(${t>=CUTS[3]?1:L(1.6,1,eo(u))})`});
    // Panzer abdunkeln nach Treffer
    const hit=before&&t>=R.erwischt;$('w_tank').style.filter=hit?`brightness(${L(1,.55,sg(t,R.erwischt,R.erwischt+.6))})`:'none';
    // Soldat
    if(t<CUTS[2]&&t<CUTS[1]){const arm=t<R.kleben-.3?0:(t<R.kleben+.25?sg(t,R.kleben-.3,R.kleben+.25):1-sg(t,R.kleben+.5,R.kleben+.9));
      place('w_sold',TXs(),1100);$('w_arm').style.transform=`rotate(${L(0,55,eio(arm))}deg)`;$('w_arm').style.transformOrigin='62px 118px'}else $('w_sold').style.opacity=0;
    // Drohne
    const rot=Math.sin(t*90)>0?1:.55;document.querySelectorAll('.rot').forEach(e=>e.setAttribute('rx',44*rot));
    if(before){const u=eio(sg(t,R.feind-.3,R.erwischt-.25)),dv=eio(sg(t,R.erwischt-.25,R.erwischt));
      const dx=L(1150,560,u),dy=L(420,760,u)+dv*330;place('w_drone',dx-150,dy-70,{op:t<R.erwischt?1:0,r:L(0,-12,u)+dv*-25})}
    else if(t>=CUTS[3]){const u=eio(sg(t,CUTS[3],R.scannen1));const hv=Math.sin(t*3)*10;place('w_drone',L(1150,600,u)-150,L(500,700,u)-70+hv,{r:L(-12,0,u)});
      const bm=sg(t,R.scannen1,R.scannen1+.3);place('beam',600-260,700+40+hv,{op:bm*(.75+.25*Math.sin(t*14))})}
    else $('w_drone').style.opacity=0;
    if(!(t>=CUTS[3]))$('beam').style.opacity=0;
    // Rauch und Blitz
    document.querySelectorAll('.smk').forEach((e,i)=>{if(!before||t<R.erwischt){e.style.opacity=0;return}const u=t-R.erwischt-i*.03;if(u<0){e.style.opacity=0;return}
      const ang=RNG(i)*Math.PI*2,r=60+RNG(i+4)*120,gx=560+Math.cos(ang)*r*Math.min(1,u*2),gy=1080+Math.sin(ang)*r*.6*Math.min(1,u*2)-u*120;
      e.style.opacity=Math.min(1,u*5)*(1-sg(u,1.8,3));e.style.transform=`translate(${gx-120}px,${gy-120}px) scale(${.5+Math.min(1.6,u*1.4)})`});
    const fu=sg(t,R.erwischt,R.erwischt+.35);place('wfl',560-350,1100-350,{op:before&&fu>0&&fu<1?1-fu:0,s:.6+fu});
    // Drohnen-Cam
    const cam=t>=CUTS[4];$('w_cam').style.opacity=cam?1:0;
    if(cam){const z=eio(sg(t,R.qr2,R.landen)),zs=L(1,1.7,z),fx=L(540,QXY[0],z),fy=L(960,QXY[1],z);
      $('w_camworld').style.transform=`translate(${540-fx*zs+Math.sin(t*2.1)*6}px,${960-fy*zs+Math.cos(t*1.7)*6}px) scale(${zs})`;$('w_zoom').textContent=zs.toFixed(1);
      const seek=sg(t,CUTS[4]+.1,R.qr2),bx=L(300,QXY[0],eio(seek))+Math.sin(t*9)*(1-seek)*60,by=L(700,QXY[1],eio(seek))+Math.cos(t*7)*(1-seek)*60;
      const bsx=540+(bx-fx)*zs,bsy=960+(by-fy)*zs,bw=L(240,QXY[2]+30,seek)*zs;
      const b=$('w_box');b.style.transform=`translate(${bsx-bw/2}px,${bsy-bw/2}px)`;b.style.width=bw+'px';b.style.height=bw+'px';
      $('w_boxlbl').style.opacity=t>=R.qr2+.05?1:0;
      $('w_pop').style.opacity=t>=R.landen?1:0;$('w_pop').style.transform=`scale(${t>=R.landen?L(.8,1,back(sg(t,R.landen,R.landen+.3))):1})`;
      $('w_bar').style.width=(sg(t,R.landen+.1,CUTS[5]-.1)*100)+'%';
      $('w_flash').style.opacity=t>=CUTS[5]-.15?sg(t,CUTS[5]-.15,CUTS[5]):0}
  }
  // ---------- Duell-Teil ----------
  ['lena','max','mia','jan','kim'].forEach(f=>{$(f).style.opacity=0;$('t_'+f).style.opacity=0});
  const sh2=shk(t,R.duell1,14)+shk(t,R.zufaellig,6)+shk(t,R.geschickt,8)+shk(t,R.laut,10)+shk(t,R.person,12);
  const st=$('stage');st.style.transformOrigin='0 0';st.style.transform=`translate(${540-540*1.25+sh2+(war?0:wx)}px,${960-1050*1.25+sh2*.4}px) scale(1.25)`;st.style.filter=!war&&bl>.5?`blur(${bl}px)`:'none';
  $('flash').style.opacity=t>=CUTS[5]&&t<CUTS[5]+.5?1-sg(t,CUTS[5],CUTS[5]+.5):0;
  pc('logo',CUTS[5],CUTS[6],190,760,-1,{pop:.4,z:9,d:.4});
  if(t>=CUTS[5]+.1&&t<CUTS[5]+2.4)confetti(t,CUTS[5]+.1,540,900,800);else if(t<CUTS[9])confetti(t,-9,0,0,0);
  // Ziehung
  if(t>=CUTS[6]&&t<CUTS[8]){const s5=t<CUTS[7];
    const pa=eio(sg(t,R.zufaellig,R.zufaellig+.5));
    figT('lena',L(-200,330,pa),1600,.9,{look:1,z:8,hy:hop(t,R.zufaellig+.4,.3,30)[0]});figT('max',L(1280,750,pa),1600,.9,{look:-1,z:8,hy:hop(t,R.zufaellig+.5,.3,30)[0]});
    pc('vs',R.zufaellig+.5,CUTS[8],455,1360,-5,{pop:1.6,z:9,d:.35})}
  else $('vs').style.opacity=0;
  if(pc('gm',R.in_?R.in_:R.zufaellig+.2,CUTS[7],210,640,-1,{from:-900,z:9,out:'up'})){const u=sg(t,R.zufaellig+.3,R.geschickt);const k=Math.min(6,Math.floor(eo(u)*6.999));
    $('gmlist').style.top=(-k*120)+'px';$('gmn').textContent=u>=1?'1':String(1+Math.floor((u*97)%26))}
  // Tippen
  if(t>=CUTS[7]&&t<CUTS[9]){const T=[[220,'mia'],[540,'jan'],[860,'kim']];
    T.forEach((p,k)=>{const a=CUTS[7]+k*.1;if(t<a)return;const o={look:0,up:1,z:6};const h=hop(t,a,.3,30);o.hy=h[0];
      const hl=hop(t,R.laut+k*.3,.3,45);if(t>=R.laut)o.hy=hl[0];figT(p[1],p[0],1050,.55,o);
      const on=pc('tp'+k,R.laut-.05+k*.3,CUTS[9],p[0]-100,660,[-4,3,-3][k],{from:-600,z:9,d:.3});
      if(on&&t>=R.holst){const ok=k!==1;$('tp'+k).style.filter=ok?`drop-shadow(0 0 ${L(0,22,sg(t,R.holst+.4,R.holst+.8))}px ${'#F2C14E'})`:'grayscale(1)';if(!ok)$('tp'+k).style.opacity=.5}
      else if(on)$('tp'+k).style.filter='none'});}
  else ['tp0','tp1','tp2'].forEach(i=>$(i).style.opacity=0);
  if(t>=CUTS[8]&&t<CUTS[9]){figT('lena',330,1600,.9,{look:1,blink:t>=R.person?.5:0,rot:t>=R.person?-5:0,z:8});figT('max',750,1600,.9,{look:-1,up:1,z:8,hy:t>=R.person?hop(t,R.person,.4,60)[0]:0})}
  pc('won',R.person-.05,CUTS[9],560,1260,-8,{pop:1.7,z:10,d:.35});
  // Punkte fliegen von Max zu Mia und Kim
  [0,1,2,3,4,5].forEach(k=>{const tgt=k%2?860:220,a=R.holst+k*.06,u=eio(sg(t,a,a+.55));if(t<a||t>=CUTS[9]||u>=1){$('ch'+k).style.opacity=0;return}
    place('ch'+k,L(740,tgt,u)-30,L(1200,720,u)-60*Math.sin(u*Math.PI),{s:L(.6,1,u)});$('ch'+k).style.zIndex=11});
  [[0,220],[1,860]].forEach(([k,x])=>{pc('pl'+k,R.holst+.6,CUTS[9],x-90,570,0,{pop:.4,z:11,d:.3})});
  // Ende
  pc('end',CUTS[9]+.02,R.END+1,190,620,-1,{from:-1100,z:10});
  pc('app',R.duell2,R.END+1,190,1330,0,{pop:.5,z:10});
  if(t>=R.bio)confetti(t,R.bio,540,850,850);else if(t>=CUTS[9])confetti(t,-9,0,0,0);
  caption(t);
};
function TXs(){return 880}
setT(0);
</script></body></html>"""
SCENE_JS = SCENE_JS.replace('__QO__', json.dumps(QR_ORDER)).replace('__QXY__', json.dumps([LX, LY, LS])).replace('__LOCK__', str(LOCK))
