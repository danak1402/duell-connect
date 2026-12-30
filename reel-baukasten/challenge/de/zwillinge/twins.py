"""Reel Flaggen-Zwillinge (Layout B). python3 twins.py frames t.. | render"""
import asyncio, json, os, subprocess, sys
from playwright.async_api import async_playwright
A = '/home/claude/duell-connect/assets'; D = '/home/claude/work/de_twins'; O = f'{D}/out'; os.makedirs(O, exist_ok=True)
FL = 'file:///home/claude/work/challenge/node_modules/flag-icons/flags/4x3/'
EP = json.load(open(f'{D}/ep.json')); V = json.load(open(f'{D}/v/vt.json'))  # name -> dur
FPS = 30; N = 5; C = 1.0; HOLD = 2.4
T = []; t = -.4
def seg(kind, dur, **kw):
    global t; T.append(dict(kind=kind, a=round(t, 3), z=round(t + dur, 3), **kw)); t += dur
def level(i):
    if i == 0:
        hook_at = .4 + .15; q_at = hook_at + V['hook'] + .25
        c0 = max(.6, q_at + V['q0'] + 1.4 - N * C)
        vs = [['hook', hook_at], ['q0', q_at]]
    else:
        c0 = .55; vs = [[f'q{i}', .35]]
    seg('level', c0 + N * C + HOLD, i=i, c0=c0, reveal=c0 + N * C, vs=vs)
