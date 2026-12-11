#!/usr/bin/env python3
"""CL447 watch v8: rows of the new pins that earlier frozen lists also hold must have the same hash.
Compared: only paths present in both.  argv: <pins> <earlier list>...  exit 0 same, 1 differs"""
import sys

sys.dont_write_bytecode = True
rows = lambda p: {x.split(None, 1)[1].lstrip('*'): x.split(None, 1)[0]
                  for x in open(p, encoding='utf-8').read().splitlines() if x.strip()}
new, bad, compared = rows(sys.argv[1]), 0, set()
for p in sys.argv[2:]:
    for rel, h in rows(p).items():
        if rel in new:
            compared.add(rel)
            bad += new[rel] != h
            print('%-4s %s %s (%s)' % ('OK' if new[rel] == h else 'STOP', h[:8], rel, p))
print('NOT_IN_ANY_EARLIER_LIST %s' % sorted(set(new) - compared))
print('PINS %s pins=%d compared=%d' % ('STOP' if bad else 'CHECKS_PASS', len(new), len(compared)))
sys.exit(1 if bad else 0)
