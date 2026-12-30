import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
exec(open('/home/claude/work/reel39_head.py').read().split("# Untertitel")[0])
S.init(DUR)
beat = 60 / 112; t = R['so'] - .1; k = 0
while t < DUR - .6:
    add(kick(), t, .5 if k % 2 == 0 else .32); add(hat(), t + beat / 2, .22)
    if k % 4 == 3: add(hat(), t + beat * .75, .14)
    t += beat; k += 1
bm = S.mix.copy(); S.mix[:] = 0
# Riser (lang, 2 bis 3 gezielte Stellen), leise Anfangsphase angehoben
RIS = S.readv('/home/claude/work/reel39/v/riser_long.wav'); PEAK = 6.0
RIS = np.sign(RIS) * np.abs(RIS) ** .62; RIS = RIS[:int(6.3 * SR)]
f = int(.04 * SR); RIS[-f:] *= np.linspace(1, 0, f)
def riser_to(at, length, vol=1.0):
    length = min(length, PEAK, at)
    v = RIS[int((PEAK - length) * SR):]; add(v, at - length, vol)
riser_to(R['ende'], R['ende'] - 0.0, .9)
riser_to(R['zwoelf'], 6.0, .9)
riser_to(R['mitternacht'] + .15, R['mitternacht'] + .15 - R['und3'] + .2, .9)
# Hook
add(thump(), 0, .9); add(pop(), .02, .5)
for k2 in range(3): add(thump(), k2 * .3, .7); add(pop(), k2 * .3, .4)
add(thump(), R['trotzdem'] - .1, 1.2); add(kick(), R['trotzdem'] - .1, .9)
for c in CUTS[1:-1]: add(whoosh(.26), c - .13, .55)
add(whoosh(.45), R['gewinnen'], .45); add(ding(), R['gewinnen'] + .3, .4)
add(whoosh(.5), R['ende'], .45); add(thump(), R['ende'] + .5, .9)
for i in range(5): add(pop(), R['fuenf'] + i * .3, .3)
for i in range(int((R['minigame'] - R['die']) / .07)): add(flick(), R['die'] + i * .07, .35)
add(thump(), R['zwei'], .6); add(thump(), R['euch'], .6); add(thump(), R['minigame'], .8)
for i in range(4): add(pop(), R['alle'] - .1 + i * .12, .5)
add(whoosh(.4), R['genau'] - .1, .4)
add(whoosh(.6), R['sieger1'], .35); add(thump(), R['falsch'], 1.2); add(crumple(.3), R['falsch'], .6)
add(pop(), R['fuenfp'], .5); add(whoosh(.5), R['zwoelf'] - .15, .5); add(thump(), R['zwoelf'], 1.0); add(ding(), R['zwoelf'] + .1, .5); add(cheer(1.4), R['zwoelf'], .35)
add(flick(), R['kein'] + .25, .5); add(flick(), R['kein'] + .65, .5); add(thump(), R['regeln'], .9)
add(thump(), R['gemein'], 1.2); add(kick(), R['gemein'], 1.0)
add(thump(), R['heute'], .7)
for i in range(4): add(pop(), R['zusammen'] - .35 + i * .08, .45)
add(thump(), R['mitternacht'] + .15, 1.1); add(cheer(1.6), R['mitternacht'] + .15, .4); add(ding(), R['mitternacht'] + .2, .5)
add(whoosh(.4), R['koenig'] - .1, .4); add(ding(), R['koenig'] + .2, .5)
add(whoosh(.4), R['hinten'], .4); add(crumple(.4), R['witz'], .5)
add(thump(), R['schick'], .8); add(ding(), R['gruppe'], .45); add(cheer(1.4), R['abgerechnet'], .35)
sm = S.mix.copy()
voice = np.zeros(S.N); v = S.readv('/home/claude/work/reel39/v/voice.wav'); off = TL['off']
i0 = int(-off * SR)
if i0 >= 0: n = min(len(v) - i0, S.N); voice[:n] = v[i0:i0 + n]
else: n = min(len(v), S.N + i0); voice[-i0:-i0 + n] = v[:n]
hop = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, S.N, hop)])
lv = np.where(rms > .02, .4, .75); lv = np.convolve(np.pad(lv, (6, 6), 'edge'), np.ones(6) / 6, 'same')[6:-6]
env = np.interp(np.arange(S.N), np.arange(len(lv)) * hop, lv)
out = bm / np.abs(bm).max() * env * .42 + sm / np.abs(sm).max() * .6 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97); f = int(.08 * SR); out[-f:] *= np.linspace(1, 0, f)
S.write('/home/claude/work/reel39/ton.wav', out); print('ok', DUR)
