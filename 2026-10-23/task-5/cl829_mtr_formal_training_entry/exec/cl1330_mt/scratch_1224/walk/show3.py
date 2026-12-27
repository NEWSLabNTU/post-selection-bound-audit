"""The findings of the second round, one text file per reader. Usage: show3.py <workflow output json file> <folder>"""
import json, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_text('utf-8')
d = json.loads(raw)
d = d.get('result', d) if isinstance(d, dict) else d
if isinstance(d, str):
    d = json.loads(d)
for r in d:
    out = []
    for k, f in enumerate(r['findings'], 1):
        out += ['--- %d [%s] %s' % (k, f['matters'], f['where']), 'quoted: ' + f['quoted'], 'wrong: ' + f['wrong'], 'shown_by: ' + f['shown_by'], 'corrected: ' + f['corrected']]
    out += ['##### held'] + ['- ' + x for x in r['held']] + ['##### open'] + ['- ' + x for x in r['open']]
    p = Path(sys.argv[2]) / (r['key'] + '.txt')
    p.write_text('\n'.join(out) + '\n', 'utf-8')
    print(r['key'], len(r['findings']), sum(f['matters'] == 'loses_a_seed' for f in r['findings']), p.stat().st_size)
