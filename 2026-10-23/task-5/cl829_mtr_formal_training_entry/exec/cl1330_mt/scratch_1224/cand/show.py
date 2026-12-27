"""Writes the three checkers' results of wf_a7df6b72-9af out of its output file, one text each."""
import json, sys
from pathlib import Path
d = json.loads(Path(sys.argv[1]).read_text('utf-8'))
r = d['result'] if isinstance(d, dict) else d
r = json.loads(r) if isinstance(r, str) else r
for name, x in zip(('watch', 'signed', 'candidate'), r):
    out = []
    for i, f in enumerate(x['findings'], 1):
        out += ['--- %d [%s] %s' % (i, f['cost'], f['where'])] + ['%s: %s' % (k, f[k]) for k in ('quoted', 'wrong', 'shown_by', 'corrected')]
    out += ['##### held'] + ['- ' + v for v in x['held']] + ['##### not checked'] + ['- ' + v for v in x['not_checked']]
    Path('found/%s.txt' % name).write_text('\n'.join(out) + '\n', 'utf-8')
    print(name, len(x['findings']), len(x['held']), len(x['not_checked']))
