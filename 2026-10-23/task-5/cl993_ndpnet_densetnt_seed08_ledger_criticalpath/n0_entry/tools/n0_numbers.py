"""Derived numbers for the N0 delivery: float32 grid at the windows' coordinates, and N0 storage at the measured row size.

Usage: python -B n0_numbers.py WINDOWS_JSONL K_RECEIPT_JSON FREE_BYTES OUT_TXT
WINDOWS_JSONL: the window table (pose = SDC x, y, heading); K_RECEIPT_JSON: receipt of the stand-in marker run
(rows and sqlite bytes per arm, same row layout as a real run); FREE_BYTES: free bytes on 133 /mnt/p5plus.
Forward counts: option A = reading subset + gates, 18,887,142 per seed; option B adds 17,978,760 (N0_FORWARDS_20261207.txt).
"""
import json, math, sys
from pathlib import Path
import numpy as np

rows = [json.loads(x) for x in Path(sys.argv[1]).read_text().splitlines()]
receipt = json.loads(Path(sys.argv[2]).read_text())
free = int(sys.argv[3])
mag = np.array([max(abs(r['pose'][0]), abs(r['pose'][1])) for r in rows])
ulp = np.spacing(mag.astype(np.float32)).astype(np.float64)
lines = [f'windows {len(rows)} sdc |coordinate| max {mag.max():.1f} m median {np.median(mag):.1f} m min {mag.min():.1f} m',
         f'float32 grid at the sdc coordinate: max {ulp.max():.8f} m median {np.median(ulp):.8f} m',
         f'windows with float32 grid >= 0.0009765625 m (|coordinate| >= 8192 m): {int((ulp >= 0.0009765625).sum())}',
         f'epsilon 0.01 m over the largest grid: {0.01 / ulp.max():.2f} grid steps']
arms = receipt['arms']
per_row = {a: v['sqlite_bytes'] / v['rows'] for a, v in arms.items()}
mean_row = sum(v['sqlite_bytes'] for v in arms.values()) / sum(v['rows'] for v in arms.values())
lines.append('stand-in sqlite bytes per row: ' + ' '.join(f'{a} {b:.1f}' for a, b in sorted(per_row.items())) + f' ; pooled {mean_row:.1f}')
A, Bx = 18887142, 17978760
for name, f in (('option A per seed', A), ('option B per seed', A + Bx), ('option A three seeds', 3 * A), ('option B three seeds', 3 * (A + Bx))):
    lines.append(f'{name}: {f} forwards x {mean_row:.1f} B = {f * mean_row / 1e9:.1f} GB')
lines.append(f'133 /mnt/p5plus free {free} B = {free / 1e9:.1f} GB')
Path(sys.argv[4]).write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('\n'.join(lines))
