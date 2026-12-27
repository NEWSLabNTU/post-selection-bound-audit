"""Window numbers of noise_rows.ordinals over the MTR window list equal the registered table (window_id, window_index), all 2,915.
usage: python -B check_ordinals.py WINDOWS.jsonl WINDOWS_SHA RANK_RATES_BY_WINDOW.csv CSV_SHA"""
import csv
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'pkg'))
import noise_rows as N

raw, tab = Path(sys.argv[1]).read_bytes(), Path(sys.argv[3]).read_bytes()
assert hashlib.sha256(raw).hexdigest() == sys.argv[2] and hashlib.sha256(tab).hexdigest() == sys.argv[4]
rows = [json.loads(x) for x in raw.decode('utf-8').splitlines()]
mine = N.ordinals([r['window_id'] for r in rows])
table = {}
for r in csv.DictReader(tab.decode('utf-8').splitlines()):
    if table.setdefault(r['window_id'], int(r['window_index'])) != int(r['window_index']):
        sys.exit('table repeats a window with another number')
R = sum((r['n_slots'] - 1) * r['n_candidates'] for r in rows)
T = sum(1 + (r['n_slots'] - 1) * (1 + r['n_candidates']) for r in rows)
print('windows', len(mine), 'table', len(table), 'equal', mine == table)
print('replacements', R, 'ledger rows', T, 'positive noise inputs 8R+2T', 8 * R + 2 * T, 'with zero gates 9R+3T', 9 * R + 3 * T)
print('ORDINALS', 'PASS' if mine == table and len(mine) == 2915 and 9 * R + 3 * T == 30051639 else 'FAIL')
