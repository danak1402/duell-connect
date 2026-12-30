"""Story „Update now! Daily League“, clean ohne Felder. python3 league3.py [de]"""
import asyncio, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, MUTE, GOLD = '#F3F0E8', '#2a2622', '#B3341F', '#5E584D', '#F2C14E'
T = dict(top='Update now!', vs='You <span class="dim">vs.</span> <span class="gold">the world</span>', sub='The Daily League starts Jan 1',
         steps=['Play the<br>Daily', 'Get points<br>for the league', 'Climb the<br>league table'], big='Every day counts!',
         th=('January', 'Points'), rows=[('1', 'Emma', '198'), ('2', 'You', '183'), ('3', 'Jake', '166'), ('4', 'Tyler', '150')], me='You',
         champ='#1 of the month = <span class="gold">League Champion</span>', out='duell-story-daily-league-en.png')
if len(sys.argv) > 1 and sys.argv[1] == 'de':
    T = dict(top='Jetzt updaten!', vs='Du <span class="dim">gegen</span> <span class="gold">die Welt</span>', sub='Die Daily-Liga startet am 1.1.',
             steps=['Spiel die<br>Daily', 'Hol Punkte<br>für die Liga', 'Klettere in<br>der Tabelle'], big='Jeder Tag zählt!',
             th=('Januar', 'Punkte'), rows=[('1', 'Lena', '198'), ('2', 'Du', '183'), ('3', 'Tom', '166'), ('4', 'Max', '150')], me='Du',
             champ='Platz 1 im Monat = <span class="gold">Liga-Champion</span>', out='duell-story-daily-liga-de.png')
steps = '<div class="ar">→</div>'.join(f'<div class="s"><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(T['steps']))
rows = ''.join(f'''<div class="r{' me' if n == T['me'] else ''}"><span class="rk">{r}</span><span class="nm">{n}{' 👑' if r == '1' else ''}{' <i>▲</i>' if n == T['me'] else ''}</span><span class="pt">{p}</span></div>''' for r, n, p in T['rows'])
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{INK};position:relative;font-family:'IBM Plex Mono';color:{PAPER};overflow:hidden}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.gold{{color:{GOLD}}} .dim{{color:#9a9184}}
.top{{top:228px}} .top b{{display:inline-block;background:{RED};color:{PAPER};font:700 150px/1.1 Oswald;text-transform:uppercase;padding:6px 46px 10px;border-radius:26px;transform:rotate(-2deg);box-shadow:0 14px 0 rgba(0,0,0,.35)}}
.vs{{top:478px;font:700 112px/1.15 Oswald;text-transform:uppercase}}
.sub{{top:612px;font:500 30px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#bdb5a6}}
.steps{{position:absolute;top:720px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:flex-start}}
.s{{width:300px;text-align:center}} .s b{{display:block;font:700 120px/1.1 Oswald;color:{RED}}}
.s span{{display:block;font:700 40px/1.15 Oswald;text-transform:uppercase;margin-top:2px}}
.ar{{font:700 56px/1 Oswald;color:#6f675c;margin-top:44px;margin:44px -10px 0}}
.big{{top:1030px;font:700 112px/1.15 Oswald;text-transform:uppercase;color:{GOLD}}}
.tab{{position:absolute;top:1222px;left:150px;right:150px}}
.th{{display:flex;justify-content:space-between;font:500 24px 'IBM Plex Mono';letter-spacing:.18em;text-transform:uppercase;color:#9a9184;padding-bottom:10px;border-bottom:3px solid #4a433b}}
.r{{display:flex;align-items:center;height:60px;border-bottom:2px solid #3d372f}}
.r .rk{{width:60px;font:700 42px/1.2 Oswald;color:#9a9184}} .r .nm{{flex:1;font:700 46px/1.2 Oswald;text-transform:uppercase}} .r .pt{{font:700 38px/1 'IBM Plex Mono'}}
.r .nm i{{font-style:normal;font-size:32px;margin-left:8px}}
.r.me .nm,.r.me .pt,.r.me .rk{{color:{RED}}}
.champ{{top:1528px;font:700 54px/1.2 Oswald;text-transform:uppercase}}
.app{{position:absolute;top:1606px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:20px}}
.app img{{width:66px;height:66px;border-radius:16px}} .app span{{font:500 24px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;color:#bdb5a6}}
</style></head><body>
<div class="c top"><b>{T['top']}</b></div>
<div class="c vs">{T['vs']}</div><div class="c sub">{T['sub']}</div>
<div class="steps">{steps}</div>
<div class="c big">{T['big']}</div>
<div class="tab"><div class="th"><span>{T['th'][0]}</span><span>{T['th'][1]}</span></div>{rows}</div>
<div class="c champ">{T['champ']}</div>
<div class="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><span>Duell App</span></div>
<div id="grain"></div></body></html>"""
open('/home/claude/work/story/league3.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/league3.html'); await pg.wait_for_timeout(1200)
        print(await pg.evaluate("['.vs','.sub','.steps','.big','.tab','.champ','.app'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return s+':'+Math.round(r.top)+'-'+Math.round(r.bottom)+' w'+Math.round(r.width)})"))
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}"); await b.close()
asyncio.run(main())
