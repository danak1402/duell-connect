"""Story „Admin auf Platz 1“ (Daily-Liga). python3 admin_top.py [en]"""
import asyncio, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, GOLD = '#F3F0E8', '#2a2622', '#B3341F', '#F2C14E'
T = dict(kick='Daily-Liga Januar', who='Der Admin.', pts='156 Punkte nach 2 Tagen', head='Könnt ihr das<br>nicht <span class="red">besser?</span>', btn='Hol mich runter', out='duell-story-admin-top-de.png')
if len(sys.argv) > 1 and sys.argv[1] == 'en':
    T = dict(kick='Daily League January', who='The admin.', pts='156 points after 2 days', head="Is that really<br>your <span class=\"red\">best?</span>", btn='Take me down', out='duell-story-admin-top-en.png')
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{INK};color:{PAPER};overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
.kick{{font:500 36px 'IBM Plex Mono';letter-spacing:.28em;text-transform:uppercase;color:#bdb5a6}}
.num{{font:700 400px/1 Oswald;color:{GOLD};margin-top:30px;letter-spacing:-.02em}}
.who{{font:700 110px/1.05 Oswald;text-transform:uppercase;margin-top:10px}}
.pts{{font:400 40px/1.4 'IBM Plex Mono';color:#bdb5a6;margin-top:26px}}
.line{{width:120px;height:6px;background:{RED};border-radius:3px;margin:90px 0 80px}}
h1{{font:700 124px/1.06 Oswald;text-transform:uppercase}} .red{{color:{RED}}}
.btn{{margin-top:90px;background:{PAPER};color:{INK};font:700 56px/1 Oswald;text-transform:uppercase;letter-spacing:.04em;padding:34px 84px;border-radius:999px}}
</style></head><body>
<div class="kick">{T['kick']}</div><div class="num">#1</div><div class="who">{T['who']}</div><div class="pts">{T['pts']}</div>
<div class="line"></div><h1>{T['head']}</h1><div class="btn">{T['btn']}</div>
</body></html>"""
open('/home/claude/work/story/admin_top.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/admin_top.html'); await pg.wait_for_timeout(1200)
        print(await pg.evaluate("['.kick','.num','h1','.btn'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+':'+Math.round(r.top)+'-'+Math.round(r.bottom)+' x'+Math.round(r.left)+'-'+Math.round(r.right)})"))
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}"); await b.close()
asyncio.run(main())
