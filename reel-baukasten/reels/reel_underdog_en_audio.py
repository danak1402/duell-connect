import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
exec(open('/home/claude/work/reel40_pre.py').read().split("# Untertitel")[0])
S.init(DUR)
beat = 60 / 112; t = R['here'] - .1; k = 0
while t < DUR - .6:
    add(kick(), t, .5 if k % 2 == 0 else .32); add(hat(), t + beat / 2, .22)
    if k % 4 == 3: add(hat(), t + beat * .75, .14)
    t += beat; k += 1
bm = S.mix.copy(); S.mix[:] = 0
# Riser (lang, 2 bis 3 gezielte Stellen), leise Anfangsphase angehoben
RIS = S.readv('/home/claude/work/reel40/v/riser_long.wav'); PEAK = 6.0
RIS = np.sign(RIS) * np.abs(RIS) ** .62; RIS = RIS[:int(6.3 * SR)]
f = int(.04 * SR); RIS[-f:] *= np.linspace(1, 0, f)
def riser_to(at, length, vol=1.0):
    length = min(length, PEAK, at)
    v = RIS[int((PEAK - length) * SR):]; add(v, at - length, vol)
riser_to(R['last'], 6.0, .9)
riser_to(R['twelve'], 6.0, .9)
riser_to(R['forget'], 6.0, .9)
# Hook
add(thump(), 0, .9); add(pop(), .02, .5)
add(pop(), R['lose'], .5); add(whoosh(.5), R['still'], .5); add(thump(), R['still'] + .7, 1.0); add(ding(), R['win'], .5); add(cheer(1.4), R['still'] + .6, .35)
add(whoosh(.4), R['dead'], .45); add(thump(), R['dead'] + .4, 1.1); add(crumple(.3), R['dead'] + .4, .5)
for c in CUTS[1:-1]: add(whoosh(.26), c - .13, .55)
for i in range(5): add(pop(), R['fifteen'] + i * .3, .3)
for k2 in range(5): add(pop(), CUTS[2] + k2 * .08, .35)
add(whoosh(.5), R['two'], .45); add(thump(), R['two'] + .5, .8)
add(whoosh(.4), R['minigame'] - .15, .4); add(thump(), R['minigame'] + .1, .6)
for i in range(3): add(pop(), R['everyone'] - .1 + i * .17, .5)
add(whoosh(.5), R['andthat'], .4)
for i in range(14): add(flick(), R['cleans'] - .1 + i * .05, .3)
add(thump(), R['nope'], 1.2); add(crumple(.5), R['nope'], .7)
for i in range(5): add(pop(), R['five'] + i * .12, .45)
for i in range(12): add(pop(), R['twelve'] - .2 + i * .07, .4)
add(thump(), R['twelve'] + .6, 1.0); add(ding(), R['twelve'] + .65, .5); add(cheer(1.4), R['twelve'] + .6, .35)
add(flick(), R['not_'] + .2, .5); add(flick(), R['not_'] + .85, .5); add(thump(), R['rules'], .9)
add(thump(), R['worse'], 1.2); add(kick(), R['worse'], 1.0)
for k2 in range(4): add(pop(), CUTS[5] + k2 * .12, .4)
add(thump(), R['one'], .8); add(thump(), R['wrong'], 1.0)
add(pop(), R['never'], .5); add(pop(), R['never'] + .15, .5); add(pop(), R['never'] + .3, .5); add(cheer(1.4), R['forget'], .4)
add(thump(), R['send'], .8); add(ding(), R['group'], .45); add(cheer(1.4), R['exposed'], .35)
sm = S.mix.copy()
voice = np.zeros(S.N); v = S.readv('/home/claude/work/reel40/v/voice.wav'); off = TL['off']
i0 = int(-off * SR)
if i0 >= 0: n = min(len(v) - i0, S.N); voice[:n] = v[i0:i0 + n]
else: n = min(len(v), S.N + i0); voice[-i0:-i0 + n] = v[:n]
hop = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, S.N, hop)])
lv = np.where(rms > .02, .4, .75); lv = np.convolve(np.pad(lv, (6, 6), 'edge'), np.ones(6) / 6, 'same')[6:-6]
env = np.interp(np.arange(S.N), np.arange(len(lv)) * hop, lv)
out = bm / np.abs(bm).max() * env * .42 + sm / np.abs(sm).max() * .6 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97); f = int(.08 * SR); out[-f:] *= np.linspace(1, 0, f)
S.write('/home/claude/work/reel40/ton.wav', out); print('ok', DUR)
