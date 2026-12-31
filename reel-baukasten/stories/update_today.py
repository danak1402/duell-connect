"""Story „Heute updaten“ (Daily-Liga startet morgen). python3 update_today.py [en]"""
import asyncio, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, MUTE, GOLD = '#F3F0E8', '#2a2622', '#B3341F', '#5E584D', '#F2C14E'
T = dict(kick='Letzter Aufruf', head='Heute<br><span class="red">updaten.</span>', l1=('Heute', 'Update laden'), l2=('Morgen', 'Daily-Liga startet'),
         big='Sonst fehlt dir<br><span class="gold">Tag 1.</span>', store='Jetzt im App Store', out='duell-story-update-heute-de.png')
if len(sys.argv) > 1 and sys.argv[1] == 'en':
    T = dict(kick='Last call', head='Update<br><span class="red">today.</span>', l1=('Today', 'Get the update'), l2=('Tomorrow', 'Daily League starts'),
             big="Or you'll miss<br><span class=\"gold\">day 1.</span>", store='On the App Store', out='duell-story-update-today-en.png')
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{INK};position:relative;color:{PAPER};overflow:hidden}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.red{{color:{RED}}} .gold{{color:{GOLD}}}
.kick{{top:300px;font:500 34px 'IBM Plex Mono';letter-spacing:.3em;text-transform:uppercase;color:#bdb5a6}}
.head{{top:370px;font:700 230px/1.02 Oswald;text-transform:uppercase}}
.line{{position:absolute;top:1010px;left:240px;right:240px;height:8px;background:#4a433b;border-radius:4px}}
.dot{{position:absolute;top:978px;width:72px;height:72px;border-radius:50%}}
.d1{{left:204px;background:{RED}}} .d2{{right:204px;background:{GOLD}}}
.lb{{position:absolute;top:1080px;width:420px;text-align:center}}
.lb b{{display:block;font:700 72px/1.1 Oswald;text-transform:uppercase}}
.lb span{{display:block;font:500 30px/1.3 'IBM Plex Mono';letter-spacing:.06em;color:#bdb5a6;margin-top:8px}}
.lb1{{left:30px}} .lb2{{right:30px}}
.big{{top:1290px;font:700 120px/1.1 Oswald;text-transform:uppercase}}
.app{{position:absolute;top:1590px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:22px}}
.app img{{width:72px;height:72px;border-radius:18px}}
.app span{{font:500 26px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#bdb5a6}}
</style></head><body>
<div class="c kick">{T['kick']}</div>
<div class="c head">{T['head']}</div>
<div class="line"></div><div class="dot d1"></div><div class="dot d2"></div>
<div class="lb lb1"><b>{T['l1'][0]}</b><span>{T['l1'][1]}</span></div>
<div class="lb lb2"><b class="gold">{T['l2'][0]}</b><span>{T['l2'][1]}</span></div>
<div class="c big">{T['big']}</div>
<div class="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><span>Duell App<br>{T['store']}</span></div>
<div id="grain"></div></body></html>"""
open('/home/claude/work/story/update_today.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/update_today.html'); await pg.wait_for_timeout(1200)
        print(await pg.evaluate("['.kick','.head','.lb1','.lb2','.big','.app'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+':'+Math.round(r.top)+'-'+Math.round(r.bottom)+' x'+Math.round(r.left)+'-'+Math.round(r.right)})"))
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}"); await b.close()
asyncio.run(main())
