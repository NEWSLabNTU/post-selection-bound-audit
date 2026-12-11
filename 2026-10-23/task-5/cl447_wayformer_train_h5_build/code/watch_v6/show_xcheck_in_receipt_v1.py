#!/usr/bin/env python3
"""CL447: what of the XCHECK result is inside the already fetched batch receipts (ruling 5e38e682 section 0 lists it as
"not in the fetched files").  Prints counts only.  Reads the local receipts; nothing on 243.
argv: <BATCH_RECEIPT.json>..."""
import collections
import hashlib
import json
import sys

sys.dont_write_bytecode = True
for p in sys.argv[1:]:
    raw = open(p, 'rb').read()
    d = json.loads(raw)
    x = d['xcheck']
    r = x['records']
    outcome = collections.Counter()
    for field, counts in r['per_key'].items():
        outcome['+'.join(sorted(counts))] += 1
    shapes_ok = all(row['model_determined'] for rows in r['shape_differences'].values() for row in rows)
    print('%s receipt=%s' % (d['batch_id'], hashlib.sha256(raw).hexdigest()))
    print('  top-level "xcheck": sections=%s ok=%s' % (sorted(x), x['ok']))
    print('  keys: wayformer=%d autobot=%d equal=%s same_order=%s' % (x['keys']['wayformer'], x['keys']['autobot'],
                                                                     x['keys']['equal'], x['keys']['same_order']))
    print('  records: compared=%d fields=%d outcomes=%s value_differ_keys=%d shape_differences_model_determined=%s'
          % (r['compared_groups'], len(r['per_key']), dict(outcome), len(r['value_differ_keys']), shapes_ok))
