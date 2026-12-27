import json, numpy as np, sys
sys.path.insert(0, '/home/claude/work')
import sfx as S
from sfx import kick, hat, whoosh, pop, thump, ding, flick, crumple, cheer, add, SR
O = '/home/claude/work/reel27'
T = json.load(open(f'{O}/timeline.json'))
DUR = round(T['segs'][-1]['end'] + 2.0, 2)
def g(txt, seg, n=0): return [w['t'] for w in T['words'] if w['text'] == txt and w['seg'] == seg][n]
st = {s['file']: s['start'] for s in T['segs']}
S.init(DUR)
# Beat: 104 bpm, ab Sekunde 0
beat = 60 / 104; t = 0.0; k = 0
while t < DUR - .6:
    add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25); t += beat; k += 1
beatmix = S.mix.copy(); S.mix[:] = 0
# Hook: Schachtel fliegt, Wuerfel klappern, Bon knallt
add(whoosh(.5), 0, .6); add(thump(), .02, .5)
for i in range(6): add(flick(), .08 + i * .07, .45)
add(whoosh(.4), .25, .35); add(thump(), .55, 1.0); add(crumple(.3), .57, .35)
add(pop(), g('letzte', 2), .5); add(thump(), g('letzte', 2) + .05, .6)
# Grund 1
add(whoosh(), st['s3'] - .15, .4); add(thump(), st['s3'] - .05, .5)
add(thump(), g('zwei', 4) - .1, .8); add(whoosh(.3), g('lost', 4) - .2, .35)
tt = g('lost', 4);
while tt < g('Starr-Duell,', 4) - .05: add(flick(), tt, .3); tt += .07
for w in ('Starr-Duell,', 'Emoji-Kino', 'blind.'): add(ding(), g(w, 4) - .03, .3); add(pop(), g(w, 4) - .05, .4)
tt = g('keine', 5) - .1; iv = .05
while tt < g('andere.', 5) + .1: add(flick(), tt, .3); tt += iv; iv *= 1.12
add(ding(), g('andere.', 5) + .15, .45)
# Grund 2
add(whoosh(), st['s6'] - .15, .4); add(thump(), st['s6'] - .05, .5)
for i in range(4): add(flick(), g('tippen', 7) - .1 + i * .12, .4); add(pop(), g('tippen', 7) - .05 + i * .12, .3)
for i in range(4): add(flick(), g('gewinnt,', 7) - .05 + i * .06, .35)
add(ding(), g('Punkte.', 7), .45); add(cheer(1.4), g('Punkte.', 7), .3)
add(cheer(2.2), st['s8'], .35)
# Rehook 2 und Grund 3
add(whoosh(.5), st['s9'] - .2, .45); add(thump(), st['s9'] + .1, .7)
tt = g('harmlos,', 9)
while tt < g('drei.', 10) - .1: add(hat(), tt, .25); tt += .14
add(thump(), g('drei.', 10), 1.0); add(crumple(.4), g('drei.', 10) + .02, .4)
add(whoosh(), st['s11'] - .15, .45); add(thump(), st['s11'] + .1, .5)
for i in range(4): add(flick(), g('sieht,', 12) - .1 + i * .1, .4)
add(whoosh(.4), g('gezogen', 13) - .2, .35); add(thump(), g('gezogen', 13), .5)
for w, sg in (('genau,', 13), ('Freunden', 13), ('gegen', 13)): add(flick(), g(w, sg) - .1, .45)
add(whoosh(.3), g('bester', 14) - .2, .4); add(thump(), g('bester', 14) + .05, 1.0); add(crumple(.5), g('bester', 14) + .1, .45)
add(whoosh(), g('Schick', 15) - .15, .45); add(ding(), g('Schick', 15), .45)
sfxm = S.mix.copy(); N = S.N
voice = np.zeros(N)
for sg in T['segs']:
    v = S.readv(f"{O}/{sg['file']}.wav").copy(); f_ = int(.01 * SR); v[:f_] *= np.linspace(0, 1, f_); v[-f_:] *= np.linspace(1, 0, f_)
    i = int(sg['offset'] * SR); n = min(len(v), N - i); voice[i:i + n] += v[:n]
hop_ = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop_] ** 2)) for i in range(0, N, hop_)])
lvl = np.where(rms > .02, .28, .6); ker = np.ones(8) / 8
lvl = np.convolve(np.pad(lvl, (8, 8), 'edge'), ker, 'same')[8:-8]
env_ = np.interp(np.arange(N), np.arange(len(lvl)) * hop_, lvl)
# Kurze Stille im Beat vor "Grund drei" fuer Spannung
a, z = int((g('harmlos,', 9) + .3) * SR), int(g('drei.', 10) * SR); env_[a:z] *= np.linspace(1, .1, z - a)
beatmix /= np.abs(beatmix).max(); sfxm /= np.abs(sfxm).max()
out = beatmix * env_ * .5 + sfxm * .45 + voice / np.abs(voice).max() * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.05 * SR); out[-fade:] *= np.linspace(1, 0, fade)
S.write(f'{O}/ton_final.wav', out); print('ok', DUR)
