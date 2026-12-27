"""Prints the results in a workflow journal. Usage: journal.py <journal.jsonl>"""
import json, sys
for line in open(sys.argv[1], encoding='utf-8'):
    d = json.loads(line)
    r = d.get('result')
    if r is None:
        continue
    r = json.loads(r) if isinstance(r, str) else r
    print('=' * 100, d.get('label') or d.get('key', '')[:12])
    for f in r.get('findings', []):
        print('-', f['severity'].upper(), '|', f['where'], '\n   ', f['what'], '\n    INPUT', f['input'])
    print('CHECKED'); [print('  *', x) for x in r.get('checked', [])]
    print('NOT CHECKED'); [print('  *', x) for x in r.get('not_checked', [])]
