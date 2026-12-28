import asyncio, sys
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'; OUT = '/home/claude/work/hof'
INK, PAPER, RED, MUTE = '#2a2622', '#F3F0E8', '#B3341F', '#5E584D'
def zet(w, inner, pad):
    return f'{D.edge(w,"top")}<div style="background:{PAPER};padding:{pad}">{inner}</div>{D.edge(w,"bottom")}'
def tipp(w, inner, pad):
    return f'<div style="background:{PAPER};padding:{pad}">{inner}</div>{D.teeth(w,16)}'
CSS = f"""@import url('file://{A}/fonts.css');*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;overflow:hidden;position:relative;background:url('file://{A}/felt/felt-gruen.png');background-size:cover;font-family:'IBM Plex Mono';color:{INK}}}
.p{{position:absolute;filter:drop-shadow(10px 16px 12px rgba(0,0,0,.35))}}
.sm{{font:500 26px/1.3 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE}}}
.foot{{position:absolute;left:0;right:0;bottom:250px;display:flex;justify-content:center;align-items:center;gap:22px;color:{PAPER}}}
.foot img{{width:96px;height:96px;border-radius:22px}} .foot b{{display:block;font:700 52px/1 Oswald;text-transform:uppercase}} .foot span{{display:block;font:500 24px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;margin-top:6px}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.5}}"""
FOOT = '<div class="foot"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div><b>Duell App</b><span>Jetzt im App Store</span></div></div>'
def page(body, w=1080, h=1920):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style></head><body>{body}<div id="grain"></div></body></html>'

steps = [('1', 'Highscore in der Duell App aufstellen'), ('2', 'Screenshot machen'), ('3', 'Per DM an uns schicken')]
step_html = ''.join(f'<div class="p" style="left:{150+i*12}px;top:{760+i*250}px;width:780px;transform:rotate({[-1.6,1.2,-1.0][i]}deg)">{tipp(780, f"<div style=\'display:flex;align-items:center;gap:30px\'><div style=\'font:700 120px/1 Oswald;color:{RED};width:80px\'>{n}</div><div style=\'font:700 60px/1.05 Oswald;text-transform:uppercase\'>{t}</div></div>", "26px 34px 30px")}</div>' for i, (n, t) in enumerate(steps))
INTRO = page(f'''<div class="p" style="left:0;right:0;top:250px;text-align:center;filter:drop-shadow(0 8px 0 rgba(0,0,0,.3))">
<div style="font:700 210px/0.92 Oswald;color:{PAPER};text-transform:uppercase">Hall of<br><span style="color:#F2C14E">Fame</span></div>
<div style="font:500 30px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:{PAPER};margin-top:26px">So kommst du rein</div></div>
{step_html}
<div class="p" style="left:170px;top:1500px;width:740px;transform:rotate(1.4deg)">{zet(740, '<div style="font:500 34px/1.45 IBM Plex Mono;text-align:center">Wir prüfen deinen Score.<br>Landest du in den <b>Top 5</b>,<br>kommst du in die Hall of Fame.</div>', '18px 30px 20px')}</div>''')

