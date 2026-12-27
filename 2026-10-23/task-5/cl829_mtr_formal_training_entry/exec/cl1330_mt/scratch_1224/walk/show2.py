"""Prints the finished refuters from the journal. Usage: show2.py <workflow folder> <out folder>"""
import json, sys
from pathlib import Path
src, out = Path(sys.argv[1]) / 'journal.jsonl', Path(sys.argv[2])
out.mkdir(exist_ok=True)
names, n = ['before', 'open', 'after', 'ran', 'missed', 'evidence', 'clauses'], 0
started = []
for line in src.read_text('utf-8').splitlines():
    x = json.loads(line)
    if x.get('type') == 'started': started.append(x.get('agentId'))
    if x.get('type') == 'result' and isinstance(x.get('result'), dict):
        r, k = x['result'], started.index(x.get('agentId')) if x.get('agentId') in started else -1
        name = names[k] if 0 <= k < 7 else str(n)
        t = ''
        for i, f in enumerate(r['findings'], 1):
            t += '--- %d [%s] %s\nquoted: %s\nwrong: %s\nshown_by: %s\ncorrected: %s\n' % (i, f['matters'], f['where'], f['quoted'], f['wrong'], f['shown_by'], f['corrected'])
        t += '##### held\n' + '\n'.join('- ' + h for h in r['held']) + '\n##### open\n' + '\n'.join('- ' + h for h in r['open']) + '\n'
        (out / (name + '.txt')).write_text(t, 'utf-8')
        print(name, len(r['findings']), [f['matters'] for f in r['findings']].count('loses_a_seed'), len(t)); n += 1
print('finished', n)