def mid(k, extra=.7): seg(k, V[k] + extra, vs=[[k, .15]])
level(0); level(1); level(2); mid('rehook'); level(3); level(4); mid('cta', .9); mid('app', 1.4)
DUR = round(t, 2)
json.dump({'segs': T, 'dur': DUR}, open(f'{O}/timing.json', 'w'), indent=1)
HTML = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@import url('file://{A}/fonts.css');
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:#2a2622;overflow:hidden;position:relative;font-family:'IBM Plex Mono';color:#F3F0E8}}
#grain{{position:absolute;inset:0;background:url('file://{A}/grain.png');background-size:cover;mix-blend-mode:multiply;opacity:.55;pointer-events:none}}
.safe{{position:absolute;left:0;top:0;width:1080px;height:1920px;transform-origin:0 0;transform:translate(97px,290px) scale(.82)}}
.x{{position:absolute;left:0;right:0;text-align:center;opacity:0}}
.red{{color:#B3341F}}
#qt{{top:30px;font:700 84px/1 Oswald;text-transform:uppercase;letter-spacing:.02em}}
#dots{{top:150px;display:flex;justify-content:center;gap:22px}}
.d{{width:64px;height:64px;border-radius:50%;border:4px solid #F3F0E8;font:600 32px/56px 'IBM Plex Mono';text-align:center;color:#F3F0E8}}
.d.on{{background:#B3341F;border-color:#B3341F}} .d.done{{background:#5E584D;border-color:#9a9184;color:#d8d2c6}}
#lvl{{top:290px;font:700 62px/1.25 Oswald;text-transform:uppercase;color:#B3341F}}
.fl{{position:absolute;background:#F3F0E8;padding:14px;box-shadow:10px 18px 24px rgba(0,0,0,.45);opacity:0}}
.fl img{{width:100%;height:100%;display:block;object-fit:cover}}
.nm{{position:absolute;width:440px;text-align:center;font:700 70px/1.25 Oswald;text-transform:uppercase;opacity:0}}
#neq{{position:absolute;left:0;right:0;top:530px;text-align:center;font:700 120px/1 Oswald;color:#B3341F;opacity:0}}
#opts{{top:1000px;display:flex;justify-content:center;gap:30px}}
.o{{width:440px;height:128px;border:5px solid #F3F0E8;border-radius:68px;display:flex;align-items:center;justify-content:center;gap:18px;font:700 60px/1.2 Oswald;text-transform:uppercase}}
.o b{{width:70px;height:70px;border-radius:50%;background:#F3F0E8;color:#2a2622;font:700 44px/70px Oswald;text-align:center;flex:none}}
.o.ok{{background:#B3341F;border-color:#B3341F}} .o.ok b{{color:#B3341F}}
#num{{top:1200px;font:700 190px/1 Oswald}}
#mid{{top:470px;font:700 128px/1.1 Oswald;text-transform:uppercase;padding:0 60px}}
#app{{top:420px}} #app img{{width:240px;height:240px;border-radius:54px;box-shadow:0 18px 30px rgba(0,0,0,.45)}}
#app .n{{font:700 120px/1.1 Oswald;text-transform:uppercase;margin-top:40px}} #app .s{{font:500 30px 'IBM Plex Mono';letter-spacing:.2em;text-transform:uppercase;color:#bdb5a6;margin-top:18px}}
#app .l{{font:700 72px/1 Oswald;text-transform:uppercase;color:#B3341F;margin-top:44px}}
</style></head><body><div class="safe">
<div class="x" id="qt">{EP['quiz_title']}</div><div class="x" id="dots">{''.join(f'<div class="d">{k+1}</div>' for k in range(5))}</div>
<div class="x" id="lvl"></div>
<div class="fl" id="f1"><img id="i1"></div><div class="fl" id="f2"><img id="i2"></div><div id="neq">&ne;</div>
<div class="nm" id="n1"></div><div class="nm" id="n2"></div>
<div class="x" id="opts"><div class="o" id="o0"><b>A</b><span></span></div><div class="o" id="o1"><b>B</b><span></span></div></div>
<div class="x" id="num"></div><div class="x" id="mid"></div>
<div class="x" id="app"><img src="file:///home/claude/duell/assets/AppIcon-1024.png"><div class="n">{EP['game']}</div><div class="s">{EP['app_sub']}</div><div class="l">{EP['link']}</div></div>
</div><div id="grain"></div>
<script>
const T={json.dumps(T)},EP={json.dumps(EP,ensure_ascii=False)},FL='{FL}';
const $=i=>document.getElementById(i),cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),sg=(t,a,b)=>cl((t-a)/(b-a));
const back=x=>{{const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}},ease=x=>1-Math.pow(1-x,3);
function show(id,on,u,from){{const e=$(id);e.style.opacity=on?cl(u*1.6):0;e.style.transform=on?`translateY(${{(1-back(cl(u)))*(from||60)}}px) scale(${{.92+.08*back(cl(u))}})`:'none'}}
EP.items.forEach(i=>{{[i.code,i.twin].forEach(c=>{{const im=new Image();im.src=FL+c+'.svg'}})}});
function box(id,x,y,w,o,rot){{const e=$(id);e.style.left=x+'px';e.style.top=y+'px';e.style.width=w+'px';e.style.height=(w*.75)+'px';e.style.opacity=o;e.style.transform=`rotate(${{rot}}deg)`}}
window.setT=function(t){{const s=t<T[0].a?T[0]:(T.find(x=>t>=x.a&&t<x.z)||T[T.length-1]);const r=t-s.a,u=sg(r,0,.3);
 ['dots','lvl','num','mid','app','opts','qt'].forEach(i=>$(i).style.opacity=0);['f1','f2','n1','n2','neq'].forEach(i=>$(i).style.opacity=0);
 const lv=T.filter(x=>x.kind==='level');let cur=-1,done=lv.filter(x=>x.z<=t).length-1;if(s.kind==='level'){{cur=s.i;done=s.i-1}}
 if(s.kind!=='app'){{$('qt').style.opacity=1;$('dots').style.opacity=1;[...document.querySelectorAll('.d')].forEach((d,k)=>{{d.className='d'+(k===cur?' on':(k<=done?' done':''))}})}}
 if(s.kind==='rehook'||s.kind==='cta'){{$('mid').innerHTML=EP[s.kind+'_html'];show('mid',1,u)}}
 if(s.kind==='app')show('app',1,u);
 if(s.kind!=='level')return;
 const it=EP.items[s.i];$('lvl').textContent=EP.labels[s.i];show('lvl',1,s.i===0?1:u);
 $('i1').src=FL+it.code+'.svg';$('i2').src=FL+it.twin+'.svg';
 const fu=s.i===0?1:sg(r,0,.35),rot=s.i%2?1.2:-1.2;
 const p=ease(sg(r,s.reveal+.15,s.reveal+.75));
 // Flagge: gross in der Mitte, bei Aufloesung nach links, Zwilling kommt rechts rein
 const w=700-(700-420)*p,x=190-(190-40)*p,y=400+(470-400)*p;
 box('f1',x,y,w,cl(fu*1.5),rot*(1-p)-1.6*p);$('f1').style.transform+=` scale(${{.6+.4*back(fu)}})`;
 const q=back(sg(r,s.reveal+.45,s.reveal+.9));
 if(r>s.reveal+.45){{box('f2',620,470,420,cl(q*1.6),1.6);$('f2').style.transform+=` scale(${{.7+.3*q}})`;$('neq').style.opacity=cl(q*1.6)}}
 const nu=sg(r,s.reveal+.7,s.reveal+1.0);
 if(r>s.reveal+.7){{const a=$('n1'),b=$('n2');a.textContent=it.name;b.textContent=it.tname;a.style.left='30px';b.style.left='610px';a.style.top=b.style.top='820px';
  a.style.color='#B3341F';b.style.color='#bdb5a6';a.style.opacity=b.style.opacity=cl(nu*1.6)}}
 // Optionen
 const ou=s.i===0?1:sg(r,.1,.45);$('opts').style.opacity=cl(ou*1.6);$('opts').style.transform=`translateY(${{(1-back(ou))*60}}px)`;
 [0,1].forEach(k=>{{const o=$('o'+k);o.querySelector('span').textContent=it.opts[k];o.style.fontSize=(it.opts[k].length>9?50:60)+'px';
  const rev=r>=s.reveal;o.className='o'+(rev&&k===it.ok?' ok':'');o.style.opacity=rev&&k!==it.ok?.3:1}});
 if(r>=s.c0&&r<s.reveal){{const k=Math.floor((r-s.c0)/1.0);$('num').textContent=5-k;show('num',1,sg((r-s.c0)%1,0,.18),30);$('num').style.color=(5-k)===1?'#B3341F':'#F3F0E8'}}
}};setT(0);
</script></body></html>"""
open(f'{O}/page.html', 'w').write(HTML)
async def main(mode, args):
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files']); pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto(f'file://{O}/page.html'); await pg.wait_for_timeout(1500)
        if mode == 'frames':
            for a in args:
                await pg.evaluate(f'setT({a})'); await pg.screenshot(path=f'{O}/f_{float(a):05.2f}.jpg', type='jpeg', quality=88)
        else:
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', f'{O}/video.part.mp4'], stdin=subprocess.PIPE)
            for f in range(int((DUR + .4) * FPS)):
                await pg.evaluate(f'setT({f / FPS - .4})'); ff.stdin.write(await pg.screenshot(type='jpeg', quality=92))
            ff.stdin.close(); assert ff.wait() == 0; os.replace(f'{O}/video.part.mp4', f'{O}/video.mp4')
        await b.close()
    print('DUR', DUR)
if __name__ == '__main__': asyncio.run(main(sys.argv[1], sys.argv[2:]))
