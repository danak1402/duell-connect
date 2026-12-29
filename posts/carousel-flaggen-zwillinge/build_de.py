"""Carousel „Flaggen-Zwillinge“ für @duell.app (1080x1350, dunkles Layout wie die Challenges)."""
import asyncio, os
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
FL = 'file:///home/claude/work/challenge/node_modules/flag-icons/flags/4x3/'
O = '/home/claude/work/carousel_twins/out_de'; os.makedirs(O, exist_ok=True)
LV = ['Leicht', 'Mittel', 'Schwer', 'Profi', 'Fast unmöglich']
Q = [('is', 'Norwegen', 'Island', 'B'), ('co', 'Ecuador', 'Kolumbien', 'B'), ('gn', 'Mali', 'Guinea', 'B'),
     ('lv', 'Österreich', 'Lettland', 'B'), ('hn', 'Nicaragua', 'Honduras', 'B')]
# Antworten nicht immer B: Reihenfolge der Optionen mischen
SWAP = [False, True, False, True, True]

CSS = f"""@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;background:#2a2622;overflow:hidden;position:relative;font-family:'IBM Plex Mono';color:#F3F0E8}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55}}
.k{{font:500 30px 'IBM Plex Mono';letter-spacing:.22em;text-transform:uppercase;color:#bdb5a6;text-align:center}}
.t{{font:700 150px/1 Oswald;text-transform:uppercase;text-align:center}}
.red{{color:#B3341F}}
.paper{{background:#F3F0E8;padding:16px;box-shadow:10px 18px 24px rgba(0,0,0,.45)}}
.paper img{{display:block;width:100%;height:100%;object-fit:cover}}
.opt{{display:flex;gap:30px;justify-content:center}}
.o{{width:430px;height:120px;border:5px solid #F3F0E8;border-radius:64px;display:flex;align-items:center;justify-content:center;gap:18px;font:700 56px/1 Oswald;text-transform:uppercase}}
.o b{{width:66px;height:66px;border-radius:50%;background:#F3F0E8;color:#2a2622;font:700 42px/66px Oswald;text-align:center}}
.lvl{{font:700 58px/1 Oswald;text-transform:uppercase;color:#B3341F;text-align:center}}
.foot{{position:absolute;left:0;right:0;bottom:70px;text-align:center;font:500 26px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;color:#7d766b}}
"""
def fs(n): return 56 if len(n) <= 10 else 46
def page(body): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}<div id="grain"></div></body></html>'

def cover():
    flags = ''.join(f'<div class="paper" style="position:absolute;left:{x}px;top:640px;width:380px;height:285px;transform:rotate({r}deg)"><img src="{FL}{c}.svg"></div>'
                    for c, x, r in [('id', 70, -4), ('mc', 630, 4)])
    return page(f'''<div style="position:absolute;top:150px;left:0;right:0"><div class="k">Flaggen-Quiz</div>
<div class="t" style="margin-top:30px;font-size:112px">Flaggen-<span class="red">Zwillinge</span></div>
<div style="font:700 74px/1.1 Oswald;text-transform:uppercase;text-align:center;margin-top:36px;padding:0 80px">Schaffst du alle <span class="red">5</span>?</div></div>
{flags}<div style="position:absolute;top:705px;left:0;right:0;text-align:center;font:700 150px/1 Oswald;color:#B3341F">&ne;</div>
<div style="position:absolute;top:1010px;left:0;right:0;text-align:center;font:700 54px/1.32 Oswald;text-transform:uppercase">Gleiche Farben.<br><span class="red">Andere Länder.</span></div>
<div class="foot">Wisch und tipp A oder B</div>''')

def question(i):
    c, a, b, ans = Q[i]
    o1, o2 = (b, a) if SWAP[i] else (a, b)
    return page(f'''<div style="position:absolute;top:110px;left:0;right:0"><div class="k">Flaggen-Zwillinge</div><div class="lvl" style="margin-top:22px">{LV[i]}</div></div>
<div class="paper" style="position:absolute;left:190px;top:290px;width:700px;height:525px;transform:rotate({-1.2 if i % 2 else 1.2}deg)"><img src="{FL}{c}.svg"></div>
<div style="position:absolute;top:900px;left:0;right:0;text-align:center;font:500 30px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:#bdb5a6">Welches Land ist es?</div>
<div class="opt" style="position:absolute;top:970px;left:0;right:0"><div class="o" style="font-size:{fs(o1)}px"><b>A</b>{o1}</div><div class="o" style="font-size:{fs(o2)}px"><b>B</b>{o2}</div></div>
<div class="foot">Lösung auf der letzten Slide</div>''')

def answers():
    rows = ''
    for i, (c, a, b, ans) in enumerate(Q):
        letter = 'A' if SWAP[i] else 'B'
        rows += f'''<div style="display:flex;align-items:center;gap:34px;margin:0 auto 22px;width:860px">
<div class="paper" style="width:170px;height:128px;padding:8px"><img src="{FL}{c}.svg"></div>
<div><div style="font:500 24px 'IBM Plex Mono';letter-spacing:.18em;text-transform:uppercase;color:#bdb5a6">{LV[i]}</div>
<div style="font:700 66px/1.05 Oswald;text-transform:uppercase"><span class="red">{letter}</span> {b}</div></div></div>'''
    return page(f'''<div style="position:absolute;top:90px;left:0;right:0"><div class="k">Lösung</div>
<div style="font:700 84px/1 Oswald;text-transform:uppercase;text-align:center;margin:18px 0 46px">Wie viele hattest du?</div>{rows}</div>
<div style="position:absolute;left:0;right:0;bottom:60px;text-align:center"><div style="font:700 56px/1 Oswald;text-transform:uppercase">Dein Score in die Kommentare</div>
<div style="font:500 26px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;color:#bdb5a6;margin-top:16px">Flaggen-Blitz ist ein Minigame in Duell.<br>Link in der Bio.</div></div>''')

async def main():
    pages = [cover()] + [question(i) for i in range(5)] + [answers()]
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for n, h in enumerate(pages):
            open(f'{O}/s{n+1}.html', 'w').write(h)
            await pg.goto(f'file://{O}/s{n+1}.html'); await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{O}/slide{n+1}.jpg', type='jpeg', quality=92)
        await b.close()
asyncio.run(main())
