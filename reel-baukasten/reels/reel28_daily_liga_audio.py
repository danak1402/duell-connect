import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
exec(open('/home/claude/work/reel38.py').read().split('BODY =')[0].split("# Untertitel")[0])
S.init(DUR)
# Beat (110 bpm), im Hook nur Schläge, Groove ab "Jeden Tag"
beat = 60 / 110; t = R['jeden1'] - .1; k = 0
while t < DUR - .6:
    add(kick(), t, .5 if k % 2 == 0 else .32); add(hat(), t + beat / 2, .22)
    if k % 4 == 3: add(hat(), t + beat * .75, .14)
    t += beat; k += 1
bm = S.mix.copy(); S.mix[:] = 0
# Riser vor "Jetzt wird's ernst"
def riser(d):
    tt = np.arange(int(d * SR)) / SR; f = 120 + 500 * (tt / d) ** 2
    n = S.rng.standard_normal(len(tt)); n = n - np.convolve(n, np.ones(20) / 20, 'same')
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .4 + n * .5) * (tt / d) ** 1.6
add(riser(R['jetzt'] - R['klingt']), R['klingt'], .8)
add(riser(.9), R['so'] - .9, .5)
# Hook
add(thump(), 0, .8); add(pop(), .02, .5)
add(thump(), R['gegen'], 1.0); add(whoosh(.3), R['ganze'] - .25, .5); add(thump(), R['ganze'], 1.2); add(kick(), R['ganze'], .9)
for c in CUTS[1:-1]: add(whoosh(.26), c - .13, .55)
# Szene 2 bis 11
add(whoosh(.3), R['challenge'] - .2, .4); add(thump(), R['versuch1'], .9); add(whoosh(.3), R['tabelle'] - .15, .4)
add(whoosh(.4), R['fehler'], .4); add(thump(), R['verzeiht'], .7)
add(thump(), R['ab'], .8)
for i in range(30): add(flick(), R['zaehlt'] + i * .07, .5)
add(thump(), R['schlecht'], 1.1); add(crumple(.3), R['schlecht'], .5)
for i in range(5): add(pop(), R['fuenf'] + i * .3, .35)
for i in range(8): add(pop(), R['dasselbe'] - .15 + i * .06, .45)
for i in range(7): add(flick(), R['minigame'] - .1 + i * .08, .6)
add(ding(), R['minigame'] + .5, .35)
add(thump(), R['versuch2'], .9); add(pop(), R['kein'] - .1, .5); add(thump(), R['kein'] + .25, 1.0)
add(thump(), R['jetzt'], 1.2); add(kick(), R['jetzt'], 1.0)
add(whoosh(.5), R['liga2'] - .1, .3)
for i in range(16): add(flick(), R['perf'] - .1 + i * .035, .4)
for i in range(12): add(pop(), R['perf'] + .25 + i * .05, .3)
add(ding(), R['perf'] + .9, .35)
add(whoosh(.5), R['ranking'] + .4, .4)
add(whoosh(.35), R['schlechte'] - .1, .4); add(crumple(.6), R['leistung'], 1.0); add(thump(), R['leistung'], 1.0); add(thump(), R['leistung'] + .25, .9)
add(whoosh(.6), R['rest'], .45)
for i in range(3): add(flick(), R['monat'] + i * .17, .6)
add(thump(), R['champion'], .9); add(ding(), R['champion'] + .05, .6); add(cheer(1.6), R['champion'], .5)
add(pop(), R['hast'], .5)
add(whoosh(.8), R['staub'] - .25, .7); add(crumple(.8), R['staub'], .5)
add(thump(), R['kann'] + .1, .8); add(ding(), R['kann'] + .5, .5); add(cheer(1.4), R['kann'] + .2, .35)
sm = S.mix.copy()
voice = np.zeros(S.N); v = S.readv('/home/claude/work/reel38/v/voice.wav'); off = TL['off']
i0 = int(-off * SR); n = min(len(v) - i0, S.N); voice[:n] = v[i0:i0 + n]
hop = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, S.N, hop)])
lv = np.where(rms > .02, .4, .75); lv = np.convolve(np.pad(lv, (6, 6), 'edge'), np.ones(6) / 6, 'same')[6:-6]
env = np.interp(np.arange(S.N), np.arange(len(lv)) * hop, lv)
out = bm / np.abs(bm).max() * env * .42 + sm / np.abs(sm).max() * .55 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97); f = int(.08 * SR); out[-f:] *= np.linspace(1, 0, f)
S.write('/home/claude/work/reel38/ton.wav', out); print('ok', DUR)
