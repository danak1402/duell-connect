"""Story „Update now! Daily League“, cleanes Layout ohne Zettel. python3 league2.py [de]"""
import asyncio, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, MUTE, GOLD = '#F3F0E8', '#2a2622', '#B3341F', '#5E584D', '#F2C14E'
T = dict(top='Update now!', l1='The <span class="gold">Daily League</span>', l2='starts Jan 1', th='January', rows=[('1', 'Emma', '198'), ('2', 'You', '183'), ('3', 'Jake', '166'), ('4', 'Tyler', '150')],
         me='You', cap='New table every month. World or friends.',
         tiles=[('1', 'shot', 'per day'), ('+100', '', 'best day'), ('−50', '', 'false start')], champ='#1 of the month = <span class="gold">League Champion</span>',
         sub='Same Daily for everyone', out='duell-story-daily-league-en.png')
if len(sys.argv) > 1 and sys.argv[1] == 'de':
    T = dict(top='Jetzt updaten!', l1='Die <span class="gold">Daily-Liga</span>', l2='startet am 1.1.', th='Januar', rows=[('1', 'Lena', '198'), ('2', 'Du', '183'), ('3', 'Tom', '166'), ('4', 'Max', '150')],
             me='Du', cap='Jeden Monat neue Tabelle. Welt oder Freunde.',
             tiles=[('1', 'Versuch', 'pro Tag'), ('+100', '', 'bester Tag'), ('−50', '', 'Fehlstart')], champ='Platz 1 im Monat = <span class="gold">Liga-Champion</span>',
             sub='Für alle dieselbe Daily', out='duell-story-daily-liga-de.png')
rows = ''.join(f'''<div class="r{' me' if n == T['me'] else ''}"><span class="rk">{r}</span><span class="nm">{n}{' <i>▲</i>' if n == T['me'] else ''}{' <em>👑</em>' if r == '1' else ''}</span><span class="pt">{p}</span></div>''' for r, n, p in T['rows'])
tiles = ''.join(f'<div class="t"><b>{v}<small>{u}</small></b><span>{l}</span></div>' for v, u, l in T['tiles'])
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{INK};position:relative;font-family:'IBM Plex Mono';color:{PAPER};overflow:hidden}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.gold{{color:{GOLD}}} .red{{color:{RED}}}
.top{{top:228px}} .top b{{display:inline-block;background:{RED};color:{PAPER};font:700 150px/1.1 Oswald;text-transform:uppercase;padding:6px 46px 10px;border-radius:26px;transform:rotate(-2deg);box-shadow:0 14px 0 rgba(0,0,0,.35)}}
.l1{{top:470px;font:700 92px/1.15 Oswald;text-transform:uppercase}} .l2{{top:576px;font:700 92px/1.15 Oswald;text-transform:uppercase;color:{PAPER}}}
.tab{{position:absolute;left:110px;width:860px;top:730px;background:rgba(243,240,232,.07);border:3px solid rgba(243,240,232,.16);border-radius:34px;padding:26px 30px}}
.th{{display:flex;justify-content:space-between;font:500 26px 'IBM Plex Mono';letter-spacing:.18em;text-transform:uppercase;color:#bdb5a6;padding:0 14px 14px}}
.r{{position:relative;display:flex;align-items:center;height:86px;border-radius:20px;padding:0 24px;margin-top:8px;background:rgba(243,240,232,.06)}}
.r .rk{{width:70px;font:700 52px/1.2 Oswald;color:#bdb5a6}} .r .nm{{flex:1;font:700 58px/1.2 Oswald;text-transform:uppercase}} .r .pt{{font:700 48px/1 'IBM Plex Mono'}}
.r .nm em{{font-style:normal;font-size:46px;margin-left:12px}} .r .nm i{{font-style:normal;font-size:40px;color:{GOLD};margin-left:10px}}
.r.me{{background:{RED};transform:scale(1.05);box-shadow:0 12px 24px rgba(0,0,0,.4)}} .r.me .rk{{color:{PAPER}}}
.cr{{position:absolute;left:-38px;top:-30px;font-size:62px;transform:rotate(-18deg)}}
.cap{{top:1225px;font:500 27px 'IBM Plex Mono';letter-spacing:.08em;text-transform:uppercase;color:#bdb5a6}}
.tiles{{position:absolute;top:1300px;left:110px;width:860px;display:flex;gap:20px}}
.t{{flex:1;background:{PAPER};color:{INK};border-radius:28px;padding:20px 10px 22px;text-align:center}}
.t b{{display:block;font:700 96px/1.1 Oswald}} .t b small{{font-size:44px;margin-left:8px;text-transform:uppercase}}
.t span{{display:block;font:600 23px/1.2 'IBM Plex Mono';letter-spacing:.1em;text-transform:uppercase;color:{MUTE};margin-top:4px}}
.t:nth-child(2) b{{color:{INK}}} .t:nth-child(3) b{{color:{RED}}}
.champ{{top:1512px;font:700 60px/1.2 Oswald;text-transform:uppercase}}
.app{{position:absolute;top:1598px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:20px}}
.app img{{width:70px;height:70px;border-radius:17px}} .app span{{font:500 24px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#bdb5a6}}
</style></head><body>
<div class="c top"><b>{T['top']}</b></div>
<div class="c l1">{T['l1']}</div><div class="c l2">{T['l2']}</div>
<div class="tab"><div class="th"><span>{T['th']}</span><span>{T['sub']}</span></div>{rows}</div>
<div class="c cap">{T['cap']}</div>
<div class="tiles">{tiles}</div>
<div class="c champ">{T['champ']}</div>
<div class="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><span>Duell App</span></div>
<div id="grain"></div></body></html>"""
open('/home/claude/work/story/league2.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/league2.html'); await pg.wait_for_timeout(1200)
        print(await pg.evaluate("['.tab','.cap','.tiles','.champ','.app','.l2','.top b'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+':'+Math.round(r.top)+'-'+Math.round(r.bottom)+' w'+Math.round(r.width)})"))
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}"); await b.close()
asyncio.run(main())
