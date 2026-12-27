"""Threshold of segment 1 from the batch-128 measurement (CL1020-34 part 2, CL1024-A section 2): process peak + 256, rounded up to a multiple of 16, MiB."""
import json
from pathlib import Path
line = (Path(__file__).resolve().parents[1] / 'records/WAIT_B128_console.txt').read_text(encoding='utf-8').splitlines()[5]
r = json.loads(line)
assert r['run'] == 'b128_expandable' and r['rc'] == 0 and r['batch'] == 128
p = r['process_peak_mib']
print('process peak %d MiB, + 256 = %d, T = %d' % (p, p + 256, (p + 256 + 15) // 16 * 16))
