"""CL999G supplement 04, debug reader for one stand-in rehearsal run (synthetic labels).

usage: python -I -B dbg_g4.py PRIVATE_ROOT
Prints the event steps, failure.json (class, reason, trace), PUBLIC.json, and for registered and supplementary
outputs only the NA / skip records (name, reason, location).  No output value is printed.
"""

import json
import sys
from pathlib import Path

if sys.argv[1] == '--cfg':                       # dbg_g4.py --cfg ROOT CASE -> "config_path config_sha256"
    c = json.loads((Path(sys.argv[2]) / 'standins.json').read_bytes())['configs'][sys.argv[3]]
    print(c['path'], c['sha256'])
    sys.exit(0)
P = Path(sys.argv[1])
for line in (P / 'events.jsonl').read_text(encoding='utf-8').splitlines():
    ev = json.loads(line)
    print('EVENT', ev.get('step'), {k: v for k, v in ev.items() if k not in ('step', 't')})
f = P / 'failure.json'
if f.exists():
    fail = json.loads(f.read_bytes())
    print('FAILURE', fail['class'], fail['reason'])
    print(fail['trace'])
if (P / 'PUBLIC.json').exists():
    print('PUBLIC', (P / 'PUBLIC.json').read_text(encoding='utf-8'))
for sub in ('registered', 'supplementary'):
    d = P / sub
    if not d.exists():
        print(sub, 'absent')
        continue
    n_ok = 0
    for p in sorted(d.glob('*.json')):
        v = json.loads(p.read_bytes())
        if isinstance(v, dict) and (v.get('status') == 'NA' or v.get('skipped')):
            print('%s %-20s %s | %s | at %s | %s' % (sub.upper(), p.stem, v.get('class', ''), v.get('reason'), v.get('at'),
                                                     v.get('where')))
        else:
            n_ok += 1
    print('%s files computed: %d' % (sub, n_ok))
