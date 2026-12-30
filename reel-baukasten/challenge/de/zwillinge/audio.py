import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, thump, ding, add, SR
D='/home/claude/work/de_twins'; T=json.load(open(f'{D}/out/timing.json')); OFF=.4; DUR=T['dur']+OFF
S.init(DUR)
def tick(hi=True):
    t=np.arange(int(.05*SR))/SR; f=1900 if hi else 1400; return np.sin(2*np.pi*f*t)*np.exp(-t*90)*.8
beat=60/108; t=0; k=0
while t<DUR-.5: add(kick(),t,.5 if k%2==0 else .3); add(hat(),t+beat/2,.2); t+=beat; k+=1
bm=S.mix.copy(); S.mix[:]=0
voice=np.zeros(S.N)
def vo(name,at):
    v=S.readv(f'{D}/v/{name}.wav'); i=int(at*SR); n=min(len(v),S.N-i); voice[i:i+n]+=v[:n]
for s in T['segs']:
    a=s['a']+OFF
    if s['kind']=='level':
        if s['i']>0: add(whoosh(.3),a,.35)
        else: add(thump(),a+.05,.7)
        for j in range(5): add(tick(j<4),a+s['c0']+j,.6)
        add(ding(),a+s['reveal'],.5); add(whoosh(.3),a+s['reveal']+.4,.3)
    else:
        add(whoosh(.3),a,.3)
        if s['kind']=='rehook': add(thump(),a+.1,.8)
        if s['kind']=='app': add(ding(),a+.2,.4)
    for n,at in s['vs']: vo(n,a+at)
sm=S.mix.copy()
hop=int(.05*SR); rms=np.array([np.sqrt(np.mean(voice[i:i+hop]**2)) for i in range(0,S.N,hop)])
lv=np.where(rms>.02,.35,.7); lv=np.convolve(np.pad(lv,(6,6),'edge'),np.ones(6)/6,'same')[6:-6]
env=np.interp(np.arange(S.N),np.arange(len(lv))*hop,lv)
out=bm/np.abs(bm).max()*env*.45+sm/np.abs(sm).max()*.45+voice/np.abs(voice).max()*.95
out/=max(1,np.abs(out).max()/.97); f=int(.05*SR); out[-f:]*=np.linspace(1,0,f)
S.write(f'{D}/out/ton.wav',out); print('ok')
