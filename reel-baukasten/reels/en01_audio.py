import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
O = '/home/claude/work/en01'; DUR = 40.0
T = json.load(open(f'{O}/timeline.json'))
def g(txt, seg, n=0): return [w['t'] for w in T['words'] if w['text'] == txt and w['seg'] == seg][n]
S.init(DUR)
beat = 60 / 100; t = 0.0; k = 0
while t < DUR - .6:
    add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25); t += beat; k += 1
beatmix = S.mix.copy(); S.mix[:] = 0
for i in range(6): add(pop(), .1 + i * .07, .3)
add(thump(), g('believe', 1), .5)
add(whoosh(), g('Here\'s', 2) - .15, .35); add(thump(), g('two', 2), .9); add(whoosh(.4), g('two', 2) + .05, .35)
add(whoosh(), g('Who', 3) - .2, .4)
for i in range(3): add(pop(), g('three', 3) - .2 + i * .18, .45)
add(pop(), g('emojis?', 3) + .25, .5); add(ding(), g('emojis?', 3) + .3, .3)
add(whoosh(), g("Who's", 4) - .2, .4); add(whoosh(.6), g("Who's", 4) + .1, .2)
add(whoosh(), g('And', 5) - .2, .4)
for i in range(7): add(pop(), g('name', 5) + i * .26, .35)
for i in range(4): add(flick(), g('pick', 6) - .1 + i * .1, .35)
add(thump(), g('showdown', 7) - .1, .7)
add(ding(), g('wins,', 8), .5); add(cheer(1.6), g('win', 8) - .1, .35)
add(whoosh(.3), g('picks', 9) - .1, .4); add(thump(), g('picks', 9), .9); add(crumple(), g('picks', 9) + .05, .4)
add(thump(), g('One', 10), .5)
add(whoosh(), g('Send', 11) - .15, .45); add(ding(), g('Send', 11), .45); add(cheer(1.4), g('Send', 11) + .1, .25)
sfxm = S.mix.copy(); N = S.N
voice = np.zeros(N)
for sg in T['segs']:
    v = S.readv(f"{O}/{sg['file']}.wav").copy(); f_ = int(.01 * SR); v[:f_] *= np.linspace(0, 1, f_); v[-f_:] *= np.linspace(1, 0, f_)
    i = int(sg['offset'] * SR); n = min(len(v), N - i); voice[i:i + n] += v[:n]
hop_ = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop_] ** 2)) for i in range(0, N, hop_)])
lvl = np.where(rms > .02, .28, .6); ker = np.ones(8) / 8
lvl = np.convolve(np.pad(lvl, (8, 8), 'edge'), ker, 'same')[8:-8]
env_ = np.interp(np.arange(N), np.arange(len(lvl)) * hop_, lvl)
a, z = int((g("Here's", 2) - .05) * SR), int(g('two', 2) * SR); env_[a:z] *= 0.15
beatmix /= np.abs(beatmix).max(); sfxm /= np.abs(sfxm).max()
out = beatmix * env_ * .5 + sfxm * .45 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.05 * SR); out[-fade:] *= np.linspace(1, 0, fade)
S.write(f'{O}/ton_final.wav', out); print('ok')
