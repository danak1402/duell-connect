"""Duell Carousel-Renderer. Baut 1080x1350-Slides aus einer spec.json.

Aufruf:  python3 render/duell.py posts/2026-12-02-13/spec.json
Ergebnis: posts/2026-12-02-13/1.jpg ... n.jpg  und  check.json (Layout-Prüfung)

Alle Pfade sind relativ zum Repo. Designregeln stehen in CLAUDE.md.
"""
import asyncio, json, os, random, sys, re
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent.parent
A = (ROOT / 'assets').as_uri()
CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
ROT = [-2.4, -1.8, -1.6, -1.2, 1.0, 1.4, 1.8, 3.2]          # feste Rotationsliste
PAPER = '#F3F0E8'; INK = '#2a2622'

# ---------- Papierkanten (fest, nie zufällig) ----------
def barcode(seed, w, h):
    r = random.Random(seed); x = 0; bars = []
    while x < w:
        bw = r.choice([2, 3, 4, 6]); gap = r.choice([3, 4, 6])
        if x + bw > w: break
        bars.append(f'<rect x="{x}" y="0" width="{bw}" height="{h}"/>'); x += bw + gap
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="{INK}">{"".join(bars)}</svg>'

def edge(w, where='bottom'):
    r = random.Random(424242 if where == 'bottom' else 171717); pts = []; x = 0
    while x <= w:
        pts.append((x, r.uniform(0, 14))); x += r.uniform(14, 24)
    if where == 'bottom':
        d = 'M0,0 ' + ' '.join(f'L{x:.0f},{20-y:.0f}' for x, y in pts) + f' L{w},0 Z'
    else:
        d = 'M0,20 ' + ' '.join(f'L{x:.0f},{y:.0f}' for x, y in pts) + f' L{w},20 Z'
    return f'<svg width="{w}" height="20" viewBox="0 0 {w} 20" style="display:block"><path d="{d}" fill="{PAPER}"/></svg>'

def teeth(w, size=22):
    d = 'M0,0 '
    for i in range(int(w // size)):
        x = i * size; d += f'L{x+size/2:.1f},{size*0.6:.1f} L{x+size:.1f},0 '
    return f'<svg width="{w}" height="{size}" viewBox="0 0 {w} {size}" style="display:block"><path d="{d} Z" fill="{PAPER}"/></svg>'

# ---------- Grundseite ----------
REEL_TOP = 200   # 4:5-Bühne im 9:16-Bild, oben 200px Luft, unten Platz für die TikTok-Leiste

def css(bg, reel=False):
    H = 1920 if reel else 1350
    light = bg in ('weiss', 'sand')
    fg = INK if light else PAPER
    shadow = 'rgba(0,0,0,.22)' if light else 'rgba(0,0,0,.33)'
    return f"""
@import url('{A}/fonts.css');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:{H}px;overflow:hidden;position:relative;background:url('{A}/felt/felt-{bg}.png');font-family:'IBM Plex Mono';color:{INK}}}
.grain{{position:absolute;inset:0;background:url('{A}/grain.png');pointer-events:none;mix-blend-mode:multiply}}
.foot{{position:absolute;left:70px;bottom:52px;display:flex;align-items:center;gap:20px;color:{fg}}}
.foot img{{width:72px;height:72px;border-radius:17px;box-shadow:0 6px 14px rgba(0,0,0,.3)}}
.foot b{{display:block;font:700 34px/1.05 'Oswald';text-transform:uppercase;letter-spacing:.02em}}
.foot span{{display:block;font:500 20px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;opacity:.8;margin-top:4px}}
.onbg{{color:{fg}}}
.stage{{position:absolute;left:0;top:{REEL_TOP if reel else 0}px;width:1080px;height:1350px}}
.piece{{position:absolute;filter:drop-shadow(8px 14px 10px {shadow})}}
.paper{{background:{PAPER};position:relative}}
.sm{{font-size:24px;letter-spacing:.12em;line-height:1.6;text-transform:uppercase}}
.c{{text-align:center}}
.hr{{border-top:3px dashed {INK};opacity:.8;margin:26px 0}}
.big{{font:700 104px/1.12 'Oswald';text-transform:uppercase}}
.q{{font:700 92px/1.1 'Oswald';text-transform:uppercase}}
.row{{display:flex;justify-content:space-between;font-size:28px;line-height:1.75}}
.stamp{{position:absolute;border:8px solid #B3341F;color:#B3341F;font:700 58px/1 'Oswald';padding:10px 22px 14px;text-transform:uppercase;opacity:.86;mix-blend-mode:multiply;white-space:nowrap}}
.red{{color:#B3341F}}
.body{{font:500 34px/1.42 'IBM Plex Mono'}}
.mute{{font:400 32px/1.45 'IBM Plex Mono';color:#5E584D}}
.rule{{display:flex;gap:30px;align-items:baseline;padding:22px 0;border-bottom:3px dashed rgba(42,38,34,.35)}}
.rule b{{font:700 84px/1 'Oswald';color:#B3341F;width:56px;flex:none}}
.rule span{{font:500 34px/1.35 'IBM Plex Mono'}}
.ans span{{display:block;font-size:24px;letter-spacing:.06em;color:#5E584D;margin-top:16px}}
.ans b{{display:block;font:700 84px/1.06 'Oswald'}}
.letter{{font:700 150px/1 'Oswald';color:#B3341F}}
.chip{{display:inline-block;border:3px solid {INK};padding:6px 16px;margin:0 12px 12px 0;font:500 24px 'IBM Plex Mono';letter-spacing:.08em;text-transform:uppercase}}
"""

FOOT = f'<div class="foot"><img src="{A}/icon.png"><div><b>Duell App</b><span>Jetzt im App Store</span></div></div>'

def page(bg, body, foot, reel=False):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css(bg, reel)}</style></head><body>'
            f'<div class="stage">{body}{FOOT if foot else ""}</div><div class="grain"></div></body></html>')

