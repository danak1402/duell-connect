import asyncio, sys
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, MUTE, GOLD = '#F3F0E8', '#2a2622', '#B3341F', '#5E584D', '#F2C14E'
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:url('file://{A}/felt/felt-gruen.png');background-size:cover;position:relative;font-family:'IBM Plex Mono';color:{INK}}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.k{{top:255px;font:500 30px 'IBM Plex Mono';letter-spacing:.2em;color:{PAPER}}}
.h{{top:315px;font:700 150px/1.08 Oswald;text-transform:uppercase;color:{PAPER};text-shadow:0 8px 0 rgba(0,0,0,.28)}}
.gold{{color:{GOLD}}} .red{{color:{RED}}}
.paper{{position:absolute;left:140px;top:690px;width:800px;transform:rotate(-.6deg);filter:drop-shadow(10px 18px 14px rgba(0,0,0,.35))}}
.p{{background:{PAPER};padding:46px 44px 0;height:680px}}
.row{{display:flex;justify-content:space-between;font:500 26px 'IBM Plex Mono';letter-spacing:.14em;color:{MUTE}}}
.q{{font:700 84px/1.05 Oswald;text-transform:uppercase;margin-top:30px}}
.hr{{border-top:4px dashed {INK};margin:30px 0 24px}}
.lab{{font:500 26px 'IBM Plex Mono';letter-spacing:.14em;color:{MUTE}}}
.f{{top:1455px;font:700 80px/1 Oswald;text-transform:uppercase;color:{PAPER};text-shadow:0 6px 0 rgba(0,0,0,.28)}}
.app{{position:absolute;top:1595px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:26px}}
.app img{{width:96px;height:96px;border-radius:22px;box-shadow:0 8px 16px rgba(0,0,0,.35)}}
.at{{color:{PAPER}}} .at b{{display:block;font:700 62px/1 Oswald;text-transform:uppercase}} .at span{{display:block;font:500 24px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;margin-top:8px}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.6}}
</style></head><body>
<div class="c k">DUELL DAILY</div>
<div class="c h">Played today's<br><span class="gold">Daily</span> yet?</div>
<div class="paper"><div class="p"><div class="row"><span>DUELL</span><span>DAILY CHALLENGE</span></div>
<div class="q">Can you <span class="red">beat</span><br>our score?</div><div class="hr"></div><div class="lab">OUR SCORE</div></div>{D.edge(800,'bottom')}</div>
<div class="c f">One try. <span class="gold">Every day.</span></div>
<div class="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div class="at"><b>Duell App</b><span>Now on the App Store</span></div></div>
<div id="grain"></div></body></html>"""
open('daily_en.html','w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/work/story/daily_en.html'); await pg.wait_for_timeout(1000)
        await pg.screenshot(path='/mnt/user-data/outputs/duell-story-daily-en.png'); await b.close()
asyncio.run(main())
