"""CL436 supplement 11, T2: the formal scale, read from the real ledgers' label-free metadata. Writes T/layout.json.

Opens INDEX.json and ACTION_IDENTITIES.jsonl of the three formal ledgers and nothing else of them. Paths, digests and
registered totals come from dev32's standin/harness_supp.py constants. The output holds counts, no identifier.
"""
import json
import os

import lib11
import tlib as L
from standin import harness_supp as HS

T = os.environ['S11_T']
rosters, sources = {}, {}
for s, d in sorted(HS.REAL_LEDGER_DIRS.items()):
    want = HS.REAL_LEDGER_08 if s == '20261008' else HS.REAL_LEDGERS[s]
    for name, key in (('INDEX.json', 'index_sha256'), ('ACTION_IDENTITIES.jsonl', 'identities_sha256')):
        p = os.path.join(d, name)
        if L.sha_file(p) != want[key]:
            raise SystemExit('STOP: digest of %s of seed %s' % (name, s))
        sources['%s/%s' % (s, name)] = [p, want[key]]
    rosters[s] = lib11.roster(d)
rows = rosters['20261006']
if any(r != rows for r in rosters.values()):
    raise SystemExit('STOP: the three ledgers differ in roster')
totals = {'scenes': len(rows), 'deletion': sum(r[1] for r in rows), 'replacement': sum(r[0] * r[1] for r in rows),
          'actions_with_order_controls': sum(r[2] for r in rows), 'L_max': max(r[0] for r in rows),
          'actions_max': max(r[2] for r in rows), 'id_chars_max': max(r[3] for r in rows)}
if totals['scenes'] != HS.REAL_WINDOWS or totals['deletion'] != HS.REAL_DELETIONS:
    raise SystemExit('STOP: totals differ from the registered roster')
with open(os.path.join(T, 'layout.json'), 'x', encoding='utf-8') as f:
    json.dump({'fields': lib11.FIELDS, 'rows': rows, 'totals': totals, 'sources': sources,
               'prenative': HS.REAL_PRENATIVE}, f)
print(json.dumps({'totals': totals, 'sources': sources}, indent=1, sort_keys=True))
