"""Zeigt, welche Posts für einen Tag gebaut werden müssen (Standard: morgen, Europe/Berlin).
Aufruf: python3 tools/next.py [YYYY-MM-DD]"""
import json, sys, datetime as dt
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT = Path(__file__).resolve().parent.parent
plan = json.loads((ROOT / 'plan.json').read_text(encoding='utf-8'))
day = sys.argv[1] if len(sys.argv) > 1 else str(dt.datetime.now(ZoneInfo('Europe/Berlin')).date() + dt.timedelta(days=1))
todo = []
for e in plan['parallel'] + plan['advent']:
    if e['date'] != day: continue
    e = dict(e, post_id=f"{e['date']}-{e['slot']}", kind='advent' if 'day' in e else 'parallel')
    e['bauen'] = e['status'] == 'offen'
    todo.append(e)
print(json.dumps({'tag': day, 'posts': sorted(todo, key=lambda x: x['slot'])}, ensure_ascii=False, indent=1))