GAMES = {'takt': ('Takt halten', 'Abweichung im Schnitt', '00 ms'), 'blind': ('10 Sekunden blind', 'Abstand zu 10,00 Sekunden', '00 ms'), 'zahlen': ('Zahlen merken', 'Längste Folge', '00 Ziffern'), 'wort': ('Wort, nicht Farbe', 'Richtige Wörter in Folge', '00 Wörter')}
GOLD_BADGE = '''<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;border:7px solid #C9962B;border-radius:22px;padding:12px 20px 14px;margin-top:40px;background:rgba(242,193,78,.16);transform:rotate(3deg)">
<svg width="100" height="65" viewBox="0 0 120 78"><path d="M6,70 L14,14 L38,40 L60,4 L82,40 L106,14 L114,70 Z" fill="#F2C14E" stroke="#C9962B" stroke-width="5" stroke-linejoin="round"/><circle cx="14" cy="12" r="7" fill="#C9962B"/><circle cx="60" cy="5" r="7" fill="#C9962B"/><circle cx="106" cy="12" r="7" fill="#C9962B"/></svg>
<div style="font:700 40px/1 Oswald;text-transform:uppercase;color:#B8861E;text-align:center;margin-top:10px">Spiel<br>durchgespielt</div></div>'''
def score(key, handle='', value=None, gold=False):
    name, lab, v0 = GAMES[key]; v = value or v0
    return page(f'''<div class="p" style="left:0;right:0;top:250px;text-align:center"><div style="font:700 110px/1 Oswald;color:{PAPER};text-transform:uppercase;filter:drop-shadow(0 6px 0 rgba(0,0,0,.3))">Hall of <span style="color:#F2C14E">Fame</span></div></div>
<div class="p" style="left:140px;top:470px;width:800px;transform:rotate(-1.2deg)"><div style="background:{PAPER};padding:40px 46px 150px;position:relative">
<div class="sm" style="display:flex;justify-content:space-between"><span>Duell</span><span>Hall of Fame</span></div>
<div style="font:700 92px/1 Oswald;text-transform:uppercase;margin-top:22px">{name}</div>
<div style="border-top:4px dashed {INK};margin:26px 0 30px"></div>
<div class="sm">{lab}</div><div style="display:flex;align-items:center;justify-content:space-between;margin-top:6px"><div style="font:700 210px/1 Oswald;white-space:nowrap">{v.split(' ')[0]}<span style="font-size:96px;color:{MUTE}"> {v.split(' ',1)[1]}</span></div>{GOLD_BADGE if gold else ''}</div>
<div style="border-top:4px dashed {INK};margin:26px 0 26px"></div>
<div class="sm">Aufgestellt von</div><div style="font:700 80px/1.05 Oswald;margin-top:8px;min-height:84px">{handle}</div>
<div style="position:absolute;right:44px;bottom:44px;border:7px solid {RED};color:{RED};font:700 58px/1 Oswald;text-transform:uppercase;padding:10px 20px;transform:rotate(-8deg)">Aufgenommen</div>
</div>{D.edge(800,'bottom')}</div>
<div class="p" style="left:0;right:0;top:1500px;text-align:center;font:700 54px/1.1 Oswald;color:{PAPER};text-transform:uppercase">{'Mach&#39;s nach. Screenshot per DM.' if gold else 'Schlag das. Screenshot per DM.'}</div>''')

def cover(inner):
    return page(f'''<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><div style="width:760px;height:760px;border-radius:50%;background:{PAPER};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:12px 18px 0 rgba(0,0,0,.25)"><div style="font:700 64px/1 Oswald;text-transform:uppercase;color:{RED};letter-spacing:2px;margin-bottom:26px">Hall of Fame</div>{inner}</div></div>''', 1080, 1080)
bars = ''.join(f'<div style="width:62px;height:{h}px;background:{INK if i!=2 else RED};border-radius:8px"></div>' for i, h in enumerate([130, 130, 130, 130]))
COVERS = {
 'takt': cover(f'<div style="display:flex;gap:30px;align-items:flex-end;height:150px">{bars}</div><div style="font:700 110px/1 Oswald;text-transform:uppercase;margin-top:28px">Takt</div>'),
 'blind': cover(f'<div style="font:700 210px/1 Oswald;letter-spacing:-4px">10<span style="color:{RED}">,</span>00</div><div style="font:700 70px/1 Oswald;text-transform:uppercase;margin-top:10px;color:{MUTE}">blind</div>'),
 'wort': cover(f'<div style="font:700 210px/1 Oswald;color:#2E5BBA;letter-spacing:4px">GRÜN</div><div style="font:700 56px/1 Oswald;text-transform:uppercase;margin-top:14px;color:{MUTE}">Wort, nicht Farbe</div>'),
 'zahlen': cover(f'<div style="font:700 180px/1 Oswald;letter-spacing:6px">47<span style="color:{RED}">1</span>9</div><div style="font:700 70px/1 Oswald;text-transform:uppercase;margin-top:16px;color:{MUTE}">Ziffern</div>'),
}
import sys as _s
GOLD = '--gold' in _s.argv
REC = [a.split('=',1) for a in _s.argv[1:] if a != '--gold']
async def main():
    jobs = [(f'hof-{k}-{v.replace(" ","").replace(",","-")}', score(k, value=v, gold=GOLD), 1080, 1920) for k, v in REC] if REC else [(f'cover-{k}', v, 1080, 1080) for k, v in COVERS.items()]
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        for name, html, w, h in jobs:
            open(f'{OUT}/{name}.html', 'w').write(html)
            pg = await b.new_page(viewport={'width': w, 'height': h}); await pg.goto(f'file://{OUT}/{name}.html'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'{OUT}/{name}.png'); await pg.close()
        await b.close()
asyncio.run(main())
