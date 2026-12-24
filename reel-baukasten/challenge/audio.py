import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, add, SR
O='/home/claude/work/chal2'; T=json.load(open(f'{O}/out/timing.json')); DUR=T['dur']; ep=json.load(open(f'{O}/ep.json'))
S.init(DUR)
def tick(hi=True):
    t=np.arange(int(.05*SR))/SR; f=1900 if hi else 1400; return np.sin(2*np.pi*f*t)*np.exp(-t*90)*.8
beat=60/108; t=0; k=0
while t<DUR-.5: add(kick(),t,.5 if k%2==0 else .3); add(hat(),t+beat/2,.2); t+=beat; k+=1
bm=S.mix.copy(); S.mix[:]=0
voice=np.zeros(S.N); env=np.ones(S.N)
def vo(name,at):
    fp=ep["voices"][name]["file"]; v=S.readv(fp if fp.startswith("/") else f"{O}/{fp}"); i=int(at*SR); n=min(len(v),S.N-i); voice[i:i+n]+=v[:n]
for s in T['segs']:
    a=s['a']
    if s['kind']=='level':
        add(whoosh(.3),a,.35)
        for j in range(s['n']): add(tick(j<s['n']-1),a+.5+j*.7,.6)
        if s.get('reveal') is not None: add(ding(),a+s['reveal'],.5)
        else:
            add(thump(),a+s['cta'],.8); i0,i1=int(a*SR),int(s['z']*SR); env[i0:i1]=.12
        vo(s['voice'],a+s['voice_at'])
    else:
        add(whoosh(.3),a,.3); vo(s['voice'],a+.15)
        if s['kind']=='hook':
            add(thump(),a+.1,.7); x=0
            while x<s['z']-.1:
                tt=np.arange(int(.02*SR))/SR; add(np.sin(2*np.pi*1400*tt)*np.exp(-tt*90)*.8,x,.18); x+=.085
        if s['kind']=='end': add(ding(),a+.2,.4)
sm=S.mix.copy()
hop=int(.05*SR); rms=np.array([np.sqrt(np.mean(voice[i:i+hop]**2)) for i in range(0,S.N,hop)])
lv=np.where(rms>.02,.35,.7); lv=np.convolve(np.pad(lv,(6,6),'edge'),np.ones(6)/6,'same')[6:-6]
env*=np.interp(np.arange(S.N),np.arange(len(lv))*hop,lv)
out=bm/np.abs(bm).max()*env*.45+sm/np.abs(sm).max()*.45+voice/np.abs(voice).max()*.95
out/=max(1,np.abs(out).max()/.97); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)
S.write(f'{O}/out/ton.wav',out); print('ok')
