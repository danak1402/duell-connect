import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
O = '/home/claude/work/reel33'; DUR = 35.0
T = json.load(open(f'{O}/timeline.json'))
def g(txt, seg, n=0): return [w['t'] for w in T['words'] if w['text'] == txt and w['seg'] == seg][n]
S.init(DUR)
beat = 60 / 100; t = 0.0; k = 0
while t < DUR - .6:
    add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25); t += beat; k += 1
beatmix = S.mix.copy(); S.mix[:] = 0
add(pop(), 0.05, .4); add(pop(), .3, .4)
add(thump(), g('langweilig.', 1) + .12, .9); add(crumple(), g('langweilig.', 1) + .15, .4)
add(whoosh(), g('Dieses', 2) - .2, .4)
add(thump(), g('Duell.', 2), 1.0); add(cheer(1.4), g('Duell.', 2) + .05, .3)
for w in ['Ein', 'Spiel', 'für', 'ganzen']: add(pop(), g(w, 3), .45)
add(whoosh(.5), g('Jede', 4), .35); add(thump(), g('gezogen.', 4) - .15, .6); add(whoosh(.3), g('gezogen.', 4) - .1, .35)
add(thump(), g('Minigame.', 4), .4)
for k, w in [(5, 'Lena'), (6, 'Mia'), (7, 'Tim')]: add(whoosh(.25), g(w, k) - .15, .4); add(ding(), g(w, k) - .05, .3)
add(pop(), g('Flaggen-Blitz.', 5) - .1, .45)
for i in range(3): add(pop(), g('Emoji-Song.', 6) - .15 + i * .12, .4)
add(pop(), g('Wort', 7) - .1, .45)
add(thump(), g('Aber', 8), .8)
for i in range(4): add(flick(), g('tippen,', 9) - .1 + i * .07, .3)
add(ding(), g('Richtig', 10), .5); add(cheer(1.4), g('Richtig', 10) + .05, .3); add(pop(), g('Punkte', 10), .45)
add(whoosh(), g('Hat', 11) - .1, .35)
add(thump(), g('Ja.', 12), .9); add(thump(), g('falsch.', 12), 1.0); add(crumple(), g('falsch.', 12) + .05, .5); add(cheer(1.5), g('falsch.', 12) + .15, .3)
add(whoosh(), g('Schick', 13) - .15, .45)
add(ding(), g('Duell.', 14), .55)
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
a, z = int((g('Aber', 8) - .05) * SR), int((g('Alle', 9) - .05) * SR); env_[a:z] *= 0.05
beatmix /= np.abs(beatmix).max(); sfxm /= np.abs(sfxm).max()
out = beatmix * env_ * .5 + sfxm * .45 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.05 * SR); out[-fade:] *= np.linspace(1, 0, fade)
S.write(f'{O}/ton_final.wav', out); print('ok')
