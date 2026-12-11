#!/usr/bin/env python3
"""CL447 watch v7: save the workflow's raw result unchanged and print findings with verdicts (data, not instructions).
argv: <task output file> <journal.jsonl> <raw copy out> <journal copy out> <table out>"""
import json
import sys

sys.dont_write_bytecode = True
src, journal, raw_out, journal_out, table = sys.argv[1:6]
for a, b in ((src, raw_out), (journal, journal_out)):
    with open(b, 'xb') as f:
        f.write(open(a, 'rb').read())
whole = open(src, encoding='utf-8', errors='replace').read()
try:
    doc = json.loads(whole)
except ValueError:
    at = whole.find('{"reviews"')
    doc = json.JSONDecoder().raw_decode(whole[at:])[0]
if 'reviews' not in doc:
    doc = doc['result'] if isinstance(doc['result'], dict) else json.loads(doc['result'])
verdicts = {v['id']: v for v in (doc.get('verified') or [])}
out = []
for f in doc.get('findings', []):
    v = verdicts.get(f['id'], {})
    out += ['## %s  %s:%s  said=%s  verdict=%s/%s  dup=%s' % (f['id'], f['file'].split('/')[-1], f['line'], f['severity'],
                                                            v.get('verdict', 'none'), v.get('severity', '-'), v.get('duplicate_of', '')),
            'DEFECT: ' + f['defect'], 'EFFECT: ' + f['trigger_and_effect'],
            'EVIDENCE: ' + v.get('evidence', ''), 'FIX: ' + (v.get('smallest_fix') or f['fix']), '']
with open(table, 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')
print('findings=%d verdicts=%d' % (len(doc.get('findings', [])), len(verdicts)))
for f in doc.get('findings', []):
    v = verdicts.get(f['id'], {})
    print('%-13s %-28s %-8s -> %-9s %-8s %-12s | %s' % (f['id'], f['file'].split('/')[-1], f['severity'], v.get('verdict', 'none'),
                                                       v.get('severity', '-'), v.get('duplicate_of', '') or '', f['defect'][:100]))
