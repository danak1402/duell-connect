"""Ton für Reel 06 'Fang nie dieses Spiel an': Beat (100 BPM), Papier-Geräusche, Stimme, weiches Ducking."""
import numpy as np, wave, json, subprocess
exec(open('/home/claude/work/reel11_audio.py').read().split('beat=60/100')[0].replace('DUR = 40.1', 'DUR = 36.0'))
O = '/home/claude/work/reel13'
W = {}
for w in json.load(open(f'{O}/words.json')): W.setdefault(w['text'], []).append(w['start'])
g = lambda k, n=0: W[k][n]

# Beat mit Pause bei "Max schaut dich an"
beat = 60 / 100; t = 0.0; k = 0; still = (g('schaut') - .45, g('stoppt') - .1)
while t < DUR - .6:
    if not (still[0] <= t < still[1]):
        add(kick(), t, .55 if k % 2 == 0 else .35); add(hat(), t + beat / 2, .25)
    t += beat; k += 1
beatmix = mix.copy(); mix[:] = 0

# Geräusche
add(whoosh(), 0.0, .35)
for i in range(4): add(flick(), g('Die') + .2 + i * .45, .6)
add(pop(), g('Max,'), .7); add(pop(), g('Tom.'), .7); add(whoosh(), g('Tom.') + .2, .35)
add(whoosh(), g('Minigame:'), .45)
for a in [0, .06, .24, .36]: add(flick(), g('tippen') + a, .8)
add(thump(), g('Tom.', 1), .9)
add(whoosh(.4), g('stoppt') - .25, .4)
add(ding(), g('zwei.'), .6); add(cheer(1.4), g('zwei.') + .05, .5)
add(thump(), g('Max', 2), .7)
add(pop(), g('Punkte.'), .7); add(ding(), g('Punkte.'), .4)
add(crumple(), g('los.') - .1, .8)
add(whoosh(), g('Schick'), .45)
sfx = mix.copy()

# Stimme
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{O}/voice.mp3', '-ac', '1', '-ar', str(SR), f'{O}/voice.wav'], check=True)
with wave.open(f'{O}/voice.wav') as f: v = np.frombuffer(f.readframes(f.getnframes()), np.int16) / 32768
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]

# Ducking: Beat 0,28 unter Sprache, 0,6 in Pausen über 0,6 s, Rampen 0,3 s
hop_ = int(.05 * SR); rms = np.array([np.sqrt(np.mean(voice[i:i + hop_] ** 2)) for i in range(0, N, hop_)])
sp = rms > .02
i = 0
while i < len(sp):  # Lücken unter 0,6 s schließen
    if not sp[i]:
        j = i
        while j < len(sp) and not sp[j]: j += 1
        if i > 0 and j < len(sp) and (j - i) * .05 < .6: sp[i:j] = True
        i = j
    else: i += 1
lvl = np.where(sp, .28, .6)
ramp = int(.3 / .05); ker = np.ones(ramp) / ramp
lvl = np.convolve(np.pad(lvl, (ramp, ramp), 'edge'), ker, 'same')[ramp:-ramp]
env_ = np.interp(np.arange(N), np.arange(len(lvl)) * hop_, lvl)

beatmix /= np.abs(beatmix).max(); sfx /= np.abs(sfx).max()
out = beatmix * env_ * .5 + sfx * .45 + voice / max(1e-9, np.abs(voice).max()) * .95
out /= max(1, np.abs(out).max() / .97)
fade = int(.3 * SR); out[-fade:] *= np.linspace(1, 0, fade)
with wave.open(f'{O}/ton_final.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('ok')
