import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
O = '/home/claude/work/en02'; DUR = 35.0
T = json.load(open(f'{O}/timeline.json'))
def g(txt, seg, n=0): return [w['t'] for w in T['words'] if w['text'] == txt and w['seg'] == seg][n]
S.init(DUR)
beat = 60 / 100; t = 0.0; k = 0
while t < DUR - .6:
    add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25); t += beat; k += 1
beatmix = S.mix.copy(); S.mix[:] = 0
add(thump(), g('fight.', 1), .9); add(crumple(), g('fight.', 1) + .05, .4)
add(whoosh(), g('Duell.', 2) - .15, .4); add(thump(), g('Duell.', 2), 1.0)
add(ding(), g('two', 3), .4); add(whoosh(.4), g('go', 3) - .1, .4); add(thump(), g('one-v-one', 3), .9)
add(pop(), g('minigames:', 3) - .1, .4)
for w in ['bluffing,', 'speed,', 'reflexes,', 'memory,']: add(whoosh(.25), g(w, 4) - .12, .45); add(thump(), g(w, 4) - .05, .4)
for i in range(10): add(pop(), g('and', 4) + i * .06, .25)
add(thump(), g('fights.', 5), .7)
for i in range(3): add(flick(), g('picks', 6) - .1 + i * .12, .35)
add(thump(), g('win.', 6), .8)
add(cheer(2.2), g('crowd', 7) - .1, .45)
add(crumple(), g('loser', 8), .5); add(thump(), g('loser', 8), .9); add(ding(), g('loser', 8) + .3, .35); add(thump(), g('nothing.', 8), .6)
add(pop(), g('Alliances', 9), .5); add(ding(), g('Alliances', 9) + .3, .3)
add(thump(), g('grudges', 9), .9); add(crumple(), g('grudges', 9) + .05, .4)
add(whoosh(.8), g('and', 9), .4)
add(thump(), g('pure', 9), 1.0); add(cheer(1.8), g('pure', 9) + .1, .35)
sfxm = S.mix.copy(); N = S.N
voice = np.zeros(N)
for sg in T['segs']:
    v = S.readv(f"{O}/{sg['file']}.wav").copy(); f_ = int(.01 * SR); v[:f_] *= np.linspace(0, 1, f_); v[-f_:] *= np.linspace(1, 0, f_)
    i = int(sg['offset'] * SR); n = min(len(v), N - i); voice[i:i + n] += v[:n]
hop_ = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop_] ** 2)) for i in range(0, N, hop_)])
lvl = np.where(rms > .02, .28, .6); ker = np.ones(8) / 8
lvl = np.convolve(np.pad(lvl, (8, 8), 'edge'), ker, 'same')[8:-8]
env_ = np.interp(np.arange(N), np.arange(len(lvl)) * hop_, lvl)
a, z = int((g('Now', 5) - .05) * SR), int((g('Everyone', 6) - .05) * SR); env_[a:z] *= 0.3
beatmix /= np.abs(beatmix).max(); sfxm /= np.abs(sfxm).max()
out = beatmix * env_ * .5 + sfxm * .45 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.05 * SR); out[-fade:] *= np.linspace(1, 0, fade)
S.write(f'{O}/ton_final.wav', out); print('ok')
