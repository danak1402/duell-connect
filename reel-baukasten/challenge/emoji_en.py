"""Challenge-Reel Vorlage (Layout B, dunkel). python3 challenge_en.py frames t.. | render"""
import asyncio, json, os, subprocess, sys
sys.path.insert(0, '/home/claude/duell-connect/render')
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'; O = '/home/claude/work/en_wk/movies1/out'; os.makedirs(O, exist_ok=True)
EP = json.load(open('/home/claude/work/en_wk/movies1/ep.json'))
V = EP['voices']  # name -> {'file','dur'}
FPS = 30; CD = .7
# Zeitplan
T = []; t = .15
def seg(kind, dur, **kw):
    global t; T.append(dict(kind=kind, a=round(t, 3), z=round(t + dur, 3), **kw)); t += dur
seg('hook', V['hook']['dur'] + .9, voice='hook')
seg('tease', V['tease']['dur'] + .6, voice='tease')
def level(i):
    it = EP['items'][i]
    if i < 4:
        hold = max(.85, V[f'ans{i}']['dur'] + .35)
        seg('level', .5 + 3 * CD + hold, i=i, reveal=.5 + 3 * CD, voice_at=.5 + 3 * CD + .05, voice=f'ans{i}', n=3)
    else:
        seg('level', .5 + 4 * CD + V['l5']['dur'] + 1.0, i=i, reveal=None, cta=.5 + 4 * CD, voice_at=.5 + 4 * CD + .1, voice='l5', n=4)
