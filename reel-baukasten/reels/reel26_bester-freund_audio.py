import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
L_ = lambda a, b, u: a + (b - a) * u
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
O = '/home/claude/work/reel36'; DUR = 44.0
T = json.load(open(f'{O}/timeline.json'))
def g(txt, seg, n=0): return [w['t'] for w in T['words'] if w['text'] == txt and w['seg'] == seg][n]
S.init(DUR)
beat = 60 / 100; t = 0.0; k = 0
while t < DUR - .6:
    add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25); t += beat; k += 1
beatmix = S.mix.copy(); S.mix[:] = 0
# Spannung: Ticken wird schneller, Riser bis zum letzten Tippschein, dann Schlag
tt = 0.0
while tt < 3.25:
    iv = L_(0.36, 0.07, (tt / 3.25) ** 1.4); add(hat(), tt, .35 + .4 * tt / 3.25); tt += iv
for ft in (.05, .9, 1.8): add(flick(), ft, .55); add(pop(), ft + .08, .45)
rl = 1.75; n = int(rl * SR); tr = np.arange(n) / SR
riser = (np.sin(2 * np.pi * np.cumsum(180 + 900 * (tr / rl) ** 2) / SR) * .5 + np.random.default_rng(3).standard_normal(n) * .25) * (tr / rl) ** 2
add(riser, 3.33 - rl, .55)
add(thump(), 3.33, 1.0); add(crumple(), 3.36, .5); add(whoosh(.5), 3.3, .4)
add(whoosh(.6), 3.8, .3); add(thump(), g('Runde.', 2), .7)
add(whoosh(), g('So', 3) - .15, .35); add(thump(), g('Zwei', 4), .9); add(whoosh(.4), g('Zwei', 4) + .05, .35)
add(whoosh(), g('Wer', 5) - .2, .4)
for i in range(3): add(pop(), g('drei', 5) - .2 + i * .18, .45)
add(pop(), g('Emojis?', 5) + .25, .5); add(ding(), g('Emojis?', 5) + .3, .3)
add(whoosh(), g('Wer', 6) - .2, .4); add(flick(), g('blind', 6) - .05, .4); add(ding(), g('blind', 6), .35)
add(whoosh(), g('Und', 7) - .2, .4)
for i in range(3): add(pop(), g('verarscht', 7) + i * .45, .4)
add(ding(), g('Begriff?', 7) + .1, .4)
for i in range(4): add(flick(), g('tippen', 8) - .1 + i * .1, .35)
add(thump(), g('Showdown,', 9) - .1, .7)
add(ding(), g('gewinnt', 10), .5); add(cheer(1.6), g('gewinnst', 10) - .1, .35)
add(whoosh(.3), g('tippt', 11) - .1, .4); add(thump(), g('tippt', 11), .9); add(crumple(), g('tippt', 11) + .05, .4)
add(pop(), g('zögern.', 12) - .2, .4)
add(whoosh(), g('Schick', 13) - .15, .45); add(ding(), g('Schick', 13), .45)
sfxm = S.mix.copy(); N = S.N
voice = np.zeros(N)
for sg in T['segs']:
    v = S.readv(f"{O}/{sg['file']}.wav").copy(); f_ = int(.01 * SR); v[:f_] *= np.linspace(0, 1, f_); v[-f_:] *= np.linspace(1, 0, f_)
    i = int(sg['offset'] * SR); n = min(len(v), N - i); voice[i:i + n] += v[:n]
hop_ = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop_] ** 2)) for i in range(0, N, hop_)])
lvl = np.where(rms > .02, .28, .6); ker = np.ones(8) / 8
lvl = np.convolve(np.pad(lvl, (8, 8), 'edge'), ker, 'same')[8:-8]
env_ = np.interp(np.arange(N), np.arange(len(lvl)) * hop_, lvl)
env_[:int((g('So', 3) - .05) * SR)] = 0
a, z = int((g('So', 3) - .05) * SR), int(g('Zwei', 4) * SR); env_[a:z] *= 0.15
beatmix /= np.abs(beatmix).max(); sfxm /= np.abs(sfxm).max()
out = beatmix * env_ * .5 + sfxm * .45 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.05 * SR); out[-fade:] *= np.linspace(1, 0, fade)
S.write(f'{O}/ton_final.wav', out); print('ok')
