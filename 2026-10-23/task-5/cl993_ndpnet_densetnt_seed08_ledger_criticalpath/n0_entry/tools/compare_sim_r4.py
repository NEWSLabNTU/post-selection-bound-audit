"""Compare the 65536-page file sizes predicted by storage_sim.py (outputs/STORAGE_SIM_20261208.txt, stand-in windows) with
the stand-in r4 receipts (entry r3, 65536 pages), for both models. Prints one line per arm and RESULT EQUAL or DIFFERENT.
Usage: python -B compare_sim_r4.py SIM_TXT RECEIPT_JSON [RECEIPT_JSON ...]
"""
import json, re, sys
from pathlib import Path

sim = {}
for line in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines():
    m = re.match(r'\s+page 65536 case \w+ \((\S+)\) rows (\d+) simulated (\d+) ', line)
    if m:
        sim[m.group(1)] = (int(m.group(2)), int(m.group(3)))
assert set(sim) == {'N1_0', 'N1_0.1', 'N1b_0.1'}, sim
same = True
for rc in sys.argv[2:]:
    r = json.loads(Path(rc).read_text())
    for arm, (rows, size) in sorted(sim.items()):
        a = r['arms'][arm]
        ok = a['rows'] == rows and a['sqlite_bytes'] == size
        same &= ok
        print(f'{Path(rc).name} {arm} rows {a["rows"]} measured {a["sqlite_bytes"]} simulated {size} '
              f'{"equal" if ok else "DIFFERENT"} bytes_per_row {a["sqlite_bytes"] / a["rows"]:.1f}')
print('RESULT', 'EQUAL' if same else 'DIFFERENT')
