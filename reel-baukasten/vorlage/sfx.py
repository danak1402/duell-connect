"""Kleine Sound-Bibliothek für Duell-Reels (synthetisch, mono, 44,1 kHz)."""
import numpy as np, wave
SR = 44100
rng = np.random.default_rng(7)
def _t(d): return np.arange(int(d * SR)) / SR
def env(d, a=.005, r=None):
    t = _t(d); r = r or d; e = np.minimum(1, t / a) * np.exp(-t / (r / 5)); return e
def kick(): t = _t(.35); f = 50 + 90 * np.exp(-t * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9)
def hat(): n = rng.standard_normal(int(.06 * SR)); n = np.diff(n, prepend=0); return n * np.exp(-_t(.06) * 70) * .5
def whoosh(d=.35):
    n = rng.standard_normal(int(d * SR)); k = np.ones(30) / 30; n = n - np.convolve(n, k, 'same')
    t = _t(d); return n * np.sin(np.pi * t / d) ** 2 * .6
def pop(): t = _t(.09); f = 900 - 500 * t / .09; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 45)
def thump():
    t = _t(.4); f = 70 + 60 * np.exp(-t * 18); n = rng.standard_normal(len(t)) * np.exp(-t * 60) * .3
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + n
def ding(): t = _t(.9); return (np.sin(2 * np.pi * 1320 * t) + .5 * np.sin(2 * np.pi * 2640 * t) + .3 * np.sin(2 * np.pi * 3960 * t)) * np.exp(-t * 5) * .5
def flick(): t = _t(.03); return rng.standard_normal(len(t)) * np.exp(-t * 200) * .7
def crumple(d=.5):
    n = np.zeros(int(d * SR))
    for _ in range(40):
        i = rng.integers(0, len(n) - 800); n[i:i + 800] += rng.standard_normal(800) * np.exp(-np.arange(800) / 120) * rng.random()
    return n * .6
def cheer(d=1.5):
    n = rng.standard_normal(int(d * SR)); k = np.ones(8) / 8; n = np.convolve(n, k, 'same')
    t = _t(d); am = 1 + .4 * np.sin(2 * np.pi * 7 * t + rng.random() * 6)
    return n * am * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .6) * .5
def init(dur):
    global N, mix
    N = int(dur * SR); mix = np.zeros(N); return mix
def add(snd, t, g=1.):
    i = int(t * SR)
    if i >= N or i < 0: return
    s = snd[:N - i] * g; mix[i:i + len(s)] += s
def write(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
def readv(path):
    with wave.open(path) as f: return np.frombuffer(f.readframes(f.getnframes()), np.int16) / 32768