# ---------- Bausteine ----------
class Ctx:
    def __init__(self, spec):
        self.spec = spec; self.day = spec.get('day', 0); self.i = 0; self.reel = spec.get('format') == 'reel'
    def up(self, top, pad):
        """Bon hängt immer von der Oberkante des Bildes, auch im Reel."""
        return (top - REEL_TOP, pad + REEL_TOP) if self.reel else (top, pad)
    def head(self):
        r = self.spec.get('header_right') or (f'Türchen {self.day:02d}' if self.day else 'Duell')
        return f'<div class="row sm" style="font-size:22px"><span>Duell</span><span>{r}</span></div><div class="hr" style="margin-top:14px"></div>'
    def rot(self, s):
        return s.get('rot', ROT[(self.i * 3 + self.day) % len(ROT)])

def advent_cover(c, s):
    d = c.day; t, pt = c.up(-30, 70)
    return (f'<div class="piece fromtop" style="left:250px;top:{t}px;width:600px;transform:rotate({s.get("rot", 3.2 if d % 2 else -2.4)}deg)">'
        f'<div class="paper" style="padding:{pt}px 54px 190px">'
        '<div class="c sm">DUELL<br>ADVENTSKALENDER 2026</div><div class="hr"></div>'
        f'<div class="row"><span>TÜRCHEN</span><span>{d:02d} / 24</span></div>'
        f'<div class="row"><span>DATUM</span><span>{d:02d}.12.</span></div><div class="hr"></div>'
        f'<div class="big">{s.get("headline", "24 Tage.<br>24 Duelle.")}</div><div class="hr"></div>'
        f'<div class="row"><span>SPIEL</span><span>{s["spiel"].upper()}</span></div>'
        f'<div class="row"><span>{s["menge_label"].upper()}</span><span>{s["menge"]}</span></div><div class="hr"></div>'
        '<div class="c sm" style="opacity:.78">WISCHEN. TIPPEN. ABSCHICKEN.</div>'
        f'<div class="c" style="margin-top:30px">{barcode(d*11, 420, 70)}</div>'
        f'<div class="c sm" style="opacity:.78;margin-top:8px">{d:02d}12 2026 2412</div>'
        f'<div class="stamp" style="right:40px;bottom:40px;transform:rotate(-11deg)">Türchen {d:02d}</div>'
        f'</div>{edge(600, "bottom")}</div>')

