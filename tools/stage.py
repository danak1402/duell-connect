"""Prüft, rendert und veröffentlicht die Bilder eines Posts im Repo.
Aufruf: python3 tools/stage.py posts/2026-12-02-13
Gibt am Ende das JSON aus, das der Prüfer für Buffer braucht (Bild-URLs, Alt-Texte, Caption, dueAt)."""
import json, subprocess, sys, asyncio
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'render')); sys.path.insert(0, str(ROOT / 'tools'))
import duell, lint, reel

RAW = 'https://raw.githubusercontent.com/danak1402/duell-connect/main'

def main(d, push=True):
    d = (ROOT / d).resolve(); spec = json.loads((d / 'spec.json').read_text(encoding='utf-8'))
    hard, warn = lint.lint(spec)
    if hard:
        print(json.dumps({'ok': False, 'text_fehler': hard}, ensure_ascii=False, indent=1)); sys.exit(1)
    for old in list(d.glob('*.jpg')) + list(d.glob('reel.mp4')): old.unlink()
    layout = asyncio.run(duell.render(d / 'spec.json'))
    if layout:
        print(json.dumps({'ok': False, 'layout_fehler': layout}, ensure_ascii=False, indent=1)); sys.exit(1)
    is_reel = spec.get('format') == 'reel'
    if is_reel: reel.main(d)
    rel = d.relative_to(ROOT).as_posix(); n = len(spec['slides'])
    if push:
        subprocess.run(['git', '-C', str(ROOT), 'add', rel], check=True)
        subprocess.run(['git', '-C', str(ROOT), 'commit', '-q', '-m', f'Post {d.name}'], check=False)
        subprocess.run(['git', '-C', str(ROOT), 'pull', '-q', '--rebase'], check=False)
        subprocess.run(['git', '-C', str(ROOT), 'push', '-q'], check=True)
    out = {'ok': True, 'hinweise': warn, 'post': d.name,
           'dueAt': f"{spec['date']}T{spec['slot']}:00:00+01:00",
           'format': 'reel' if is_reel else 'carousel',
           'images': [] if is_reel else [{'url': f'{RAW}/{rel}/{i}.jpg', 'altText': spec['alts'][i-1]} for i in range(1, n + 1)],
           'video': {'url': f'{RAW}/{rel}/reel.mp4', 'cover': f'{RAW}/{rel}/cover.jpg'} if is_reel else None,
           'preview': [f'{RAW}/{rel}/{i}.jpg' for i in range(1, n + 1)],
           'caption': spec['caption'], 'tiktok_title': spec.get('tiktok_title', spec['caption'].split('\n')[0][:90])}
    (d / 'buffer.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(json.dumps(out, ensure_ascii=False, indent=1))

if __name__ == '__main__':
    main(sys.argv[1], push='--no-push' not in sys.argv)
