"""Story „Daily League“ (EN), 1080x1920. python3 league_en.py"""
import asyncio, sys
sys.path.insert(0, '/home/claude/duell-connect/render')
import duell as D
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'
PAPER, INK, RED, MUTE, GOLD, NAVY = '#F3F0E8', '#2a2622', '#B3341F', '#5E584D', '#F2C14E', '#1C2638'
T = dict(kick='New in Duell', h1='Daily', h2='League', start='Starts Jan 1',
         s1t='Play the Daily', s1a='1 minigame a day', s1b='Same for everyone', s1c='1 shot',
         s2t='Score points', s2a='Great day', s2b='False start',
         s3t='Climb the table', s3a='Resets every month', s3b='World or friends',
         champ='Top of the month = League Champion', app='Duell App', sub='Play the Daily in Duell',
         rows=[('1', 'Emma', '198'), ('2', 'You', '183'), ('3', 'Jake', '166')], out='duell-story-daily-league-en.png')
if len(sys.argv) > 1 and sys.argv[1] == 'de':
    T = dict(kick='Neu in Duell', h1='Daily', h2='Liga', start='Ab 1.1.',
             s1t='Spiel die Daily', s1a='1 Minigame am Tag', s1b='Für alle dasselbe', s1c='1 Versuch',
             s2t='Hol dir Punkte', s2a='Guter Tag', s2b='Fehlstart',
             s3t='Klettere hoch', s3a='Jeden Monat neu', s3b='Welt oder Freunde',
             champ='Platz 1 im Monat = Liga-Champion', app='Duell App', sub='Spiel die Daily in Duell',
             rows=[('1', 'Lena', '198'), ('2', 'Du', '183'), ('3', 'Tom', '166')], out='duell-story-daily-liga-de.png')

def step(n, title, inner, rot):
    return f'''<div class="step" style="transform:rotate({rot}deg)"><div class="num">{n}</div>
 <div class="card"><div class="paper"><div class="st">{title}</div>{inner}</div>{D.teeth(760, 18)}</div></div>'''
chips1 = f'<div class="chips"><span>{T["s1a"]}</span><span>{T["s1b"]}</span><span class="rc">{T["s1c"]}</span></div>'
pts = f'''<div class="pts"><div><b class="plus">+100</b><i>{T["s2a"]}</i></div><div class="vs">/</div><div><b class="minus">−50</b><i>{T["s2b"]}</i></div></div>'''
rows = ''.join(f'<div class="tr{" me" if n in ("You", "Du") else ""}"><span class="rk">{r}</span><span class="nm">{"👑 " if r == "1" else ""}{n}</span><span class="pt">{p}</span></div>' for r, n, p in T['rows'])
tab = f'<div class="tab">{rows}</div><div class="chips" style="margin-top:14px"><span>{T["s3a"]}</span><span>{T["s3b"]}</span></div>'
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:url('file://{A}/felt/felt-tanne.png');background-size:cover;position:relative;font-family:'IBM Plex Mono';color:{INK};overflow:hidden}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.k{{top:230px;font:500 30px 'IBM Plex Mono';letter-spacing:.22em;text-transform:uppercase;color:{PAPER}}}
.h{{top:272px;font:700 168px/1.12 Oswald;text-transform:uppercase;color:{PAPER};text-shadow:0 8px 0 rgba(0,0,0,.28);white-space:nowrap}}
.gold{{color:{GOLD}}}
.date{{position:absolute;top:470px;left:50%;transform:translateX(-50%) rotate(-3deg);border:9px solid {RED};border-radius:16px;background:rgba(243,240,232,.96);padding:4px 30px;font:700 64px/1.2 Oswald;text-transform:uppercase;color:{RED};white-space:nowrap}}
.step{{position:relative;margin-left:70px;width:940px;display:flex;align-items:flex-start;gap:20px;filter:drop-shadow(8px 14px 10px rgba(0,0,0,.32))}}
.num{{flex:none;width:110px;height:110px;border-radius:50%;background:{RED};color:{PAPER};font:700 72px/98px Oswald;text-align:center;margin-top:16px;border:6px solid {PAPER}}}
.card{{width:760px}} .paper{{background:{PAPER};padding:16px 28px 18px}}
.st{{font:700 62px/1.15 Oswald;text-transform:uppercase}}
.chips{{display:flex;flex-wrap:wrap;gap:10px;margin-top:10px}}
.chips span{{font:600 21px/1.3 'IBM Plex Mono';letter-spacing:.04em;text-transform:uppercase;border:3px solid {INK};border-radius:30px;padding:5px 13px;white-space:nowrap}}
.chips .rc{{background:{RED};border-color:{RED};color:{PAPER}}}
.pts{{display:flex;align-items:center;gap:26px;margin-top:4px}}
.pts div{{display:flex;flex-direction:column}} .pts b{{font:700 78px/1.15 Oswald}} .pts i{{font:600 24px/1.2 'IBM Plex Mono';font-style:normal;letter-spacing:.1em;text-transform:uppercase;color:{MUTE}}}
.plus{{color:{INK}}} .minus{{color:{RED}}} .pts .vs{{font:700 70px Oswald;color:#c9c2b4}}
.tab{{margin-top:10px;border-top:3px dashed #c9c2b4}}
.tr{{display:flex;align-items:center;height:56px;border-bottom:3px dashed #d8d1c3;padding:0 10px}}
.tr .rk{{width:56px;font:700 42px/1.2 Oswald;color:{MUTE}}} .tr .nm{{flex:1;font:700 46px/1.2 Oswald;text-transform:uppercase}} .tr .pt{{font:700 38px/1 'IBM Plex Mono'}}
.tr.me{{background:#EBD3CC}} .tr.me .nm{{color:{RED}}}
.arrow{{position:absolute;left:118px;width:24px;height:46px}}
.champ{{top:1480px;font:700 52px/1.2 Oswald;text-transform:uppercase;color:{PAPER};text-shadow:0 5px 0 rgba(0,0,0,.3)}}
.app{{position:absolute;top:1560px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:22px}}
.app img{{width:86px;height:86px;border-radius:20px;box-shadow:0 8px 16px rgba(0,0,0,.35)}}
.at{{color:{PAPER}}} .at b{{display:block;font:700 54px/1.1 Oswald;text-transform:uppercase}} .at span{{display:block;font:500 22px 'IBM Plex Mono';letter-spacing:.16em;text-transform:uppercase;margin-top:6px}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55}}
</style></head><body>
<div class="c k">{T['kick']}</div>
<div class="c h">{T['h1']} <span class="gold">{T['h2']}</span></div>
<div class="date">{T['start']}</div>
<div style="position:absolute;top:590px;left:0;width:100%;display:flex;flex-direction:column;gap:20px">{step(1, T['s1t'], chips1, -.6)}{step(2, T['s2t'], pts, .5)}{step(3, T['s3t'], tab, -.4)}</div>
<div class="c champ">{T['champ'].replace('=', '<span class="gold">=</span>')}</div>
<div class="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div class="at"><b>{T['app']}</b><span>{T['sub']}</span></div></div>
<div id="grain"></div></body></html>"""
open('/home/claude/work/story/league.html', 'w').write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file:///home/claude/work/story/league.html'); await pg.wait_for_timeout(1200)
        await pg.screenshot(path=f"/mnt/user-data/outputs/{T['out']}")
        print(await pg.evaluate("[...document.querySelectorAll('.step')].map(e=>{const r=e.getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom)]})"))
        await b.close()
asyncio.run(main())
