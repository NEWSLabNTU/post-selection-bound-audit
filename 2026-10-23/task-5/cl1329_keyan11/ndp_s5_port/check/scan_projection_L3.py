"""Scan the PC three-lane run's E9.json (runs/f4/L3, invented data, my own PC output) for the joint projection
records: count by status, and whether the registered wording reached the record.  PC only; no server record."""
import collections, json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
F = HERE.parent / 'runs/f4/L3/restricted/E9.json'
doc = json.loads(F.read_bytes())
found = collections.Counter()
failures = collections.Counter()
examples = []


def walk(x, path):
    if isinstance(x, dict):
        a = x.get('analysis')
        if isinstance(a, str) and a.startswith('projection_sign') and 'site_index' in x:
            st = x.get('status')
            site = x.get('site') if isinstance(x.get('site'), dict) else {}
            words = bool(site.get('reading_text')) or bool(site.get('sentence_B_clause'))
            found[(st, words)] += 1
            if st != 'complete':
                failures[json.dumps(x.get('failure'), sort_keys=True)] += 1
            if len(examples) < 2:
                examples.append((path, st, sorted(site)[:12]))
        for k, v in x.items():
            walk(v, path + '/' + str(k))
    elif isinstance(x, list):
        for i, v in enumerate(x):
            walk(v, path + '/' + str(i))


walk(doc, '')
print('E9', F.stat().st_size, 'bytes; top keys', sorted(doc)[:12])
print('joint projection records by (status, wording present):', dict(found))
print('failure kinds:', dict(failures))
for e in examples:
    print('example', e)
