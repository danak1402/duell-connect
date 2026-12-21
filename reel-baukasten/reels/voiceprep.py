"""python3 voiceprep.py <status.json> <outdir> <tempo> <gid1,gid2,...> <gap1,gap2,...>"""
import json, subprocess, sys, wave, numpy as np, os
st, out, T, gids, gaps = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4].split(','), [float(x) for x in sys.argv[5].split(',')]
os.makedirs(out, exist_ok=True)
A = json.load(open(st)); M = {m['generation_id']: m for m in A['media']}
segs = []; words = []; pe = None
for k, g in enumerate(gids, 1):
    m = M[g]; f = f'{out}/s{k}'
    subprocess.run(['curl', '-s', '-o', f + '_orig.mp3', m['url']], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f + '_orig.mp3', '-filter:a', f'atempo={T}', '-ac', '1', '-ar', '44100', f + '.wav'], check=True)
    w = wave.open(f + '.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; h = 441
    r = np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0, len(x)-h, h)]); idx = np.where(r > .015)[0]
    a, b = idx[0]*.01, (idx[-1]+1)*.01
    off = 0.0 if k == 1 else pe + gaps[k-1] - a
    segs.append({'file': f's{k}', 'offset': round(off, 3), 'start': round(off+a, 3), 'end': round(off+b, 3), 'len': len(x)/44100})
    for wd in m['words']:
        if wd['type'] == 'word' and not wd['text'].startswith('['):
            words.append({'text': wd['text'], 't': round(wd['start']/T + off, 3), 'seg': k})
    pe = off + b
json.dump({'segs': segs, 'words': words}, open(f'{out}/timeline.json', 'w'), ensure_ascii=False)
for s in segs: print(s['file'], s['start'], s['end'])
