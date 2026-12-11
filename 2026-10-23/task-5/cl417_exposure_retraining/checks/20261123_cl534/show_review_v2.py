"""v2 of show_review.py: the second workflow's schema has no 'cases' field (KeyError, records/review_harness_v2_02/findings.err); it prints '-'.  Same items.

Print a saved workflow result of this session: every finding beside the sceptic's verdict.  Judges nothing.

usage: python -I -B show_review.py RESULT_JSON [LENS ...]"""
import json, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
with open(sys.argv[1], encoding='utf-8') as f:
    doc = json.load(f)
rows = doc['result'] if isinstance(doc, dict) else doc
if isinstance(rows, str):
    rows = json.loads(rows)
only = sys.argv[2:]
for r in rows:
    if not r or (only and r['lens'] not in only):
        continue
    review = r.get('review') or {}
    print('######## LENS %s findings=%d' % (r['lens'], len(review.get('findings', []))))
    verdicts = {v['id']: v for v in ((r.get('verify') or {}).get('verdicts') or [])}
    for f in review.get('findings', []):
        v = verdicts.get(f['id'], {})
        print('=== %s found=%s verdict=%s severity=%s | %s:%s cases %s' % (f['id'], f['severity'], v.get('verdict'), v.get('severity'), f['file'].replace('\\', '/').rsplit('/', 1)[-1], f['line'], f.get('cases', '-')))
        for k in ('claim', 'evidence', 'fix'):
            print('  %s: %s' % (k.upper(), f[k]))
        print('  SCEPTIC: %s' % v.get('why'))
        print('  SCEPTIC_FIX: %s' % v.get('fix'))
    print('-- covered: %s' % review.get('covered'))
    print('-- not covered: %s' % review.get('not_covered'))
    print('-- out of scope (self-reported): reviewer=%s | sceptic=%s' % (review.get('out_of_scope_calls'), (r.get('verify') or {}).get('out_of_scope_calls')))
