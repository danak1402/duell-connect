"""Ton fürs Reel: leiser Beat (100 BPM) plus Papier-Geräusche auf den Aktionen."""
import numpy as np, wave
SR = 44100; DUR = 31.0
N = int(SR * DUR); mix = np.zeros(N)
rng = np.random.default_rng(3)

def add(sig, t, g=1.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i < N: mix[i:j] += sig[:j - i] * g

def env(n, a=0.002, d=0.15):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t / d)

def kick():
    n = int(.35 * SR); t = np.arange(n) / SR
    f = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .12)

def hat():
    n = int(.06 * SR); x = rng.standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))  # Hochpass
    return x * env(n, .0005, .015) * .5

def thump():  # Stempel
    n = int(.45 * SR); t = np.arange(n) / SR
    low = np.sin(2 * np.pi * (70 + 60 * np.exp(-t * 40)) * t) * env(n, .001, .09)
    nz = rng.standard_normal(n) * env(n, .0005, .02) * .6
    return low * 1.2 + nz

def whoosh(d=.28):
    n = int(d * SR); x = rng.standard_normal(n)
    k = np.ones(30) / 30; x = np.convolve(x, k, 'same')  # Tiefpass, papierig
    w = np.sin(np.linspace(0, np.pi, n)) ** 2
    return x * w * 2.2

def flick():
    n = int(.08 * SR); x = rng.standard_normal(n)
    return np.diff(np.concatenate([[0], x])) * env(n, .0005, .02) * .9

def ding():
    n = int(1.2 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1320 * t) + .5 * np.sin(2 * np.pi * 2640 * t) + .25 * np.sin(2 * np.pi * 3960 * t)) * env(n, .001, .35) * .5

def crumple():
    n = int(.6 * SR); x = np.zeros(n)
    for _ in range(40):
        p = rng.integers(0, n - 800); x[p:p + 800] += rng.standard_normal(800) * np.exp(-np.arange(800) / 120)
    return x * .5

# Beat
beat = 60 / 100
t = 0.0; k = 0
while t < DUR - .3:
    if not (13.5 <= t < 13.9):  # kurze Pause vor CHAOS
        add(kick(), t, .55 if k % 2 == 0 else .35)
        add(hat(), t + beat / 2, .25)
    t += beat; k += 1

for tt in [4.95, 9.6, 10.9, 12.2, 13.7, 23.6, 27.55]: add(thump(), tt, .9)
for tt in [2.4, 6.4, 13.5, 17.7, 17.95, 18.2, 18.45, 20.0, 20.2, 27.2]: add(whoosh(), tt, .5)
for tt in [8.2, 8.46, 8.72, 8.98, 9.24]: add(flick(), tt, .7)
add(ding(), 9.62, .8)
add(crumple(), 25.0, .7)
add(whoosh(.2), 30.4, .4)

mix /= max(1e-9, np.abs(mix).max()) / .85
fade = int(.25 * SR); mix[-fade:] *= np.linspace(1, 0, fade); mix[:int(.02 * SR)] *= np.linspace(0, 1, int(.02 * SR))
pcm = (mix * 32767).astype(np.int16)
with wave.open('/home/claude/work/reel4/ton.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
