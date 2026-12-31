import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
exec(open('/home/claude/work/reel41_pre.py').read().split("# Untertitel")[0])
S.init(DUR)
beat = 60 / 112; t = CUTS[1] - .1; k = 0
while t < DUR - .6:
    add(kick(), t, .5 if k % 2 == 0 else .32); add(hat(), t + beat / 2, .22)
    if k % 4 == 3: add(hat(), t + beat * .75, .14)
    t += beat; k += 1
bm = S.mix.copy(); S.mix[:] = 0
RIS = S.readv('/home/claude/work/reel41/v/riser_long.wav'); PEAK = 6.0
RIS = np.sign(RIS) * np.abs(RIS) ** .62; RIS = RIS[:int(6.3 * SR)]
f = int(.04 * SR); RIS[-f:] *= np.linspace(1, 0, f)
def riser_to(at, length, vol=1.0):
    length = min(length, PEAK, at)
    v = RIS[int((PEAK - length) * SR):]; add(v, at - length, vol)
riser_to(R['tippt1'], 6.0, .9)
riser_to(R['verliere'], 6.0, .9)
# Hook
add(thump(), 0, .9); add(pop(), .02, .5)
add(crumple(.5), R['niemals'], .7); add(whoosh(.4), R['niemals'] + .1, .4)
add(flick(), R['getippt'], .5); add(whoosh(.4), R['joker1'] - .3, .45); add(thump(), R['joker1'], 1.2)
for c in CUTS[1:-1]: add(whoosh(.26), c - .13, .55)
for k2 in range(6): add(pop(), CUTS[1] + k2 * .08, .35)
for k2 in range(3): add(pop(), R['lieb'] - .1 + k2 * .1, .35)
add(thump(), R['punkte1'], 1.1); add(crumple(.4), R['punkte1'] + .15, .4)
add(thump(), R['tippt1'], 1.2); add(ding(), R['tippt1'] + .05, .45)
add(flick(), R['pass_'], .5)
for i in range(5): add(pop(), R['fuenf'] + i * .3, .3)
for k2 in range(5): add(pop(), CUTS[4] + k2 * .08, .35)
add(whoosh(.5), R['zwei'], .45); add(thump(), R['zwei'] + .5, .8)
add(whoosh(.4), R['minigame'] - .15, .4); add(thump(), R['minigame'] + .1, .6)
for i in range(3): add(pop(), R['alle'] - .1 + i * .17, .5)
add(thump(), R['joker2'], 1.0); add(ding(), R['doppelt'], .5)
add(flick(), CUTS[5] + .1, .4); add(thump(), R['mit2'], 1.0)
add(thump(), R['verliere'], 1.3); add(crumple(.5), R['verliere'], .6)
for i in range(24): add(pop(), R['vier'] + i * .04, .28)
add(ding(), R['vier'] + .9, .5); add(cheer(1.4), R['vier'] + .9, .35)
add(whoosh(.6), R['stiller'] - .9, .3)
add(thump(), CUTS[7] + .05, .8); add(ding(), R['traut'], .45); add(cheer(1.4), R['traut'], .35)
sm = S.mix.copy()
voice = np.zeros(S.N); v = S.readv('/home/claude/work/reel41/v/voice.wav'); off = TL['off']
i0 = int(-off * SR)
if i0 >= 0: n = min(len(v) - i0, S.N); voice[:n] = v[i0:i0 + n]
else: n = min(len(v), S.N + i0); voice[-i0:-i0 + n] = v[:n]
hop = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, S.N, hop)])
lv = np.where(rms > .02, .4, .75); lv = np.convolve(np.pad(lv, (6, 6), 'edge'), np.ones(6) / 6, 'same')[6:-6]
env = np.interp(np.arange(S.N), np.arange(len(lv)) * hop, lv)
out = bm / np.abs(bm).max() * env * .42 + sm / np.abs(sm).max() * .6 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97); f = int(.08 * SR); out[-f:] *= np.linspace(1, 0, f)
S.write('/home/claude/work/reel41/ton.wav', out); print('ok', DUR)
