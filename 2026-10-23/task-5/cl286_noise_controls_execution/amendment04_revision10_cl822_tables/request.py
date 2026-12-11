"""Read only six bound CSVs; stdout is structural evidence, with no row values."""
import csv
import hashlib
import json
import math
import sys
from pathlib import Path

def check(seed, name, observed, expected):
    print(json.dumps(dict(seed=seed, check=name, observed=observed, expected=expected)), flush=True)
    if observed != expected:
        raise SystemExit(1)

def parse_all(row, missing):
    for key in ('L_w', 'n_occ', 'best_swap', 'J_S0_mm', 'H_w_mm'):
        try:
            if key in ('L_w', 'n_occ', 'best_swap'):
                int(row[key])
            elif not math.isfinite(float(row[key])):
                missing[key] += 1
        except (ValueError, TypeError, KeyError):
            missing[key] += 1

def main(plan):
    for s in plan:
        seed = s['seed']
        with Path(s['windows']).open('rb') as f:
            h = hashlib.sha256()
            for block in iter(lambda: f.read(1048576), b''):
                h.update(block)
            check(seed, 'windows_sha256', h.hexdigest(), s['sha'])
            import io
            f.seek(0)
            text = io.TextIOWrapper(f, encoding='utf-8-sig', newline='')
            rows = csv.DictReader(text)
            check(seed, 'windows_header_has_best_swap', 'best_swap' in rows.fieldnames, True)
            with Path(s['actions']).open(encoding='utf-8-sig',newline='') as a:
                check(seed, 'actions_header_has_o_slot', 'o_slot' in next(csv.reader(a)), True)
            total = 0
            available = 0
            unscorable = 0
            bad = dict.fromkeys(('L_w','n_occ','best_swap','J_S0_mm','H_w_mm'), 0)
            for row in rows:
                total += 1
                unscorable += row.get('scorable') != 'True'
                parse_all(row,bad)
                try:
                    available += int(row['L_w']) > 0
                except (ValueError, TypeError, KeyError):
                    pass
            check(seed, 'windows', total, s['count'])
            for key,n in bad.items():
                check(seed, 'invalid_'+key, n, 0)
            check(seed, 'replaceable', available, s['replaceable'])
            check(seed, 'unscorable', unscorable, 0)

main([{'seed': '20261006', 'windows': '/home/thsxw/cl131/formal_s20261006/cl182/scoring/out/windows.csv', 'sha': 'e4bf7669b3157249fbe90a094b74ea70b7799abfa2009327628d27e2d59a369a', 'actions': '/home/thsxw/cl131/formal_s20261006/cl182/scoring/out/actions.csv', 'count': 2915, 'replaceable': 2455}, {'seed': '20261007', 'windows': '/home/thsxw/cl131/cl151_scoring/out/windows.csv', 'sha': '01cc14acddc494b29b006857d6d8549e2058cbd2f60698bd09f44dd30133bcfe', 'actions': '/home/thsxw/cl131/cl151_scoring/out/actions.csv', 'count': 2915, 'replaceable': 2455}, {'seed': '20261008', 'windows': '/home/thsxw/cl131/formal_s20261008/cl167/scoring/out/windows.csv', 'sha': '7681e70ac72fd539b8cf4e4197f76fd74b9d43c7c70fc23cc1280432ee695736', 'actions': '/home/thsxw/cl131/formal_s20261008/cl167/scoring/out/actions.csv', 'count': 2915, 'replaceable': 2455}])
