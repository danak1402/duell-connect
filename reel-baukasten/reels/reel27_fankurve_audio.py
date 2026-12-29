import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
L_ = lambda a, b, u: a + (b - a) * u
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
O = '/home/claude/work/reel37'; DUR = 39.6
T = json.load(open(f'{O}/timeline.json'))
def g(txt, seg, n=0): return [w['t'] for w in T['words'] if w['text'] == txt and w['seg'] == seg][n]
S.init(DUR)
beat = 60 / 100; t = 0.0; k = 0
while t < DUR - .6:
    add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25); t += beat; k += 1
beatmix = S.mix.copy(); S.mix[:] = 0
# Hook: Schritte der Überläufer, Ankunft bei Tom, Spannung vor dem besten Freund, Schlag bei "Rücken"
for a0 in (-.3, .8, 1.9):
    for k in range(4):
        tt = a0 + k * .2
        if tt >= 0: add(pop(), tt, .28)
    if a0 + .8 >= 0: add(flick(), a0 + .8, .4)
sg = g('sogar', 2) + .1
tt = 2.9
while tt < sg:
    iv = L_(0.4, 0.1, (tt - 2.9) / (sg - 2.9)); add(hat(), tt, .3 + .4 * (tt - 2.9) / (sg - 2.9)); tt += iv
for k in range(4): add(pop(), sg + k * .2, .35)
# Spannungsbett von Frame 0 bis "Rücken": Drone + Riser + Herzschlag, wird immer lauter
end = g('Rücken.', 2); n = int(end * SR); tr = np.arange(n) / SR; u = tr / end
f0 = 55 + 110 * u ** 2
drone = (np.sin(2 * np.pi * np.cumsum(f0) / SR) * .6 + np.sin(2 * np.pi * np.cumsum(f0 * 2.01) / SR) * .25)
rng = np.random.default_rng(5); nz = rng.standard_normal(n); nz = np.convolve(nz, np.ones(40) / 40, mode='same')
sweep = np.sin(2 * np.pi * np.cumsum(300 + 1400 * u ** 3) / SR) * .35
bed = (drone * (.25 + .75 * u) + nz * 2.5 * u ** 2 + sweep * u ** 3) * (.4 + .6 * u ** 1.3)
fade = int(.02 * SR); bed[:fade] *= np.linspace(0, 1, fade); bed[-int(.01 * SR):] *= np.linspace(1, 0, int(.01 * SR))
BED = bed / np.abs(bed).max()
tt = 0.0
while tt < end - .15:
    add(thump(), tt, .25 + .45 * tt / end); tt += L_(0.7, 0.28, (tt / end) ** 1.2)
add(thump(), g('Rücken.', 2), 1.0); add(crumple(), g('Rücken.', 2) + .03, .45)
add(whoosh(), g('So', 3) - .15, .35); add(thump(), g('Zwei', 4), .8); add(whoosh(.4), g('Zwei', 4) + .05, .3)
add(ding(), g('harmlos?', 5), .35)
add(whoosh(), g('Wer', 6) - .2, .4)
for i in range(3): add(pop(), g('drei', 6) - .2 + i * .18, .45)
add(pop(), g('Emojis?', 6) + .25, .5); add(ding(), g('Emojis?', 6) + .3, .3)
add(whoosh(), g('Wer', 7) - .2, .4); add(flick(), g('blind', 7) - .05, .4); add(ding(), g('blind', 7), .35)
add(whoosh(), g('Und', 8) - .2, .4)
for i in range(7): add(pop(), g('zählt', 8) + i * .26, .35)
for i in range(4): add(flick(), g('tippen', 9) - .1 + i * .1, .35)
add(ding(), g('gewinnt', 10), .5)
add(thump(), g('gewinnst', 11), .8); add(ding(), g('gewinnst', 11) + .1, .5); add(cheer(1.8), g('gewinnst', 11), .4)
for k in range(4): add(crumple(), g('keiner', 11) + k * .12, .25)
add(whoosh(), g('Schick', 12) - .15, .45); add(ding(), g('Schick', 12), .45)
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
bedbus = np.zeros(N); bedbus[:len(BED)] = BED[:N]
out = beatmix * env_ * .5 + sfxm * .45 + bedbus * .8 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.05 * SR); out[-fade:] *= np.linspace(1, 0, fade)
S.write(f'{O}/ton_final.wav', out); print('ok')
