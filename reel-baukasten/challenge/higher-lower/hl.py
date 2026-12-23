"""Higher-or-Lower Challenge (Layout B, dunkel). python3 hl.py frames t.. | render"""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'; W = '/home/claude/work/hl'; O = f'{W}/out'; os.makedirs(O, exist_ok=True)
FL = 'file:///home/claude/work/challenge/node_modules/flag-icons/flags/4x3/'
EP = json.load(open(f'{W}/ep.json')); V = EP['voices']
FPS = 30; CD = .7
T = []; t = .0
def seg(kind, dur, **kw):
    global t; T.append(dict(kind=kind, a=round(t, 3), z=round(t + dur, 3), **kw)); t += dur
seg('hook', V['hook']['dur'] + .7, voice='hook', vat=.1, split=EP['hook_split'] + .1)
seg('tease', V['tease']['dur'] + .5, voice='tease', vat=.15)
def level(i):
    if i < 4:
        rv = .7 + 3 * CD
        seg('level', rv + V[f'ans{i}']['dur'] + .35, i=i, reveal=rv, voice=f'ans{i}', vat=rv + .05, n=3)
    else:
        c = .7 + 4 * CD
        seg('level', c + V['l5']['dur'] + 1.0, i=i, reveal=None, cta=c, voice='l5', vat=c + .1, n=4)