level(0); level(1)
seg('app', V['app']['dur'] + .6, voice='app')
level(2)
seg('warn', V['warn']['dur'] + .6, voice='warn')
level(3)
seg('follow', V['follow']['dur'] + .6, voice='follow')
level(4)
seg('end', V['endv']['dur'] + 1.3, voice='endv')
DUR = round(t, 2)
json.dump({'segs': T, 'dur': DUR}, open(f'{O}/timing.json', 'w'), indent=1)
L = EP['labels']
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#2a2622;overflow:hidden;position:relative;font-family:'IBM Plex Mono';color:#F3F0E8}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55;pointer-events:none}}
.safe{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;transform:translate(97px,290px) scale(.82)}}
.x{{position:absolute;left:0;right:0;text-align:center;opacity:0}}
.red{{color:#B3341F}}
#dots{{top:150px;display:flex;justify-content:center;gap:22px}}
.d{{width:64px;height:64px;border-radius:50%;border:4px solid #F3F0E8;font:600 32px/56px 'IBM Plex Mono';text-align:center;color:#F3F0E8}}
.d.on{{background:#B3341F;border-color:#B3341F}} .d.done{{background:#5E584D;border-color:#9a9184;color:#d8d2c6}}
#lvl{{top:300px;font:700 62px/1 Oswald;text-transform:uppercase;color:#B3341F}}
#flag{{position:absolute;left:190px;top:400px;width:700px;height:525px;background:#F3F0E8;padding:16px;box-shadow:10px 18px 24px rgba(0,0,0,.45);opacity:0}}
#flag img{{width:100%;height:100%;display:block;object-fit:cover}}
#num{{top:1050px;font:700 230px/1 Oswald}}
#ans{{top:1090px;font:700 150px/1 Oswald;text-transform:uppercase}}
#cta{{top:1060px;font:700 92px/1.05 Oswald;text-transform:uppercase;padding:0 60px}}
#big{{top:540px;font:700 150px/1.02 Oswald;text-transform:uppercase;padding:0 50px}}
#kick{{top:470px;font:500 28px 'IBM Plex Mono';letter-spacing:.22em;text-transform:uppercase;color:#bdb5a6}}
#mid{{top:560px;font:700 128px/1.04 Oswald;text-transform:uppercase;padding:0 60px}}
#app{{top:470px}} #app img{{width:240px;height:240px;border-radius:54px;box-shadow:0 18px 30px rgba(0,0,0,.45)}}
#app .n{{font:700 120px/1 Oswald;text-transform:uppercase;margin-top:40px}} #app .s{{font:500 30px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;color:#bdb5a6;margin-top:18px}}
#app .l{{font:700 72px/1 Oswald;text-transform:uppercase;color:#B3341F;margin-top:44px}}
</style></head><body><div class="safe">
<div class="x" id="dots">{''.join(f'<div class="d">{k+1}</div>' for k in range(5))}</div>
<div class="x" id="lvl"></div><div id="flag"><img id="fimg"><div id="emo" style="position:absolute;inset:16px;display:flex;align-items:center;justify-content:center;font-size:120px;letter-spacing:6px;white-space:nowrap;color:#2a2622"></div></div>
<div class="x" id="num"></div><div class="x" id="ans"></div><div class="x" id="cta">{EP['cta_html']}</div>
<div class="x" id="kick">{EP['kicker']}</div><div class="x" id="big">{EP['hook_html']}</div><div class="x" id="mid"></div>
<div class="x" id="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div class="n"></div><div class="s"></div><div class="l"></div></div>
</div><div id="grain"></div>
<script>
const T={json.dumps(T)},EP={json.dumps(EP,ensure_ascii=False)},CD={CD};
const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sg=(t,a,b)=>cl((t-a)/(b-a));
const back=x=>{{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
function show(id,on,u,from){{const e=$(id);e.style.opacity=on?cl(u*1.6):0;e.style.transform=on?`translateY(${{(1-back(cl(u)))*(from||60)}}px) scale(${{.92+.08*back(cl(u))}})`:'none'}}
[].forEach(c=>{{const im=new Image();im.src='file:///home/claude/work/challenge/node_modules/flag-icons/flags/4x3/'+c+'.svg'}});
window.setT=function(t){{const s=t<T[0].a?T[0]:(T.find(x=>t>=x.a&&t<x.z)||T[T.length-1]);const r=t-s.a,u=sg(r,0,.3);
 ['dots','lvl','num','ans','cta','kick','big','mid','app'].forEach(i=>$(i).style.opacity=0);$('flag').style.opacity=0;
 let cur=-1,done=-1;if(s.kind==='level'){{cur=s.i;done=s.i-1}}else{{const prev=T.filter(x=>x.kind==='level'&&x.z<=t);done=prev.length-1}}
 if(s.kind!=='hook'&&s.kind!=='end'){{$('dots').style.opacity=1;[...document.querySelectorAll('.d')].forEach((d,k)=>{{d.className='d'+(k===cur?' on':(k<=done?' done':''))}})}}
 if(s.kind==='hook'){{show('kick',1,1);show('big',1,1);$('kick').style.top='110px';$('big').style.top='170px';
  const k=Math.floor(t/0.085),B=EP.blur_emoji;$('fimg').style.display='none';$('emo').textContent=B[k%B.length];$('emo').style.filter='blur(14px)';
  const f=$('flag');f.style.opacity=1;f.style.top='700px';f.style.transform=`translateY(${{Math.sin(t*40)*6}}px)`}}
 else {{$('kick').style.top='';$('big').style.top='';$('fimg').style.filter='none';$('emo').style.filter='none';$('flag').style.top=''}}
 if(['tease','warn','follow'].includes(s.kind)){{$('mid').innerHTML=EP[s.kind+'_html'];show('mid',1,u)}}
 if(s.kind==='app'||s.kind==='end'){{const a=$('app');a.querySelector('.n').textContent=s.kind==='app'?EP.game:'Duell';a.querySelector('.s').textContent=s.kind==='app'?EP.app_sub:EP.end_sub;a.querySelector('.l').textContent=EP.link;show('app',1,u)}}
 if(s.kind==='level'){{const it=EP.items[s.i];$('lvl').textContent=EP.labels[s.i];show('lvl',1,u);$('fimg').style.display='none';$('emo').textContent=it.emoji;$('emo').style.fontSize=(it.emoji.split(' ').length>3?'92px':'120px');
  const f=$('flag');const fu=sg(r,0,.35);f.style.opacity=cl(fu*1.5);f.style.transform=`rotate(${{s.i%2?1.2:-1.2}}deg) scale(${{.6+.4*back(fu)}})`;
  const c0=.5;if(s.reveal===null){{if(r>=c0&&r<s.cta){{const k=Math.floor((r-c0)/CD);$('num').textContent=s.n-k;show('num',1,sg((r-c0)%CD,0,.18),30);$('num').style.color=(s.n-k)===1?'#B3341F':'#F3F0E8'}}
    if(r>=s.cta)show('cta',1,sg(r,s.cta,s.cta+.3))}}
  else if(r>=c0&&r<s.reveal){{const k=Math.floor((r-c0)/CD);$('num').textContent=3-k;show('num',1,sg((r-c0)%CD,0,.18),30);$('num').style.color=(3-k)===1?'#B3341F':'#F3F0E8'}}
  else if(r>=s.reveal){{$('ans').textContent=it.name;show('ans',1,sg(r,s.reveal,s.reveal+.25))}}}}
}};setT(0);
</script></body></html>"""
open(f'{O}/page.html', 'w').write(HTML)
async def main(mode, args):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(f'file://{O}/page.html'); await pg.wait_for_timeout(1200)
        if mode == 'frames':
            for a in args:
                await pg.evaluate(f'setT({a})'); await pg.screenshot(path=f'{O}/f_{float(a):05.2f}.jpg', type='jpeg', quality=88)
        else:
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', f'{O}/video.part.mp4'], stdin=subprocess.PIPE)
            for f in range(int(DUR * FPS)):
                await pg.evaluate(f'setT({f / FPS})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0; os.replace(f'{O}/video.part.mp4', f'{O}/video.mp4')
        await b.close()
    print('DUR', DUR)
if __name__ == '__main__': asyncio.run(main(sys.argv[1], sys.argv[2:]))
