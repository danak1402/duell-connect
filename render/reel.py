"""Macht aus den 9:16-Slides eines Posts ein Reel (mp4, 1080x1920, 30 fps).
Jede Slide zoomt langsam rein, am Ende jeder Szene ein kurzer Wisch-Übergang zur nächsten.
Dauer pro Slide aus spec.slides[i].dauer (Sekunden, Standard 2.6).
Aufruf: python3 render/reel.py posts/<id>
Ergebnis: posts/<id>/reel.mp4 und cover.jpg (erste Slide)"""
import json, subprocess, sys, shutil, os
from pathlib import Path
from PIL import Image

W, H, FPS, XF = 1080, 1920, 30, 0.28      # XF = Übergangslänge in s
ZOOM = 0.035                               # 3,5 % Zoom pro Szene

def ease(t): return t * t * (3 - 2 * t)

def frame(img, z):
    """Bild um Faktor z (>=1) mittig vergrößert ausschneiden."""
    w, h = img.size; cw, ch = w / z, h / z
    box = ((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2)
    return img.resize((W, H), Image.LANCZOS, box=box)

def encode(frames_iter, out):
    tmp = out.with_suffix('.part.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast',
                          '-crf', '23', '-pix_fmt', 'yuv420p', '-r', str(FPS), str(tmp)], stdin=subprocess.PIPE)
    for f in frames_iter: p.stdin.write(f.tobytes())
    p.stdin.close()
    if p.wait() != 0: raise SystemExit(f'ffmpeg-Fehler bei {out.name}')
    tmp.rename(out)

def scene(cur, nxt, dur):
    n = round(dur * FPS); nx = round(XF * FPS) if nxt is not None else 0
    for k in range(n):
        z = 1 + ZOOM * k / max(n - 1, 1)
        f = frame(cur, z)
        if nxt is not None and k >= n - nx:
            # Wisch nach oben: nächste Slide schiebt sich von unten rein
            t = ease((k - (n - nx) + 1) / nx); off = int(H * (1 - t))
            g = frame(nxt, 1.0); f = f.copy(); f.paste(g.crop((0, 0, W, H - off)), (0, off))
        yield f

def main(d):
    d = Path(d).resolve(); spec = json.loads((d / 'spec.json').read_text(encoding='utf-8'))
    imgs = [Image.open(d / f'{i}.jpg').convert('RGB') for i in range(1, len(spec['slides']) + 1)]
    for im in imgs:
        if im.size != (W, H): raise SystemExit('Slides sind nicht 1080x1920: spec braucht "format": "reel"')
    work = d / '_scenes'; shutil.rmtree(work, ignore_errors=True); work.mkdir()
    parts = []
    for i, im in enumerate(imgs):
        dur = float(spec['slides'][i].get('dauer', 2.6))
        out = work / f's{i+1:02d}.mp4'
        encode(scene(im, imgs[i + 1] if i + 1 < len(imgs) else None, dur), out); parts.append(out)
    lst = work / 'list.txt'; lst.write_text(''.join(f"file '{p.name}'\n" for p in parts))
    tmp = d / 'reel.part.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst),
                    '-c', 'copy', '-movflags', '+faststart', str(tmp)], check=True)
    tmp.rename(d / 'reel.mp4'); shutil.rmtree(work)
    imgs[0].save(d / 'cover.jpg', quality=92)
    total = sum(float(s.get('dauer', 2.6)) for s in spec['slides'])
    print(f'reel.mp4 fertig, {total:.1f} s, {(d / "reel.mp4").stat().st_size / 1e6:.1f} MB')

if __name__ == '__main__':
    main(sys.argv[1])
