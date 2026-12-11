#!/usr/bin/env python3
"""CL447: is WRITE exit 1 the documented outcome of a batch with a class-I ego row?  Reads stored receipts only.
Prints, per stored batch receipt: status, WRITE exit code, class-I count.  argv: <root>..."""
import collections
import glob
import json
import os
import sys
seen, table = set(), collections.Counter()
for root in sys.argv[1:]:
    for p in sorted(glob.glob(os.path.join(root, '**', '*BATCH_RECEIPT*.json'), recursive=True)):
        try:
            d = json.load(open(p, encoding='utf-8'))
            rc = d['runs']['WRITE']['returncode']
            n = d['verification']['difference_report']['counts']['class_I']
        except (KeyError, TypeError, ValueError):
            continue
        key = (d['batch_id'], d['attempt'])
        if key in seen:
            continue
        seen.add(key)
        print('%s attempt=%d status=%s WRITE_rc=%s class_I=%s' % (key[0], key[1], d['status'], rc, n))
        table[(d['status'], rc, n)] += 1
print('receipts=%d' % len(seen), {str(k): v for k, v in sorted(table.items(), key=str)})
