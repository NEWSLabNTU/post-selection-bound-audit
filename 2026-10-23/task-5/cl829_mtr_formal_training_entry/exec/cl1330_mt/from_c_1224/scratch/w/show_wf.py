"""Prints the results of a workflow journal. Usage: show_wf.py <journal> <first finding>"""
import json
import sys
for line in open(sys.argv[1], encoding='utf-8'):
    x = json.loads(line)
    if x.get('type') != 'result':
        continue
    r = x['result'] if isinstance(x['result'], dict) else json.loads(x['result'])
    for i, f in enumerate(r['findings'], 1):
        if i >= int(sys.argv[2]):
            print('\n[%d]' % i, *('%s: %s' % kv for kv in f.items()), sep='\n  ')
    print('\nNOT CHECKED', *r['not_checked'], sep='\n  - ')
    print('\nRIGHT', len(r['checked_right']))
