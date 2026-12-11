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
