#!/usr/bin/env python3
"""CL447 final report, design reading only (no judgement): print the key structure of one receipt, the ledger and the
progress rows, so that the table script reads the right fields.  argv: <receipt.json> <space_ledger.jsonl> <progress.jsonl>"""
import json
import sys

sys.dont_write_bytecode = True


def show(o, pre='', depth=0):
    if isinstance(o, dict) and depth < 3:
        for k, v in o.items():
            if isinstance(v, (dict, list)) and depth < 2:
                print('%s%s: %s(%d)' % (pre, k, type(v).__name__, len(v)))
                if isinstance(v, dict):
                    show(v, pre + '  ', depth + 1)
            else:
                print('%s%s = %s' % (pre, k, json.dumps(v)[:100]))


d = json.load(open(sys.argv[1], encoding='utf-8'))
print('== receipt', sys.argv[1])
show(d)
for p in sys.argv[2:4]:
    rows = [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]
    print('== %s rows=%d' % (p, len(rows)))
    for r in (rows[0], rows[-1]):
        print(json.dumps(r)[:600])
