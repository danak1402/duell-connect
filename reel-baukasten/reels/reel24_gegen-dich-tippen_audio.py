import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
O = '/home/claude/work/reel34'; DUR = 62.2
T = json.load(open(f'{O}/timeline.json'))
def g(txt, seg, n=0): return [w['t'] for w in T['words'] if w['text'] == txt and w['seg'] == seg][n]
st = {s['file']: s['start'] for s in T['segs']}
S.init(DUR)
beat = 60 / 100; t = 0.0; k = 0
while t < DUR - .6:
    add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25); t += beat; k += 1
beatmix = S.mix.copy(); S.mix[:] = 0
for a in [.15, .3, .45]: add(pop(), a, .35)
add(pop(), g('welcher', 1), .5); add(pop(), g('Freunde', 1), .5); add(pop(), g('gegen', 1), .5); add(pop(), g('tippen', 1) + .15, .5); add(pop(), g('um', 1), .5)
add(thump(), g('gegen', 1), .7)
add(whoosh(), st['s2'] - .15, .4); add(thump(), g('Duell.', 2), 1.0); add(cheer(1.3), g('Duell.', 2) + .05, .25)
add(whoosh(.5), st['s3'], .35); add(thump(), g('zwei', 3) + .1, .5)
add(whoosh(.3), st['s4'] - .15, .4); add(thump(), st['s4'] + .25, .7)
add(whoosh(.3), g('Minigame', 4) - .1, .3)
for w in ['Reaktion.', 'Bluffen.', 'Wissen.']: add(pop(), g(w, 5) - .05, .5)
add(pop(), st['s6'], .45); add(pop(), g('gerissener', 6) + .1, .4)
add(whoosh(), st['s7'] - .15, .35); add(flick(), g('Tabelle', 7), .35); add(thump(), g('unten.', 7) + .2, .6)
add(pop(), st['s8'], .4); add(whoosh(.6), g('schwerer', 8) - .2, .35)
add(whoosh(), st['s9'] - .15, .35)
add(thump(), g('Keiner', 10), 1.0); add(crumple(), g('Keiner', 10) + .05, .4)
for i in range(4): add(flick(), g('tippen,', 11) - .1 + i * .1, .35)
add(thump(), g('verliert', 12) + .2, .6); add(pop(), g('leer', 12), .5); add(pop(), g('leer', 12) + .1, .5)
for i in range(6): add(pop(), g('Problem', 13) - .05 + i * .06, .35)
for i in range(2): add(flick(), g('auf', 14) - .15 + i * .12, .35)
for i in range(2): add(flick(), g('gegen', 14) - .1 + i * .12, .35)
add(thump(), g('Gewinnst', 15) + .2, .6); add(ding(), g('Gewinnst', 15) + .3, .5); add(cheer(1.4), g('Gewinnst', 15) + .3, .3)
add(pop(), g('leer', 15), .5); add(pop(), g('leer', 15) + .1, .5)
add(thump(), g('Dann', 16), .6); add(flick(), g('gegen', 16) - .15, .4)
add(whoosh(), st['s17'] - .15, .4); add(pop(), g('nie', 17), .5)
add(ding(), g('Duell.', 18), .55)
sfxm = S.mix.copy(); N = S.N
voice = np.zeros(N)
for sg in T['segs']:
    v = S.readv(f"{O}/{sg['file']}.wav").copy(); f_ = int(.01 * SR); v[:f_] *= np.linspace(0, 1, f_); v[-f_:] *= np.linspace(1, 0, f_)
    i = int(sg['offset'] * SR); n = min(len(v), N - i); voice[i:i + n] += v[:n]
hop_ = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop_] ** 2)) for i in range(0, N, hop_)])
sp = rms > .02; i = 0
while i < len(sp):
    if not sp[i]:
        j = i
        while j < len(sp) and not sp[j]: j += 1
        if i > 0 and j < len(sp) and (j - i) * .05 < .6: sp[i:j] = True
        i = j
    else: i += 1
lvl = np.where(sp, .28, .6); ramp = 6; ker = np.ones(ramp) / ramp
lvl = np.convolve(np.pad(lvl, (ramp, ramp), 'edge'), ker, 'same')[ramp:-ramp]
env_ = np.interp(np.arange(N), np.arange(len(lvl)) * hop_, lvl)
a, z = int((st['s9'] - .05) * SR), int((g('Keiner', 10) - .02) * SR); env_[a:z] *= 0.15
beatmix /= np.abs(beatmix).max(); sfxm /= np.abs(sfxm).max()
out = beatmix * env_ * .5 + sfxm * .45 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.05 * SR); out[-fade:] *= np.linspace(1, 0, fade)
S.write(f'{O}/ton_final.wav', out); print('ok')
