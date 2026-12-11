"""Does the window-order count reproduce the full-table counts the 06 reader took?

The entry commits once per window, in windows.jsonl order (predict_ledger_133.py lines 56, 66, 112), so after k
committed windows the table holds exactly the actions of the first k windows. The new reader finds k with indexed
point queries and reports prefix[k]; this script checks that prefix[k] equals the three full-table counts
(count(*), count(distinct window_id)) on file, and that each window's 'actions' field equals the number of actions
the shared action code yields for it.

Usage: python -B check_prefix_counts.py <windows.jsonl> <dir holding shared_actions.py> <reading.txt> [<reading.txt> ...]
Read-only. Prints observed and expected for every check; exit 1 if any check fails.
"""
import hashlib
import json
import sys
from pathlib import Path

windows_path = Path(sys.argv[1])
sys.path.insert(0, sys.argv[2])
from shared_actions import actions  # noqa: E402

failures = 0


def check(name, observed, expected):
    global failures
    ok = observed == expected
    failures += not ok
    print(f'{"PASS" if ok else "FAIL"} {name}: observed {observed!r} expected {expected!r}')


raw = windows_path.read_bytes()
check('windows.jsonl sha256', hashlib.sha256(raw).hexdigest(),
      '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90')
rows = [json.loads(line) for line in raw.decode('utf-8').splitlines()]
ids = [r['window_id'] for r in rows]
check('window_id unique', len(set(ids)), len(ids))
mismatch = [r['window_id'] for r in rows if r['actions'] != sum(1 for _ in actions(r, False))]
check('actions field equals shared action count (windows differing)', len(mismatch), 0)
prefix = [0]
for r in rows:
    prefix.append(prefix[-1] + r['actions'])
check('total rows per seed (K31 main count)', prefix[-1], 3299254)
check('number of windows', len(rows), 5858)
for reading in sys.argv[3:]:
    record = json.loads(Path(reading).read_text(encoding='utf-8').strip().splitlines()[-1])
    k = record['committed_windows']
    check(f'prefix at {k} windows vs count(*) in {Path(reading).name} at {record["time"]}', prefix[k],
          record['committed_rows'])
print('first window', json.dumps({k: rows[0][k] for k in ('window_id', 'sdc_id', 'anchor', 'actions')}))
print('largest window actions', max(r['actions'] for r in rows), 'smallest', min(r['actions'] for r in rows))
print('RESULT', 'PASS' if failures == 0 else f'FAIL {failures}')
raise SystemExit(1 if failures else 0)
