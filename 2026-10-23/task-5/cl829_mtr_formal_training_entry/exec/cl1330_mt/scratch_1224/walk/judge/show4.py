"""The verdicts of the four judges, one text file each, and one table. Usage: show4.py <workflow output json> <folder>"""
import json, sys
from pathlib import Path
d = json.loads(Path(sys.argv[1]).read_text('utf-8'))
d = d.get('result', d) if isinstance(d, dict) else d
d = json.loads(d) if isinstance(d, str) else d
rows = []
for r in d:
    out = []
    for v in sorted(r['verdicts'], key=lambda v: v['number']):
        rows.append((v['number'], v['verdict'], v['lost'][:110]))
        out += ['=== %d %s' % (v['number'], v['verdict'])] + ['%s: %s' % (k, v[k]) for k in ('why', 'shown_by', 'lost', 'was_run', 'words', 'code_defect')]
    out += ['=== also seen'] + ['- ' + x for x in r['also_seen']]
    p = Path(sys.argv[2]) / ('verdict_%s.txt' % r['key'])
    p.write_text('\n'.join(out) + '\n', 'utf-8')
    print(p.name, p.stat().st_size)
print(sorted(set(range(1, 27)) - {r[0] for r in rows}), 'missing')
for r in sorted(rows):
    print(*r, sep=' | ')
