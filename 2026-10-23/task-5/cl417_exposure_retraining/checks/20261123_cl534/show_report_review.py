"""Print the saved report-verification result: an index of every finding, or the sceptic's wording for chosen lenses.  Judges nothing.

usage: python -I -B show_report_review.py RESULT_JSON index|LENS"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
path, mode = sys.argv[1:]
with open(path, encoding='utf-8') as f:
    doc = json.load(f)
res = doc['result'] if 'result' in doc else doc
if isinstance(res, str):
    res = json.loads(res)
ver = {v['id']: v for v in ((res.get('verify') or {}).get('verdicts') or [])}
for r in res['reviews']:
    if mode not in ('index', r['key']):
        continue
    print('######## %s findings=%d' % (r['key'], len(r['findings'])))
    for f in r['findings']:
        v = ver.get(f['id'], {})
        print('== %s %s->%s %s | %s | %s' % (f['id'], f['severity'], v.get('severity'), v.get('verdict'), f['where'][:90], f['claim'].replace('\n', ' ')[:175 if mode == 'index' else 900]))
        if mode != 'index':
            print('  SCEPTIC: %s' % str(v.get('why')).replace('\n', ' ')[:700])
            print('  FIX: %s' % str(v.get('fix')).replace('\n', ' '))