def rules(c, s):
    L = s['lines']
    rows = ''.join(f'<div class="rule"{" style=\"border:0\"" if i == len(L)-1 else ""}><b>{i+1}</b><span>{t}</span></div>' for i, t in enumerate(L))
    return (f'<div class="piece" style="left:90px;top:{s.get("top",150)}px;width:900px;transform:rotate({c.rot(s)}deg)">'
        f'{edge(900, "top")}<div class="paper" style="padding:40px 60px 60px">{c.head()}'
        f'<div class="big" style="font-size:96px;margin-bottom:10px">{s.get("title", "So geht&#39;s.")}</div>{rows}</div>{edge(900, "bottom")}</div>')

def card(c, s):
    lt = f'<div class="letter" style="margin-bottom:18px">{s["letter"]}</div>' if s.get('letter') else ''
    lab = f'<div class="sm red" style="font-weight:600;margin-bottom:22px">{s["label"]}</div>' if s.get('label') else ''
    sub = f'<div class="mute" style="margin-top:24px">{s["sub"]}</div>' if s.get('sub') else ''
    return (f'<div class="piece" style="left:90px;top:{s.get("top",230)}px;width:900px;transform:rotate({c.rot(s)}deg)">'
        f'<div class="paper" style="padding:46px 60px 70px">{c.head()}{lab}{lt}'
        f'<div class="q" style="font-size:{s.get("size",92)}px">{s["text"]}</div>{sub}</div>{teeth(900)}</div>')

def four_cards(c, s):
    pos = [(80, 455, -2.2), (560, 440, 1.8), (90, 830, 1.4), (565, 840, -1.6)]
    out = (f'<div class="piece" style="left:90px;top:120px;width:900px;transform:rotate(-1deg)">'
        f'{edge(900, "top")}<div class="paper" style="padding:30px 60px 40px">{c.head()}'
        f'<div class="big" style="font-size:84px;line-height:1.05">{s["title"]}</div></div>{edge(900, "bottom")}</div>')
    for (x, y, r), (l, t) in zip(pos, s['items']):
        out += (f'<div class="piece" style="left:{x}px;top:{y}px;width:440px;transform:rotate({r}deg)">'
            f'<div class="paper" style="padding:28px 34px 40px;min-height:300px">'
            f'<div class="letter" style="font-size:110px;margin-bottom:10px">{l}</div>'
            f'<div style="font:700 {s.get("size",50)}px/1.08 Oswald;text-transform:uppercase">{t}</div></div>{teeth(440, 20)}</div>')
    return out

def solution(c, s):
    rows = ''.join(f'<div class="ans"><span>{a}</span><b>{b}</b></div>' for a, b in s['rows'])
    t, pt = c.up(-40, 80)
    return (f'<div class="piece fromtop" style="left:240px;top:{t}px;width:620px;transform:rotate(-2.4deg)">'
        f'<div class="paper" style="padding:{pt}px 54px 120px">{c.head()}'
        f'<div class="big" style="font-size:96px">{s.get("title","Auflösung.")}</div><div class="hr"></div>{rows}<div class="hr"></div>'
        f'<div class="sm" style="font-size:24px;line-height:1.5">{s.get("note","")}</div>'
        f'<div class="stamp" style="right:40px;bottom:46px;transform:rotate(-9deg)">{s.get("stamp","Geholt")}</div>'
        f'</div>{edge(620, "bottom")}</div>')

def tomorrow(c, s):
    return (f'<div class="piece" style="left:90px;top:180px;width:820px;transform:rotate(-2deg)">'
        f'{edge(820, "top")}<div class="paper" style="padding:40px 60px 60px">{c.head()}'
        f'<div class="big" style="line-height:1.18">Morgen:<br><span class="red">Türchen {c.day+1:02d}.</span></div>'
        f'<div class="mute" style="margin-top:26px">{s["spiel"] if s["spiel"][-1] in "?!." else s["spiel"] + "."}{" " + s["teaser"] if s.get("teaser") else ""}</div>'
        f'</div>{edge(820, "bottom")}</div>'
        '<div class="onbg" style="position:absolute;left:90px;top:960px;font:500 34px/1.4 IBM Plex Mono">'
        f'{s.get("cta","Folg uns, damit dein<br>Duellpartner nicht vorne liegt.")}</div>')

