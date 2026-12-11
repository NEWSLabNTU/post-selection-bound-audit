#!/usr/bin/env python3
"""CL447 watch v8: keep the review workflow's journal and a readable table of every finding with the skeptic's verdict.
Judges nothing.  argv: <journal.jsonl> <new out dir>"""
import json
import os
import sys

sys.dont_write_bytecode = True
JOURNAL, OUT = sys.argv[1:3]
raw = open(JOURNAL, 'rb').read()
os.makedirs(OUT)
with open(os.path.join(OUT, 'journal.jsonl'), 'xb') as f:
    f.write(raw)
label, result = {}, {}
for line in raw.decode('utf-8').splitlines():
    d = json.loads(line)
    if d.get('type') == 'started':
        label[d['agentId']] = d['label']
    elif d.get('type') == 'result':
        result[label[d['agentId']]] = d['result']
rows, cnc = [], []
for name in sorted(result):
    if not (name.startswith('review:') or name == 'critic'):
        continue
    verdicts = {}
    if name.startswith('review:'):
        verdicts = {v['id']: v for v in result.get('refute:' + name[7:], {}).get('verdicts', [])}
    for f in result[name]['findings']:
        rows.append(dict(f, **{'verdict': verdicts.get(f['id'], {}).get('verdict', 'not refuted by anyone (critic)' if name == 'critic' else 'none'),
                               'evidence': verdicts.get(f['id'], {}).get('evidence', ''),
                               'better_fix': verdicts.get(f['id'], {}).get('better_fix', '')}))
    cnc += ['%s: %s' % (name, x) for x in result[name]['could_not_check']]
with open(os.path.join(OUT, 'findings.json'), 'x', encoding='utf-8', newline='\n') as f:
    json.dump({'findings': rows, 'could_not_check': cnc}, f, ensure_ascii=False, indent=1)
for group in sorted({r['id'].rsplit('-', 1)[0] for r in rows}):
    with open(os.path.join(OUT, 'findings_%s.txt' % group), 'x', encoding='utf-8', newline='\n') as f:
        for r in rows:
            if r['id'].rsplit('-', 1)[0] != group:
                continue
            f.write('## %s [%s] %s:%s -> %s\n' % (r['id'], r['severity'], os.path.basename(r['file']), r['line'], r['verdict']))
            for k in ('claim', 'scenario', 'fix', 'evidence', 'better_fix'):
                f.write('%s: %s\n' % (k.upper(), r[k]))
            f.write('\n')
for r in rows:
    print('%-14s %-6s %-9s %s:%s' % (r['id'], r['severity'], r['verdict'][:9], os.path.basename(r['file']), r['line']))
print('SAVED findings=%d' % len(rows))
