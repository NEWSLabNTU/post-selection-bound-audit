"""Provisional threshold of segment 1 (CL1024-A section 2): A + B + 256, rounded up to a multiple of 16, MiB."""
import json, math
from pathlib import Path
T5 = Path(__file__).resolve().parents[4]
rows = (T5 / 'cl807_wayformer_noise_production/final_delivery_20261203/FINAL_EVIDENCE.json').read_text(encoding='utf-8').splitlines()
A = int(rows[843].split(':')[1].strip(' ,')) / 2 ** 20
assert '"peak_allocated_bytes"' in rows[843]
line = (Path(__file__).resolve().parents[1] / 'records/MEMTEST_SMALL_console.txt').read_text(encoding='utf-8').splitlines()[6]
r = json.loads(line)
assert r['run'] == 'b24_expandable' and r['rc'] == 0
B = r['process_peak_mib'] - r['allocated_mib']
T = math.ceil((A + B + 256) / 16) * 16
print('A %.2f MiB = 22907785728 bytes, B %.2f = %d - %.2f, A + B = %.2f, + 256 = %.2f, T = %d' % (A, B, r['process_peak_mib'], r['allocated_mib'], A + B, A + B + 256, T))
