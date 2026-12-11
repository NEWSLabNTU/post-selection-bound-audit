"""Print a saved build workflow result of this session: files, findings beside their disposition, what is not met, risks.  Judges nothing.

usage: python -I -B show_build.py RESULT_JSON [KEY ...]"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
with open(sys.argv[1], encoding='utf-8') as f:
    doc = json.load(f)
rows = doc['result'] if isinstance(doc, dict) else doc
if isinstance(rows, str):
    rows = json.loads(rows)
only = sys.argv[2:]
for r in rows:
    if not r or (only and r.get('key') not in only):
        continue
    final = r.get('final') or {}
    done = {d['id']: d for d in final.get('dispositions') or []}
    finds = (r.get('review') or {}).get('findings') or []
    print('######## BUILD %s findings=%d files=%d' % (r.get('key'), len(finds), len(final.get('files') or [])))
    for f in finds:
        d = done.get(f['id'], {})
        print('== %s %s -> %s | %s:%s | %s' % (f['id'], f['severity'], d.get('action'), f['file'].replace('\\', '/').rsplit('/', 1)[-1], f['line'], f['claim'].replace('\n', ' ')[:260]))
        if d.get('action') != 'FIXED':
            print('   WHY %s' % str(d.get('why')).replace('\n', ' ')[:700])
    for k in ('not_met', 'remaining_risks'):
        for x in final.get(k) or []:
            print('%s: %s' % (k.upper(), x.replace('\n', ' ')))
    print('HOW_TO_RUN: %s' % final.get('how_to_run'))
