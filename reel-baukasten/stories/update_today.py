"""Story „Heute updaten“ v2, clean: App-Icon mit Badge, Headline, Button. python3 update_today2.py [en]"""
import asyncio, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, GOLD = '#F3F0E8', '#2a2622', '#B3341F', '#F2C14E'
T = dict(head='Die Daily-Liga<br>startet <span class="gold">morgen.</span>', sub='Update heute laden,<br>damit Tag 1 für dich zählt.', btn='Jetzt updaten', out='duell-story-update-heute-de.png')
if len(sys.argv) > 1 and sys.argv[1] == 'en':
    T = dict(head='The Daily League<br>starts <span class="gold">tomorrow.</span>', sub='Update today<br>so day 1 counts for you.', btn='Update now', out='duell-story-update-today-en.png')
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{INK};color:{PAPER};overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.ic{{position:relative;width:300px;height:300px;margin-bottom:110px}}
.ic img{{width:300px;height:300px;border-radius:68px;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.badge{{position:absolute;top:-34px;right:-34px;width:108px;height:108px;border-radius:50%;background:{RED};border:8px solid {INK};display:flex;align-items:center;justify-content:center;font:700 60px/1 Oswald;color:{PAPER}}}
h1{{font:700 112px/1.08 Oswald;text-transform:uppercase;letter-spacing:.01em}}
.gold{{color:{GOLD}}}
p{{margin-top:44px;font:400 42px/1.45 'IBM Plex Mono';color:#bdb5a6}}
.btn{{margin-top:90px;background:{PAPER};color:{INK};font:700 56px/1 Oswald;text-transform:uppercase;letter-spacing:.04em;padding:34px 84px;border-radius:999px}}
</style></head><body>
<div class="ic"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div class="badge">1</div></div>
<h1>{T['head']}</h1><p>{T['sub']}</p><div class="btn">{T['btn']}</div>
</body></html>"""
open('/home/claude/work/story/update_today2.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/update_today2.html'); await pg.wait_for_timeout(1200)
        print(await pg.evaluate("['.ic','h1','p','.btn'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+':'+Math.round(r.top)+'-'+Math.round(r.bottom)+' x'+Math.round(r.left)+'-'+Math.round(r.right)})"))
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}"); await b.close()
asyncio.run(main())
