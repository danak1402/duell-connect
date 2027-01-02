"""Story „Admin auf Platz 1“ mit Liga-Tabelle im App-Look. python3 admin_top2.py [en]"""
import asyncio, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
INK, RED, BLUE, BG, CARD, MUTE = '#1e1b16', '#B3341F', '#7DB4DA', '#D9D3C5', '#FBFAF6', '#5E584D'
ROWS = [('Duell-Admin', 156, 2), ('FloNakouzi', 85, 1), ('Juli15+4', 83, 1), ('iliaseintracht', 81, 1), ('s.marcel1911', 77, 1)]
T = dict(kick='Daily-Liga', h='Der Admin<br>führt.', mon='Januar', pk='Punkte', pl='Platz', days='2 Tage gespielt', ww='weltweit',
         c=('Spieler', 'Punkte', 'Tage'), q='Könnt ihr das<br>nicht <span class="red">besser?</span>', sub='Spiel die Daily. Hol mich runter.', out='duell-story-admin-top-de.png')
if len(sys.argv) > 1 and sys.argv[1] == 'en':
    T = dict(kick='Daily League', h='The admin<br>leads.', mon='January', pk='Points', pl='Rank', days='2 days played', ww='worldwide',
             c=('Player', 'Points', 'Days'), q="Can't you do<br><span class=\"red\">better?</span>", sub='Play the Daily. Take me down.', out='duell-story-admin-top-en.png')
rows = ''.join(f'<div class="row{" me" if i == 0 else ""}"><span class="n">{i + 1}.</span><span class="nm">{n}</span><span class="p">{p}</span><span class="d">{d}</span></div>' for i, (n, p, d) in enumerate(ROWS))
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{BG};color:{INK};overflow:hidden;position:relative;text-align:center}}
.kick{{position:absolute;top:200px;left:0;right:0;font:500 34px 'IBM Plex Mono';letter-spacing:.28em;text-transform:uppercase;color:{MUTE}}}
h1{{position:absolute;top:255px;left:0;right:0;font:700 104px/1.16 Oswald;text-transform:uppercase}}
.card{{position:absolute;left:80px;right:80px;top:540px;background:{CARD};padding:34px 48px 26px;box-shadow:0 18px 40px rgba(0,0,0,.12)}}
.mon{{font:700 64px/1 Oswald;text-transform:uppercase}}
.blue{{background:{BLUE};margin-top:26px;padding:26px 40px 24px;display:flex;justify-content:space-between;text-align:left}}
.lb{{font:600 24px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase}}
.big{{font:700 128px/1 Oswald;margin-top:8px}} .sm{{font:400 26px 'IBM Plex Mono';margin-top:8px}}
.rk{{text-align:right}} .rk .big{{font-size:110px;margin-top:38px}} .rk .big span{{font-size:60px}}
.hd{{display:flex;font:500 22px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:{MUTE};margin:30px 0 8px;padding:0 16px}}
.row{{display:flex;align-items:center;height:68px;padding:0 16px;border-bottom:2px dashed #d6d0c4;font:400 36px 'IBM Plex Mono'}}
.row.me{{background:{INK};color:#fff;border:0}} .row.me .p{{color:{RED}}}
.n{{width:70px;text-align:left;font-weight:600;font-size:30px}} .nm{{flex:1;text-align:left}} .p{{width:120px;text-align:right;font:700 40px Oswald}} .d{{width:90px;text-align:right}}
.hd .a{{width:70px;text-align:left}} .hd .b{{flex:1;text-align:left}} .hd .c{{width:120px;text-align:right}} .hd .e{{width:90px;text-align:right}}
.q{{position:absolute;top:1400px;left:0;right:0;font:700 96px/1.05 Oswald;text-transform:uppercase}} .red{{color:{RED}}}
.sub{{position:absolute;top:1620px;left:0;right:0;font:400 34px 'IBM Plex Mono';color:{MUTE}}}
</style></head><body>
<div class="kick">{T['kick']}</div><h1>{T['h']}</h1>
<div class="card"><div class="mon">{T['mon']}</div>
<div class="blue"><div><div class="lb">{T['pk']}</div><div class="big">156</div><div class="sm">{T['days']}</div></div>
<div class="rk"><div class="lb">{T['pl']}</div><div class="big">#1 <span>/ 27</span></div><div class="sm">{T['ww']}</div></div></div>
<div class="hd"><span class="a">#</span><span class="b">{T['c'][0]}</span><span class="c">{T['c'][1]}</span><span class="e">{T['c'][2]}</span></div>{rows}</div>
<div class="q">{T['q']}</div><div class="sub">{T['sub']}</div>
</body></html>"""
open('/home/claude/work/story/admin_top2.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/admin_top2.html'); await pg.wait_for_timeout(1200)
        print(await pg.evaluate("['h1','.card','.q','.sub'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+':'+Math.round(r.top)+'-'+Math.round(r.bottom)})"))
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}"); await b.close()
asyncio.run(main())
