import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
exec(open('/home/claude/work/reel42_pre.py').read().split("# Untertitel")[0])
S.init(DUR)
beat = 60 / 112; t = CUTS[1] - .1; k = 0
while t < DUR - .6:
    add(kick(), t, .5 if k % 2 == 0 else .32); add(hat(), t + beat / 2, .22)
    if k % 4 == 3: add(hat(), t + beat * .75, .14)
    t += beat; k += 1
bm = S.mix.copy(); S.mix[:] = 0
RIS = S.readv('/home/claude/work/reel39/v/riser_long.wav'); PEAK = 6.0
RIS = np.sign(RIS) * np.abs(RIS) ** .62; RIS = RIS[:int(6.3 * SR)]
f = int(.04 * SR); RIS[-f:] *= np.linspace(1, 0, f)
def riser_to(at, length, vol=1.0):
    length = min(length, PEAK, at)
    v = RIS[int((PEAK - length) * SR):]; add(v, at - length, vol)
riser_to(R['erwischt'], 5.0, .9)
riser_to(R['duell1'], 5.0, .9)
# Drohnen-Summen
def buzz(d):
    tt=np.arange(int(d*SR))/SR; f=190+8*np.sin(2*np.pi*3*tt)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+np.sin(2*np.pi*2*np.cumsum(f)/SR)*.3
    e=np.minimum(1,tt/.4)*np.minimum(1,(d-tt)/.4); return x*e*.35
add(thump(), 0, .8)
add(flick(), R['kleben']+.25, .6); add(thump(), R['kleben']+.25, .6)
n=0
for k in range(14): add(pop(), R['unz']+(R['und0']-R['unz'])*k/14, .3)
for k in range(30): add(pop(), R['und0']+(R['ecke']+.4-R['und0'])*k/30, .25)
for c in CUTS[1:-1]: add(whoosh(.26), c - .13, .55)
add(buzz(R['erwischt']-R['feind']+.6), R['feind']-.4, .5)
add(thump(), R['erwischt'], 1.6); add(crumple(.8), R['erwischt'], .9); add(whoosh(.8), R['erwischt']+.05, .5)
add(buzz(CUTS[4]-CUTS[3]), CUTS[3], .45)
for k in range(6): add(ding(), R['panzer3']+.4+k*.18, .12)
add(ding(), R['qr2']+.05, .6); add(flick(), R['landen'], .4)
add(thump(), R['duell1'], 1.3); add(cheer(1.4), R['duell1']+.1, .3)
add(thump(), R['zufaellig']+.5, .8)
for k in range(10): add(pop(), R['zufaellig']+.3+k*.13, .25)
add(ding(), R['geschickt'], .45)
for k in range(3): add(thump(), R['laut']+k*.3, .7)
add(thump(), R['person'], 1.1); add(ding(), R['person']+.05, .4)
for k in range(6): add(pop(), R['holst']+k*.06+.5, .3)
add(thump(), CUTS[9]+.05, .8); add(ding(), R['bio'], .45); add(cheer(1.4), R['bio'], .35)
sm = S.mix.copy()
voice = np.zeros(S.N); v = S.readv('/home/claude/work/reel42/v/voice.wav'); off = TL['off']
i0 = int(-off * SR)
if i0 >= 0: n = min(len(v) - i0, S.N); voice[:n] = v[i0:i0 + n]
else: n = min(len(v), S.N + i0); voice[-i0:-i0 + n] = v[:n]
hop = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, S.N, hop)])
lv = np.where(rms > .02, .4, .75); lv = np.convolve(np.pad(lv, (6, 6), 'edge'), np.ones(6) / 6, 'same')[6:-6]
env = np.interp(np.arange(S.N), np.arange(len(lv)) * hop, lv)
out = bm / np.abs(bm).max() * env * .42 + sm / np.abs(sm).max() * .6 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97); f = int(.08 * SR); out[-f:] *= np.linspace(1, 0, f)
S.write('/home/claude/work/reel42/ton.wav', out); print('ok', DUR)
