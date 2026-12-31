"""Story „Jetzt updaten“ (31.12.): Ab morgen Ligapunkte sammeln. python3 update_now.py [en]"""
import asyncio, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, GOLD = '#F3F0E8', '#2a2622', '#B3341F', '#F2C14E'
T = dict(head='Jetzt<br><span class="gold">updaten.</span>', sub='Ab morgen bringt dir jede Daily<br>Punkte für die Liga.', chip='Tag 1: Pi-Mal-Daumen', out='duell-story-jetzt-updaten-de.png')
if len(sys.argv) > 1 and sys.argv[1] == 'en':
    T = dict(head='Update<br><span class="gold">now.</span>', sub='From tomorrow, every Daily<br>earns you league points.', chip='Day 1: Rule of Thumb', out='duell-story-update-now-en.png')
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{INK};color:{PAPER};overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.ic{{position:relative;width:300px;height:300px;margin-bottom:100px}}
.ic img{{width:300px;height:300px;border-radius:68px;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.badge{{position:absolute;top:-34px;right:-34px;width:108px;height:108px;border-radius:50%;background:{RED};border:8px solid {INK};display:flex;align-items:center;justify-content:center;font:700 60px/1 Oswald;color:{PAPER}}}
h1{{font:700 190px/.98 Oswald;text-transform:uppercase;letter-spacing:.01em}}
.gold{{color:{GOLD}}}
p{{margin-top:56px;font:400 44px/1.45 'IBM Plex Mono';color:#bdb5a6}}
.chip{{margin-top:84px;border:4px solid {PAPER};color:{PAPER};font:700 48px/1 Oswald;text-transform:uppercase;letter-spacing:.05em;padding:28px 60px;border-radius:999px}}
</style></head><body>
<div class="ic"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div class="badge">1</div></div>
<h1>{T['head']}</h1><p>{T['sub']}</p><div class="chip">{T['chip']}</div>
</body></html>"""
open('/home/claude/work/story/update_now.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/update_now.html'); await pg.wait_for_timeout(1200)
        print(await pg.evaluate("['.ic','h1','p','.chip'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+':'+Math.round(r.top)+'-'+Math.round(r.bottom)+' x'+Math.round(r.left)+'-'+Math.round(r.right)})"))
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}"); await b.close()
asyncio.run(main())