def zettel(c, s):
    """Titel-/Endzettel mit Abrisskante oben und unten (List-Cover, Endfrage, Typen-Intro)."""
    body = f'<div class="hr"></div><div class="body">{s["text"]}</div>' if s.get('text') else ''
    mute = f'<div class="mute" style="margin-top:26px">{s["mute"]}</div>' if s.get('mute') else ''
    return (f'<div class="piece" style="left:{s.get("left",80)}px;top:{s.get("top",200)}px;width:{s.get("w",920)}px;transform:rotate({c.rot(s)}deg)">'
        f'{edge(s.get("w",920), "top")}<div class="paper" style="padding:40px 56px 60px">{c.head()}'
        f'<div class="big" style="font-size:{s.get("size",100)}px;line-height:1.08">{s["title"]}</div>{body}{mute}'
        f'</div>{edge(s.get("w",920), "bottom")}</div>')

def item(c, s):
    """Nummerierter Tippschein (Listenplatz, Typ, Red Flag, Minigame)."""
    ch = ''.join(f'<span class="chip">{x}</span>' for x in s.get('chips', []))
    num = f'<div class="letter" style="font-size:150px;margin-bottom:6px">{s["n"]}</div>' if s.get('n') not in (None, '') else ''
    return (f'<div class="piece" style="left:90px;top:{s.get("top",250)}px;width:900px;transform:rotate({c.rot(s)}deg)">'
        f'<div class="paper" style="padding:46px 60px 60px">{c.head()}{num}'
        f'<div class="q" style="font-size:{s.get("size",96)}px;margin-bottom:22px">{s["name"]}</div>'
        f'<div class="body" style="margin-bottom:28px">{s["text"]}</div>{ch}'
        f'</div>{teeth(900)}</div>')

def bon(c, s):
    """Freier Kassenbon von oben (Rückblick, Ergebnis, Gericht)."""
    rows = ''.join(f'<div class="row"><span>{a}</span><span>{b}</span></div>' for a, b in s.get('rows', []))
    st = f'<div class="stamp" style="right:40px;bottom:46px;transform:rotate(-9deg)">{s["stamp"]}</div>' if s.get('stamp') else ''
    t, pt = c.up(-40, 80)
    return (f'<div class="piece fromtop" style="left:200px;top:{t}px;width:680px;transform:rotate({s.get("rot",-1.8)}deg)">'
        f'<div class="paper" style="padding:{pt}px 54px 180px">{c.head()}'
        f'<div class="big" style="font-size:{s.get("size",96)}px">{s["title"]}</div><div class="hr"></div>{rows}'
        f'{"<div class=hr></div>" if rows else ""}<div class="body" style="font-size:30px">{s.get("text","")}</div>{st}'
        f'</div>{edge(680, "bottom")}</div>')

TYPES = dict(advent_cover=advent_cover, rules=rules, card=card, four_cards=four_cards, solution=solution,
             tomorrow=tomorrow, zettel=zettel, item=item, bon=bon)

def build(spec):
    c = Ctx(spec); pages = []
    foot = spec.get('footer', 'all')            # 'all' | 'none' | Liste von Slide-Nummern (1-basiert)
    for i, s in enumerate(spec['slides']):
        c.i = i
        f = foot == 'all' or (isinstance(foot, list) and (i + 1) in foot) or s.get('footer') is True
        pages.append(page(spec['bg'], TYPES[s['type']](c, s), f, spec.get('format') == 'reel'))
    return pages

