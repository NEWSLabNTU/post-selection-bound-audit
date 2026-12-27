"""Prints the finished readers' results from the journal of a workflow, one text file per reader. Usage: show.py <workflow folder> <new folder>"""
import json, sys
from pathlib import Path
J, out = Path(sys.argv[1]) / 'journal.jsonl', Path(sys.argv[2])
out.mkdir(exist_ok=True)
names = {}
for line in J.read_text('utf-8').splitlines():
    x = json.loads(line)
    if x['type'] == 'started':
        names[x['agentId']] = x.get('label', x['agentId']).replace(':', '_')
    elif x['type'] == 'result':
        r = x['result']
        r = json.loads(r) if isinstance(r, str) else r
        t = []
        for k, v in r.items():
            t.append('##### ' + k)
            for i, e in enumerate(v if isinstance(v, list) else [v], 1):
                t.append('--- %d' % i)
                t += ['%s: %s' % kv for kv in e.items()] if isinstance(e, dict) else [str(e)]
        p = out / (names[x['agentId']] + '.txt')
        p.write_text('\n'.join(t) + '\n', 'utf-8')
        print(p.name, p.stat().st_size, {k: len(v) for k, v in r.items() if isinstance(v, list)})