level(0); level(1)
seg('app', V['app']['dur'] + .5, voice='app', vat=.15)
level(2)
seg('warn', V['warn']['dur'] + .5, voice='warn', vat=.15)
level(3)
seg('follow', V['follow']['dur'] + .5, voice='follow', vat=.15)
level(4)
seg('end', V['endv']['dur'] + 1.3, voice='endv', vat=.15)
DUR = round(t, 2)
json.dump({'segs': T, 'dur': DUR}, open(f'{O}/timing.json', 'w'), indent=1)
B = EP['base']
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#2a2622;overflow:hidden;position:relative;font-family:'IBM Plex Mono';color:#F3F0E8}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55;pointer-events:none}}
.safe{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;transform:translate(97px,290px) scale(.82)}}
.x{{position:absolute;left:0;right:0;text-align:center;opacity:0}}
.red{{color:#B3341F}}
#dots{{top:110px;display:flex;justify-content:center;gap:22px}}
.d{{width:64px;height:64px;border-radius:50%;border:4px solid #F3F0E8;font:600 32px/56px 'IBM Plex Mono';text-align:center;color:#F3F0E8}}
.d.on{{background:#B3341F;border-color:#B3341F}} .d.done{{background:#5E584D;border-color:#9a9184;color:#d8d2c6}}
#lvl{{top:205px;font:700 58px/1 Oswald;text-transform:uppercase;color:#B3341F}}
#kick{{top:112px;font:500 40px 'IBM Plex Mono';letter-spacing:.22em;text-transform:uppercase;color:#bdb5a6}}
#ttl{{top:170px;font:700 96px/1 Oswald;text-transform:uppercase}}
.paper{{position:absolute;background:#F3F0E8;color:#2a2622;box-shadow:10px 18px 24px rgba(0,0,0,.45);opacity:0}}
#base{{left:150px;top:300px;width:780px;height:210px;padding:18px;display:flex;align-items:center;gap:34px}}
#base img{{width:232px;height:174px;display:block;object-fit:cover}}
#base .bn{{font:700 64px/1 Oswald;text-transform:uppercase}} #base .bv{{font:700 92px/1 Oswald;color:#B3341F;margin-top:10px}}
#base .bk{{font:500 22px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;color:#5E584D;margin-bottom:10px}}
#q{{top:545px;font:500 28px 'IBM Plex Mono';letter-spacing:.14em;text-transform:uppercase;color:#bdb5a6}}
#card{{left:250px;top:600px;width:580px;padding:16px 16px 0}}
#card .fw{{width:548px;height:411px;overflow:hidden;position:relative}}
#card img{{width:548px;height:411px;display:block;object-fit:cover;position:absolute;left:0;top:0}}
#card .cn{{font:700 72px/110px Oswald;text-transform:uppercase;text-align:center;height:110px}}
#btns{{top:1190px;display:flex;justify-content:center;gap:40px}}
.b{{width:340px;height:112px;border:5px solid #F3F0E8;border-radius:60px;font:700 58px/102px Oswald;text-transform:uppercase;text-align:center;transition:none}}
.b.win{{background:#B3341F;border-color:#B3341F}} .b.lose{{opacity:.28}}
#num{{top:1350px;font:700 170px/1 Oswald}}
#val{{top:1365px;font:700 150px/1 Oswald;color:#F3F0E8}}
#cta{{top:1345px;font:700 80px/1.05 Oswald;text-transform:uppercase;padding:0 60px}}
#mid{{top:720px;font:700 112px/1.05 Oswald;text-transform:uppercase;padding:0 70px}}
#sub{{top:1180px;font:700 120px/1.02 Oswald;text-transform:uppercase}}
#big{{top:560px;font:700 190px/1 Oswald;text-transform:uppercase;padding:0 50px}}
#app{{top:470px}} #app img{{width:240px;height:240px;border-radius:54px;box-shadow:0 18px 30px rgba(0,0,0,.45)}}
#app .n{{font:700 120px/1 Oswald;text-transform:uppercase;margin-top:40px}} #app .s{{font:500 30px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;color:#bdb5a6;margin-top:18px}}
#app .l{{font:700 72px/1 Oswald;text-transform:uppercase;color:#B3341F;margin-top:44px}}
</style></head><body><div class="safe">
<div class="x" id="dots">{''.join(f'<div class="d">{k+1}</div>' for k in range(5))}</div>
<div class="x" id="lvl"></div><div class="x" id="kick">{EP['kicker']}</div><div class="x" id="ttl">{EP['title_html'].replace('<br>',' ')}</div>
<div class="paper" id="base"><img src="{FL}{B['code']}.svg"><div><div class="bk">Base card</div><div class="bn">{B['name']}</div><div class="bv">{B['val']}</div></div></div>
<div class="x" id="q">Higher or lower than {B['name']}?</div>
<div class="paper" id="card"><div class="fw"><img id="fimg"></div><div class="cn" id="cn"></div></div>
<div class="x" id="btns"><div class="b" id="bh">&#9650; Higher</div><div class="b" id="bl">&#9660; Lower</div></div>
<div class="x" id="num"></div><div class="x" id="val"></div><div class="x" id="cta">{EP['cta_html']}</div>
<div class="x" id="mid"></div><div class="x" id="sub"></div><div class="x" id="big">{EP['hook_html']}</div>
<div class="x" id="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div class="n"></div><div class="s"></div><div class="l"></div></div>
</div><div id="grain"></div>
<script>
const T={json.dumps(T)},EP={json.dumps(EP,ensure_ascii=False)},CD={CD},FL='{FL}';
const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sg=(t,a,b)=>cl((t-a)/(b-a));
const back=x=>{{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
function show(id,on,u,from){{const e=$(id);e.style.opacity=on?cl(u*1.6):0;e.style.transform=on?`translateY(${{(1-back(cl(u)))*(from||60)}}px) scale(${{.92+.08*back(cl(u))}})`:'none'}}
function paper(id,u,rot){{const e=$(id);e.style.opacity=cl(u*1.5);e.style.transform=`rotate(${{rot}}deg) scale(${{.6+.4*back(cl(u))}})`}}
// alle Flaggen vorladen
EP.blur.concat(EP.items.map(i=>i.code)).forEach(c=>{{const im=new Image();im.src=FL+c+'.svg'}});
window.setT=function(t){{const s=T.find(x=>t>=x.a&&t<x.z)||T[T.length-1];const r=t-s.a,u=sg(r,0,.3);
 ['dots','lvl','kick','ttl','q','btns','num','val','cta','mid','sub','big','app'].forEach(i=>$(i).style.opacity=0);['base','card'].forEach(i=>$(i).style.opacity=0);
 $('card').style.filter='none';$('fimg').style.filter='none';$('bh').className='b';$('bl').className='b';
 let cur=-1,done=-1;if(s.kind==='level'){{cur=s.i;done=s.i-1}}else{{done=T.filter(x=>x.kind==='level'&&x.z<=t).length-1}}
 if(!['hook','end','app'].includes(s.kind)){{$('dots').style.opacity=1;[...document.querySelectorAll('.d')].forEach((d,k)=>{{d.className='d'+(k===cur?' on':(k<=done?' done':''))}})}}
 if(!['end','app'].includes(s.kind)){{paper('base',s.kind==='hook'?1:1,-1.2)}}
 if(s.kind==='hook'){{
  if(r<s.split||r>=s.split+.9){{
   $('kick').style.opacity=1;$('ttl').style.opacity=1;
   // Schnelldurchlauf, verschwommen
   const k=Math.floor(t/0.085);$('fimg').src=FL+EP.blur[k%EP.blur.length]+'.svg';$('fimg').style.filter='blur(16px)';$('cn').textContent='?????';
   const c=$('card');c.style.opacity=1;c.style.transform=`rotate(1.4deg) translateY(${{Math.sin(t*40)*6}}px)`;$('cn').style.filter='blur(6px)';
   $('btns').style.opacity=1;
   if(r>=s.split+.9){{$('sub').innerHTML='All <span class=red>5</span>?';$('sub').style.opacity=0;$('q').style.opacity=1}}
  }} else {{['base'].forEach(i=>$(i).style.opacity=0);show('big',1,sg(r,s.split,s.split+.25))}}
 }} else $('cn').style.filter='none';
 if(['tease','warn','follow'].includes(s.kind)){{$('mid').innerHTML=EP[s.kind+'_html'];show('mid',1,u)}}
 if(s.kind==='app'||s.kind==='end'){{const a=$('app');a.querySelector('.n').textContent=s.kind==='app'?EP.game:'Duell';a.querySelector('.s').textContent=s.kind==='app'?EP.app_sub:EP.end_sub;a.querySelector('.l').textContent=EP.link;show('app',1,u)}}
 if(s.kind==='level'){{const it=EP.items[s.i];$('lvl').textContent=EP.labels[s.i];show('lvl',1,u);$('q').style.opacity=cl(r*3);
  $('fimg').src=FL+it.code+'.svg';$('cn').textContent=it.name;paper('card',sg(r,0,.35),s.i%2?1.4:-1.6);
  show('btns',1,sg(r,.25,.55),30);
  const c0=.7;
  if(s.reveal===null){{if(r>=c0&&r<s.cta){{const k=Math.floor((r-c0)/CD);$('num').textContent=s.n-k;show('num',1,sg((r-c0)%CD,0,.18),30);$('num').style.color=(s.n-k)===1?'#B3341F':'#F3F0E8'}}
    if(r>=s.cta){{$('btns').style.opacity=0;show('cta',1,sg(r,s.cta,s.cta+.3))}}}}
  else if(r>=c0&&r<s.reveal){{const k=Math.floor((r-c0)/CD);$('num').textContent=3-k;show('num',1,sg((r-c0)%CD,0,.18),30);$('num').style.color=(3-k)===1?'#B3341F':'#F3F0E8'}}
  else if(r>=s.reveal){{$('bh').className='b '+(it.hi?'win':'lose');$('bl').className='b '+(it.hi?'lose':'win');$('val').textContent=it.val;show('val',1,sg(r,s.reveal,s.reveal+.25))}}}}
}};setT(0);
</script></body></html>"""
open(f'{O}/page.html', 'w').write(HTML)
async def main(mode, args):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(f'file://{O}/page.html'); await pg.wait_for_timeout(1500)
        async def at(x):
            await pg.evaluate(f'setT({x})'); await pg.evaluate('new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
        if mode == 'frames':
            for a in args:
                await at(a); await pg.screenshot(path=f'{O}/f_{float(a):05.2f}.jpg', type='jpeg', quality=88)
        else:
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', f'{O}/video.part.mp4'], stdin=subprocess.PIPE)
            for f in range(int(DUR * FPS)):
                await at(f / FPS); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0; os.replace(f'{O}/video.part.mp4', f'{O}/video.mp4')
        await b.close()
    print('DUR', DUR)
if __name__ == '__main__': asyncio.run(main(sys.argv[1], sys.argv[2:]))