# ---------- Layout-Prüfung im Browser ----------
CHECK_JS = r"""() => {
  const W=1080,H=document.body.clientHeight, reel=H>1500, out=[];
  const pieces=[...document.querySelectorAll('.piece')];
  const foot=document.querySelector('.foot');
  const fr=foot?foot.getBoundingClientRect():null;
  pieces.forEach((p,i)=>{
    const r=p.getBoundingClientRect();
    if(r.left<-10||r.right>W+10) out.push(`Papier ${i+1} ragt seitlich aus dem Bild`);
    if(r.bottom>H-20) out.push(`Papier ${i+1} ragt unten aus dem Bild`);
    if(reel && r.bottom>H-330) out.push(`Papier ${i+1} liegt in der TikTok-Leiste unten (Reel)`);
    if(reel && r.top<120 && !p.classList.contains('fromtop')) out.push(`Papier ${i+1} liegt oben unter der App-Leiste (Reel)`);
    if(fr && r.bottom>fr.top-14 && r.right>fr.left && r.left<fr.right) out.push(`Papier ${i+1} überdeckt den Footer`);
  });
  document.querySelectorAll('.big,.q,.letter,.body,.rule span,.ans b').forEach(e=>{
    if(e.scrollWidth>e.clientWidth+2) out.push(`Text zu breit: "${e.textContent.slice(0,40)}"`);
  });
  document.querySelectorAll('.stamp').forEach(s=>{
    const sr=s.getBoundingClientRect();
    // echte Textzeilen messen, nicht die Blockbox; Stempel ist gedreht, daher Mitte der Box prüfen
    const cx=(sr.left+sr.right)/2, cy=(sr.top+sr.bottom)/2, hw=s.offsetWidth/2-8, hh=s.offsetHeight/2-8;
    const ang=-(parseFloat((s.style.transform.match(/-?[\d.]+/)||[0])[0]))*Math.PI/180;
    const inside=(x,y)=>{const dx=x-cx,dy=y-cy;const u=dx*Math.cos(ang)-dy*Math.sin(ang),v=dx*Math.sin(ang)+dy*Math.cos(ang);return Math.abs(u)<hw&&Math.abs(v)<hh;};
    document.querySelectorAll('.big,.q,.row span,.ans,.body,.mute,.sm').forEach(e=>{
      if(s.contains(e)) return;
      const rg=document.createRange(); rg.selectNodeContents(e);
      for(const r of rg.getClientRects()){
        const t=r.top+r.height*.22,b=r.bottom-r.height*.22;
        const pts=[[r.left,t],[r.right,t],[r.left,b],[r.right,b],[(r.left+r.right)/2,(t+b)/2]];
        if(pts.some(([x,y])=>inside(x,y))){out.push(`Stempel liegt auf Text: "${e.textContent.slice(0,30)}"`);break;}
      }
    });
  });
  for(let i=0;i<pieces.length;i++)for(let j=i+1;j<pieces.length;j++){
    const a=pieces[i].getBoundingClientRect(),b=pieces[j].getBoundingClientRect();
    const ox=Math.min(a.right,b.right)-Math.max(a.left,b.left), oy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);
    if(ox>40&&oy>40) out.push(`Papier ${i+1} und ${j+1} überlappen (${Math.round(ox)}x${Math.round(oy)}px)`);
  }
  return [...new Set(out)];
}"""

async def render(spec_path):
    spec_path = Path(spec_path).resolve(); out = spec_path.parent
    spec = json.loads(spec_path.read_text(encoding='utf-8'))
    pages = build(spec); report = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920 if spec.get('format') == 'reel' else 1350})
        for n, html in enumerate(pages, 1):
            fn = out / f'_slide{n}.html'; fn.write_text(html, encoding='utf-8')
            await pg.goto(fn.as_uri()); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            issues = await pg.evaluate(CHECK_JS)
            # vier Karten liegen gewollt nah beieinander: kleine Überlappung erlaubt, Titelzettel nicht
            if issues: report[n] = issues
            await pg.screenshot(path=str(out / f'{n}.jpg'), type='jpeg', quality=92)
            fn.unlink()
        await b.close()
    (out / 'check.json').write_text(json.dumps({'layout': report}, ensure_ascii=False, indent=1), encoding='utf-8')
    return report

if __name__ == '__main__':
    r = asyncio.run(render(sys.argv[1]))
    print(json.dumps(r, ensure_ascii=False, indent=1) if r else 'Layout ok')
