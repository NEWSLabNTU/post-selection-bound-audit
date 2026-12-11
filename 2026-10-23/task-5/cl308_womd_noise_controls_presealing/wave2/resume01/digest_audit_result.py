"""Print a workflow audit result compactly, for reading.  Judges nothing.

usage: digest_audit_result.py RESULT_FILE list | full KEY [ID ...]
"""
import json
import pathlib
import sys

text = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
obj = None
try:
    obj = json.loads(text)
    obj = obj.get('result', obj)
    if isinstance(obj, str):
        obj = json.loads(obj)
except ValueError:
    obj = json.JSONDecoder().raw_decode(text[text.index('{"done"'):])[0]
mode = sys.argv[2]
groups = [(r['key'], r['found'], r['check']) for r in obj['done'] if r] + [('critic', obj['critic'], None)]
for key, found, check in groups:
    if not found:
        print('##', key, 'no result')
        continue
    v = {x['id']: x for x in (check or {}).get('verdicts', [])}
    if mode == 'list':
        print('##', key, 'findings', len(found['findings']), 'verdicts', len(v), 'breaches', found['scope_breaches'],
              (check or {}).get('scope_breaches'), 'files_needed', found['files_needed'])
        for f in found['findings']:
            r = v.get(f['id'], {})
            print('%-5s %-7s %-19s ruling=%d/%s %-9s %s' % (f['id'], f['severity'], f['when'], f['needs_ruling'],
                  int(r['needs_ruling']) if r else '-', r.get('verdict', '-'), f['claim'].replace('\n', ' ')[:330]))
    elif key == sys.argv[3]:
        for f in found['findings']:
            if sys.argv[4:] and f['id'] not in sys.argv[4:]:
                continue
            r = v.get(f['id'], {})
            print('=== %s %s/%s %s' % (f['id'], f['severity'], f['when'], r.get('verdict', '-')))
            for k in ('claim', 'evidence', 'consequence', 'action'):
                print('%s: %s' % (k, f[k]))
            for k in ('reason', 'corrected_action', 'needs_ruling'):
                if k in r:
                    print('  verdict %s: %s' % (k, r[k]))
        if not sys.argv[4:]:
            print('not covered:', found['not_covered'])
