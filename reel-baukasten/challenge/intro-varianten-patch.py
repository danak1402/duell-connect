import sys, re
def rep(s, a, b):
    assert a in s, (a[:80]); return s.replace(a, b, 1)
def patch_hl(p):
    s = open(p).read()
    a = s.index("T = []; t = .0"); b = s.index("DUR = round(t, 2)")
    s = s[:a] + '''ORDER = EP.get('order', 'normal'); FN = EP.get('first_n', 3); FCD = EP.get('first_cd', CD)
T = []; t = .0 if ORDER == 'normal' else -.4
def seg(kind, dur, **kw):
    global t; T.append(dict(kind=kind, a=round(t, 3), z=round(t + dur, 3), **kw)); t += dur
def hook():
    sp = EP['hook_split'] + .1 if ORDER == 'normal' else 0
    seg('hook', V['hook']['dur'] + (.7 if ORDER == 'normal' else .5), voice='hook', vat=.1 if ORDER == 'normal' else .05, split=sp)
def level(i):
    n, cd = (FN, FCD) if (i == 0 and ORDER != 'normal') else (3, CD)
    if i < 4:
        rv = .7 + n * cd
        seg('level', rv + V[f'ans{i}']['dur'] + .35, i=i, reveal=rv, voice=f'ans{i}', vat=rv + .05, n=n, cd=cd)
    else:
        c = .7 + 4 * CD
        seg('level', c + V['l5']['dur'] + 1.0, i=i, reveal=None, cta=c, voice='l5', vat=c + .1, n=4, cd=CD)
def mid(k): seg(k, V[k]['dur'] + .5, voice=k, vat=.15)
if ORDER == 'normal':
    hook(); mid('tease'); level(0); level(1); mid('app'); level(2); mid('warn'); level(3); mid('follow'); level(4)
elif ORDER == 'cold':
    level(0); level(1); mid('app'); level(2); mid('warn'); level(3); mid('follow'); level(4)
elif ORDER == 'after1':
    level(0); hook(); level(1); mid('app'); level(2); mid('warn'); level(3); mid('follow'); level(4)
elif ORDER == 'after2':
    level(0); level(1); hook(); level(2); mid('app'); level(3); mid('follow'); level(4)
seg('end', V['endv']['dur'] + 1.3, voice='endv', vat=.15)
''' + s[b:]
    s = rep(s, "const k=Math.floor((r-c0)/CD);$('num').textContent=s.n-k;", "const k=Math.floor((r-c0)/s.cd);$('num').textContent=s.n-k;")
    s = rep(s, "show('num',1,sg((r-c0)%CD,0,.18),30);$('num').style.color=(s.n-k)===1", "show('num',1,sg((r-c0)%s.cd,0,.18),30);$('num').style.color=(s.n-k)===1")
    s = rep(s, "else if(r>=c0&&r<s.reveal){{const k=Math.floor((r-c0)/CD);$('num').textContent=3-k;show('num',1,sg((r-c0)%CD,0,.18),30);$('num').style.color=(3-k)===1",
               "else if(r>=c0&&r<s.reveal){{const k=Math.floor((r-c0)/s.cd);$('num').textContent=s.n-k;show('num',1,sg((r-c0)%s.cd,0,.18),30);$('num').style.color=(s.n-k)===1")
    # Kalter Einstieg: Titel oben statt Punkte
    s = rep(s, " if(s.kind==='level'){{const it=EP.items[s.i];$('lvl').textContent=EP.labels[s.i];show('lvl',1,u);",
               " if(s.kind==='level'){{const it=EP.items[s.i];$('lvl').textContent=EP.labels[s.i];show('lvl',1,u);\n  if(EP.order==='cold'&&s.i===0){{$('dots').style.opacity=0;$('lvl').style.opacity=0;$('kick').style.opacity=1;$('ttl').style.opacity=1;$('base').style.top='300px'}}")
    open(p, 'w').write(s)
def patch_ch(p):
    s = open(p).read()
    a = s.index("T = []; t = .15"); b = s.index("DUR = round(t, 2)")
    s = s[:a] + '''ORDER = EP.get('order', 'normal')
T = []; t = .15 if ORDER == 'normal' else -.4
def seg(kind, dur, **kw):
    global t; T.append(dict(kind=kind, a=round(t, 3), z=round(t + dur, 3), **kw)); t += dur
def level(i):
    if i < 4:
        hold = max(.85, V[f'ans{i}']['dur'] + .35)
        seg('level', .5 + 3 * CD + hold, i=i, reveal=.5 + 3 * CD, voice_at=.5 + 3 * CD + .05, voice=f'ans{i}', n=3)
    else:
        seg('level', .5 + 4 * CD + V['l5']['dur'] + 1.0, i=i, reveal=None, cta=.5 + 4 * CD, voice_at=.5 + 4 * CD + .1, voice='l5', n=4)
def mid(k): seg(k, V[k]['dur'] + .6, voice=k)
def hook(): seg('hook', V['hook']['dur'] + (.9 if ORDER == 'normal' else .6), voice='hook')
if ORDER == 'normal':
    hook(); mid('tease'); level(0); level(1); mid('app'); level(2); mid('warn'); level(3); mid('follow'); level(4)
elif ORDER == 'after1':
    level(0); hook(); level(1); mid('app'); level(2); mid('warn'); level(3); mid('follow'); level(4)
elif ORDER == 'after2':
    level(0); level(1); hook(); level(2); mid('app'); level(3); mid('follow'); level(4)
seg('end', V['endv']['dur'] + 1.3, voice='endv')
''' + s[b:]
    open(p, 'w').write(s)
def patch_audio(p):
    s = open(p).read()
    s = s.replace("for s in T['segs']:\n    a=s['a']", "for s in T['segs']:\n    a=max(0,s['a'])", 1)
    s = s.replace("for j in range(s['n']): add(tick(j<s['n']-1),a+.7+j*.7,.6)", "for j in range(s['n']): add(tick(j<s['n']-1),s['a']+.7+j*s.get('cd',.7),.6)")
    s = s.replace("if s.get('reveal') is not None: add(ding(),a+s['reveal'],.5)", "if s.get('reveal') is not None: add(ding(),s['a']+s['reveal'],.5)")
    s = s.replace("add(thump(),a+s['cta'],.8)", "add(thump(),s['a']+s['cta'],.8)")
    s = s.replace("vo(s['voice'],a+s['vat'])", "vo(s['voice'],s['a']+s['vat'])")
    s = s.replace("for j in range(s['n']): add(tick(j<s['n']-1),a+.5+j*.7,.6)", "for j in range(s['n']): add(tick(j<s['n']-1),s['a']+.5+j*.7,.6)")
    s = s.replace("vo(s['voice'],a+s['voice_at'])", "vo(s['voice'],s['a']+s['voice_at'])")
    s = s.replace("x=0\n            while x<s['z']-.1:", "x=a\n            while x<s['z']-.1:")
    s = s.replace("add(thump(),a+s['split'],.6)", "if s['split']>0: add(thump(),a+s['split'],.6)")
    s = s.replace("add(thump(),a+.02,.7); x=0\n            while x<s['z']-.05:\n                if x<s['split']:", "add(thump(),a+.02,.7); x=a\n            while x<s['z']-.05:\n                if x<a+s['split']:")
    open(p, 'w').write(s)
for d in sys.argv[1:]:
    import os
    if os.path.exists(f'{d}/hl.py'): patch_hl(f'{d}/hl.py')
    if os.path.exists(f'{d}/challenge_en.py'): patch_ch(f'{d}/challenge_en.py')
    patch_audio(f'{d}/audio.py'); print('ok', d)
