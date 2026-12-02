"""Textprüfung für eine spec.json. Aufruf: python3 tools/lint.py posts/<id>/spec.json
Gibt Verstöße aus und endet mit Code 1, wenn harte Regeln verletzt sind."""
import json, re, sys
from pathlib import Path

HART = [
    (r'\bwett\w*|\bgewett\w*', 'Wett-Vokabular (Tipp/tippen verwenden)'),
    (r'partyspiel', 'Duell nie Partyspiel nennen'),
    (r'\beinsatz\b|\beinsätze\b|\bpot\b|\bquoten?\b|\bjackpot\b|\bzocken\b|\bglücksspiel', 'Glücksspiel-Vokabular'),
    (r'alkohol|\bbier\b|\bshots?\b|\bwein\b|\bsaufen|\bbesoffen|\btrinkspiel|vortrinken|\bprost\b|\bschnaps|\bvodka|\bcocktail|\bkater\b',
     'Alkohol, auch angedeutet'),
    (r'·', 'Mittelpunkt "·"'),
    (r'—|–| - ', 'Gedankenstrich'),
    (r'✦|✨|★', 'KI-Glitzersymbol'),
    (r'_{3,}|\.{4,}|\[\s*\]', 'Ausfüllfeld'),
    (r'handy\s*(?:in die hand|zocken|scroll)', 'Handy im Fokus'),
]
WARN = [
    (r'\bduelle\b(?!\.)', 'Lieber "Minigames" statt "Duelle" (außer "24 Duelle." auf dem Advent-Cover)'),
    (r'\bapp\b', 'App-Erwähnung: nur auf Duell-Slide oder Footer'),
    (r'gewinn', '"gewinnen" ist ok, aber kein Geldgewinn andeuten'),
]

def texts(spec):
    def walk(o, path):
        if isinstance(o, str): yield path, o
        elif isinstance(o, dict):
            for k, v in o.items():
                if k not in ('type', 'bg', 'date', 'slot', 'kind', 'channels', 'footer'): yield from walk(v, f'{path}.{k}')
        elif isinstance(o, list):
            for i, v in enumerate(o): yield from walk(v, f'{path}[{i}]')
    yield from walk(spec, '')

def lint(spec):
    hard, warn = [], []
    for path, t in texts(spec):
        plain = re.sub(r'<[^>]+>', ' ', t)
        low = plain.lower()
        for rx, msg in HART:
            if re.search(rx, plain, re.I): hard.append(f'{path}: {msg}: "{plain[:60]}"')
        for m in re.finditer(r'\b(\d+)\s*/\s*(\d+)\b', plain):
            if m.group(0).replace(' ', '') == '10/10' or m.group(2) == '18': continue
            hard.append(f'{path}: Seitenzahl wie "1/7" (erlaubt: "10/10" und "Spiel 01/18"): "{m.group(0)}"')
        for rx, msg in WARN:
            if re.search(rx, low):
                if msg.startswith('Lieber') and '24 Duelle' in plain: continue
                warn.append(f'{path}: {msg}')
    cap = spec.get('caption', '')
    if spec.get('werbung') and 'Werbung:' not in cap:
        hard.append('caption: Werbehinweis fehlt ("Werbung: Duell (Platz X) ist unsere eigene App.")')
    if len(spec.get('alts', [])) != len(spec.get('slides', [])):
        hard.append('alts: Anzahl passt nicht zur Slide-Anzahl')
    if len(spec.get('slides', [])) > 10: hard.append('slides: mehr als 10 Slides')
    if len(cap) > 2000: hard.append('caption: zu lang')
    return hard, warn

if __name__ == '__main__':
    p = Path(sys.argv[1]); p = p / 'spec.json' if p.is_dir() else p; spec = json.loads(p.read_text(encoding='utf-8'))
    hard, warn = lint(spec)
    for h in hard: print('FEHLER ', h)
    for w in warn: print('HINWEIS', w)
    if not hard: print('Text ok')
    sys.exit(1 if hard else 0)
